#!/usr/bin/env python3
"""Verify F(500) = 12 for Erdos problem #32 (fresh-shell offset minimum).

F(N) = least |C|, C subset of {0..floor((N-1)/2)}, such that every
1 <= m <= N has some c in C with m + c prime.

Upper bound: explicit 12-offset set, checked directly.
Lower bound: parity split. For odd m >= 3, m + c an odd prime forces c even;
for even m >= 4, m + c an odd prime forces c odd (m + c = 2 is impossible
for m >= 3). So the even offsets in any cover must cover all odd m in
[3, 499] and the odd offsets all even m in [4, 500]. Each half is encoded
as SAT (one clause per m: some offset of the right parity makes m + c prime;
cardinality <= 5 via totalizer) and shown UNSAT with CaDiCaL, so each half
needs >= 6 offsets and |C| >= 12.

Requires python-sat (pip install python-sat). Runtime ~4 minutes.
"""
import sys
import time

N = 500
WITNESS = [20, 24, 28, 29, 33, 37, 122, 124, 131, 133, 186, 195]


def primes_upto(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return s


P = primes_upto(4000)


def covers(C, n):
    return all(any(P[m + c] for c in C) for m in range(1, n + 1))


def half_sat(n, parity, k):
    """Can k offsets of given parity cover all m>=3 of opposite parity, m<=n?"""
    from pysat.card import CardEnc, EncType
    from pysat.solvers import Cadical195

    cmax = (n - 1) // 2
    offs = [c for c in range(cmax + 1) if c % 2 == parity]
    idx = {c: i + 1 for i, c in enumerate(offs)}
    clauses = []
    for m in range(3, n + 1):
        if m % 2 == parity:
            continue
        clauses.append([idx[c] for c in offs if P[m + c]])
    enc = CardEnc.atmost(
        lits=list(range(1, len(offs) + 1)),
        bound=k,
        top_id=len(offs),
        encoding=EncType.totalizer,
    )
    clauses += enc.clauses
    with Cadical195(bootstrap_with=clauses) as solver:
        sat = solver.solve()
        model = solver.get_model() if sat else None
    chosen = [offs[v - 1] for v in model if 1 <= v <= len(offs)] if model else []
    return sat, chosen


def main():
    t0 = time.time()
    assert len(WITNESS) == 12 and max(WITNESS) <= (N - 1) // 2
    assert covers(WITNESS, N), "witness does not cover"
    print(f"upper: 12 offsets cover 1..{N}: {WITNESS}")

    # Positive control: the witness itself splits 6/6 by parity and each
    # half covers its side, so k=6 per half suffices and the k=5 UNSAT
    # below is not a broken encoding.
    for parity in (0, 1):
        half = [c for c in WITNESS if c % 2 == parity]
        assert len(half) == 6
        assert all(
            any(P[m + c] for c in half)
            for m in range(3, N + 1)
            if m % 2 != parity
        )
        print(f"control: parity {parity} half {half} covers its side")

    # Negative control: dropping any witness offset breaks coverage or
    # is reported (sensitivity check on the upper-bound checker).
    broken = [c for c in WITNESS if not covers([d for d in WITNESS if d != c], N)]
    print(f"sensitivity: {len(broken)}/12 witness offsets are critical")

    for parity in (0, 1):
        sat, _ = half_sat(N, parity, 5)
        assert not sat, f"parity {parity} k=5 unexpectedly SAT"
        print(f"lower: parity {parity} k=5 UNSAT ({time.time()-t0:.0f}s elapsed)")

    print(f"PASS: F({N}) = 12  (total {time.time()-t0:.0f}s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
