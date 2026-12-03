"""Exact zero counts and local-coefficient identities, Python standard library."""
from fractions import Fraction as Q
from math import factorial, gcd, prod
from functools import cache
from itertools import product


@cache
def log_bracket(p):
    u = Q(p-1, p+1)
    s = 2*sum(u**(2*j+1)/(2*j+1) for j in range(160))
    tail = 2*u**321/(321*(1-u*u))
    scale = 10**30
    low = Q(s*scale//1, scale)
    assert low <= s < s + tail < low+Q(1,scale)
    return low, low+Q(1,scale)


def times(z,w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def zero_disc(bases, real, imag, sign, bound, degree, exp_bound, slope, curvature):
    c = (Q(real,10**12), Q(imag,10**12))
    r = Q(1,10**9)
    residual = [Q(1),Q(0)]
    derivative = Q(0)
    residual_error = derivative_error = Q(0)
    curvature_bound = Q(0)
    for factors in bases:
        brackets = [log_bracket(p) for p in factors]
        lo,hi = (sum(v[k] for v in brackets) for k in (0,1))
        mid,eta=(lo+hi)/2,(hi-lo)/2
        z=(sign*c[0]*mid, sign*c[1]*mid)
        assert abs(z[0])+abs(z[1])<bound
        assert (sign*c[0]+r)*hi < (1 if exp_bound==3 else 2)
        curvature_bound += exp_bound*hi*hi
        term=(Q(1),Q(0))
        sums=list(term)
        for j in range(1,degree+1):
            term=tuple(x/j for x in times(term,z))
            for k in (0,1):
                sums[k] += term[k]
        tail=Q(bound**(degree+1),factorial(degree+1))/(1-Q(bound,degree+2))
        err=tail+exp_bound*(abs(c[0])+abs(c[1]))*eta
        for k in (0,1):
            residual[k] += sums[k]
        residual_error += err
        derivative += sign*mid*sums[0]
        derivative_error += mid*err + exp_bound*eta
    # Errors bound complex modulus, so bound the center residual via a 1-norm.
    assert sum(map(abs,residual))+residual_error < Q(1,10**11)
    assert abs(derivative)-derivative_error > slope
    assert curvature_bound < curvature
    assert Q(1,10**11)+curvature*r*r/2 < slope*r
    print('disc PASS',real,imag,'denominator 10^12; radius 10^-9; slope >',slope)


def mobius(n):
    k=2; sign=1
    while k*k<=n:
        if n%k==0:
            n//=k; sign=-sign
            if n%k==0: return 0
        k+=1
    return sign if n==1 else -sign


def coefficients():
    # In the group algebra use values at residue elements, without character arithmetic.
    # At order n, a product of L-functions with coefficients c_d contributes
    # sum_{d|n} d*c_d(a^{n/d}) to n times the prime-power coefficient.
    cases=0
    for mod,b in product((3,4,5,8,9,12), (0,2,3,4,6,9)):
        group=[a for a in range(1,mod) if gcd(a,mod)==1]
        for form in ('indicator','constant','signed'):
            def f(a):
                if form=='indicator': return int(a==group[-1])
                if form=='constant': return 1
                return a-2
            def direct(n,a):
                kterm=b if b and n%b==0 else 0
                return (1-kterm)*f(a)
            def coeff(n,a):
                return sum(mobius(d)*direct(n//d,pow(a,d,mod)) for d in range(1,n+1) if n%d==0)
            for n,a in product(range(1,97),group):
                recovered=sum(coeff(d,pow(a,n//d,mod)) for d in range(1,n+1) if n%d==0)
                assert recovered==direct(n,a)
                cases+=1
                if form=='constant' and n>max(1,b): assert coeff(n,a)==0
    # Nontrivial quadratic mask, q=4 and b=2: a=3 must survive every high dyadic rung.
    print('direct prime-power coefficients:',cases,'passed')
    print('constant-weight controls: only n=1 and finite b survive')


if __name__=='__main__':
    zero_disc(((2,),(2,3,5)),-206245877571,1037248327521,-1,5,80,3,5,51)
    zero_disc(((2,),(3,)),940592183315,8230709548417,1,11,160,9,1,45)
    coefficients()
