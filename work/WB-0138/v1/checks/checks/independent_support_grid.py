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
deficit_bounds = {3:3236, 5:3472, 7:4239, 11:4051, 13:4935}
integral_bounds = {3:64495, 5:39535, 7:26334, 11:30763, 13:22920}
B_units, I_units = {}, {}
for ell in (3,5,7,11,13):
    g = array('Q',[0])*(X+1)
    g[1] = D
    A, worst, G, integral, theta_high = 0,0,0,0,0
    for n in range(1,X+1):
        if n>1:
            p = spf[n]
            j = n//p
            rho = 1 + (p==ell) + (ell-1)*(p%ell==1)
            if j%p: g[n] = rho*g[j]//(p-rho)
            if n==p:
                lo,hi = log_bounds(p)
                A += rho*lo//p
                theta_high += rho*hi
        worst = max(worst,199*log_bounds(n+1)[1]-100*A)
        G += g[n]
        if n<X:
            v = 2*n+1
            integral += 2*G//v + 2*G//(3*v**3)
    print(ell, 'deficit upper', F(worst,100*D), 'integral lower', F(integral,D))

    tail_deficit = 199*log_bounds(X)[1]-100*A+100*((theta_high+X-1)//X)-199*D
    print('tail bound',F(tail_deficit,100*D))
    full_deficit = max(worst,tail_deficit)
    B_units[ell] = (full_deficit*100000+100*D-1)//(100*D)
    I_units[ell] = (integral*100000)//D
    assert 1000*worst < 100*D*deficit_bounds[ell]
    assert 100*integral > D*integral_bounds[ell]
from decimal import Decimal, getcontext
getcontext().prec = 45
class IV:
    def __init__(self, low, high=None):
        if isinstance(low, IV):
            self.lo, self.hi = low.lo, low.hi
        else:
            self.lo = Decimal(str(low))
            self.hi = self.lo if high is None else Decimal(str(high))
    def __add__(self, other):
        o = IV(other)
        return IV((self.lo+o.lo).next_minus(), (self.hi+o.hi).next_plus())
    __radd__ = __add__
    def __neg__(self): return IV(-self.hi,-self.lo)
    def __sub__(self, other): return self+(-IV(other))
    def __rsub__(self, other): return IV(other)+(-self)
    def __mul__(self, other):
        o = IV(other)
        a = [i*j for i in (self.lo,self.hi) for j in (o.lo,o.hi)]
        return IV(min(a).next_minus(), max(a).next_plus())
    __rmul__ = __mul__
    def __truediv__(self, other):
        o = IV(other)
        assert o.lo>0
        return self*IV((1/o.hi).next_minus(),(1/o.lo).next_plus())
    def __rtruediv__(self,other): return IV(other)/self
    def exp(self): return IV(self.lo.exp().next_minus(),self.hi.exp().next_plus())
    def log(self):
        assert self.lo>0
        return IV(self.lo.ln().next_minus(),self.hi.ln().next_plus())
    def __pow__(self, other): return (self.log()*other).exp()


# This independent 40-stage recurrence uses upper endpoints from shorter sieves.
# For a count cut at y there is a P(y)/y boundary term in addition to the
# integral to y; the term is excluded in final integrals to infinity.
from decimal import ROUND_CEILING
alpha = IV('1.99')
B = {j: IV(B_units[j])/100000 for j in B_units}
I0 = {j:IV(I_units[j])/100000 for j in I_units}
k0 = {j:(IV('1.00001')+(-2*B[j]).exp())*IV(2)**alpha*
       (B[j]+IV(X).log())**(1+alpha)/((1+alpha)*I0[j]) for j in B}
print('ceil B x 100000', B_units, 'floor I x 100000', I_units)
def verify_six(P, L):
    tiny = IV('1e-9')
    L = IV(L)
    pairs = [(j,m) for j in P for m in (1,)+P if j!=m]
    cumulative = dict.fromkeys(pairs,IV(0))
    hazards = dict.fromkeys(P,IV(0))
    def rate(j,m):
        if m==1: return k0[j]
        rho = 1+(j-1)*(m%j==1)
        return k0[j]/(m-rho)
    for stage in range(1,41):
        t = L*2**stage
        old = t/2
        points = {}
        for j,m in pairs:
            loss = (IV(j-1)+IV('.001'))*(hazards[j]+tiny)
            factor = IV(1) if stage==1 else loss.exp()
            scale = rate(j,m)*factor
            lower,upper = old-IV(m).log(),t-IV(m).log()
            increment = scale/(alpha-1)*(1/lower**(alpha-1)-1/upper**(alpha-1))
            cumulative[j,m] += increment
            points[j,m] = cumulative[j,m]+scale/upper**alpha+tiny
        hazards = {m:IV(min(Decimal('.694'),sum(points[j,m] for j in P if j!=m).hi))
                   for m in P}
    result = IV(0)
    for j in P:
        loss = ((j-1+IV('.001'))*(IV('.694')+tiny)).exp()
        result += cumulative[j,1]+rate(j,1)*loss/((alpha-1)*t**(alpha-1))+tiny
    return result.hi
for primes, target in [((3,5),58),((3,7),84),((5,7),99),((3,5,7),126),
                       ((3,5,7,11),186),((3,5,7,11,13),273)]:
    L = target
    while True:
        bound = verify_six(primes,L)
        print(primes, L, 'combined upper (outward)',
              (bound*1000000).to_integral_value(rounding=ROUND_CEILING)/1000000,
              'certifies' if bound<Decimal('.69314') else 'threshold not certified')
        if L==target: assert bound<Decimal('.69314')
        if bound>=Decimal('.69314'): break
        L -= 1
