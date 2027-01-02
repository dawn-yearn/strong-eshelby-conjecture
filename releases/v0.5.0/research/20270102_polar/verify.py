"""Readback of local and Office pilot payloads, with exact interval checks."""
import science as s, json, sys, time
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256

def datum(x):
    return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def local():
    tasks=json.loads(Path("pilot_tasks.json").read_bytes())
    out={}
    for i in [0,1,2,3,4,5,6,7,9,8]:
        t=tasks[i]
        start=time.monotonic()
        r=s.compute(t)
        for d in r['results']:
            if 'matrix' not in d: raise ValueError(d)
            a,b=d['sums8']
            if i<2 and (a>40 or b>112): raise ValueError("control failure")
        out[str(i)]=datum(r)
        print(i,round(time.monotonic()-start,3),out[str(i)],flush=True)
        Path("local.json").write_text(json.dumps(out,indent=1))
        if i in [1,2,4]:
            for k in [2,6]:
                probe(t,k)

def probe(t,k):
    # Full rational congruence with fractions. Bound directions validated via independent exact LDL.
    axes=s.spec(t)
    mom,v=s.moments(t,s.request(axes,k))
    V,G,L=s.assemble(axes,mom,k)
    B=192
    lo=s.bounds(G,L,V,B,1)
    hi=s.bounds(G,L,V,B,-1)
    n=len(G);m=len(L[0])
    R=[[F(0)]*m for j in range(m)]
    for i in range(n):
        d=G[i][i]
        if d<=0:raise ValueError("nonpositive G")
        for j in range(i+1,n):
            a=G[j][i]/d
            for u in range(i+1,j+1):G[j][u]-=a*G[u][i]
            for u in range(m): L[j][u]-=a*L[i][u]
        for j in range(m):
            for u in range(m):R[j][u]+=L[i][j]*L[i][u]/d/V
    for side,H in [(1,lo),(-1,hi)]:
        D=[[side*(x-F(v,1<<B)) for x,v in zip(a,b)] for a,b in zip(R,H)]
        while D:
            d=D[0][0]
            if d<=0: raise ValueError("bad enclosure")
            D=[[val-row[0]*f/d for val,f in zip(row[1:],D[0][1:])] for row in D[1:]]
    print("verified Loewner bounds",t.get("m","control"),k,flush=True)

def compare(folder):
    local=json.loads(Path("local.json").read_text())
    jobs=json.loads(Path("pilot_tasks.json").read_text())
    secs=[]
    for file in sorted(Path(folder).glob("*.json")):
        rec=json.loads(file.read_bytes())
        i=rec['index']
        s.need(rec['task']==jobs[i],"wrong task")
        r=rec['result']
        if str(i) in local: s.need(local[str(i)]==datum(r),"host mismatch")
        secs.append(rec['seconds'])
        print(i,round(rec['seconds'],2),str(i) in local,r["degree"],
              [(v["k"],v["lower_counts"][1],v["sums8"],v["first_all"],v["z_joint"]) for v in r["results"]])
    s.need(len(secs)==len(jobs),"incomplete")
    print("worker seconds",sum(secs),"payload matches",len(local))

if __name__=="__main__":
    if len(sys.argv)>1:compare(sys.argv[1])
    else:local()
