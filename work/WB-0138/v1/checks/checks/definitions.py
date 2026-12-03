"""Finite controls from residue classes, divisor sums and squarefree integers."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod, gcd
from sympy import primerange, factorint


def main():
    primes=list(primerange(2,300)); roots=0
    for l in [3,5,7,11,13]:
        for r in primes:
            zeroes={x for x in range(r) if sum(pow(x,i,r) for i in range(l))%r==0}
            if r==l: assert zeroes=={1}
            else:
                orders={x for x in range(2,r) if pow(x,l,r)==1}
                assert orders==zeroes and len(zeroes)==(l-1 if r%l==1 else 0)
            roots+=1
    # At seven it is the order-three residues, not all nontrivial residues.
    assert [x for x in range(7) if (x*x+x+1)%7==0]==[2,4]
    assert (3*3+3+1)%7!=0
    # Toy large-sieve instance with a small announced least-prime threshold.
    B,l,y,q=15,3,17,31
    trials=0
    for w in [5,8,13,19,29,37,43]:
        residues={}
        for p in primerange(2,w):
            A={0}
            if p==l:A.add(1)
            if p<y or (p%B==1 and p!=q):
                A.update(x for x in range(2,p) if (x*x+x+1)%p==0)
            residues[p]=A
        G=Q(0)
        for n in range(1,w+1):
            fac=factorint(n)
            if all(e==1 and p in residues for p,e in fac.items()): G+=prod(Q(len(residues[p]),p-len(residues[p])) for p in fac)
        for t in (25,100,1000,5000):
            eligible=sum(all(n%p not in bad for p,bad in residues.items()) for n in range(1,t+1))
            assert eligible*G<=t+w*w;trials+=1
    P=(3,5,7);W=sum(prod(j-1 for j in P if j!=l) for l in P)
    assert W==44 and W==prod(j-1 for j in P)*sum(Q(1,l-1) for l in P)
    # Refutes a global upper bound S_3(x)-log(x)/2 <= -0.694968 (take x=2).
    assert not [p for p in primerange(2,3) if p%3==1]
    # The right hand side matters to the algebraic obstruction. [y]_2 is
    # critical at -1/2 and its value is 3/4, while span exactly 2 is smooth.
    y=Q(-1,2);assert 1+2*y==0 and 1+y+y*y==Q(3,4) and 1+y+y*y!=2
    print(f'{roots} complete residue tests; {trials} exact interval sieve tests; W(3,5,7)={W}; three false extensions rejected.')

if __name__=='__main__':main()
