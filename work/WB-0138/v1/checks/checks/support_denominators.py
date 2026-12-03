"""Certified finite divisor sums for all five colors. CC0."""
from fractions import Fraction as F
from math import isqrt
from array import array

D, M, X = 10**10, 1024, 4*10**6
def loggrid(j):
    r = F(j, 2*M+j)
    z = sum(2*r**a/a for a in range(1,24,2))
    return int(D*z)
grid = [loggrid(j) for j in range(M+1)]
def log_bounds(n):
    k = n.bit_length()-1
    j = ((n-(1<<k))*M) >> k
    return (k*grid[M] + grid[j],
            k*(grid[M]+2) + grid[j+1]+2)

spf = array('I', range(X+1))
for p in range(2,isqrt(X)+1):
    if spf[p] == p:
        for n in range(p*p,X+1,p):
            if spf[n] == n: spf[n]=p
for ell in (3,5,7,11,13):
    g = array('Q',[0])*(X+1)
    g[1] = D
    A, worst, G, integral, theta_upper = 0,0,0,0,0
    for n in range(1,X+1):
        if n>1:
            p = spf[n]
            j = n//p
            rho = 1 + (p==ell) + (ell-1)*(p%ell==1)
            if j%p: g[n] = rho*g[j]//(p-rho)
            if n==p:
                low, high = log_bounds(p)
                A += rho*low//p
                theta_upper += rho*high
        worst = max(worst,199*log_bounds(n+1)[1]-100*A)
        G += g[n]
        if n<X:
            odd = 2*n+1
            integral += (2*G)//odd + (2*G)//(3*odd**3)
    # The possible post-X deficit is bounded by partial summation from X.
    endpoint = 199*log_bounds(X)[1] - 100*A + 100*((theta_upper+X-1)//X) - 199*D
    deficit = max(worst, endpoint)
    b_units = (100000*deficit + 100*D-1)//(100*D)
    integral_units = 100000*integral//D
    print(ell,b_units,integral_units,flush=True)
