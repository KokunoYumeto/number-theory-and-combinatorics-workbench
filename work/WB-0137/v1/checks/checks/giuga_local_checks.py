"""Controls for Giuga's congruence, the Bernoulli local tower, and progression moduli."""
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, lcm, prod
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from giuga_bounds import primes_below


def order_at(q,p):
    if not q:
        return float('inf')
    a,b=q.numerator,q.denominator
    t=0
    while a%p==0:
        a//=p
        t+=1
    while b%p==0:
        b//=p
        t-=1
    return t


def main():
    ps=primes_below(700)
    inequalities=0
    for n in range(2,601):
        divisors=[p for p in ps if n%p==0]
        power=(1+sum(pow(a,n-1,n) for a in range(1,n)))%n==0
        local=all((n-p)%(p*p*(p-1))==0 for p in divisors)
        assert power==local
        if local:
            assert n in ps
        inequalities+=1
    bern=[Fraction(1)]
    for j in range(1,61):
        bern.append(-sum(comb(j+1,i)*v for i,v in enumerate(bern))/(j+1))
    towers=0
    for p in [3,5,7,11,13]:
        for a in [1,2,3]:
            for j in range(2,61,2):
                observed=Fraction(sum(x**j for x in range(p**a) if x%p),p**(a-1))
                target=p*(1-p**(j-1))*bern[j]
                assert observed.denominator==1
                assert order_at(observed-target,p)>=2*a-(p==3)
                towers+=1
    assert order_at(5*bern[4]+1,5)==1
    for p in [5,7]:
        assert (19705-p)%(p*p*(p-1))==0
    assert (19705-563)%(563**2*562)!=0
    # Canonical residue class for d: nonvacuous check on its first two representatives.
    periods=0
    for k in [1,2,3]:
        for support in combinations([3,5,7,11,13,17,19],k):
            d=prod(support)
            lam=lcm(*(p-1 for p in support))
            if gcd(lam,d)>1:continue
            modulus=d*d*lam
            residue=(sum(p*(modulus//(p*p))*pow(modulus//(p*p),-1,p*p)
                         for p in support)+(modulus//lam)*pow(modulus//lam,-1,lam))%modulus
            for n in (residue,residue+modulus):
                assert all((n-p)%(p*p*(p-1))==0 for p in support)
                assert not all((n+1-p)%(p*p*(p-1))==0 for p in support)
            periods+=1
    # The two endpoints of the competing log certificate coincide; log10(2)
    # is irrational, so a finite singleton Decimal interval cannot contain it.
    with localcontext() as c:
        c.prec=50
        c.rounding=ROUND_FLOOR
        lo=Decimal(2).log10()
        c.rounding=ROUND_CEILING
        hi=Decimal(2).log10()
        assert lo==hi
    print(f'power-sum comparisons: {inequalities}; composite hits: 0')
    print(f'Bernoulli tower comparisons: {towers}; all passed')
    print(f'CRT moduli with two accepted representatives and an offset rejected: {periods}')
    print('19705: exactly the prime 563 fails; n=5: the next Bernoulli digit fails')
    print('Decimal.log10(2) agrees at both directed settings: singleton enclosure rejected')


if __name__=='__main__':
    main()
