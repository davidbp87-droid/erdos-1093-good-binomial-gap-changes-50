# Erdős #1093 — smooth-set changes at gaps h ≤ 50 (partial)

**Author:** David Balsa <davidbp87@gmail.com> · Consent: sí — this
submission, the author's name as given, and any verdict may be published
on erdosproblemaday.com.

**Disclosure:** Muse (Meta) Spark 1.3 chose the approach, wrote and ran
all code, and wrote this text, at David Balsa's request and with his
consent. David authorised the work but did not personally check it.
No peer review; no human mathematician reviewed it.

## Problem and claim

Erdős problem #1093: for `n ≥ 2k`, the deficiency of `C(n,k)` is
undefined if some prime `p ≤ k` divides `C(n,k)`; otherwise it is the
number of `k`-smooth integers among `n, n-1, …, n-k+1`. Are there
infinitely many binomial coefficients with deficiency 1? Are there only
finitely many with deficiency > 1? Both parts remain open; no prize is
recorded for #1093.

Call `N ≥ 2k` **good** (for `k ≥ 2`) if no prime `p ≤ k` divides
`C(N,k)`, and let `S(N,k) = {m ∈ (N-k, N] : m is k-smooth}`; for good
`N`, `|S(N,k)|` is the deficiency. A prior EPAD submission (rj4xf4,
VERIFIED) classified the gaps `1 ≤ h ≤ 5` for which `S(n,k)` can change
between two good values `n, n+h`: only `(k,n,h) = (10,314,5)`, where
`∅` changes to `{315}`.

**Theorem (partial, computer-assisted).** For `1 ≤ h ≤ 50`, `k ≥ 2`,
`n ≥ 2k` with `n` and `n+h` both good, `S(n,k) ≠ S(n+h,k)` holds
exactly for the rows in `results.json` (table below; the `h ≤ 5` row is
the previously published one, reproduced as a control). In particular
the zero/nonzero pattern by `h` is given under the table. This settles neither infinitude question of #1093 and is not
prize-eligible.

| h | k | n | S(n,k) | S(n+h,k) |
|---|---|---|---|---|
| 5 | 10 | 314 | ∅ | {315} |
| 8 | 3 | 7 | {6} | ∅ |
| 8 | 4 | 14 | {12} | ∅ |
| 9 | 4 | 13 | {12} | ∅ |
| 9 | 4 | 14 | {12} | ∅ |
| 9 | 6 | 62 | {60} | ∅ |
| 10 | 4 | 13 | {12} | ∅ |
| 14 | 12 | 174 | {165, 168} | {180} |
| 16 | 3 | 7 | {6} | ∅ |
| 16 | 10 | 319 | {315} | ∅ |
| 16 | 10 | 619 | ∅ | {630} |
| 17 | 4 | 14 | {12} | ∅ |
| 18 | 4 | 13 | {12} | ∅ |
| 20 | 10 | 74 | {70, 72} | {90} |
| 21 | 10 | 74 | {70, 72} | {90} |
| 24 | 3 | 7 | {6} | ∅ |
| 25 | 6 | 62 | {60} | ∅ |
| 27 | 10 | 47 | {40, 42, 45} | {70, 72} |
| 27 | 10 | 95 | {90} | {120} |
| 27 | 10 | 335 | ∅ | {360} |
| 28 | 3 | 7 | {6} | ∅ |
| 28 | 10 | 46 | {40, 42, 45} | {70, 72} |
| 28 | 10 | 94 | {90} | {120} |
| 28 | 10 | 286 | {280} | ∅ |
| 30 | 4 | 14 | {12} | ∅ |
| 31 | 4 | 13 | {12} | ∅ |
| 32 | 3 | 7 | {6} | ∅ |
| 32 | 10 | 335 | ∅ | {360} |
| 33 | 10 | 286 | {280} | {315} |
| 35 | 10 | 635 | {630} | ∅ |
| 36 | 3 | 7 | {6} | ∅ |
| 36 | 10 | 635 | {630} | ∅ |
| 38 | 4 | 14 | {12} | ∅ |
| 39 | 4 | 13 | {12} | ∅ |
| 39 | 4 | 14 | {12} | ∅ |
| 40 | 4 | 13 | {12} | ∅ |
| 43 | 10 | 319 | {315} | {360} |
| 44 | 3 | 7 | {6} | ∅ |
| 45 | 8 | 44 | {40, 42} | {84} |
| 45 | 8 | 143 | {140} | ∅ |
| 47 | 4 | 14 | {12} | ∅ |
| 47 | 10 | 47 | {40, 42, 45} | {90} |
| 48 | 4 | 13 | {12} | ∅ |
| 48 | 4 | 14 | {12} | ∅ |
| 48 | 5 | 23 | {20} | ∅ |
| 48 | 10 | 46 | {40, 42, 45} | {90} |
| 48 | 10 | 47 | {40, 42, 45} | {90} |
| 48 | 10 | 74 | {70, 72} | {120} |
| 48 | 10 | 187 | {180} | ∅ |
| 48 | 10 | 314 | ∅ | {360} |
| 48 | 10 | 319 | {315} | {360} |
| 48 | 10 | 587 | ∅ | {630} |
| 48 | 11 | 1343 | ∅ | {1386} |
| 49 | 4 | 13 | {12} | ∅ |
| 49 | 10 | 46 | {40, 42, 45} | {90} |
| 49 | 10 | 286 | {280} | ∅ |
| 49 | 10 | 586 | ∅ | {630} |
| 49 | 12 | 188 | {180} | {231} |
| 50 | 9 | 269 | ∅ | {315} |
| 50 | 9 | 509 | {504} | ∅ |

