r"""Own recomputation of the numerical part of 'A polynomial bound for the least prime factor of an odd perfect number with restricted
exponents' (SER_PROBLEMS final, PENDING-oddperfect v1; GPT-6 Astra (OpenAI), ChatGPT Pro mode). Written by fork 2 (session 78d702d1),
Claude Opus 5.5 at effort max, 2 Dec 2026, from the paper's DEFINITIONS (Lemma 4.2 and Section 4.2), not from its code.

What it computes, for j in {3,5,7,11,13}, X = 4*10^6, delta = 1.99:
  rho(p) = number of sieved classes at p: 1 (the class 0) for p not 1 mod j and p != j; j (0 and the j-1 classes of order j) for
           p = 1 mod j; 2 (0 and 1) at p = j.
  A_j(t) = sum_{p<=t} rho(p) log p / p;  a(n) = mu^2(n) prod_{p|n} rho(p)/(p-rho(p));  J_j = I_j(log X) = sum_{n<=X} a(n) log(X/n).
  b_j = max( sup_{1<=t<=X} (delta log t - A_j(t)),  1.99 log X - A_j(X) + Theta_j(X)/X - 1.99 ),
        Theta_j(t) = theta(t) + (j-1) theta(t; j, 1) + log j.
Then the 40-step recursion of Section 4.2 for the six families and the final upper bound for S_1(infinity), at g and at g-1.
Floating point (double); the paper's own figures are outward-rounded rationals, so agreement to about 1e-6 is what this can show.
usage: python -I -B opn_recompute.py"""
import math
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
X = 4 * 10**6
DELTA = 1.99

# smallest-prime-factor sieve up to X
spf = np.zeros(X + 1, dtype=np.int32)
for i in range(2, X + 1):
    if spf[i] == 0:
        spf[i:: i][spf[i:: i] == 0] = i
primes = np.nonzero(spf[2:] == np.arange(2, X + 1))[0] + 2
logn = np.log(np.arange(1, X + 1, dtype=np.float64))  # logn[n-1] = log n


def constants(j):
    rho = np.ones(X + 1, dtype=np.float64)          # rho at primes; only prime indices are used
    one_mod_j = primes[(primes % j) == 1]
    rho[one_mod_j] = j
    rho[j] = 2
    # A_j(n) for integer n: cumulative sum over primes p<=n of rho(p) log p / p
    contrib = np.zeros(X + 1, dtype=np.float64)
    contrib[primes] = rho[primes] * np.log(primes.astype(np.float64)) / primes
    A = np.cumsum(contrib)                          # A[n] = A_j(n)
    n = np.arange(1, X, dtype=np.int64)            # on [n, n+1) the sup of delta log t - A is at t -> n+1
    finite = np.max(DELTA * np.log(n + 1.0) - A[n])
    finite = max(finite, DELTA * math.log(X) - A[X])
    # Theta_j(X)
    lp = np.log(primes.astype(np.float64))
    theta = lp.sum()
    theta_j1 = lp[(primes % j) == 1].sum()
    Theta = theta + (j - 1) * theta_j1 + math.log(j)
    tail = 1.99 * math.log(X) - A[X] + Theta / X - 1.99
    b = max(finite, tail)
    # a(n) multiplicatively, squarefree only
    a = np.zeros(X + 1, dtype=np.float64)
    a[1] = 1.0
    w = np.zeros(X + 1, dtype=np.float64)
    w[primes] = rho[primes] / (primes - rho[primes])
    for m in range(2, X + 1):
        p = spf[m]
        q = m // p
        if q % p == 0:
            continue                                # not squarefree: a = 0
        a[m] = a[q] * w[p]
    idx = np.arange(1, X + 1)
    J = float(np.sum(a[1:] * (math.log(X) - logn)))
    return b, J, finite, tail, Theta / X


C = {}
for j in (3, 5, 7, 11, 13):
    b, J, finite, tail, ThX = constants(j)
    C[j] = (b, J)
    print("j=%2d  b_j=%.6f (finite sup %.6f, tail %.6f, Theta_j(X)/X %.6f)   J_j=%.6f" % (j, b, finite, tail, ThX, J))

PAPER = {3: (3.23506, 646.38045), 5: (3.47183, 396.37253), 7: (4.23811, 264.25570), 11: (4.05060, 308.54755), 13: (4.93441, 230.08455)}
print("paper's values:", PAPER)


def recursion(P, g, consts):
    logX = math.log(X)
    c = {j: (1 + DELTA) * consts[j][1] / (consts[j][0] + logX) ** (1 + DELTA) for j in P}
    k1 = {j: (1.00001 + math.exp(-2 * consts[j][0])) * 2 ** DELTA / c[j] for j in P}

    def rho_at(m, j):  # number of classes at prime m in the j-system
        if m == j:
            return 2
        return j if m % j == 1 else 1

    def k(j, m):
        return k1[j] if m == 1 else k1[j] / (m - rho_at(m, j))

    lam = {j: j - 1 + 0.001 for j in P}
    F = {m: 0.0 for m in [1] + list(P)}
    s = {j: 0.0 for j in P}
    for n in range(40):
        a_ = 2 ** n * g
        b_ = 2 * a_
        v = {j: math.exp(lam[j] * s[j]) for j in P}
        newF = dict(F)
        for m in F:
            js = [j for j in P if j != m]
            lm = math.log(m)
            newF[m] = F[m] + sum(k(j, m) * v[j] / (DELTA - 1) * ((a_ - lm) ** (1 - DELTA) - (b_ - lm) ** (1 - DELTA)) for j in js)
        news = {}
        for m in P:
            lm = math.log(m)
            js = [j for j in P if j != m]
            news[m] = min(0.694, newF[m] + sum(k(j, m) * v[j] / (b_ - lm) ** DELTA for j in js) + 1e-8)
        F, s = newF, news
    total = F[1] + 1e-8 + sum(k1[j] * math.exp(0.694 * lam[j]) / ((DELTA - 1) * (2 ** 40 * g) ** (DELTA - 1)) for j in P)
    return total


FAMILIES = [((3, 5), 58), ((3, 7), 83), ((5, 7), 98), ((3, 5, 7), 125), ((3, 5, 7, 11), 184), ((3, 5, 7, 11, 13), 270)]
PAPER_S1 = [0.68416112, 0.69151732, 0.68835210, 0.68857969, 0.69045767, 0.69307655]
print("\nfamily            g   S1 bound (own consts)  S1 bound (paper consts)  paper   | at g-1 (own)   need < 0.69314")
for (P, g), ps in zip(FAMILIES, PAPER_S1):
    own = recursion(P, g, C)
    pap = recursion(P, g, PAPER)
    own_m1 = recursion(P, g - 1, C)
    print("%-16s %4d   %.8f            %.8f              %.8f | %.6f" % (str(set(P)), g, own, pap, ps, own_m1))
print("log 2 =", math.log(2))
