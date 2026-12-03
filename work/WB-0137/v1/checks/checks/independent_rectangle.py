"""Independent check of the final rational reconstruction using g/G itself.
Usage: python independent_rectangle.py prime REFERENCE_CUTOFF CUTOFF DISTANCE OMISSIONS
       python independent_rectangle.py size  REFERENCE_CUTOFF DECIMAL_EXPONENT OMISSIONS
The graph bounds on distance and omissions are inputs to this checker.
"""
from math import prod
from sys import argv


def greedy_reference(cut):
    # Trial divisors of p-1 are found with a smallest-prime-factor table.
    factor = list(range(cut))
    for p in range(2,cut):
        if factor[p]==p and p*p<cut:
            for n in range(p*p,cut,p):
                if factor[n]==n: factor[n]=p
    chosen={5,7,13}
    for p in range(17,cut):
        if factor[p]!=p: continue
        k=p-1
        while k>1 and factor[k] not in chosen:
            k//=factor[k]
        if k==1: chosen.add(p)
    return sorted(chosen)


def legendre_check(g, modulus, x_limit, y_limit):
    # If |g*x-k*modulus|<=Y with x<=X and 2XY<M,
    # the reduced k/x must be a convergent to g/M.
    assert 2*x_limit*y_limit < modulus
    num,den = g,modulus
    a0,a1,b0,b1 = 0,1,1,0
    count=0
    closest=modulus
    while den:
        q,r = divmod(num,den)
        a,b=q*a1+a0,q*b1+b0
        if b>x_limit: break
        # For convergent k/x, the absolute remainder equals den or r
        # via the signed Euclidean invariant (r for this convergent).
        closest=min(closest,r)
        if r<=y_limit:
            return False, count+1, r.bit_length()
        count+=1
        num,den=den,r
        a0,a1,b0,b1=a1,a,b1,b
    return True,count,closest.bit_length()


def run(args):
    mode=args[0]
    if mode=='control':
        assert not legendre_check(13,101,8,4)[0]  # 13*8-101=3
        assert legendre_check(13,101,7,4)[0]
        print('controls passed')
        return
    cutoff,target=map(int,args[1:3])
    primes=greedy_reference(cutoff)
    G=prod(primes)
    g=sum(G//p for p in primes)%G
    tail=[p for p in primes if p>13]
    removals=int(args[-1])
    ymax=prod(sorted(tail,reverse=True)[:removals])**2
    xmax=target**int(args[3]) if mode=='prime' else 10**target*ymax//G
    print('G-primes',len(primes),'G/X/Y bits',G.bit_length(),xmax.bit_length(),ymax.bit_length())
    result,count,bits=legendre_check(g,G,xmax,ymax)
    print('convergents tested',count,'smallest absolute residual bits',bits,'excluded',result)
    assert result


if __name__=='__main__': run(argv[1:])