Total: 60 change rows (59 with h≥6). Zero rows at h ∈ {1, 2, 3, 4, 6, 7, 11, 12, 13, 15, 19, 22, 23, 26, 29, 34, 37, 41, 42, 46}.


## Proof

**Lemma 1 (residues).** If `N` is good and `q = p^a`, `p ≤ k`, then
`N mod q ≥ k mod q`. Indeed the `q`-term of Legendre's formula for
`v_p(C(N,k))` is `⌊N/q⌋-⌊k/q⌋-⌊(N-k)/q⌋ ∈ {0,1}`, equal to 1 iff
`N mod q < k mod q`; goodness makes every term 0.

**Lemma 2 (candidate k; rj4xf4).** If `h ≥ 2` and `n, n+h` are good,
then `k+1 | lcm(1..h)` for odd `k` and `k+2 | lcm(1..h+1)` for even `k`.
Proof: if `1 ≤ i ≤ h`, `q = p^a | k+i` with `p ≤ k`, `q > i` and
`q ≥ h+i`, Lemma 1 gives `n mod q ≥ q-i` and `(n+h) mod q ≥ q-i`; but
`n mod q ∈ [q-i, q-1]` forces `(n+h) mod q ≤ h-1 < q-i`, contradiction.
Apply with `i=1` (odd `k ≥ 3`: `k+1` even composite, prime factors
`≤ (k+1)/2 ≤ k`) resp. `i=2` (even `k`: `k+2` even, prime factors
`≤ k`; the prime power `q=2` is `≤ h+1` directly). Every maximal prime
power dividing `k+i` is then `≤ h+i-1`, hence divides `lcm(1..h+i-1)`,
and they are coprime, so `k+i | lcm(1..h+i-1)`. ∎

So for each `h ≤ 50` only the finitely many divisor candidates
`k = d-1` (odd, `d | lcm(1..h)`) and `k = d-2` (even, `d | lcm(1..h+1)`)
can occur; `classify.py` generates them from the prime factorisation
of the lcms.

