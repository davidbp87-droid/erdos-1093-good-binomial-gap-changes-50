#!/usr/bin/env python3
"""Adversarial verification of results.json (independent implementations).

Checks, none of which reuse classify.py's candidate restriction:
 1. Every listed row directly: gcd(C(n,k),k!)=1 and gcd(C(n+h,k),k!)=1
    via math.comb; S sets by trial division of every window element.
 2. Brute-force scan k=2..40, n=2k..100000, h=1..50, with goodness by
    Legendre floor-sums and smoothness by a largest-prime-factor sieve:
    the change pairs found must equal the listed rows in that box
    (this catches both missing and extra rows there).
 3. Anchors: h<=5 gives exactly the previously published unique change
    (h,k,n)=(5,10,314), S empty -> {315}; survivor lists for h=2..5
    match the EPAD table (rj4xf4).
 4. ELS divisor lemma on all good N<5000, k<30 (instances counted).
 5. survives_fast == survives_brute for k<200, 2<=h<=20, k>h
    (imported from classify.py only for this equivalence check).
 6. Negative controls: planted fake row (5,10,315), a mutated row
    (n+1), and a dropped row must each be detected by checks 1-2 logic.
Stdlib only.  Prints PASS/FAIL lines; exit 0 iff all pass.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    if n >= 1:
        s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i:n + 1:i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(2, n + 1) if s[i]]


def good_comb(N, k):
    return math.gcd(math.comb(N, k), math.factorial(k)) == 1


def smooth_trial(m, k):
    x = m
    for d in range(2, k + 1):
        while x % d == 0:
            x //= d
    return x == 1


def s_trial(N, k):
    return [m for m in range(N - k + 1, N + 1) if smooth_trial(m, k)]


def row_direct_ok(r):
    h, k, n = r["h"], r["k"], r["n"]
    return (n >= 2 * k and good_comb(n, k) and good_comb(n + h, k)
            and s_trial(n, k) == r["S_n"]
            and s_trial(n + h, k) == r["S_n_plus_h"]
            and r["S_n"] != r["S_n_plus_h"])


def good_legendre(N, k, ps):
    for p in ps:
        if p > k:
            break
        q = p
        while q <= N:
            if N // q - k // q - (N - k) // q:
                return False
            if q > N // p:
                break
            q *= p
    return True


def brute_box(kmax=40, nmax=100000, hmax=50):
    # largest prime factor sieve up to nmax+hmax
    lim = nmax + hmax
    lpf = list(range(lim + 1))
    for p in primes_upto(lim):
        for m in range(p, lim + 1, p):
            lpf[m] = p
    ps = primes_upto(kmax)
    found = set()
    for k in range(2, kmax + 1):
        good = [False] * (nmax + hmax + 1)
        for N in range(2 * k, nmax + hmax + 1):
            good[N] = good_legendre(N, k, ps)
        # S(N,k) as tuple, only where needed (good N)
        s_of = {}
        for N in range(2 * k, nmax + hmax + 1):
            if good[N]:
                s_of[N] = tuple(m for m in range(N - k + 1, N + 1)
                                if lpf[m] <= k)
        for n in range(2 * k, nmax + 1):
            if not good[n]:
                continue
            for h in range(1, hmax + 1):
                if good[n + h] and s_of[n] != s_of[n + h]:
                    found.add((h, k, n))
    return found


def main():
    with open(os.path.join(HERE, "results.json")) as f:
        res = json.load(f)
    rows = res["rows"]
    check("total count field", res["total_change_rows"] == len(rows),
          f"{len(rows)} rows, hmax={res['hmax']}")

    check("every row direct (comb gcd + trial-division S)",
          all(row_direct_ok(r) for r in rows))

    listed_box = {(r["h"], r["k"], r["n"]) for r in rows
                  if r["k"] <= 40 and r["n"] <= 100000}
    found = brute_box()
    check("brute box k<=40 n<=100000 h<=50 equals listed rows there",
          found == listed_box,
          f"brute={len(found)} listed={len(listed_box)} "
          f"symdiff={sorted(found ^ listed_box)[:5]}")

    h5 = [(r["h"], r["k"], r["n"]) for r in rows if r["h"] <= 5]
    check("anchor h<=5 unique published change (5,10,314)",
          h5 == [(5, 10, 314)], str(h5))
    surv_anchor = {2: [4], 3: [2, 4, 10], 4: [2, 3, 10], 5: [2, 4, 10]}
    ok = all(res["per_h"][str(h)]["survivors"] == v
             for h, v in surv_anchor.items())
    check("anchor survivors h=2..5 match EPAD rj4xf4 table", ok,
          str({h: res["per_h"][str(h)]["survivors"] for h in surv_anchor}))

    # ELS lemma instances
    cnt = 0
    els_ok = True
    for k in range(2, 30):
        for N in range(2 * k, 5000):
            if good_legendre(N, k, primes_upto(k)):
                for m in s_trial(N, k):
                    cnt += 1
                    if (k * math.comb(k - 1, N - m)) % m:
                        els_ok = False
    check("ELS divisor lemma instances N<5000 k<30", els_ok and cnt > 0,
          f"{cnt} instances")

    import classify
    qeq = all(classify.q_ok_brute(k, h, q)
              == any(r >= k % q and (r + h) % q >= k % q for r in range(q))
              for q in range(2, 80) for h in range(1, 60)
              for k in range(2, 200))
    check("q_ok analytic == literal brute (q<80,h<60,k<200)", qeq)
    eq = all(classify.survives_fast(k, h) == classify.survives_brute(k, h)
             for h in range(2, 21) for k in range(h + 1, 200))
    check("survives_fast == survives_brute (k<200, h<=20)", eq)

    # Negative controls
    fake = {"h": 5, "k": 10, "n": 315, "S_n": [315], "S_n_plus_h": []}
    check("negative control: planted fake (5,10,315) rejected",
          not row_direct_ok(fake))
    if rows:
        mut = dict(rows[0]); mut["n"] = rows[0]["n"] + 1
        check("negative control: mutated row n+1 rejected or not listed",
              (not row_direct_ok(mut))
              or (mut["h"], mut["k"], mut["n"]) not in listed_box)
        dropped = listed_box - {(rows[0]["h"], rows[0]["k"], rows[0]["n"])}
        check("negative control: dropped row detected by brute box",
              found != dropped)

    print("ALL PASS" if not FAIL else f"FAILURES: {FAIL}")
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
