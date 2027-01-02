"""Read-only analysis of the archived family coefficients, without generating jets."""
from collections import Counter
from fractions import Fraction as F
import gzip
import hashlib
import json
from math import factorial, prod
from pathlib import Path

root = Path(__file__).resolve().parents[2] / "20270101_office/inverse/results/office/el_01n_inverse/collected"
result = json.loads((root / "output/result.json").read_bytes())


def read(name):
    raw = (root / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == result["inventory"][name]
    return raw


def data(j):
    return json.loads(read(f"science/{j:04d}/result.json"))


def selected(j, words):
    path = f"science/{j:04d}/rows.gz"
    out = {}
    with gzip.open(root / path) as f:
        header = json.loads(next(f))
        assert header["version"] == 1 and header["identity"] == families[j]["identity"]
        for line in f:
            word, den, values, _ = json.loads(line)
            key = tuple(word)
            if key in words:
                factor = int(den, 16) * prod(factorial(n) for n in Counter(word).values())
                out[key] = [F((-1)**(len(word)+1)*int(v,16), factor) for v in values]
                if len(out) == len(words):
                    break
    assert len(out) == len(words)
    return out


families = {j: item for j in range(result["accepted"]) if (item := data(j))["config"]["type"] == "family"}
print("families", Counter(x["config"]["law"] for x in families.values()))
for j in families:
    read(f"science/{j:04d}/rows.gz")
groups = Counter()
for item in families.values():
    cfg = item["config"]
    if "modes" not in cfg:
        for name, row in item["series"].items():
            groups[name, "signs"] += int("-" in row["signs"] or "0" in row["signs"])
            groups[name, "renewal"] += int("-" in row.get("renewal",""))
            groups[name, "pivots"] += int(any(set(h) - {"+"} for h, _ in row["pivots"]))
            groups[name, "ratio"] += int(bool(set(row["ratio"]) - {"+"}))
print("single pair adverse cases", groups)
print("recurrence rank losses", Counter((d-rank, d-test) for item in families.values()
      for row in item["series"].values() for _, _, attempts in row.get("recurrence", [])
      for _, _, d, rank, test in attempts))
for j in (135,136,424):
    words = [(-3,)+(0,)*h+(3,) for h in range(6)]
    print("axial", j, [str(v[3]) for v in selected(j,words).values()])
for j in (63,64,65,108,129,170,225):
    words = {63:[(-3,-1,1,3)],64:[(-3,-1,1,3)],65:[(-3,-1,1,3)],
             108:[(-5,2,2)],129:[(-6,2,2)],170:[(-8,-8,7,7,7)],
             225:[(-9,-9,6,6,6)]}[j]
    print("mixed",j,[(w,list(map(str,v[:4]))) for w,v in selected(j,words).items()])
for j in (75,76,77,225,226,228):
    r,t = families[j]["config"]["modes"]
    a,b = (2,1) if t == 2*r else (3,2)
    w = (-t,)*b+(r,)*a
    words = [(-r,r),(-t,t),w]
    values = selected(j,words)
    print("phase",j,[(k,str(values[k][3])) for k in words])


def determinants(seq):
    size = (len(seq)+1)//2
    det = F(1)
    mat = [[seq[a+b] for a in range(size)] for b in range(size)]
    for k in range(size):
        det *= mat[k][k]
        yield det
        for a in range(k+1,size):
            for b in range(k+1,size):
                mat[a][b] -= mat[a][k]*mat[k][b]/mat[k][k]


for j in (81,82,83,485):
    words = [(-3,)*n+(3,)*n for n in range(1,16)]
    values = selected(j,words)
    seq = [values[w][3] for w in words]
    det = list(determinants(seq))
    assert all(v > 0 for v in det[:7]) and det[7] < 0
    print("spin 3 H8", j, float(det[7]))
for j,item in families.items():
    if item["config"]["law"] != "branch":
        continue
    with gzip.open(root / f"science/{j:04d}/rows.gz") as f:
        header = json.loads(next(f))
    seq = [F(int(n,16),int(d,16)) for _,h,(n,d) in header["material"] if not h]
    for shift in [0,1]:
        assert all(v > 0 for v in determinants(seq[shift:]))
    print("detuning verified",j,item["config"]["r"],len(seq))
