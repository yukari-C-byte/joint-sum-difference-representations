# SPDX-License-Identifier: Apache-2.0
"""Check centred progressions and incoming carries in Lemma 7.1."""

from itertools import product
from math import gcd

if not __debug__:
    raise SystemExit("Run without -O or -OO. The checks use assertions.")

CARRIES = (-1, 0, 1)


def centre(x, modulus):
    """Return the centred representative for an odd modulus."""
    return (x + modulus // 2) % modulus - modulus // 2


def check(r, L, u, v):
    """Test a single pair of slopes against every residue modulo r squared."""
    # These divisibilities suffice for the identities in this example.
    assert r % 2 and 0 <= u < v and L % (v - u) == 0 and gcd(L, r) == 1
    assert L % v == 0 and (not u or L % u == 0)
    assert (1 - r) * u % (v - u) == 0
    assert (1 - r) * u * v % (L * (v - u)) == 0
    a = (1 - r) * u // (v - u)
    b = (1 - r) * u * v // (L * (v - u))
    C = r // 2
    digits = range(-C, C + 1)
    P = r * r
    inv_L = pow(L, -1, r)

    def progression(slope, x):
        return centre((1 + r * (slope * inv_L % r)) * x, P)

    def high(slope, x):
        return centre(slope * x * inv_L, r)

    # Symmetry reduces the calculations to two positive signs.
    for slope in (u, v):
        for x in digits:
            assert progression(slope, x) == x + r * high(slope, x)
            assert progression(slope, x) == -progression(slope, -x)
    A = [progression(u, x) for x in digits]
    B = [progression(v, x) for x in digits]
    for values in (A, B):
        assert set(values) == {-z for z in values} and len(set(values)) == r

    # Count preimages before extension. Only a unique sum is used below.
    counts = [0] * P
    sums = [0] * P
    for i, j in product(A, B):
        counts[(i + j) % P] += 1
        sums[(i + j) % P] = i + j
    missing = counts.count(0)
    assert sum(max(0, n - 1) for n in counts) == missing

    # Solve each request with the extended parameter intervals.
    inv_diff = pow(v - u, -1, r)
    for t0, t1 in product(digits, repeat=2):
        for e in CARRIES:
            y = centre((L * t1 - u * (t0 - e)) * inv_diff, r)
            x = centre(t0 - e - y, r)
            c = (x + y + e - t0) // r
            assert abs(c) <= 1
            z = c * L // (v - u)
            assert abs(x + z) <= C + L and abs(y - z) <= C + L
            total = progression(u, x + z) + progression(v, y - z) + e
            assert (total - t0 - r * t1) % P == 0

    # Inclusion of e = 0 in the uniqueness test prevents double counting.
    stable = predicted = 0
    for x, y in product(digits, repeat=2):
        total = progression(u, x) + progression(v, y)
        t = centre(total, P)
        if any(counts[(t - e) % P] != 1 for e in CARRIES):
            continue
        outgoing = [(sums[(t - e) % P] + e - t) // P for e in CARRIES]
        constant = len(set(outgoing)) == 1 and (u != 0 or outgoing[0] == 0)
        stable += constant

        # Retain the subset on which the predicted shifts avoid wrapping.
        if (
            abs(x) + abs(1 + a) > C
            or abs(y) + abs(a) > C
            or max(abs(high(u, x)), abs(high(v, y))) + abs(b) > C
            or (u == 0 and abs(t) >= P // 2 - r)
        ):
            continue
        predicted += 1
        for e in CARRIES:
            shifted = progression(u, x - e * (1 + a)) + progression(v, y + e * a)
            assert shifted + e == total
        assert constant
    assert 0 < predicted <= stable
    print(
        "r L u v", r, L, u, v, "targets", P, "extended OK", 3 * P,
        "missing", missing, "unique and stable", stable, "certified subset", predicted,
    )


if __name__ == "__main__":
    # Only the first two examples use r = 1 modulo 2L^2.
    check(289, 12, 0, 4)
    check(289, 12, 1, 4)
    check(145, 48, 4, 16)
    check(289, 48, 4, 16)
