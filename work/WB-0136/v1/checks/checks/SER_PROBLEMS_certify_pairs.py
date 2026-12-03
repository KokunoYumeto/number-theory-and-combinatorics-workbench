"""Adapted exact pair-family producer for activity159/100.

Adapted after reading the independent activity8/5 proof and producer;
this variant is not an independent derivation of that reduction.

No floating-point arithmetic is used in any certification decision. Intervals
have denominator 2**80. Logarithms use a positive atanh series with a proved
geometric remainder. The proof and the rounding rule appear in the accompanying article.
"""
import sys, json, time, hashlib
from functools import lru_cache
from pathlib import Path

BITS=80
Q=1<<BITS
NLOG=32
ROOT = Path.cwd()

def ceildiv(a,b):
    assert b>0
    return -((-a)//b)

class I:
    __slots__=('lo','hi')
    def __init__(self,lo,hi=None):
        self.lo=int(lo);self.hi=int(lo if hi is None else hi)
        assert self.lo<=self.hi
    @staticmethod
    def rat(n,d=1):
        return I((n*Q)//d,ceildiv(n*Q,d))
    def __add__(self,o):
        if not isinstance(o,I):o=I.rat(o)
        return I(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+-o if isinstance(o,I) else self+-I.rat(o)
    def __rsub__(self,o):return I.rat(o)+-self
    def __mul__(self,o):
        if not isinstance(o,I):o=I.rat(o)
        vals=[self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi]
        return I(min(vals)//Q,ceildiv(max(vals),Q))
    __rmul__=__mul__
    def __truediv__(self,o):
        if not isinstance(o,I):o=I.rat(o)
        assert o.lo>0
        vals=[(self.lo*Q,o.lo),(self.lo*Q,o.hi),(self.hi*Q,o.lo),(self.hi*Q,o.hi)]
        return I(min(n//d for n,d in vals),max(ceildiv(n,d) for n,d in vals))
    def intersect(self,lo,hi):
        return I(max(self.lo,lo),min(self.hi,hi))

def atanh_series(un,ud):
    """Return log((1+u)/(1-u)), 0<=u<=1/3, with exact enclosure."""
    assert 0<=3*un<=ud
    u=I.rat(un,ud);uu=u*u;power=u;total=I(0)
    for k in range(NLOG):
        total=total+power*I.rat(2,2*k+1)
        power=power*uu
    # 2*u**(2N+1)/((2N+1)*(1-u*u)) <= (9/4)*3**(-2N-1)/(2N+1)
    rem=ceildiv(9*Q,4*(2*NLOG+1)*3**(2*NLOG+1))
    return I(total.lo,total.hi+rem)

LN2=atanh_series(1,3)

@lru_cache(maxsize=1000000)
def logpoint(n):
    """Enclose log(n/Q), n>0."""
    assert n>0
    k=n.bit_length()-1-BITS
    if k>=0:
        vn=n;vd=Q<<k
    else:
        vn=n<<(-k);vd=Q
    assert vd<=vn<2*vd
    return atanh_series(vn-vd,vn+vd)+k*LN2

@lru_cache(maxsize=1000000)
def hpoint(n):
    assert 0<=n<=Q
    if n==0 or n==Q:return I(0)
    return -I(n)*logpoint(n)-I(Q-n)*logpoint(Q-n)

def h(x):
    x=x.intersect(0,Q)
    a=hpoint(x.lo);b=hpoint(x.hi)
    return I(min(a.lo,b.lo),LN2.hi if 2*x.lo<=Q<=2*x.hi else max(a.hi,b.hi))

# log(159/100), with atanh parameter59/259.
T=atanh_series(59,259)
ALPHA=I.rat(99,250);INDEP=I.rat(151,250)
TARGET=I.rat(159,259)
FMAX=atanh_series(59,459)+LN2 # log(259/100)=log2+log(259/200), atanh parameter59/459

def fpoint(n):return hpoint(n)+T*I(n)

def f(x):
    x=x.intersect(0,Q)
    a=fpoint(x.lo);b=fpoint(x.hi)
    contains=(259*x.lo<=159*Q<=259*x.hi)
    return I(min(a.lo,b.lo),FMAX.hi if contains else max(a.hi,b.hi))

def union(x,y):
    # Coordinatewise monotonicity gives a sharper enclosure than expression arithmetic.
    lo=x.lo+y.lo-ceildiv(x.lo*y.lo,Q)
    hi=x.hi+y.hi-(x.hi*y.hi)//Q
    return I(max(0,lo),min(Q,hi))

def diag_gain(x):
    if 259*x.lo>=159*Q:return I(0)
    # s=max(x,min(2x,159/259)); this map is monotone.
    slo=max(x.lo,min(2*x.lo,TARGET.lo))
    shi=max(x.hi,min(2*x.hi,TARGET.hi))
    v=f(I(slo,shi))-f(x)
    return I(max(0,v.lo),max(0,v.hi))

def bilinear_energy(x,y):
    vals=[]
    for a in [x.lo,x.hi]:
        for b in [y.lo,y.hi]:
            vals.append((a+b)*Q-2*a*b)
    return I(min(vals)//(2*Q),ceildiv(max(vals),2*Q))

def diag_coeff(x):
    return INDEP*(h(union(x,x))-h(x)+T*bilinear_energy(x,x))+ALPHA*diag_gain(x)

def coefficients(kind,x,y):
    hx,hy=h(x),h(y);dx,dy=diag_gain(x),diag_gain(y)
    c=INDEP*(h(union(x,x))-hx+T*bilinear_energy(x,x))+ALPHA*dx
    if kind=='D':
        e=INDEP*(h(union(y,y))-hy+T*bilinear_energy(y,y))+ALPHA*dy
        d=INDEP*(h(union(x,y))-(hx+hy)/2+T*bilinear_energy(x,y))+ALPHA*(dx+dy)/2
    else:
        # Pair law R is the symmetrization of (y,1).
        cr=(T-f(y))/2
        mr=(1+y)/2
        er=bilinear_energy(mr,mr)
        e=INDEP*(h(union(y,y))/4-hy/2+T*er)+ALPHA*cr
        cross=bilinear_energy(x,mr)
        d=INDEP*(h(union(x,y))/2-hx/2-hy/4+T*cross)+ALPHA*(dx+cr)/2
    return c,d,e

def weight_range(kind,x,y):
    if kind=='D':
        top=y;den=y-x
    else:
        top=(1+y)/2;den=top-x
    if den.lo<=0:return I(0,Q)
    lower=(top-I.rat(1,2))/den
    upper=(top-I.rat(2,5))/den
    return I(max(0,lower.lo),min(Q,upper.hi))

def quadratic_lower(c,d,e,w):
    """Exact min of lower Bernstein polynomial over a rational interval.

    Return lower bound in units Q. c,d,e are integer lower endpoints.
    """
    a=c-2*d+e;b=2*(d-e)
    def eval_num(z):return a*z*z+b*z*Q+e*Q*Q
    lo=min(eval_num(w.lo),eval_num(w.hi))//(Q*Q)
    if a>0 and 2*a*w.lo < -b*Q < 2*a*w.hi:
        # Vertex is e-b*b/(4*a), measured in units Q.
        lo=min(lo,(4*a*e-b*b)//(4*a))
    return lo

def lower_bound(kind,x,y):
    c,d,e=coefficients(kind,x,y)
    # Positivity of all Bernstein coefficients avoids singular weight ratios.
    elementary=min(c.lo,d.lo,e.lo)
    if elementary>0:return elementary
    w=weight_range(kind,x,y)
    return quadratic_lower(c.lo,d.lo,e.lo,w)

def rectangle(kind,ix,iy,depth):
    # A common dyadic split grid on each rectangular root domain.
    scale=1<<depth
    xlo=Q*ix//(2*scale);xhi=Q*(ix+1)//(2*scale)
    if kind=='D':
        # y in [2/5,1], denominator 5 requires outward conversion.
        ylo=(Q*(2*scale+3*iy))//(5*scale)
        yhi=ceildiv(Q*(2*scale+3*(iy+1)),5*scale)
    else:
        ylo=Q*iy//scale;yhi=Q*(iy+1)//scale
    return I(xlo,xhi),I(ylo,yhi)

def run(kind,maxdepth=20,threshold=ceildiv(Q,100000)):
    start=time.time();stack=[(0,0,0)];counts={};worst=None;done=0;seen=0
    target=ROOT/('tilt159_pair_'+kind+'.jsonl')
    pending=ROOT/('tilt159_pair_'+kind+'_unfinished.json')
    digest=hashlib.sha256()
    with target.open('w') as out:
        while stack:
            ix,iy,depth=stack.pop();seen+=1
            x,y=rectangle(kind,ix,iy,depth)
            if kind=='D' and x.lo>y.hi:
                bound=None
            else:
                bound=lower_bound(kind,x,y)
            if bound is None or bound>threshold:
                rec=[ix,iy,depth,bound]
                line=json.dumps(rec,separators=(',',':'))+'\n'
                out.write(line);digest.update(line.encode());done+=1
                counts[depth]=counts.get(depth,0)+1
                if bound is not None:worst=bound if worst is None else min(worst,bound)
            else:
                if depth>=maxdepth:
                    state={'kind':kind,'box':[ix,iy,depth],'bound':bound,'seen':seen,'done':done,'stack':stack}
                    pending.write_text(json.dumps(state))
                    print(json.dumps({'FAILED':state['box'],'bound':bound,'seen':seen,'done':done}),flush=True)
                    return False
                for a,b in [(0,0),(0,1),(1,0),(1,1)]:
                    stack.append((2*ix+a,2*iy+b,depth+1))
            if seen%50000==0:
                print(json.dumps({'kind':kind,'seen':seen,'leaves':done,'pending':len(stack),'seconds':round(time.time()-start,1)}),flush=True)
    summary={'kind':kind,'bits':BITS,'log_terms':NLOG,'seen':seen,'leaves':done,'depth_counts':counts,'lower_bound_units':worst,'threshold_units':threshold,'denominator':Q,'sha256':digest.hexdigest(),'seconds':time.time()-start}
    (ROOT/('tilt159_pair_'+kind+'_summary.json')).write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)
    if pending.exists():pending.unlink()
    return True

if __name__=='__main__':
    for kind in sys.argv[1:] or ['D','O']:
        assert kind in ['D','O']
        if not run(kind):sys.exit(1)
