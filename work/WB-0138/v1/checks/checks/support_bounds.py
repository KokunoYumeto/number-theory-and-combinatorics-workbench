"""Outward integration of the cleaned Euler factors, with dyadic cutoffs. CC0."""
import sys
from decimal import Decimal
from pathlib import Path
from mpmath import iv
from mpmath.libmp import to_rational

iv.dps = 40
I = iv.mpf
alpha = I('1.99')
tiny = I('1e-8')
X = 4_000_000
PSET = ((3,5),(3,7),(5,7),(3,5,7),(3,5,7,11),(3,5,7,11,13))
def data(path):
    coeff = {}
    for line in Path(path).read_text().splitlines():
        ell, b_units, integral_units = map(int,line.split())
        b = I(b_units)/100000
        integral = I(integral_units)/100000
        c = (1+alpha)*integral/(b+iv.log(X))**(1+alpha)
        coeff[ell] = (b,(I('1.00001')+iv.exp(-2*b))*2**alpha/c)
    return coeff

def run(family, L, coeff):
    logarithm = I(L)
    assert 3*len(family)*iv.exp(-logarithm/2)+iv.exp(-logarithm)<tiny
    assert iv.log(2)+iv.exp(-logarithm)/(1-iv.exp(-logarithm)) < I('.694')
    classes = (1,)+family
    pair = {}
    for m in classes:
        for i in family:
            if i == m: continue
            b,k = coeff[i]
            r = (1+(i-1)*int(m%i==1)) if m!=1 else 0
            assert (logarithm-iv.log(m))/2-b>iv.log(X)
            pair[i,m] = (k/(m-r),iv.log(m))
    integral={m:I(0) for m in classes}
    mass={m:I(0) for m in family}
    for h in range(40):
        left = 2**h*logarithm
        right = 2*left
        weight = {i:iv.exp((i-1+I('.001'))*mass[i]) for i in family}
        bound = {}
        for m in classes:
            endpoint=I(0)
            for i in family:
                if i==m: continue
                k,shift=pair[i,m]
                k *= weight[i]
                integral[m] += k*((left-shift)**(1-alpha)-(right-shift)**(1-alpha))/(alpha-1)
                endpoint += k/(right-shift)**alpha
            bound[m] = min(I('.694').b,(integral[m]+endpoint+tiny).b)
        mass = {i:bound[i] for i in family}
    tail = sum(pair[i,1][0]*iv.exp((i-1+I('.001'))*I('.694'))*right**(1-alpha)/(alpha-1) for i in family)
    return integral[1]+tail+tiny

def decimal_upper(v,digits=8):
    num,den=to_rational(v._mpi_[1]);scale=10**digits
    rounded=-((-num*scale)//den)
    return Decimal(rounded)/Decimal(scale)
if __name__ == '__main__':
    params = data(sys.argv[1])
    thresholds = (58,83,98,125,184,270)
    for offset in (0,1):
        for family,t in zip(PSET,thresholds,strict=True):
            L=t-offset
            s=run(family,L,params)
            if offset:
                assert s.a>iv.log(2)
            else:
                assert s.b<I('.69314')
            print(family,L,decimal_upper(s),'control' if offset else 'pass')
