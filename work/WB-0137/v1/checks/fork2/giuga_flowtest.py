import random, sys, importlib.util, time
import networkx as nx
src = open("giuga_recertify.py", encoding="utf-8").read()
ns = {}
exec(src[:src.index("results = {}")], ns)   # definitions only (sieve, maxflow, setup, U_of)
maxflow = ns["maxflow"]
# 1) random bipartite tests against networkx
for trial in range(200):
    n = random.randint(2, 12)
    nodes = {v: random.randint(0, 50) for v in range(n)}
    edges = [(a, b) for a in range(n) for b in range(n) if a != b and random.random() < 0.3]
    G = nx.DiGraph()
    for v, c in nodes.items():
        G.add_edge("s", ("L", v), capacity=c); G.add_edge(("R", v), "t", capacity=c)
    for a, b in edges:
        G.add_edge(("L", a), ("R", b), capacity=10**9)
    ref = nx.maximum_flow_value(G, "s", "t") if G.has_node("s") and G.has_node("t") else 0
    mine = maxflow(nodes, edges)
    if ref != mine:
        print("MISMATCH", trial, ref, mine, nodes, edges); break
else:
    print("200 random tests: own Dinic == networkx")
# 2) the real first case, one orientation vs both, networkx vs own
st = ns["setup"]("prime", (3,), 5)
cp = {p: max(0, x) for p, x in st["w"].items()}
for label, E in (("p->q only", st["edges"]), ("both orientations", st["edges"] + [(q, p) for p, q in st["edges"]])):
    t = time.time(); mine = maxflow(cp, E); t1 = time.time() - t
    U = 2 * sum(cp.values()) - mine
    print("%-18s own flow %d  U+2K0 = %d  (%.1fs)" % (label, mine, U + 2 * st["K0"], t1))
G = nx.DiGraph()
for v, c in cp.items():
    G.add_edge("s", ("L", v), capacity=c); G.add_edge(("R", v), "t", capacity=c)
for a, b in st["edges"]:
    G.add_edge(("L", a), ("R", b), capacity=10**30)
t = time.time(); ref = nx.maximum_flow_value(G, "s", "t"); print("networkx p->q only flow", ref, "(%.1fs)" % (time.time() - t))
print("paper U+2K0 for this case: -93980115969426")
