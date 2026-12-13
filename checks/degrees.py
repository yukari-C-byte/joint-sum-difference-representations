# SPDX-License-Identifier: Apache-2.0
"""Check specific cyclic and abelian Cayley graphs from Section 10."""

from itertools import combinations, product
from math import gcd, isqrt, lcm

if not __debug__:
    raise SystemExit("Run without -O or -OO. The checks use assertions.")


def complete(S, d, group, zero, neg, add):
    """Complete the degree with an involution if needed, then inverse pairs."""
    elements = set(group)

    def check_graph():
        assert zero not in S and S < elements and {neg(x) for x in S} == S
        B = S | {zero}
        assert {add(x, y) for x in B for y in B} == elements

    # The strict upper bound excludes a complete graph, even after padding.
    initial = len(S)
    assert initial <= d < len(group) - 1
    check_graph()
    added = (d - initial) % 2
    if added:
        S.add(next(x for x in group if x != zero and neg(x) == x and x not in S))
    for x in group:
        if len(S) == d:
            break
        if neg(x) != x and x not in S:
            S.update((x, neg(x)))
    assert len(S) == d
    check_graph()
    return initial, added


def cyclic(A, m, q):
    """Enlarge one signed covering and fill any missing residue classes."""
    k = len(A)
    L = lcm(*range(1, k + 1))
    assert (q - 1) % (2 * L) == 0 and k == len(set(A))
    covered = {
        (i * x + j * y) % m
        for x, y in combinations(A, 2)
        for i, j in product((-1, 1), repeat=2)
    }
    holes = set(range(m)) - covered
    h = len(holes)

    def threshold(Q):
        # Use integer arithmetic for the ceiling of 4Q times sqrt(h).
        extra = 1 + isqrt(16 * h * Q * Q - 1) if h else 0
        return 2 * k * Q + extra + 4 * k * L + 2 * h + 4

    d = threshold(q)
    d += int(d % 2 == m % 2)
    n = m * q * q
    assert threshold(q) <= d < threshold(q + 2 * L) and d + 1 < n

    C = (q - 1) // 2
    inv_L = pow(L, -1, q)
    points = set()
    for i, a in enumerate(A, 1):
        step = 1 + q * (i * inv_L % q)
        points.update((a + m * step * x) % n for x in range(-C - L, C + L + 1))
    if h:
        b = 1 + isqrt(h * q * q - 1)
        points.update(m * u % n for u in range(b))
        points.update(
            (r + m * b * v) % n for r in holes for v in range((q * q - 1) // b + 1)
        )
    S = (points | {-x % n for x in points}) - {0}
    assert len(S) <= d - 2
    initial, added = complete(S, d, range(n), 0, lambda x: -x % n, lambda x, y: (x + y) % n)
    print(
        "CC m k q gcd(m,q) h n initial involution_added d",
        m, k, q, gcd(m, q), h, n, initial, added, d,
    )
    return added


def binary(columns):
    """Use indexed columns in the three-bit syndrome space with XOR addition."""
    H = range(8)
    assert {a ^ b for a, b in combinations(columns, 2)} == set(H)
    # Only the unit condition on slope differences is used for these examples.
    u = 7
    assert gcd(u, lcm(*range(1, len(columns)))) == 1
    group = list(product(H, range(u), range(u)))
    zero = (0, 0, 0)
    S = {
        (h, t, i * t % u) for i, h in enumerate(columns, 1) for t in range(u)
    } - {zero}

    def neg(x):
        return x[0], -x[1] % u, -x[2] % u

    def add(x, y):
        return x[0] ^ y[0], (x[1] + y[1]) % u, (x[2] + y[2]) % u

    for d in (u * len(columns), u * len(columns) + 1):
        initial, added = complete(S.copy(), d, group, zero, neg, add)
        print(
            "AC columns u n initial involution_added d",
            columns, u, len(group), initial, added, d,
        )


if __name__ == "__main__":
    examples = (
        ((1, 2), 3, 9),
        ((1, 2, 5), 6, 13),
        ((1, 2), 9, 9),
        ((1, 2), 8, 9),
        ((1, 4), 8, 9),
        ((0, 1), 10, 9),
    )
    added = [cyclic(*example) for example in examples]
    assert set(added) == {0, 1}
    binary((1, 2, 4, 7, 0, 0))
    binary((1, 2, 4, 7, 7, 0, 0))
    print("All chosen examples have exact degree and diameter two.")
