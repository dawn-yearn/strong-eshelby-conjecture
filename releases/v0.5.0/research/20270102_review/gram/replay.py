"""Audit the sealed Gram search inventory and replay the archived integer vectors."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, prod
from pathlib import Path
import gzip
import json

ROOT = Path(__file__).resolve().parents[2] / "20270101_office/inverse/results/office/el_01n_inverse/collected"


def digest(data):
    return sha256((json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()).hexdigest()


def parts(mass, minimum=3):
    if mass == 0:
        yield ()
    for k in range(minimum, mass + 1):
        for tail in parts(mass - k, k):
            yield (k,) + tail


def coefficients(path, certificate):
    table = {}
    with gzip.open(path, "rt") as f:
        header = json.loads(next(f))
        assert header == {"version": 1, "material": [], "identity": certificate["identity"]}
        for line in f:
            signed, denominator, values, _ = json.loads(line)
            key = tuple(signed)
            assert key not in table and int(denominator, 16) > 0
            scale = int(denominator, 16) * prod(factorial(n) for n in Counter(key).values())
            table[key] = [F((-1)**(len(key)+1) * int(v, 16), scale) for v in values]
    assert len(table) == certificate["nodes"]
    return table


def replay(g, table):
    c = F(g["c"])
    weights = {}
    for word, i, t in g["witness"]:
        key = tuple(word), i
        assert key not in weights and len(word) <= g["degree"] and all(k >= 3 for k in word)
        assert i >= (1 if word else 3)
        weights[key] = int(t, 16)

    def row(p, q, i):
        signed = tuple(sorted(p + tuple(-k for k in q)))
        key = min(signed, tuple(-k for k in reversed(signed)))
        v = table[key]
        if len(key) == 1 and i == 1:
            assert len(v) == 1
            m = abs(key[0])
            variance = F(4*(m+1), (2*m+3)**2*(2*m+5))
            return ((1-2*c)*F(2*m+3, 2*m+1)-1) / ((2*m+3)*variance)
        return v[i] if i < len(v) else F(0)

    def entry(p, q):
        value = F(0)
        for (word, i), t in weights.items():
            if not word:
                value += t * row(p, q, i)
                continue
            for a, b in ((p, q), (q, p)):
                rest = list(a)
                for k in word:
                    if k not in rest:
                        break
                    rest.remove(k)
                else:
                    value += t * row(tuple(rest), b, i)
        return value

    sizes = []
    for mass in range(3, g["layers"] + 1):
        basis = sorted(parts(mass), key=lambda p: (len(p), p))
        A = [[entry(p, q) for q in basis] for p in basis]
        assert A == list(map(list, zip(*A)))
        sizes.append(len(A))
        while A:
            pivot = A[0][0]
            assert pivot > 0
            A = [[v - r[0]*s/pivot for v, s in zip(r[1:], A[0][1:])] for r in A[1:]]
    print("exact PD", c, "degree", g["degree"], "sizes", sizes, "total", sum(sizes),
          "witness", digest(g["witness"]))


def main():
    assert __debug__
    run = json.loads((ROOT / "output/result.json").read_bytes())
    plan = json.loads((ROOT / "manifests/plan.json").read_bytes())
    assert run["accepted"] == len(run["receipts"])
    total = Counter()
    for j, item in enumerate(plan):
        if not item["key"].endswith(("first_gram", "multipliers")):
            continue
        receipt = run["receipts"][j]
        assert receipt["status"] == "recorded" and all(receipt[k] == v for k, v in item.items())
        folder = ROOT / "science" / f"{j:04d}"
        for path in (folder / "result.json", folder / "complete.json", folder / "rows.gz"):
            h = sha256(path.read_bytes()).hexdigest()
            assert run["inventory"][path.relative_to(ROOT).as_posix()] == h
        seal = json.loads((folder / "complete.json").read_bytes())
        cert = seal["body"]
        assert digest(cert) == seal["sha256"] and cert["passed"]
        for name, h in cert["files"].items():
            assert sha256((folder / name).read_bytes()).hexdigest() == h
        doc = json.loads((folder / "result.json").read_bytes())
        cfg = doc["config"]
        assert digest(cfg) == receipt["config_sha256"] and doc["identity"] == cert["identity"]
        assert cfg["type"] == "gram" and cfg["law"] == "raw"
        assert len(doc["search"]) == len(cfg["tests"])
        assert sum(g["proved"] for g in doc["search"]) == cert["certified"]
        table = coefficients(folder / "rows.gz", cert) if cert["certified"] else None
        print(f"unit {j:04d} weight {cfg['mass']}")
        for g, (degree, c, steps) in zip(doc["search"], cfg["tests"]):
            assert (g["degree"], g["c"], g["layers"]) == (degree, c, cfg["mass"])
            total[g["proved"]] += 1
            if g["proved"]:
                replay(g, table)
            else:
                assert g["iterations"] == steps
                print("no certificate", c, "degree", degree, "worst", g["worst_mass"],
                      "best minimum", g["best_minimum"])
    print("certified", total[True], "uncertified", total[False])


if __name__ == "__main__":
    main()
