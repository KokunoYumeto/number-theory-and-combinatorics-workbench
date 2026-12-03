"""Exact-disc Rouché proof for the critical values of the geometric sums. CC0."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb, isqrt
from sympy import Poly, Symbol, nroots, re, im


def add(z,w): return (z[0]+w[0],z[1]+w[1])
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def norm1(z): return abs(z[0])+abs(z[1])
def val(cf,z):
    w=(0,0)
    for a in reversed(cf): w=add(mul(w,z),(a,0))
    return w


def main():
    x=Symbol('x'); radius=F(1,10**31); Q=10**30; values=[]; previous=[]
    for a in [2,4,5,6,8,9,10,12]:
        deriv=list(range(1,a+1)); poly=Poly(sum(b*x**j for j,b in enumerate(deriv)),x)
        centers=[]
        for candidate in nroots(poly,n=43,maxsteps=500):
            center=tuple(F(str(v)) for v in (re(candidate),im(candidate)))
            coeff=[val([comb(j,k)*deriv[j] for j in range(k,a)],center) for k in range(a)]
            assert max(map(abs,coeff[1]))*radius>norm1(coeff[0])+sum(norm1(coeff[k])*radius**k for k in range(2,a))
            assert all(max(abs(center[j]-old[j]) for j in (0,1))>2*radius for old in centers)
            centers.append(center)
            w=val([1]*(a+1),center); b=norm1(center)+radius
            error=radius*sum(j*b**(j-1) for j in range(1,a+1))+F(2,Q)
            assert error<F(1,10**26)
            z=(round(w[0]*Q),round(w[1]*Q)); assert norm1(z)<4*Q
            values.append((a,z))
        assert len(centers)==a-1
    assert len(values)==48
    best=None; count=0
    for k in range(1,5):
        den=Q**k
        for rows in combinations_with_replacement(values,k):
            w=(1,0)
            for _,z in rows: w=mul(w,z)
            square=(w[0]-2*den)**2+w[1]**2
            if best is None or square*best[1]**2<best[0]*den**2: best=(square,den,[a for a,_ in rows]);
            count+=1
    assert count==270724
    # Each length-k product moves by at most k * 5**(k-1) * 10**-26.
    err=F(500,10**26); q,d,pattern=best
    lo_text='0.00918989199914793968'; hi_text='0.00918989199914793969'
    lo=F(lo_text); hi=F(hi_text)
    assert (lo+err)**2<F(q,d*d)<(hi-err)**2 and pattern==[6,12,12]
    # Prove uniqueness of the exponent pattern, allowing conjugate minimizers.
    for k in range(1,5):
        den=Q**k
        for rows in combinations_with_replacement(values,k):
            if [a for a,_ in rows]==pattern: continue
            w=(1,0)
            for _,z in rows: w=mul(w,z)
            assert (w[0]-2*den)**2+w[1]**2>((hi+err)*den)**2
    print(f'{len(values)} disjoint root discs by degree; {count} products; minimum in ({lo_text}, {hi_text}); exponents {pattern}.')

if __name__=='__main__': main()
