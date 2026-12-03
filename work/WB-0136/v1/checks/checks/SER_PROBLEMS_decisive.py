"""Definition-level checks and negative controls for the frequency theorem."""
from fractions import Fraction
from itertools import product
from math import prod,log

def entropy(p):
    return -sum(x*log(x) for x in (p,1-p) if x)

def binary_or_law(p,r,v):
    # Enumerate the two extreme feasible 11 probabilities and the stationary
    # point. Compute the union bit by summing the three nonzero bit cells.
    target=1/(1+__import__('math').exp(-v))
    candidates=[max(0,p+r-1), min(p,r)]
    if candidates[0]<=p+r-target<=candidates[1]: candidates.append(p+r-target)
    outcomes=[]
    for both in candidates:
        cells=(1-p-r+both,r-both,p-both,both)
        union=sum(cells[1:])
        outcomes.append(entropy(union)+v*union)
    return max(outcomes)

def gain(pairs,v,alpha):
    independent=coupled=previous=0.
    for p,r,weight in pairs:
        coupled+=weight*binary_or_law(p,r,v)
        previous+=weight*(entropy(p)+v*p)
        for q,_,other in pairs:
            absent=(1-p)*(1-q)
            independent+=weight*other*(entropy(absent)+v*(1-absent))
    return (1-alpha)*independent+alpha*coupled-previous

def all_small_families():
    total=0
    for n in range(1,5):
        top=(1<<n)-1
        activity_sets=[[Fraction(base+i*790,10000) for i in range(n)] for base in (15893,15900)]
        weight_cases=[([prod(acts[i] for i in range(n) if a>>i&1) for a in range(top+1)],cap)
                      for acts,cap in zip(activity_sets,(25001,25007))]
        codes=[sum(3**i for i in range(n) if a>>i&1) for a in range(top+1)]
        for bitset in range(1<<top):
            family=[a for a in range(top) if bitset>>a&1]+[top]
            S=set(family)
            if any(a|b not in S for a in family for b in family): continue
            total+=1
            for weights,cap in weight_cases:
                Z=sum(weights[a] for a in family)
                assert any(sum(weights[a] for a in family if a>>i&1)*50000>cap*Z for i in range(n))
            c=top
            for a in family: c&=a
            classes={tuple(a>>i&1 for a in family) for i in range(n) if not (c>>i&1)}
            block=(c in S and len(family)==2**len(classes))
            support={codes[a] for a in family}
            reciprocal=support=={min(support)+max(support)-u for u in support}
            assert block==reciprocal
    return total

if __name__=='__main__':
    print('full-support labelled families tested:',all_small_families())
    F=[0,1,3,7]
    assert all(3-a.bit_count() in [b.bit_count() for b in F] for a in F)
    assert 7^1 not in F
    print('negative control: size polynomial of a chain passes reciprocity but relative complement fails')
    v=log(63/40); a=.4; fair=[(.5,.5,1)]; other=[(1,.5,1/3),(.5,1,1/3),(0,0,1/3)]
    assert gain(fair,v,a)<0 and gain(other,v,a)<0
    assert 103**8<2**17*3**11*5**7*7 and 3**23*7**13<2**43*5**13
    assert abs(gain(fair,log(27/16),0))<1e-14
    assert gain(fair,log(159/100),0)<0<gain(fair,log(159/100),99/250)
    print('independent endpoint, two coupled witnesses and subthreshold false control passed')
    n=512
    error=Fraction(9,4*(n*n-8))
    for i in range(1,n//2):
        node_right=Fraction(2*(i+1)**2,n*n)
        chord=Fraction((2*i+1)**2,4*i*i*n*n)/(1-node_right)
        assert chord<=error
    assert 0<error<Fraction(1,100000)<Fraction(1,50000)
    assert (1-Fraction(991,2500))*Fraction(1853,4000)*Fraction(49,50)-Fraction(991,7500)>Fraction(1,10)
    x=Fraction(59,259)
    assert 2*sum(x**(2*j+1)/(2*j+1) for j in range(4))-Fraction(1,50000)>Fraction(4637,10000)
    print('all chord bounds, both positive margins, small-presence estimate and original activity comparison passed')
