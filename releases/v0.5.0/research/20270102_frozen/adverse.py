"""Exact common-product evaluation of A15_02, without constructing Gram matrices."""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

source = Path(__file__).resolve().parent.parent / "20270102_weight15"
run = source / "runs/A15_02"


def pinned(path, expected):
    data = path.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(path)
    return data


def unpack(rows):
    return {(tuple(head), i): F(int(a, 16), int(b, 16))
            for head, i, (a, b) in rows}


def words(m, second):
    for n in range(m // second + 1):
        rem = m - n * second
        if rem % 3 == 0:
            yield (3,) * (rem // 3) + (second,) * n


def evaluate(table, weights, second):
    """Sum ordered pairs. The two orientations of a head give twice its first sum."""
    def raw(a, b, i):
        signed = tuple(sorted(a + tuple(-j for j in b)))
        key = min(signed, tuple(-j for j in reversed(signed)))
        if len(signed) == 1 and i == 1:
            m = abs(signed[0])
            return F((2*m+3)*(2*m+5), 2*(m+1)*(2*m+1))
        row = table[key]
        return row[i] if i < len(row) else F(0)

    totals = {}
    for m in range(3, 19):
        total = F(0)
        active = list(words(m, second))
        for p in active:
            for q in active:
                factor = F(1, 4)**(len(p)+len(q))
                for (head, i), weight in weights.items():
                    if not head:
                        total += factor * weight * raw(p, q, i)
                    elif not (Counter(head) - Counter(p)):
                        tail = tuple(sorted((Counter(p) - Counter(head)).elements()))
                        total += 2 * factor * weight * raw(tail, q, i)
        totals[m] = total
    return totals


def main():
    pinned(source / "exact.py", "1675f21a56ccbc2df4fc58fd55f37914cb5950cd576fe821f4d564601ac599ea")
    sys.path.insert(0, str(source))
    from exact import load

    primal = json.loads(pinned(run / "zero.proposal.json",
                                "1b8be2c47822656f5df9b8044f16daf5a50e1314882051634dd352549072e854"))
    flag = json.loads(pinned(run / "zero.flag.json",
                             "0d0be5a81f074489c3109bbfadd0a28b77ce73dab5bce09997f557d202f07d78"))
    weights = unpack(primal["certificate"])
    assert len(weights) == 142
    shifts = [286, 211, 143, 124, 76, 64, 0]
    layers = [unpack(step["weights"]) for step in flag["certificate"]]
    assert len(layers) == len(shifts)
    reconstructed = defaultdict(F)
    for exponent, layer in zip(shifts, layers):
        for label, value in layer.items():
            reconstructed[label] += (1 << exponent) * value
    assert reconstructed == weights
    table = load(408)[1]
    assert all(table[key] == value for key, value in load(324)[1].items())
    for second, expected, last_zero in [
        (5, [68, -5434, -5437, 1274899561594803], 17),
        (4, [27, 183, 155, -1255], 18),
    ]:
        total = evaluate(table, weights, second)
        pieces = [evaluate(table, layer, second) for layer in layers]
        for m in total:
            assert sum((1 << k) * piece[m] for k, piece in zip(shifts, pieces)) == total[m]
            if m <= last_zero:
                assert all(piece[m] == 0 for piece in pieces[:-1])
        print("x3 = x%d = 1/4" % second)
        for m, floor in zip(range(15, 19), expected):
            value = sum(total[j] for j in range(3, m+1))
            assert value // 10**6 == floor
            print("N", m, "block", total[m], "cumulative", value, "floor / 10^6", floor)
        print("All six lifted layers vanish separately through", last_zero)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
