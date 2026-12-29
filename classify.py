#!/usr/bin/env python3
"""Erdos #1093: complete classification of smooth-set changes at gap h<=50.

For k>=2, N>=2k call N good (for this k) if no prime p<=k divides C(N,k).
S(N,k) = {m in (N-k,N] : m is k-smooth}.  We list every (h,k,n) with
1<=h<=HMAX, n>=2k, n and n+h good, and S(n,k) != S(n+h,k).

Method (proof in README.md):
 1. h>=2 and n,n+h good  =>  k+1 | lcm(1..h) (k odd) or
    k+2 | lcm(1..h+1) (k even).  Candidates k are divisors of those lcms.
 2. Residue filter: for every prime power q=p^a<=k+h with p<=k there must
    be a residue r mod q with r>=k mod q and (r+h) mod q>=k mod q.
    Implemented by an equivalent fast test (validated against brute force
    in verify.py); k<=h uses the brute prime-power test directly.
 3. If S changes, some k-smooth m in the symmetric difference divides
    k*C(k-1,j) for j in [0,min(h,k)) (entering window) or
    j in [max(0,k-h),k) (leaving window)  [ELS93 Lemma 2].
    Enumerate all k-smooth divisors m of those numbers, recover the
    finitely many candidate n, and test goodness/S directly.
 4. h=1 has no rows (same divisor bound gives n<=2k-1).

Checkpoint: after each h, progress is written atomically to the
checkpoint file (default checkpoint.json next to this script); rerunning
resumes from it.  Final output: results.json (atomic write).
Stdlib only.
"""
import argparse
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


import functools


