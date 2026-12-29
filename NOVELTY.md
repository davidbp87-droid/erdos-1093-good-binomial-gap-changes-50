# Novelty record — Erdős #1093 gap classification h<=50

Checked 2026-12-29, before computing and again before publishing.
Negative searches are not proof of priority; gaps are declared below.

## What was already known (located)

- Erdős problem #1093 (erdosproblems.com/1093): for n>=2k, deficiency of
  C(n,k) is undefined if some prime p<=k divides C(n,k), else the number
  of k-smooth integers among n,...,n-k+1. (i) Infinitely many with
  deficiency 1? (ii) Only finitely many with deficiency >1? Both open;
  no prize recorded (database status: open, prize: no; EPAD board
  2026-12-28 lists #1093 OPEN, no prize marker).
- Erdős–Lacampagne–Selfridge, Math. Comp. 61 (1993) 215–224: definition,
  finiteness reduction m | k*C(k-1,r) (their Lemma 2), tables to k<=101.
- EPAD submission rj4xf4 (VERIFIED, reviewed 2026-12-22 approx.):
  "Short gaps between good binomial coefficients and a unique change at
  distance five" — for 1<=h<=5, S(n,k)=S(n+h,k) whenever n,n+h are good,
  except (k,n,h)=(10,314,5). It gives the fixed-gap divisibility
  restriction (k+1|lcm(1..h) odd k; k+2|lcm(1..h+1) even k) used here.
  **This package extends that classification from h<=5 to h<=50** and
  does not claim the h<=5 part or the restriction as new.
- EPAD submissions 6u635x / ujcdes / ca2etj (Dec 2026): exhaustive
  positive-deficiency tables to k<=200/209/240. Different question
  (deficiency>=1 census), not gap changes; not duplicated here.
- arXiv:2609.25042 (Xu Zhang, Aug 2026) claims infinitely many
  deficiency-1 examples; EPAD 6u635x records it as withdrawn/refuted in
  part (Corollary re-kills the construction). Not relied on; part (i)
  treated as open.
- Lean partials (openagentswarms, Dec 2026): deficiency>1 pairs n<=1000
  list. Different question.

## Searches run (2026-12-29)

- EPAD: submissions on #1093 (rj4xf4, 6u635x, ujcdes, ca2etj) read via
  search extracts; no gap classification beyond h=5 located.
- Zenodo: site search `"Erdős Problem #1093" OR "Erdos 1093" binomial`
  and `1093 "good binomial"` — no record for a gap classification
  located (a survey Part V covering problems 1056–1209 exists,
  2026-12-02; its #1093 content, if any, was not inspected in full —
  declared gap).
- DataCite: web search `datacite "Erdos 1093" binomial` — no separate
  record located. Gap: no exhaustive DataCite API audit.
- OEIS: searches for "good binomial" deficiency sequences located no
  OEIS sequence for deficiency/gap-change counts (problem page lists
  OEIS: N/A in the database extract). Hence no b-file or Links section
  exists to inspect for this quantity — declared, not assumed.
- teorth/erdosproblems: #1093 open, no prize, formalised statement;
  no gap table located.
- General web/GitHub: "short gaps between good binomial",
  "smooth-set stability", github erdos-1093 — only rj4xf4 and the
  deficiency-census repos (alvarocv04/erdos-1093 k<=200, BitterLemma
  k<=160) located; no h>5 change classification.
- Own repos: `gh repo list davidbp87-droid` (2026-12-29) contains
  erdos-1094-* but no erdos-1093-* repo; no duplication.

## Claim scope

New here, as far as the searches above found: the complete list of
smooth-set change pairs for 6<=h<=50 (59 rows; 60 including the
published h=5 row), the equivalent fast residue filter, and the
smooth-divisor candidate enumeration replacing the n<=B scan.
No priority claim beyond "not located in the sources above".
