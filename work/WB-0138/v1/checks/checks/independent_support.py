from fractions import Fraction as F
from math import isqrt
from array import array

D, M, X = 10**10, 1024, 10**6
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
for ell in (3,5):
    g = array('Q',[0])*(X+1)
    g[1] = D
    A, worst, G, integral = 0,0,0,0
    for n in range(1,X+1):
        if n>1:
            p = spf[n]
            j = n//p
            rho = 1 + (p==ell) + (ell-1)*(p%ell==1)
            if j%p: g[n] = rho*g[j]//(p-rho)
            if n==p: A += rho*log_bounds(p)[0]//p
        worst = max(worst,199*log_bounds(n+1)[1]-100*A)
        G += g[n]
        if n<X: integral += G//(n+1)
    print(ell, 'deficit upper', F(worst,100*D), 'integral lower', F(integral,D))
    assert worst < (324 if ell==3 else 348)*D
    assert 10*integral > (5040 if ell==3 else 3098)*D

# Directed interval arithmetic, with correctly rounded Decimal.exp and .ln.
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

alpha = IV('1.99')
B = {3: IV('3.27'), 5: IV('3.51')}
I0 = {3: IV(504), 5: IV('309.8')}
K = {i: (IV('1.00001')+(-2*B[i]).exp())*IV(2)**alpha
        *(B[i]+IV(X).log())**(1+alpha)/((1+alpha)*I0[i]) for i in (3,5)}
assert K[3].hi<Decimal('12.80') and K[5].hi<Decimal('21.70')
def check_case(L):
    L = IV(L)
    tiny = IV('0.00000001')
    data = {}
    for i,m in [(5,3),(3,5),(3,1),(5,1)]:
        k = K[i]/max(1,m-1)
        d = L-IV(m).log()
        a = k/((alpha-1)*d**(alpha-1))
        f2 = (d/(2*L-IV(m).log()))**(alpha-1)
        f4 = (d/(4*L-IV(m).log()))**(alpha-1)
        early = a*(1-f2)+k/(2*L-IV(m).log())**alpha+tiny
        data[i,m] = a, f2, f4, early
    def upper(i,m,early,full):
        a,f2,f4,_ = data[i,m]
        coeff = i-1+IV('.001')
        return (a*(1+(f2-f4)*((coeff*(early+tiny)).exp()-1)
                   +f4*((coeff*(full+tiny)).exp()-1))+tiny)
    ea, eb = data[5,3][3], data[3,5][3]
    a=b=IV('.694')
    for _ in range(20):
        na,nb = upper(5,3,eb,b),upper(3,5,ea,a)
        a,b=IV(min(a.hi,na.hi)),IV(min(b.hi,nb.hi))
    result = upper(3,1,ea,a)+upper(5,1,eb,b)
    return result.hi
for L in (124,100,80,70,64,61,60,59):
    print('log Y',L,'combined upper (outward)',
          (check_case(L)*1000000).to_integral_value(rounding='ROUND_CEILING')/1000000)
assert check_case(60)<Decimal('.6900')
