from math import isqrt,prod
import sys
C=int(sys.argv[1]);Q=10**12
s=bytearray(b'\1')*C;s[:2]=b'\0\0'
for p in range(2,isqrt(C)+1):
 if s[p]:s[p*p::p]=bytes((C-1-p*p)//p+1)
primes=[p for p in range(C) if s[p]]
for pref,low in (([3],5),([],7),([5],13),([5,7],17),([5,7,13],17)):
 v=[p for p in primes if p>=low and all((p-1)%q for q in pref)]
 B=set(); blocked=set(); ids=set(v);parents={}
 for p in v:
  if p not in blocked:B.add(p)
  for q in range(2*p+1,C,2*p):
   if q in ids:
    parents.setdefault(q,p)
    if p in B:blocked.add(q)
 def maxsum(z):
  w={p:(Q+p-1)//p + (-z if p in B else z) for p in v}
  total=sum((Q+p-1)//p for p in pref)+z*len(B)
  for p in reversed(v):
   t=max(0,w[p]);total+=t
   if p in parents:w[parents[p]]-=t
  return total
 if maxsum(0)<=Q:print(pref,'empty');continue
 Ds=[((maxsum(Q*i//C//20)-Q)//(Q*i//C//20),i) for i in range(15,61,1)]
 d,i=min(Ds);print(C,pref,'D',d,'i',i,'base',len(B),flush=True)
 # Want M > constant * C^(3d). CRT use balanced product tree
 import math
 def tree(pairs):
  while len(pairs)>1:
   pp=[]
   for j in range(0,len(pairs)-1,2):
    (a,m),(b,n)=pairs[j:j+2]
    pp.append((a+m*((b-a)*pow(m,-1,n)%n),m*n))
   if len(pairs)%2:pp.append(pairs[-1])
   pairs=pp
  return pairs[0]
 B.update(pref);G=prod(B)
 if G.bit_length()<d*3*math.log2(C):continue
 # equivalent CRT inverse of G'=sum G/p, residues G' mod p = G/p
 def derivative(primes):
  pairs=[(p,1) for p in primes]
  while len(pairs)>1:
   pp=[]
   for j in range(0,len(pairs)-1,2):
    (m,dm),(n,dn)=pairs[j:j+2];pp.append((m*n,m*dn+dm*n))
   if len(pairs)%2:pp.append(pairs[-1])
   pairs=pp
  return pairs[0]
 G,der=derivative(B);r=pow(der,-1,G); max_u=C**d; max_v=max_u**2
 a,b=G,r;h,k=0,1
 while b>max_u:
  q=a//b;a,b=b,a-q*b;h,k=k,h-q*k
 # previous vector pair (a,h),(b,k) basis. homogenous congruence; k uniquely possible
 print('Mbits',G.bit_length(),'abits',a.bit_length(),'bbits',b.bit_length(),'hbits',abs(h).bit_length(),'kbits',abs(k).bit_length(),'bounds',max_u.bit_length(),max_v.bit_length(),'solved',abs(k)>max_v,flush=True)
