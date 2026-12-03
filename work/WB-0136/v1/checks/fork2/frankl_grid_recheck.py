r"""Own recomputation of Lemma 4.1 (the grid certificate) of 'Frankl's frequency inequality at positive tilt' (SER_PROBLEMS final,
PENDING-frankl v1; GPT-6 Astra (OpenAI), ChatGPT Pro mode). Fork 2 (session 78d702d1), Claude Opus 5.5 at effort max, 2 Dec 2026,
from the paper's text (Sections 2-4), not from its code. Double precision; reports the exact count of admissible orbit pairs (to compare
with the paper's 6,524,776,814 / 6,527,013,045), the number of failed sign tests, and the smallest value of J - g over every admissible
mixture, so that the margin against rounding is visible. Also the chord-gap bound E_N of Lemma 3.1.
usage: python -I -B frankl_grid_recheck.py ROW   (ROW = 1: L = 1853/4000, c = 25001/50000, g = 1/50000; ROW = 2: L = 4637/10000, c = 25007/50000, g = 1/100000)"""
import sys
import time

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
ROW = int(sys.argv[1]) if len(sys.argv) > 1 else 1
L, c, g = {1: (1853 / 4000, 25001 / 50000, 1 / 50000), 2: (4637 / 10000, 25007 / 50000, 1 / 100000)}[ROW]
alpha = 991 / 2500
N = 512
E_N = 9 / (4 * (N * N - 8))
MHI = 49 / 50
MLO = 1 - c
x = np.empty(N + 1)
for i in range(N // 2 + 1):
    x[i] = 2 * i * i / N ** 2
for i in range(N // 2 + 1, N + 1):
    x[i] = 1 - x[N - i]


def h(t):
    t = np.asarray(t, dtype=np.float64)
    out = np.zeros_like(t)
    m = (t > 0) & (t < 1)
    tt = t[m]
    out[m] = -tt * np.log(tt) - (1 - tt) * np.log1p(-tt)
    return out


def F(t):
    return h(t) - L * np.asarray(t, dtype=np.float64)


# chord gap of h on the grid (Lemma 3.1)
gap = 0.0
for i in range(N):
    s = np.linspace(x[i], x[i + 1], 2001)
    chord = h(np.array([x[i]]))[0] + (h(np.array([x[i + 1]]))[0] - h(np.array([x[i]]))[0]) * (s - x[i]) / (x[i + 1] - x[i])
    gap = max(gap, float(np.max(h(s) - chord)))
print("row %d: L=%.5f c=%.5f g=%.1e alpha=%.4f; max chord gap of h on the grid %.4e vs E_N = %.4e  (%s)" % (
    ROW, L, c, g, alpha, gap, E_N, "OK" if gap <= E_N else "EXCEEDS"))

FT = F(np.multiply.outer(x, x))               # FT[i, k] = F(x_i x_k)
I_, J_ = np.triu_indices(N + 1)               # unordered pairs i <= j
mA = (x[I_] + x[J_]) / 2
TA = (F(x[I_]) + F(x[J_])) / 2
lo = np.maximum(0.0, x[I_] + x[J_] - 1)
hi = np.minimum(x[I_], x[J_])
GA = F(np.clip(100 / 259, lo, hi))
order = np.argsort(mA, kind="stable")
I_, J_, mA, TA, GA = I_[order], J_[order], mA[order], TA[order], GA[order]
P = len(mA)
QAA = (1 - alpha) * (FT[I_, I_] + 2 * FT[I_, J_] + FT[J_, J_]) / 4 + alpha * GA - TA
first_B = np.searchsorted(mA, MLO, side="left")     # B must have m_B >= 1 - c
t0 = time.time()
admissible = 0
failed = 0
minval = np.inf
argmin = None
for a in range(P):
    if mA[a] > MHI:
        break
    start = max(a, first_B)
    if start >= P:
        continue
    i, j = I_[a], J_[a]
    k, l = I_[start:], J_[start:]
    FAB = (FT[i, k] + FT[i, l] + FT[j, k] + FT[j, l]) / 4
    QAB = (1 - alpha) * FAB + alpha / 2 * (GA[a] + GA[start:]) - (TA[a] + TA[start:]) / 2
    X = QAA[a] - g
    Y = QAB - g
    Z = QAA[start:] - g
    mB = mA[start:]
    n = len(mB)
    admissible += n
    dm = mB - mA[a]
    with np.errstate(divide="ignore", invalid="ignore"):
        wlo = np.where(dm > 0, np.maximum(0.0, (MLO - mA[a]) / dm), 0.0)
        whi = np.where(dm > 0, np.minimum(1.0, (MHI - mA[a]) / dm), 1.0)
    b = Y - X
    e = X + Z - 2 * Y

    def q(w):
        return X + 2 * b * w + e * w * w
    v = np.minimum(q(wlo), q(whi))
    with np.errstate(divide="ignore", invalid="ignore"):
        ws = np.where(e > 0, -b / e, -1.0)
    inside = (e > 0) & (ws > wlo) & (ws < whi)
    v = np.where(inside, np.minimum(v, X - b * b / np.where(e > 0, e, 1.0)), v)
    failed += int(np.count_nonzero(v <= 0))
    kmin = int(np.argmin(v))
    if v[kmin] < minval:
        minval = float(v[kmin])
        argmin = ((int(i), int(j)), (int(k[kmin]), int(l[kmin])))
    if a % 20000 == 0:
        print("  A %6d / %d  admissible so far %d  failed %d  min J-g %.3e  (%.0fs)" % (a, P, admissible, failed, minval, time.time() - t0))
paper = {1: 6524776814, 2: 6527013045}[ROW]
print("row %d: admissible orbit pairs %d (paper %d: %s); failed sign tests %d (paper 0); smallest J - g over the allowed mixtures %.6e at pairs %s  (%.0fs)" % (
    ROW, admissible, paper, "MATCH" if admissible == paper else "DIFFERS", failed, minval, argmin, time.time() - t0))
