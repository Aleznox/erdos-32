# Erdős #32 — F(500) = 12

For Erdős problem #32, let F(N) be the least |C| with
C ⊆ {0, …, ⌊(N−1)/2⌋} such that every 1 ≤ m ≤ N has some c ∈ C with
m + c prime (the "fresh-shell" offset minimum of the site's working
report). The exact table was previously known for 3 ≤ N ≤ 320
(VERIFIED submission r5qbv2, 23 Dec 2026), ending with F(319) = F(320) = 12.

**Claim: F(500) = 12.** (Also F(400) = 12 by the same method; the
verifier checks N = 500.)

- Upper bound: C = {20, 24, 28, 29, 33, 37, 122, 124, 131, 133, 186, 195}
  covers every m ≤ 500; all 12 offsets are critical.
- Lower bound: parity split. For odd m ≥ 3, m + c an odd prime forces c
  even; for even m ≥ 4 it forces c odd (m + c = 2 is impossible for
  m ≥ 3). Hence the even offsets of any cover must cover all odd
  m ∈ [3, 499] and the odd offsets all even m ∈ [4, 500]. Each half is
  encoded as SAT (one clause per m, cardinality ≤ 5 by totalizer) and is
  UNSAT under CaDiCaL, so each half needs ≥ 6 offsets and |C| ≥ 12.
  Positive control: each half is SAT at k = 6.

This says nothing about the asymptotic question of #32, and does not
determine F(N) for 321 ≤ N < 500 (F is not obviously monotone, since
larger N allows larger offsets).

## Verify

```
pip install python-sat
python3 verify_erdos32.py   # ~4-5 minutes, prints PASS
```

MIT License. Author: Aleznox, with AI assistance (Mega / Muse Spark),
declared separately in the submission.