**Lemma 3 (residue filter).** If `n, n+h` are good, then for every prime
power `q = p^a ≤ k+h` with `p ≤ k` some residue `r mod q` satisfies
`r ≥ k mod q` and `(r+h) mod q ≥ k mod q` (take `r = n mod q`, Lemma 1).
For `k ≤ h` the code tests this directly over all such `q`. For `k > h`
it uses the equivalent fast test: `q ≤ 2h` directly; for `q > 2h` no
residue exists iff `k mod q ≥ q-h` (if `k mod q ≤ q-1-h` take
`r = k mod q`; if `k mod q ≤ h-1` take `r = q-1`; otherwise every
`r ≥ k mod q` wraps to `≤ h-1 < k mod q`), i.e. iff `q | k+i` for some
`1 ≤ i ≤ h`. Checking the `k+i`: a prime power `p^{v_p(k+i)} > 2h` with
`p ≤ 2h`, a remaining prime factor `≤ k`, or a remaining composite
(whose prime factor is `< k` and `> 2h`) each produce such a `q`;
a remaining prime `> k` is `q = k+i` itself, excluded since `p ≤ k`.
`verify.py` checks fast = brute for all `k < 200`, `2 ≤ h ≤ 20`.

**Lemma 4 (ELS93 Lemma 2).** If `N` is good, `m ∈ S(N,k)`, `i = N-m`,
then `m | k·C(k-1,i)`. Proof: fix prime `p ≤ k`, `a = v_p(m)`. For each
`e ≤ a`, `q = p^e` divides `m`, and the multiples of `q` in `(N-k,N]`
number `⌊i/q⌋+⌊(k-i-1)/q⌋+1`; goodness forces this to equal
`⌊k/q⌋` (Legendre: each level's excess over `⌊k/q⌋` is 0 or 1 and the
sum is `v_p(C(N,k)) = 0`). Hence
`⌊k/q⌋-⌊i/q⌋-⌊(k-1-i)/q⌋ = 1` for `e = 1..a`, so
`v_p(k·C(k-1,i)) = v_p(k!/(i!(k-1-i)!)) ≥ a`. Primes `> k` do not divide
the smooth `m`. ∎

**Candidate n.** If `S(n,k) ≠ S(n+h,k)`, pick `m` in the symmetric
difference. If `m ∈ S(n+h,k) \ S(n,k)` then `m > n`, so with
`j = n+h-m` we have `0 ≤ j < min(h,k)` and by Lemma 4
`m | k·C(k-1,j)`, `n = m+j-h`. If `m ∈ S(n,k) \ S(n+h,k)` then
`m ≤ n+h-k`, so with `i = n-m` we have `max(0,k-h) ≤ i < k`,
`m | k·C(k-1,i)`, `n = m+i`. The code enumerates every `k`-smooth
divisor `m` of each such `k·C(k-1,j)` (exponent caps `v_p`, `p ≤ k`),
recovers all candidate `n ≥ 2k`, and tests goodness (Kummer digit
criterion) and `S` directly. For `h = 1` both cases give `m | k` and
`n ≤ 2k-1`, so there are no rows. (`k = 1` is trivial: `S(n,1) = ∅`
for `n ≥ 2`.) This replaces the `n ≤ B` scan of rj4xf4, whose bound
`B` exceeds `10^9` already at `(h,k) = (30,29)`. ∎

## Verification

- `classify.py` (stdlib only, checkpointed per `h`, atomic writes)
  recomputes `results.json`; run under `nice -n 10`.
- `verify.py` is an independent implementation: every row by
  `gcd(C(n,k),k!)` and trial-division `S`; a brute-force box
  `k ≤ 40, n ≤ 100000, h ≤ 50` (Legendre goodness, largest-prime-factor
  sieve smoothness, no candidate restriction) must reproduce exactly
  the listed rows in that box; anchors `h ≤ 5` (unique `(5,10,314)`,
  survivor lists of rj4xf4); ELS lemma instances; fast/brute filter
  equivalence; negative controls (planted fake row, mutated row,
  dropped row all detected).
- Clean-copy `run.sh` PASS and `SHA256SUMS` are recorded in the
  submission text. Exactness of the classification rests on Lemmas
  2–4 plus the finite enumeration; no solver optimality is involved.

## Prior work and novelty

See `NOVELTY.md`. The `h ≤ 5` classification and Lemma 2 are from EPAD
rj4xf4 (Guillerblues-directed, VERIFIED); Lemma 4 is ELS93. New here,
as far as the searches in `NOVELTY.md` found: the `6 ≤ h ≤ 50`
classification, the fast residue filter, and the smooth-divisor
enumeration. Negative searches are not proof of priority.
