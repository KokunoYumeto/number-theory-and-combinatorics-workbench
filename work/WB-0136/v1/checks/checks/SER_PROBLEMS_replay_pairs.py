"""Recompute every pair-law inequality with 60 logarithm terms and verify a complete quadtree."""
from functools import lru_cache
from fractions import Fraction
from pathlib import Path

BITS=80
Q=1<<BITS
ZERO=(0,0)
ONE=(Q,Q)
def rat(a,b=1): return (a*Q//b,-(-a*Q//b))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[1],-a[0])
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[x*y for x in a for y in b]
    return (min(p)//Q,-(-max(p)//Q))
def div(a,b): return (a[0]//b,-(-a[1]//b))
def scale(a,b): return mul(a,rat(b))
def min_i(a,b): return (min(a[0],b[0]),min(a[1],b[1]))
def max_i(a,b): return (max(a[0],b[0]),max(a[1],b[1]))
def point(a): return (a,a)

def log_unit(n):
    assert Q <= n <= 2*Q
    z=((n-Q)*Q//(n+Q),-(-(n-Q)*Q//(n+Q)))
    z2=mul(z,z); power=z; result=ZERO
    for j in range(60):
        result=add(result,div(power,2*j+1))
        power=mul(power,z2)
    result=scale(result,2)
    return result[0],result[1]+1

assert 3**121 > Q
LN2=log_unit(2*Q)
@lru_cache(None)
def log_point(n):
    assert n>0
    exponent=0
    while n<Q:
        n*=2;exponent-=1
    assert n<=2*Q
    return add(log_unit(n),scale(LN2,exponent))
def log_i(a): return (log_point(a[0])[0],log_point(a[1])[1])

@lru_cache(None)
def u_point(n):
    assert 0<=n<=Q
    return ZERO if n in (0,Q) else neg(mul(point(n),log_point(n)))
@lru_cache(None)
def h_point(n):return add(u_point(n),u_point(Q-n))
def h_i(a):
    lo,hi=a;p,q=h_point(lo),h_point(hi)
    return min(p[0],q[0]),LN2[1] if lo<=Q//2<=hi else max(p[1],q[1])
from SER_PROBLEMS_cover import decode
import json
import hashlib
import sys

THETA=rat(151,250);ALPHA=rat(99,250)
L=log_i(rat(159,100));BETA=rat(159,259)
FMAX=add(LN2,log_i(rat(259,200)))
THRESHOLD=-(-Q//100000)

def quotient(a,b):
    assert b[0]>0
    terms=[(x*Q,y) for x in a for y in b]
    return min(n//d for n,d in terms),max(-(-n//d) for n,d in terms)
def fpoint(n):return add(h_point(n),mul(L,point(n)))
def f(x):
    a,b=fpoint(x[0]),fpoint(x[1]);hi=max(a[1],b[1])
    if 259*x[0]<=159*Q<=259*x[1]:hi=max(hi,FMAX[1])
    return min(a[0],b[0]),hi
def union_i(x,y):
    return (max(0,x[0]+y[0]-(-(-x[0]*y[0]//Q))),
            min(Q,x[1]+y[1]-(x[1]*y[1]//Q)))
def energy(x,y):
    nums=[(a+b)*Q-2*a*b for a in x for b in y]
    return min(nums)//(2*Q),-(-max(nums)//(2*Q))
def diagonal_gain(x):
    if 259*x[0]>=159*Q:return ZERO
    s=max_i(x,min_i(scale(x,2),BETA))
    gain=sub(f(s),f(x))
    return max(0,gain[0]),max(0,gain[1])
def coefficients(kind,x,y):
    hx,hy=h_i(x),h_i(y);dx,dy=diagonal_gain(x),diagonal_gain(y)
    c=add(mul(THETA,add(sub(h_i(union_i(x,x)),hx),mul(L,energy(x,x)))),mul(ALPHA,dx))
    if kind=='D':
        e=add(mul(THETA,add(sub(h_i(union_i(y,y)),hy),mul(L,energy(y,y)))),mul(ALPHA,dy))
        d=add(mul(THETA,add(sub(h_i(union_i(x,y)),div(add(hx,hy),2)),mul(L,energy(x,y)))),mul(ALPHA,div(add(dx,dy),2)))
    else:
        r=div(add(ONE,y),2);cr=div(sub(L,f(y)),2)
        e=add(mul(THETA,add(sub(div(h_i(union_i(y,y)),4),div(hy,2)),mul(L,energy(r,r)))),mul(ALPHA,cr))
        d=add(mul(THETA,add(sub(sub(div(h_i(union_i(x,y)),2),div(hx,2)),div(hy,4)),mul(L,energy(x,r)))),mul(ALPHA,div(add(dx,cr),2)))
    return c[0],d[0],e[0]
def weights(kind,x,y):
    top=y if kind=='D' else div(add(ONE,y),2)
    den=sub(top,x)
    if den[0]<=0:return (0,Q)
    low=quotient(sub(top,rat(1,2)),den)
    high=quotient(sub(top,rat(2,5)),den)
    out=max(0,low[0]),min(Q,high[1])
    assert out[0]<=out[1]
    return out
def quadratic(c,d,e,w):
    a=c-2*d+e;b=2*(d-e)
    low=min(a*z*z+b*z*Q+e*Q*Q for z in w)//(Q*Q)
    if a>0 and 2*a*w[0]<-b*Q<2*a*w[1]:low=min(low,(4*a*e-b*b)//(4*a))
    return low
def rectangle(kind,i,j,depth):
    s=1<<depth;x=(Q*i//(2*s),Q*(i+1)//(2*s))
    y=((Q*(2*s+3*j)//(5*s)),-(-Q*(2*s+3*(j+1))//(5*s))) if kind=='D' else (Q*j//s,Q*(j+1)//s)
    return x,y
def check_cover(leaves):
    active=set(leaves)
    assert len(active)==len(leaves)
    for depth,i,j in leaves:
        assert depth>=0 and 0<=i<(1<<depth) and 0<=j<(1<<depth)
        for d in range(depth):assert (d,i>>(depth-d),j>>(depth-d)) not in active,('overlap',depth,i,j,d)
    for depth in range(max(d for d,i,j in active),0,-1):
        parents={(depth-1,i//2,j//2) for d,i,j in active if d==depth}
        for parent in parents:
            d,i,j=parent;children={(depth,2*i+a,2*j+b) for a in range(2) for b in range(2)}
            assert children<=active,('coverage hole',parent)
            active.difference_update(children);assert parent not in active;active.add(parent)
    assert active=={(0,0,0)}
def verify(kind,directory):
    path=directory/f'SER_PROBLEMS_cover_{kind}.bin';data=path.read_bytes()
    records=decode(data)
    leaves=[];positive=excluded=0;minimum=None
    for index,rec in enumerate(records):
        assert isinstance(rec,list) and len(rec)==4
        i,j,depth,stored=rec;assert all(isinstance(t,int) for t in (i,j,depth)) and 0<=depth<=30
        leaves.append((depth,i,j));x,y=rectangle(kind,i,j,depth)
        if stored is None:
            assert kind=='D' and x[0]>y[1],('invalid excluded rectangle',kind,index)
            excluded+=1;continue
        c,d,e=coefficients(kind,x,y)
        bound=min(c,d,e)
        if bound<=0:bound=quadratic(c,d,e,weights(kind,x,y))
        assert bound>THRESHOLD,('positivity failed',kind,index,rec,bound,THRESHOLD)
        minimum=bound if minimum is None else min(minimum,bound);positive+=1
        if (index+1)%25000==0:print('PROGRESS',kind,index+1,flush=True)
    check_cover(leaves)
    result={'status':'PASS','kind':kind,'bits':BITS,'log_terms':60,'leaves':len(leaves),'positive_leaves':positive,'excluded_leaves':excluded,'maximum_depth':max(d for d,i,j in leaves),'minimum_lower_integer':minimum,'threshold_integer':THRESHOLD,'scale':Q,'sha256':hashlib.sha256(data).hexdigest()}
    (directory/f'tilt159_pair_{kind}_independent_result.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',json.dumps(result),flush=True)

def small_mean_check():
    # Elementary exact constants used in the analytic part of the proof.
    assert L[0]*1000>463*Q and LN2[1]*500<347*Q
    assert Fraction(559,250)**2<5
    assert Fraction(159,100)>Fraction(3,2)
    small=Fraction(151,250)*Fraction(463,1000)*Fraction(3,5)-Fraction(99,250)*Fraction(1,3)
    middle=Fraction(151,250)*(Fraction(463,1000)*Fraction(59,250)-Fraction(73,2500)*Fraction(347,500))-Fraction(99,250)*Fraction(2,15)
    assert small>0 and middle>0
    print('PASS exact small-mean bounds',str(small),str(middle),flush=True)

if __name__=='__main__':
    directory=Path.cwd();small_mean_check()
    for kind in sys.argv[1:] or ['D','O']:
        assert kind in ('D','O');verify(kind,directory)
