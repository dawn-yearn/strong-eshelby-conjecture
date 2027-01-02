"""Read existing pilot and sealed production units. Diagnostic counters and exact inertia replay."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import json,sys,hashlib
from pathlib import Path
from math import factorial as fact

def inertia(A):
    # Independent rational Schur complement with fixed order, no tolerance.
    cnt=0
    while A:
        if not A[0][0]:
            for j in range(1,len(A)):
                if A[j][0]:
                    # An isotropic 2 by 2 pair has one pivot of each sign.
                    idx=[i for i in range(1,len(A)) if i!=j]
                    u=A[j][0]; v=A[j][j]
                    A=[[A[a][b]+A[a][0]*A[b][0]*v/u**2-
                        (A[a][j]*A[b][0]+A[a][0]*A[b][j])/u for b in idx] for a in idx]
                    cnt+=1
                    break
            else:
                A=[row[1:] for row in A[1:]]
        else:
            d=A[0][0]
            cnt+=int(d<0)
            A=[[v-r[0]*s/d for v,s in zip(r[1:],A[0][1:])] for r in A[1:]]
    return cnt

def inspect(x):
    m=[(l,abs(i)) for l in (0,2,4) for i in range(-l,l+1)]
    w=[F(fact(l+j),(2 if j else 1)*(2*l+1)*fact(l-j)) for l,j in m]
    C=x["matrix"]
    def get(i,j):
        a,b=max(i,j),min(i,j)
        return F(int(C[a*(a+1)//2+b],16),2**x["bits"])
    expected=[]
    for n,t in [(5,5),(14,14),(14,2)]:
        r=range(1,n+1)
        M=[[t*w[i]*int(i==j)-get(i,j) for i in r] for j in r]
        expected.append(inertia(M))
    if expected!=x["lower_counts"]:raise ArithmeticError("inertia")
    return expected

def marks(x):
    if "matrix" not in x:return set()
    a,b=x["sums8"]
    r,t,_=x["lower_counts"]
    return {s for s,flag in (("first",r>=3 or a>40 or x["first_all"]),
                             ("joint",t>=7 or b>112),("first_z",x["z_first"]),
                             ("joint_z",x["z_joint"])) if flag}

def review(job,full=False):
    folder=Path(__file__).resolve().parent.parent/"20270102_office"/"prepared"/job/"results"/"office"/job/"collected"
    report=json.loads((folder/"output/result.json").read_bytes())
    by_id={};c=Counter();first=defaultdict(dict);checked=0
    for rec in json.loads((folder/"receipts.json").read_bytes()):
        idx=rec["index"]
        buf=(folder/"units"/f"{idx:08d}.json").read_bytes()
        if hashlib.sha256(buf).hexdigest()!=rec["sha256"]:raise ValueError("digest")
        row=json.loads(buf)
        if row["index"]!=idx or idx in by_id:raise ValueError("index")
        by_id[idx]=row["task"]
        for x in row["result"]["results"]:
            if "matrix" not in x:
                c["unresolved"]+=1
                continue
            if idx<16 or full:
                inspect(x)
                checked+=1
            a=marks(x)
            if idx<2 and a:raise ValueError("ellipsoid control")
            if "joint" in a and "first" not in a:c["joint_without_first_at_k"]+=1
            if x["lower_counts"]!=x["upper_counts"]:c["threshold_inconclusive"]+=1
            for label in a:first[idx].setdefault(label,x["k"])
        if idx<16:print(idx,dict(first[idx]))
    if len(by_id)!=report["completed"]:raise ValueError("coverage")
    print("units",len(by_id),"inertias independently checked",checked*3,dict(c))
    if job=="el_02a_exact":
        groups=json.loads(Path(__file__).with_name("groups.json").read_bytes())
        for name in dict.fromkeys(g["block"] for g in groups):
            s=Counter()
            for g in groups:
                if g["block"]!=name:continue
                i,j=g["raw"],g["corrected"]
                if i not in by_id or j not in by_id:
                    s["partial" if i in by_id or j in by_id else "unseen"]+=1
                    continue
                s["matched"]+=1
                for t,arm in [(i,"raw"),(j,"corrected")]:
                    x=first[t]
                    if "joint" in x:s[arm+"_joint"]+=1
                    if "first" in x:s[arm+"_first"]+=1
                    if x.get("joint",1000)<x.get("first",1000):s[arm+"_joint_lead"]+=1
                if first[j].get("first",1000)>first[i].get("first",1000):s["first_delay"]+=1
            print(name,dict(s))
if __name__=="__main__":
    review(sys.argv[1] if len(sys.argv)>1 else "el_02a_pilot","--full" in sys.argv)
