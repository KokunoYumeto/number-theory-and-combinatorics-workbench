from math import isqrt,prod
import sys
from collections import deque
class Flow:
 def __init__(self,n):
  self.to=[]; self.cap=[]; self.adj=[[] for _ in range(n)]
 def edge(self,i,j,w):
  e=len(self.to); self.to.extend((j,i));self.cap.extend((w,0));self.adj[i].append(e);self.adj[j].append(e+1)
 def solve(self,s,t):
  val=0; cap,to,adj=self.cap,self.to,self.adj
  while True:
   h=[-1]*len(adj);h[s]=0;q=deque([s])
   while q:
    i=q.popleft()
    if i==t:break
    for e in adj[i]:
     j=to[e]
     if cap[e]>0 and h[j]<0:h[j]=h[i]+1;q.append(j)
   if h[t]<0:return val
   it=[0]*len(adj)
   def send(i,x):
    if i==t:return x
    while it[i]<len(adj[i]):
     e=adj[i][it[i]];j=to[e]
     if cap[e]>0 and h[j]==h[i]+1:
      z=send(j,min(cap[e],x))
      if z:cap[e]-=z;cap[e^1]+=z;return z
     it[i]+=1
    return 0
   while z:=send(s,10**40):val+=z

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
  if len(pref)!=3:
   return treemax(z)
  N=len(v); w=[max(0,(Q+p-1)//p-m*L[p]-(z if p in B else 0)) for p in v]
  net=Flow(2*N+2);st=2*N;en=st+1
  for j,c in enumerate(w):net.edge(st,j,c);net.edge(j+N,en,c)
  idx={p:j for j,p in enumerate(v)}
  for j,p in enumerate(v):
   for q in range(2*p+1,C,2*p):
    if q in idx:
     k=idx[q];net.edge(j,k+N,Q);net.edge(k,j+N,Q)
  return sum((Q+p-1)//p-m*L[p] for p in pref)+z*len(B)+sum(w)-net.solve(st,en)//2
 def treemax(z):
  w={p:(Q+p-1)//p-m*L[p]-(z if p in B else 0) for p in v}
  total=sum((Q+p-1)//p-m*L[p] for p in pref)+z*len(B)
  for p in reversed(v):
   t=max(0,w[p]);total+=t
   if p in parents:w[parents[p]]-=t
  return total
 slack=maxsum(0)-Q+E*m*h
 if slack<=0:print(pref,'empty',flush=True);continue
 ds=[((maxsum(Q*i//C//5)-Q+E*m*h)//(Q*i//C//5),i) for i in range(1,11)]
 d,i=min(ds)
 G=prod(B)*prod(pref)
 delta=2*G.bit_length()-h-4*d*K.bit_length()
 print(pref,'d',d,'i',i,'bits',G.bit_length(),'spare',delta,flush=True)
