"""Exact archived prerequisites for WEIGHT15_REVIEW_20270102.md §1.

Compare equation (2) with all leading single-opposite coefficients in 0324
for triples of mass 9 through 15 and opposite parts 3 through 15. Check
the four rational minors, the reported modular pivots and the scalar pivots
of §§1.2–1.3. Compare the first five repeated-three zonal coefficients in
0083 and 0324 and verify the signs in the 0083 series report. For the
alternative closure, check the leading mixed powers with two conjugate
threes for nonvanishing and the specified reduced denominator factors.

The caller supplies a hash-verified collected directory. This readback
neither generates Taylor coefficients nor proves the grading or product
arguments. Rational results are represented as exact strings.
"""

from collections import Counter
from fractions import Fraction as F
import gzip
from itertools import combinations, combinations_with_replacement, permutations
import json
from math import factorial, prod
from pathlib import Path


def _multiplicity(word):
    return prod(factorial(n) for n in Counter(word).values())


def _table(root, unit):
    folder = root / "science" / unit
    report = json.loads((folder / "result.json").read_bytes())
    cfg = report["config"]
    if cfg["law"] != "raw":
        raise ValueError(f"{unit}: expected raw coefficients")
    if unit == "0083":
        if (cfg["type"] != "family" or cfg["r"] != 3 or cfg["order"] < 10
                or cfg["zonal"] != 0 or cfg.get("tilt", 0)
                or cfg.get("modes", [3]) != [3]):
            raise ValueError("0083: expected the pure spin-three family")
    elif cfg["type"] != "gram" or cfg["mass"] != 15 or cfg.get("lo", 3) != 3:
        raise ValueError("0324: expected the mass-15 Gram table")

    rows = {}
    with gzip.open(folder / "rows.gz", "rt", encoding="ascii") as stream:
        header = json.loads(next(stream))
        if header != {"version": 1, "material": [], "identity": report["identity"]}:
            raise ValueError(f"{unit}: unexpected raw table header")
        for line in stream:
            labels, denominator, values, _ = json.loads(line)
            word = tuple(labels)
            den = int(denominator, 16)
            if word in rows or den <= 0:
                raise ValueError(f"{unit}: duplicate or invalid row {word}")
            # Convert the derivatives in U to ordinary coefficients of Z = -V(-X).
            sign = (-1) ** (len(word) + 1)
            scale = den * _multiplicity(word)
            rows[word] = tuple(F(sign * int(v, 16), scale) for v in values)
    if len(rows) != report["stats"]["nodes"]:
        raise ValueError(f"{unit}: row count mismatch")
    return report, rows


def _leading(rows, partition, t):
    word = (-t,) + partition
    key = min(word, tuple(-x for x in reversed(word)))
    # Either sign may have greater total mass. The archived monic index
    # is the lesser exponent after the leading contractions.
    index = min(t, sum(partition)) - len(partition) + 1
    values = rows.get(key)
    if values is None or not 0 <= index < len(values):
        raise ValueError(f"Missing coefficient {key} at index {index}")
    if any(values[index + 1:]) or values[index] <= 0:
        raise ValueError(f"Expected positive leading entry {key} at index {index}")
    return values[index]


def _repeated_threes(report, family, gram):
    signs = report["series"]["z3"]["signs"][:5]
    if signs != "+++++":
        raise ValueError(f"0083: unexpected first five z3 signs {signs!r}")
    result = []
    for j in range(1, 6):
        word = (-3,) * j + (3,) * j
        # Index 3 need not be the highest index when j > 1.
        value = family[word][3]
        if value <= 0 or value != gram[word][3]:
            raise ValueError(f"Repeated-three z3 mismatch at j={j}")
        result.append({"j": j, "mass": 3 * j, "z3": str(value)})
    return {"signs_0083": signs, "exact_overlap_0324": result}


def _scaled_formula(partition, t):
    """Equation (2), with pair sums over positions even for repeated parts."""
    T = F(2 * t - 1, 2)
    mass = sum(partition)

    def f(i):
        return i / (i + T)

    def g(a):
        return (a - 1) / (a + T - 2)

    def h(a):
        return a / (a + T - 1)

    pairs = sum(g(i + j) * (f(i) + f(j) - h(i + j))
                for i, j in combinations(partition, 2))
    return pairs + g(mass) * (3 * h(mass) - 2 * sum(map(f, partition)))


def _mixed_threes(family, gram):
    result = []
    for j, prime in [(4, 29), (5, 31)]:
        word = (-3, -3) + (3,) * j
        index = 6 - j
        key = min(word, tuple(-v for v in reversed(word)))
        value = gram[key][index]
        if not value or value.denominator % prime or value.denominator % (prime*prime) == 0:
            raise ValueError(f"0324: expected nonzero mixed coefficient with "
                             f"denominator divisible by {prime} for {word}: {value}")
        if family[key][index] != value:
            raise ValueError(f"0083 and 0324 disagree for {word} at index {index}")
        result.append({"word": word, "index": index, "E": str(value),
                       "denominator_factor": prime, "matched_0083": True})
    return result


