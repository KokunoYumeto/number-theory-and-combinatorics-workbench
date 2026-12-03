"""Least prime bounds. Only input files are the two documented text tables. CC0."""
import sys
from functools import lru_cache
from math import factorial, prod
from pathlib import Path
from fractions import Fraction
from mpmath import iv
from sympy import primitive_root, totient
iv.dps=38
I=iv.mpf
exp,log=iv.exp,iv.log
zero=I(0)


def rat(x):
    x=Fraction(x);return I(x.numerator)/x.denominator


def pad(value,r): return value+I([-r.b,r.b])


def convolution(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(3)]


@lru_cache(None)
def progression(a,l):
    # Regular Taylor coefficients at s=1 of sum_{j>=0}(a+jl)^(-s).
    # Its pole is 1/[l(s-1)]. The omitted EM integral is bounded on |s-1|<=1/4.
    N=1024; A=I(a+N*l); b=log(A); w=[-b/l,b*b/(2*l),-b**3/(6*l)]
    for j in range(N):
        x=I(a+j*l); v=log(x);w[0]+=1/x;w[1]-=v/x;w[2]+=v*v/(2*x)
    E=[1,-b,b*b/2]; pol=[I(1),zero,zero];corr=[1/(2*A),zero,zero]
    bern={1:rat('1/6'),2:rat('-1/30'),3:rat('1/42'),4:rat('-1/30')}
    for n in range(1,8):
        pol=convolution(pol,[I(n),I(1),zero]);
        if n%2:
            k=(n+1)//2; coeff=bern[k]*I(l)**n/(factorial(n+1)*A**(n+1));corr=[x+coeff*y for x,y in zip(corr,pol)]
    reg=convolution(E,corr);R=4*factorial(9)*I(l)**7/(A**rat('7.75'))
    return [pad(w[j]+reg[j],R*4**j) for j in range(3)]


@lru_cache(None)
def L_data(l):
    g=int(primitive_root(l)); residue=[pow(g,i,l) for i in range(l-1)]
    roots=[iv.mpc(iv.cos(2*iv.pi*i/(l-1)),iv.sin(2*iv.pi*i/(l-1))) for i in range(l-1)]
    product=iv.mpc(1);h1=iv.mpc(0);h2=iv.mpc(0)
    for j in range(1,l-1):
        v,d,e=[sum(roots[i*j%(l-1)]*progression(a,l)[k] for i,a in enumerate(residue)) for k in range(3)]
        product*=v; h1+=d/v; h2+=2*e/v-(d/v)**2
    assert all(z.imag.a<=0<=z.imag.b for z in (product,h1,h2)) and product.real.a>0
    return product.real,h1.real,h2.real


def tails(s,k,two=False):
    # The two-endpoint and one-endpoint errors, respectively. The integrals of
    # negative powers are bounded above by the first term of integration by parts.
    l=log(k); phi=int(totient(k)); assert k<400000
    terms=[(1/(8*iv.pi*phi)+1/(6*iv.pi),rat('.5'),2), (I('.184')*l+I('8.250'),rat('.5'),1),
           (I('5.314')*l+I('124.318')+log(4),rat('.5'),0),
           (I('5.048')*l*l+I('109.573')*l+I('725.316'),rat('.5'),-1),
           (I('2.015')*l+I('.5'),I(1),1),
           (I('.014')*iv.sqrt(k)*l+I('.034')*iv.sqrt(k)+I('3.679')*l+I('263.886'),I(1),0), (I(2),rat('2/3'),1)]
    eps=eta=zero
    for c,b,j in terms:
        def inte(n):
            v=s**n/b
            if n>0:v+=n/b*inte(n-1)
            return v
        base=c*exp(-b*s); val=s**j*(2 if two else 1)
        eps+=base*(val/s+inte(j-1)+inte(j-2));eta+=base*(val+inte(j))
    return eps,eta


