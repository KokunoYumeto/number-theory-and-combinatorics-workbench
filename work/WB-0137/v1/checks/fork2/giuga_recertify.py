r"""Own recertification of Theorem 1.1 of 'Size and counting bounds for Giuga-Agoh counterexamples' (SER_PROBLEMS final, PENDING-giuga
v1; GPT-6 Astra (OpenAI), ChatGPT Pro mode): every counterexample n has n > 10^43750 and P(n) > 475000. Written by fork 2 (session
78d702d1), Claude Opus 5.5 at effort max, 2 Dec 2026, from the paper's text (Section 4 and 'Completion of the proof'), not from its code.
Exact integers throughout; own Dinic max-flow (scipy's maximum_flow silently truncates 64-bit capacities: it returned 0 on a test).

Stages, for the two columns (prime cap: C = K = 475000; size cap: H = 43750, C = 420000, K = 315000), Q = 10^15, c(p) = ceil(Q/p):
 1. the five prefixes (S, l); V = primes l <= p < C with p != 1 mod q for q in S; oriented edges p -> q (p < q, p | q - 1);
    weights w(p) = c(p) (prime cap) or c(p) - m L(p) with E = 256, L(p) = floor(log2 p^E), h = 1 + floor(log2 10^H), m = 1 + floor(c(C)/L(C));
    U(w) = 2 sum c_p - maxflow, c_p = max(0, w_p); K0 = sum_S w - Q + E m h (m h = 0 in the prime case). Print U + 2 K0.
 2. last prefix {5,7,13}: J = greedy scan of V cap [1, K); bonus weights w - z 1_J + e z 1_{V\J}; bounds d and r;
    G = prod(S u J), g = sum G/p, u = g^-1 mod G; X, Y as in the paper; the Euclidean reduction of Lemma 3.2; check |k| > Y.
usage: python -I -B giuga_recertify.py"""
import sys
import time
from collections import deque

sys.setrecursionlimit(10000)
sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
T0 = time.time()
Q = 10**15
E = 256
PAPER = {"prime": [-93980115969426, -56038817351892, -100680152330178, -49685146830832, 17372430814450],
         "size": [-95251738648286, -74213383643736, -118229505786206, -64888594620100, 4138255697792]}