def _quartics(rows):
    entries = {}
    for partition in combinations_with_replacement(range(3, 10), 3):
        if sum(partition) > 15:
            continue
        for t in range(3, 16):
            value = _leading(rows, partition, t)
            scaled = value * _multiplicity(partition) / (8 * t * (t - 1))
            expected = _scaled_formula(partition, t)
            if scaled != expected:
                raise ValueError(f"Equation (2) failed for {partition}, t={t}: "
                                 f"{scaled} != {expected}")
            entries[t, partition] = value
    return entries


def _determinant(matrix):
    total = 0
    for order in permutations(range(len(matrix))):
        inversions = sum(i > j for i, j in combinations(order, 2))
        total += (-1) ** inversions * prod(row[i] for row, i in zip(matrix, order))
    return total


def _residue(value, prime):
    if value.denominator % prime == 0:
        raise ValueError(f"Uncancelled denominator {value} modulo {prime}")
    return value.numerator * pow(value.denominator, -1, prime) % prime


def _minor(entries, columns, parts, prime, shifts, expected):
    # A shift a denotes multiplication by T+a. None leaves a row unchanged.
    raw = [[entries[t, p] for p in columns] for t in parts]
    scaled = [[_scaled_formula(p, t) for p in columns] for t in parts]
    det = _determinant(raw)
    scaled_det = _determinant(scaled)
    row_scale = prod(8 * t * (t - 1) for t in parts)
    column_scale = prod(_multiplicity(p) for p in columns)
    if not det or det * column_scale != scaled_det * row_scale:
        raise ValueError(f"Failed exact minor for {columns}, parts {parts}")

    residues = []
    for t, shift, row in zip(parts, shifts, scaled):
        factor = 1 if shift is None else F(2 * t - 1, 2) + shift
        residues.append([_residue(factor * x, prime) for x in row])
    for i, j, value in expected:
        if residues[i][j] != _residue(F(value), prime):
            raise ValueError(f"Review residue mismatch for {columns}, entry {(i, j)}")
    modular_det = _determinant(residues) % prime
    if not modular_det:
        raise ValueError(f"Singular modular minor for {columns} modulo {prime}")
    return {
        "columns": columns, "parts": parts, "E": [[str(x) for x in row] for row in raw],
        "det_E": str(det), "det_R": str(scaled_det), "prime": prime,
        "row_shifts": shifts, "residues": residues, "det_mod_prime": modular_det,
    }


def audit(root: Path) -> dict:
    """Return the §1 arithmetic readback or raise on missing or failed checks."""
    report, family = _table(root, "0083")
    _, gram = _table(root, "0324")
    repeated = _repeated_threes(report, family, gram)
    entries = _quartics(gram)
    A, B, C, D, E = (3, 3, 9), (3, 4, 8), (3, 6, 6), (4, 5, 6), (5, 5, 5)
    minors = {
        "A": _minor(entries, (A, B), (3, 9), 23, (9, 3),
                    [(0, 0, 20), (0, 1, 12), (1, 0, 20), (1, 1, 1)]),
        "B": _minor(entries, (B, E), (3, 4), 17, (6, 5),
                    [(0, 0, 42), (0, 1, 0), (1, 1, F(75, 2))]),
        "D_prime": _minor(entries, (C, D, E), (4, 5, 6), 17, (5, 4, 3),
                          [(0, 0, 0), (0, 1, 15), (0, 2, F(75, 2)),
                           (1, 0, 0), (1, 1, F(65, 9)), (1, 2, 0),
                           (2, 0, F(18, 5)), (2, 1, 0), (2, 2, 0)]),
        "C": _minor(entries, (C, E), (3, 6), 19, (7, None),
                    [(0, 0, -252), (0, 1, 0), (1, 1, F(43, 3))]),
    }
    pivots = []
    for partition, t in [(E, 5), ((3, 3, 8), 8), ((4, 4, 6), 6),
                         ((3, 4, 4, 4), 4), ((4, 4, 4), 4)]:
        index = t - len(partition) + 1
        value = _leading(gram, partition, t)
        pivots.append({"partition": partition, "t": t, "index": index, "E": str(value)})
    return {
        "repeated_threes": repeated,
        "mixed_threes": _mixed_threes(family, gram),
        "equation_2": {"unit": "0324", "triple_masses": [9, 15],
                       "opposite_parts": [3, 15], "compared": len(entries)},
        "minors": minors,
        "scalar_pivots": pivots,
    }