def rounded(x,upper,places=8):
    from mpmath.libmp import to_rational
    a,b=to_rational(x._mpi_[1 if upper else 0]); scale=10**places
    n=-((-a*scale)//b) if upper else (a*scale)//b
    return I(n)/scale


def read_factors(path):
    data={}
    for line in Path(path).read_text().splitlines():
        key,l,a,b=line.split();data[key,int(l)]=I([a,b])
    return data


def endpoint(data,l,Y):
    H=10**7; tail=(log(H)+1)/(H-1)
    if l==1: numer=-iv.euler-data['weighted',1];mod=3;mult=2
    else:
        v,L1,_=L_data(l);numer=(-iv.euler-log(l)/(l-1)-L1)/(l-1)-data['weighted',l];mod=l;mult=1
    C=numer+I([-tail.b,0]); eps,eta=tails(log(Y),mod)
    A=max(data['A_prefix',l].b,(-C+mult*tails(log(10**10),mod)[1]).b);D=(C+mult*eta).b
    if l==1:return rounded(A,True),rounded(D,True),None
    logK=-iv.euler-log(1-I(1)/l)-log(v)+data['logcor',l]+I(l-1)/4*(I(1)/H+I(1)/(H+1))
    K=exp(logK+(l-1)*(eps+I(1)/(2*(Y-1))))*data['J',l]
    return rounded(A,True),rounded(D,True),rounded(K,True)


def polynomials(data,l):
    R=10**6; lr=log(R); rn=iv.sqrt(R); product,L1,L2=L_data(l);k={3:1,5:2,7:2,11:3,13:4}[l]
    h0=pad(data['h0',l],I(l*l)/R)
    h1=data['h1',l]+I([0,(2*l*(lr+1)/R).b]);h2=data['h2',l]+I([(-3*l*l*(lr*lr+2*lr+2)/R).a,0])
    A=(1-I(1)/l)*product*exp(h0);B1=log(l)/(l-1)+L1+h1;B2=-l*log(l)**2/(l-1)**2+L2+h2
    euler=iv.euler; gamma1=-progression(1,1)[1]
    aa=A;bb=A*(B1+2*euler);cc=A*((B1**2+B2)/2+2*euler*B1+euler**2-2*gamma1)
    hk=sum(I(1)/j for j in range(1,k+1));h2k=sum(I(1)/j**2 for j in range(1,k+1))
    hs=exp(data['lognorm',l]+20*l*l/rn)
    m0=2*hs*(I(20)/3)**2*(I(5*l)/6)**(l-2);m1=128*hs*(5+I(4*l)/3)**(l-2)
    E=factorial(k)/iv.pi*(m0/(rat('1/4')*prod(j-rat('1/4') for j in range(1,k+1)))+m1/(k-I(l)/4))
    return rounded(aa/2,False),rounded(bb-aa*hk,False),rounded(cc-bb*hk+aa*(hk*hk+h2k)/2,False),rounded(E,True,0)


def ein(t):
    assert t.a>=0 and t.b<2
    # Positive series through degree 24; bound the rest by a geometric series.
    value=zero
    for n in range(24,0,-1):value=(value+I(1)/(n*factorial(n)))*t
    return value+I([0,(t**25/(25*factorial(25))/(1-I(2)/26)).b])


def certify(rows,data,g,negative=False):
    P=tuple(int(r[1]) for r in rows);Y=10**(14 if P==(3,5) else 17);lY=log(Y);ym=exp(-g);A0,D0,_=endpoint(data,1,Y)
    eps,eta=tails(g,prod(P),True);phi=prod(l-1 for l in P);total=zero;minimum=I(1)
    for row,l in zip(rows,P):
        u,v0,c0,v1,c1,S=map(I,row[2:]);A,D,K=endpoint(data,l,Y);pa,pb,pc,pe=polynomials(data,l);tau=I(l-2)/(l-1);kappa=I(l-1)/phi
        assert 2<u<v0 and u<v1 and v0<S and v1<S and u*g>v0*lY and g>lY
        assert A0+D0>=0 and A+D>=0 and A0>=log(2) and A>=log(2)/(l-1)
        def Z(c):return (A0+D0+(l-1)*(A+D))*(exp(c)-1)-(A0+(l-1)*A)*c+lY/l*(exp(c*log(l)/lY)-1)
        Q=c0*v0/u-2*ein(c0);d=-v0*Z(c0)
        assert Q>0 and d>0
        low=v0*v0/d*log((exp(Q+d/(u*g))-1)/(exp(Q+d/(v0*g))-1))
        grid=zero;lo=g/u;step=(g-lo)/1000
        for j in range(1000):
            a=lo+j*step;b=a+step;Dg=pa*a*a+pb*a+pc-pe*exp(-a/4)
            assert Dg.a>0
            grid+=(u*step+(exp((2-u)*b)-exp((2-u)*a))/(2/u-1))/Dg
        high=zero
        for k,(v,c,n) in enumerate([(v0,c0,300),(v1,c1,1000)]):
            zh=Z(c)+2*(l-1)*eta*(exp(c)-1)+g*(l-1)*(exp(c)-1)*ym;base=(1+kappa)*ein(c)
            old=None
            for j in range(n+1):
                x=v/S+(1-v/S)*I(j)/n if k==0 else v/S*(I(j)/n)**2
                value=base+(1-kappa)*ein(c*x)+zh*x/g
                mass=exp(kappa*log(x)) if x.a>0 else zero
                if old is not None:
                    prev,lmass=old;den=1-exp(-c*v/u+max(prev.b,value.b));assert den.a>0 and mass>lmass
                    minimum=min(minimum,den.a);high+=v/(g*kappa)*(mass-lmass)/den
                old=value,mass
        rest=(1+exp((2-u)*g))*exp(-iv.euler)*tau*K*((1+v0*v0/(2*u*u*g*g))*low+(1+1/(2*g*g))*(1-ym)**(-(l-1))*exp((l-1)*eps)*high)
        total+=grid+rest+exp((1/u-1)*g)/(1-1/u)
    bound=(log(2)-ym/(1-ym))/(1+ym)
    if negative:
        assert total.a>bound.b
    else: assert total.b<bound.a,(P,g,total,bound)
    # A one-unit outward allowance also covers truncation toward zero.
    from decimal import Decimal
    scale=10**14
    def displayed(x, direction):
        scaled = x * scale
        endpoint = scaled.b if direction > 0 else scaled.a
        return Decimal(int(endpoint) + direction) / Decimal(scale)
    print('P',P,'g',format(float(g.mid),'.2f'),'sum upper',displayed(total.b,1),'gap lower',displayed((bound-total).a,-1),'min positive high denominator lower',displayed(minimum,-1),'control' if negative else 'pass',flush=True)


def main():
    data=read_factors(sys.argv[1]); family={}
    for line in Path(sys.argv[2]).read_text().splitlines():
        if line.startswith('#'):continue
        row=line.split();family.setdefault(row[0],[]).append(row)
    for g,rows in family.items():certify(rows,data,I(g))
    certify(list(family.values())[0],data,I(123),True)

if __name__=='__main__':main()