PREFIXES = [((3,), 5), ((), 7), ((5,), 13), ((5, 7), 17), ((5, 7, 13), 17)]
NMAX = 475000
sieve = bytearray([1]) * (NMAX + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(NMAX ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(range(i * i, NMAX + 1, i)))
PRIMES = [i for i in range(3, NMAX + 1) if sieve[i]]


def c_of(p):
    return -(-Q // p)


def L_of(p):
    return (p ** E).bit_length() - 1


def maxflow(nodes_cap, edges):
    """Bipartite: source -> left v (cap c_v), left p -> right q for (p, q) in edges (cap INF), right v -> sink (cap c_v). Dinic."""
    idx = {v: i for i, v in enumerate(nodes_cap)}
    n = len(nodes_cap)
    S, Tn = 2 * n, 2 * n + 1
    N = 2 * n + 2
    head = [-1] * N
    to, cap, nxt = [], [], []

    def add(a, b, c):
        to.append(b); cap.append(c); nxt.append(head[a]); head[a] = len(to) - 1
        to.append(a); cap.append(0); nxt.append(head[b]); head[b] = len(to) - 1

    INF = sum(nodes_cap.values()) + 1
    for v, c in nodes_cap.items():
        if c > 0:
            add(S, idx[v], c)
            add(n + idx[v], Tn, c)
    for p, q in edges:
        add(idx[p], n + idx[q], INF)
    flow = 0
    while True:
        level = [-1] * N
        level[S] = 0
        dq = deque([S])
        while dq:
            a = dq.popleft()
            e = head[a]
            while e != -1:
                if cap[e] > 0 and level[to[e]] < 0:
                    level[to[e]] = level[a] + 1
                    dq.append(to[e])
                e = nxt[e]
        if level[Tn] < 0:
            return flow
        it = head[:]
        while True:  # iterative blocking-flow DFS
            stack = [S]
            path_edges = []
            pushed = 0
            while stack:
                a = stack[-1]
                if a == Tn:
                    f = min(cap[e] for e in path_edges)
                    for e in path_edges:
                        cap[e] -= f
                        cap[e ^ 1] += f
                    pushed = f
                    break
                e = it[a]
                advanced = False
                while e != -1:
                    b = to[e]
                    if cap[e] > 0 and level[b] == level[a] + 1:
                        stack.append(b)
                        path_edges.append(e)
                        advanced = True
                        break
                    e = nxt[e]
                    it[a] = e
                if not advanced:
                    level[a] = -1  # dead end
                    stack.pop()
                    if path_edges:
                        path_edges.pop()
                        it[stack[-1]] = nxt[it[stack[-1]]]
            if pushed == 0:
                break
            flow += pushed


def setup(col, S, l):
    if col == "prime":
        C, K, H = 475000, 475000, None
    else:
        C, K, H = 420000, 315000, 43750
    V = [p for p in PRIMES if l <= p < C and all(p % q != 1 for q in S)]
    Vs = set(V)
    edges = []
    for p in V:
        q = 2 * p + 1
        while q < C:
            if q in Vs:
                edges.append((p, q))
            q += 2 * p
    edges = edges + [(q, p) for (p, q) in edges]  # each conflict edge in both orientations (matches the paper's table exactly)
    if H is None:
        m, h = 0, 0
        w = {p: c_of(p) for p in V}
        wS = sum(c_of(p) for p in S)
    else:
        h = (10 ** H).bit_length()          # 1 + floor(log2 10^H)
        m = 1 + c_of(C) // L_of(C)
        w = {p: c_of(p) - m * L_of(p) for p in V}
        wS = sum(c_of(p) - m * L_of(p) for p in S)
    K0 = wS - Q + E * m * h
    return dict(C=C, K=K, H=H, V=V, edges=edges, w=w, K0=K0, m=m, h=h)


def U_of(w, edges):
    cp = {p: max(0, x) for p, x in w.items()}
    f = maxflow(cp, edges)
    return 2 * sum(cp.values()) - f


results = {}
for col in ("prime", "size"):
    for k, (S, l) in enumerate(PREFIXES):
        st = setup(col, S, l)
        U = U_of(st["w"], st["edges"])
        val = U + 2 * st["K0"]
        print("%-5s prefix %-11s |V|=%5d edges=%6d  U+2K0 = %d   paper %d   %s   (%.0fs)" % (
            col, str(set(S)) if S else "{}", len(st["V"]), len(st["edges"]), val, PAPER[col][k],
            "MATCH" if val == PAPER[col][k] else "DIFFERS", time.time() - T0))
        results[(col, k)] = (st, val)

# stage 2: the last prefix, lattice step
for col in ("prime", "size"):
    st, val = results[(col, 4)]
    S, l = PREFIXES[4]
    V, edges, w, K0, C, K, H = st["V"], st["edges"], st["w"], st["K0"], st["C"], st["K"], st["H"]
    Vs = set(V)
    adj = {p: set() for p in V}
    for p, q in edges:
        adj[p].add(q); adj[q].add(p)
    J = []
    Jset = set()
    for p in V:
        if p >= K:
            break
        if not (adj[p] & Jset):
            J.append(p); Jset.add(p)

    def bound(e, z):
        w2 = {p: w[p] - (z if p in Jset else 0) + (e * z if p not in Jset else 0) for p in V}
        U2 = U_of(w2, edges)
        return (U2 + 2 * K0 + 2 * z * len(J) - 1) // (2 * z)

    if col == "prime":
        d = bound(1, (28 * Q) // (20 * C))
        r = bound(0, (30 * Q) // (20 * C))
        print("prime cap: |J| = %d (paper 11546 incl. S? see G), d = %d (paper 3719), r = %d (paper 3439)" % (len(J), d, r))
    else:
        d = None
        r = bound(0, (4 * Q) // (5 * C))
        print("size cap: |J| = %d, r = %d (paper 1600)" % (len(J), r))
    G = 1
    for p in list(S) + J:
        G *= p
    g = sum(G // p for p in list(S) + J)
    u = pow(g, -1, G)
    top = 1
    for p in sorted(J)[-r:]:
        top *= p
    Y = top * top
    X = C ** d if col == "prime" else (10 ** H) * Y // G
    assert 1 <= X < G and Y >= 1
    a, hh, b, kk = G, 0, u, 1
    steps = 0
    while b > X:
        qq = a // b
        a, hh, b, kk = b, kk, a - qq * b, hh - qq * kk
        steps += 1
    print("%-5s cap: reference primes %d (with S) | bits G %d, X %d, Y %d, last |k| %d | steps %d | |k| > Y: %s   (%.0fs)" % (
        col, len(S) + len(J), G.bit_length(), X.bit_length(), Y.bit_length(), abs(kk).bit_length(), steps, abs(kk) > Y, time.time() - T0))
print("paper: prime cap 11546 / 198730 / 70132 / 127862 / 128598; size cap 7991 / 132679 / 70532 / 57877 / 62146")
