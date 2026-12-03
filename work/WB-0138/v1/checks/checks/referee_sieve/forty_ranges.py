import mpmath as mp
mp.mp.dps=65
a,b,q,ln,exp=mp.mpf('1.99'),mp.mpf('0.694'),mp.mpf('1e-8'),mp.log,mp.exp
seeds={k:(mp.mpf(B),mp.mpf(J)) for k,B,J in [(3,'3.23506','646.38045'),(5,'3.47183','396.37253'),(7,'4.23811','264.25570'),(11,'4.05060','308.54755'),(13,'4.93441','230.08455')]}
def upper(colors,g):
 I=dict.fromkeys([1]+list(colors),mp.mpf(0)); S=dict(I)
 K={}
 for j in colors:
  B,J=seeds[j]
  C=(1+a)*J/(B+ln(4000000))**(1+a)
  K[j]=(mp.mpf('1.00001')+exp(-2*B))*2**a/C
 for i in range(40):
  l,r=mp.mpf(g*2**i),mp.mpf(g*2**(i+1))
  end=dict.fromkeys(I,mp.mpf(0))
  for m in I:
   logm=ln(m)
   for j in colors:
    if m==j:continue
    rho=0 if m==1 else 1+(j-1)*(m%j==1)
    factor=K[j]*exp((j-1+mp.mpf('.001'))*S[j])/(m-rho)
    I[m]+= factor*((l-logm)**(1-a)-(r-logm)**(1-a))/(a-1)
    end[m]+=factor/(r-logm)**a
  for j in colors:S[j]=min(b,I[j]+end[j]+q)
 return I[1]+q+sum(K[j]*exp((j-1+mp.mpf('.001'))*b) for j in colors)*r**(1-a)/(a-1)
for C,g in [((3,5),58),((3,7),83),((5,7),98),((3,5,7),125),((3,5,7,11),184),((3,5,7,11,13),270)]:
 print(C,g,mp.nstr(upper(C,g),14),mp.nstr(upper(C,g-1),14))
