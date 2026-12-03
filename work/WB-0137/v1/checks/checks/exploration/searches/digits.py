from math import isqrt,prod
import sys
Q=10**15;E=256; C=int(sys.argv[1]); H=int(sys.argv[2]);K=int(sys.argv[3])
s=bytearray(b'\1')*C;s[:2]=b'\0\0'
for p in range(2,isqrt(C)+1):
 if s[p]:s[p*p::p]=bytes((C-1-p*p)//p+1)
primes=[p for p in range(C) if s[p]];L={p:(p**E).bit_length()-1 for p in primes}; h=(10**H).bit_length()
m=1+((Q+C-1)//C)//(pow(C,E).bit_length()-1)
print('C H K',C,H,K,flush=True)
for pref,low in (([3],5),([],7),([5],13),([5,7],17),([5,7,13],17)):
 v=[p for p in primes if p>=low and all((p-1)%q for q in pref)]
 B=set();blocked=set();ids=set(v);parents={}
 for p in v:
  if p<K and p not in blocked:B.add(p)
  for q in range(2*p+1,C,2*p):
   if q in ids:
    parents.setdefault(q,p)
    if p in B:blocked.add(q)
 def maxsum(z):
  w={p:(Q+p-1)//p-m*L[p]-(z if p in B else 0) for p in v}
  total=sum((Q+p-1)//p-m*L[p] for p in pref)+z*len(B)
  for p in reversed(v):
   t=max(0,w[p]);total+=t
   if p in parents:w[parents[p]]-=t
  return total
 slack=maxsum(0)-Q+E*m*h
 if slack<=0:print(pref,'empty',flush=True);continue
 ds=[((maxsum(Q*i//C//5)-Q+E*m*h)//(Q*i//C//5),i) for i in range(1,51)]
 d,i=min(ds)
 G=prod(B)*prod(pref)
 delta=2*G.bit_length()-h-4*d*K.bit_length()
 print(pref,'d',d,'i',i,'bits',G.bit_length(),'spare',delta,flush=True)
