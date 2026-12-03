"""Definition test for the dyadic tail-count mechanism in the signed weak bound."""
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod

def prime_list(bound):
    return [n for n in range(2,bound+1) if all(n%d for d in range(2,isqrt(n)+1))]

def tail(primes, R, L):
    terms = [Fraction(L,p) for p in primes if p>=R*L]
    total=sum(terms,Fraction())
    diagonal=sum((v*v for v in terms),Fraction())
    ordered=sum((2*a*b for a,b in combinations(terms,2)),Fraction())
    assert ordered==total*total-diagonal
    assert ordered>=total*(total-Fraction(1,R))
    return total,ordered

def main():
    primes=prime_list(300); checks=0
    for R in (32,64):
        for L in (1,2,4):
            eligible=[p for p in primes if p>=R*L]
            total,ordered=tail(eligible,R,L)
            if total>=Fraction(1,8):
                assert ordered>=Fraction(3,256)
                checks+=1
            if eligible:
                small,diag=tail(eligible[:1],R,L)
                assert small>0 and diag==0
    # A one-prime tail can defeat the distinct-pair test without the large-gap hypothesis.
    assert tail([5],4,1)==(Fraction(1,5),0)
    print("dyadic tail cases above 1/8:",checks)
    print("known failure without the large-gap hypothesis: one prime 5, reciprocal 1/5, ordered-pair mass zero")
if __name__=="__main__":
    main()
