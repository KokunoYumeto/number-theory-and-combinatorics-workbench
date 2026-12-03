import importlib.util, sys, math
sys.argv = ["x"]
src = open("opn_recompute.py", encoding="utf-8").read()
# reuse only the recursion with the paper's constants (no sieve needed)
start = src.index("def recursion"); end = src.index("FAMILIES = ")
ns = {"math": math, "X": 4 * 10**6, "DELTA": 1.99}
exec(src[start:end], ns)
PAPER = {3: (3.23506, 646.38045), 5: (3.47183, 396.37253), 7: (4.23811, 264.25570), 11: (4.05060, 308.54755), 13: (4.93441, 230.08455)}
for P, g in [((3, 5), 58), ((3, 7), 83), ((5, 7), 98), ((3, 5, 7), 125), ((3, 5, 7, 11), 184), ((3, 5, 7, 11, 13), 270)]:
    print(P, g - 1, "%.6f" % ns["recursion"](P, g - 1, PAPER), "| above .6950:", ns["recursion"](P, g - 1, PAPER) > 0.6950)
print("e^58 =", "%.4e" % math.exp(58))