@functools.lru_cache(maxsize=None)
def primes_upto(n):
    if n < 2:
        return ()
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i:n + 1:i] = b"\x00" * (((n - i * i) // i) + 1)
    return tuple(i for i in range(2, n + 1) if s[i])


def is_prime(n):
    """Deterministic Miller-Rabin for n < 3.3e24 (our n <= lcm(1..51)+50)."""
    if n < 2:
        return False
    for p in primes_upto(100):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def q_ok_brute(k, h, q):
    """Exists r in [t,q-1], t=k mod q, with (r+h) mod q >= t.

    O(1) interval form (validated against literal brute force in
    verify.py): the bad r are the cyclic interval of length t starting
    at q-(h mod q); check [t,q-1] is not contained in it.
    """
    t = k % q
    if t == 0:
        return True
    s = h % q
    if s == 0:
        return True
    a = q - s
    # bad intervals within [0,q-1]
    bad = [(a, min(q - 1, a + t - 1))]
    if a + t > q:
        bad.append((0, a + t - q - 1))
    # is [t,q-1] covered by bad?
    cur = t
    for lo, hi in sorted(bad):
        if hi < cur:
            continue
        if lo > cur:
            return True
        cur = max(cur, hi + 1)
        if cur > q - 1:
            return False
    return cur <= q - 1


def survives_brute(k, h):
    """Residue filter, direct prime-power enumeration."""
    for p in primes_upto(k):
        q = p
        while q <= k + h:
            if not q_ok_brute(k, h, q):
                return False
            if q > (k + h) // p:
                break
            q *= p
    return True


def survives_fast(k, h):
    """Residue filter for k>h, equivalent to survives_brute (README Lemma 3).

    Prime powers q<=2h are tested directly.  For q>2h the residue test
    fails iff q | k+i for some 1<=i<=h; that is checked by stripping
    prime factors <=2h from each k+i (a stripped prime power >2h, a
    remaining prime <=k, or a remaining composite each give such a q;
    a remaining prime >k is the excluded case q=k+i itself).
    """
    small = primes_upto(2 * h)
    for p in small:
        if p > k:
            break
        q = p
        while q <= min(2 * h, k + h):
            if not q_ok_brute(k, h, q):
                return False
            if q > min(2 * h, k + h) // p:
                break
            q *= p
    for i in range(1, h + 1):
        rest = k + i
        for p in small:
            if rest % p == 0:
                pw = 1
                while rest % p == 0:
                    rest //= p
                    pw *= p
                if pw > 2 * h:
                    return False
        if rest == 1:
            continue
        if rest > k and is_prime(rest):
            continue
        return False
    return True


def lcm_divisors(t):
    """All divisors of lcm(1..t), generated from its prime factorisation."""
    divs = [1]
    for p in primes_upto(t):
        e, q = 0, 1
        while q * p <= t:
            q *= p
            e += 1
        divs = [d * p ** a for d in divs for a in range(e + 1)]
    return divs


def candidates(h):
    cand = set()
    for d in lcm_divisors(h):
        k = d - 1
        if k >= 3 and k % 2 == 1:
            cand.add(k)
    for d in lcm_divisors(h + 1):
        k = d - 2
        if k >= 2 and k % 2 == 0:
            cand.add(k)
    return sorted(cand)


def survivors(h):
    return [k for k in candidates(h)
            if (survives_brute(k, h) if k <= h else survives_fast(k, h))]


def good(N, k):
    """Kummer: base-p digits of k componentwise <= those of N, all p<=k."""
    for p in primes_upto(k):
        n, kk = N, k
        while kk:
            if kk % p > n % p:
                return False
            n //= p
            kk //= p
    return True


def smooth_set(N, k):
    out = []
    ps = primes_upto(k)
    for m in range(N - k + 1, N + 1):
        x = m
        for p in ps:
            while x % p == 0:
                x //= p
        if x == 1:
            out.append(m)
    return out


def smooth_divisors(k, j):
    """All k-smooth divisors m of k*C(k-1,j) (exponent caps for p<=k)."""
    val = k * math.comb(k - 1, j)
    divs = [1]
    for p in primes_upto(k):
        e, v = 0, val
        while v % p == 0:
            v //= p
            e += 1
        divs = [d * p ** a for d in divs for a in range(e + 1)]
    return divs


def rows_for_h(h):
    """(survivor ks, change rows) for one gap h>=2."""
    surv = survivors(h)
    rows = []
    for k in surv:
        cand_n = set()
        for j in range(min(h, k)):            # m enters S(n+h)
            for m in smooth_divisors(k, j):
                n = m + j - h
                if n >= 2 * k:
                    cand_n.add(n)
        for i in range(max(0, k - h), k):      # m leaves S(n)
            for m in smooth_divisors(k, i):
                n = m + i
                if n >= 2 * k:
                    cand_n.add(n)
        for n in sorted(cand_n):
            if good(n, k) and good(n + h, k):
                s1, s2 = smooth_set(n, k), smooth_set(n + h, k)
                if s1 != s2:
                    rows.append({"h": h, "k": k, "n": n,
                                 "S_n": s1, "S_n_plus_h": s2})
    return surv, rows


def atomic_write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hmax", type=int, default=50)
    ap.add_argument("--checkpoint", default=os.path.join(HERE, "checkpoint.json"))
    ap.add_argument("--out", default=os.path.join(HERE, "results.json"))
    args = ap.parse_args()

    state = {"hmax": args.hmax, "done": {}}
    if os.path.exists(args.checkpoint):
        with open(args.checkpoint) as f:
            old = json.load(f)
        if old.get("hmax") == args.hmax:
            state = old
            print(f"resuming: h done = {sorted(int(x) for x in state['done'])}",
                  flush=True)

    t0 = time.time()
    for h in range(2, args.hmax + 1):
        if str(h) in state["done"]:
            continue
        surv, rows = rows_for_h(h)
        state["done"][str(h)] = {"survivors": surv, "rows": rows}
        atomic_write_json(args.checkpoint, state)
        print(f"h={h} candidates={len(candidates(h))} survivors={surv} "
              f"change_rows={len(rows)} elapsed={time.time()-t0:.1f}s",
              flush=True)

    all_rows = []
    per_h = {}
    for h in range(1, args.hmax + 1):
        if h == 1:
            per_h["1"] = {"survivors": None, "rows": [],
                          "note": "no rows: divisor bound gives n<=2k-1"}
            continue
        per_h[str(h)] = state["done"][str(h)]
        all_rows.extend(state["done"][str(h)]["rows"])
    result = {
        "problem": 1093,
        "claim": ("Complete list of (h,k,n), 1<=h<=50, k>=2, n>=2k, with "
                  "n and n+h good for k and S(n,k) != S(n+h,k). "
                  "Partial result; neither infinitude question of #1093 "
                  "is settled; no prize is recorded for #1093."),
        "hmax": args.hmax,
        "total_change_rows": len(all_rows),
        "rows": all_rows,
        "per_h": per_h,
    }
    atomic_write_json(args.out, result)
    print(f"TOTAL change rows h=1..{args.hmax}: {len(all_rows)}")
    for r in all_rows:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
