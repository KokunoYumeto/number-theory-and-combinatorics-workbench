"""Independent 60-term interval evaluation of every grid ordinate."""
from fractions import Fraction
from functools import cache
import sys
from SER_PROBLEMS_replay_pairs import Q, rat, h_i, mul, sub

case=sys.argv[1] if len(sys.argv)>1 else "low-field"
assert case in ("low-field","high-frequency")
L=rat(1853,4000) if case=="low-field" else rat(4637,10000)
N=512
S=10**8
def binary(v): return rat(v.numerator,v.denominator)
@cache
def ordinate(v):
    if v==0:return 0,0
    if v==1:
        value= -Fraction(1853,4000) if case=="low-field" else -Fraction(4637,10000)
        return int(value*S),int(value*S)
    lo,hi=sub(h_i(binary(v)),mul(L,binary(v)))
    return lo*S//Q,-(-hi*S//Q)
left=[Fraction(2*i*i,N*N) for i in range(N//2+1)]
nodes=left+[1-x for x in reversed(left[:-1])]
with open("values.dat","w") as out:
    for x in nodes: print(ordinate(x)[1],file=out)
    for x in nodes: print(*(ordinate(x*y)[0] for y in nodes),file=out)
    for i,x in enumerate(nodes):
        for y in nodes[i:]:
            lower=max(0,x+y-1)
            clamped=max(lower,min(Fraction(100,259),x,y))
            print(ordinate(clamped)[0],file=out)
