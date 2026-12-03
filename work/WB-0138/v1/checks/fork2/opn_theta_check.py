# Own check of the inequality the paper takes from Ramare-Rumely: Theta_j(t) = theta(t) + (j-1) theta(t; j, 1) + log j >= 1.99 t
# for all t >= X = 4e6, tested for every t up to LIM (min of Theta_j(t)/t on [p_i, p_{i+1}) is Theta_j(p_i)/p_{i+1}).
import numpy as np, math, sys
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 10**8
X = 4 * 10**6
s = np.ones(LIM + 1, dtype=bool); s[:2] = False
for i in range(2, int(LIM ** 0.5) + 1):
    if s[i]: s[i*i::i] = False
p = np.nonzero(s)[0].astype(np.int64); lp = np.log(p.astype(np.float64))
th = np.cumsum(lp)
for j in (3, 5, 7, 11, 13):
    thj = np.cumsum(np.where(p % j == 1, lp, 0.0))
    Th = th + (j - 1) * thj + math.log(j)
    sel = (p >= X)
    idx = np.nonzero(sel)[0]
    ratio = Th[idx[:-1]] / p[idx[1:]]          # value just before the next prime
    k = np.argmin(ratio)
    print("j=%2d  min Theta_j(t)/t on [%d, %d] = %.6f at t ~ %d   (needs >= 1.99)" % (j, X, p[idx[-1]], ratio[k], p[idx[1:]][k]))
