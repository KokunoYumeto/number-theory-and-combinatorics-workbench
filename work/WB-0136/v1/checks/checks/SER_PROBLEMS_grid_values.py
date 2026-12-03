"""Produce certified Gibbs-free-energy ordinates with integer interval arithmetic."""
from functools import cache
from fractions import Fraction
import sys

case = sys.argv[1] if len(sys.argv) > 1 else "low-field"
assert case in ("low-field", "high-frequency", "original", "extended")
N = 256 if case in ("original", "extended") else 512
P = 1 << 80
S = 10**8
THETA = Fraction(1853, 4000) if case == "low-field" else Fraction(4637, 10000)

def ceildiv(a, b):
    return -((-a)//b)

def twice_atanh(n,d):
    """Return 2 atanh(n/d) in units P, with 0<=n/d<=1/3."""
    assert 0 <= 3*n <= d
    zl,zh = P*n//d,ceildiv(P*n,d)
    z2l,z2h = zl*zl//P,ceildiv(zh*zh,P)
    vl,vh = zl,zh
    lower,upper = 0,0
    for j in range(1,65,2):
        lower += 2*vl//j
        upper += ceildiv(2*vh,j)
        vl,vh = vl*z2l//P,ceildiv(vh*z2h,P)
    # Remaining terms are at most 2*(1/3)^65/(1-1/9), less than one unit.
    return lower,upper+1

L2,U2=twice_atanh(1,3)

def neglog(n,d):
    assert 0<n<=d
    k = d.bit_length()-n.bit_length()
    u = n << k
    if u<d: k+=1;u<<=1
    assert d<=u<2*d
    l,h=twice_atanh(u-d,u+d)
    return k*L2-h,k*U2-l

@cache
def F(x):
    n,d=x.numerator,x.denominator
    lo=hi=0
    for u in (n,d-n):
        if u:
            l,h=neglog(u,d)
            lo+=u*l
            hi+=u*h
    denom=d*P*THETA.denominator
    off=THETA.numerator*n*P
    return ((S*(THETA.denominator*lo-off))//denom,
            ceildiv(S*(THETA.denominator*hi-off),denom))

nodes = [Fraction(2*i*i,N*N) if 2*i<=N else 1-Fraction(2*(N-i)**2,N*N) for i in range(N+1)]
q=Fraction(100,259)
with open("values.dat","w") as f:
    for x in nodes: print(F(x)[1],file=f)
    for x in nodes:
        print(*(F(x*y)[0] for y in nodes),file=f)
    for i,x in enumerate(nodes):
        for y in nodes[i:]:
            z=min(x,max(x+y-1,0,q))
            print(F(z)[0],file=f)
