from collections import deque
from math import isqrt,prod
import sys
sys.setrecursionlimit(200000)
C=int(sys.argv[1]); Q=10**12
sieve=bytearray(b'\1')*C;sieve[:2]=b'\0\0'
for p in range(2,isqrt(C)+1):
 if sieve[p]:sieve[p*p:C:p]=bytes((C-1-p*p)//p+1)
primes=[p for p in range(C) if sieve[p]]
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

def run(C):
 for prefix,low in (([3],5),([],7),([5],13),([5,7],17),([5,7,13],17)):
  v=[p for p in primes if low<=p<C and all((p-1)%q for q in prefix)]
  idx={p:i for i,p in enumerate(v)};N=len(v);edges=[];eligible=set(v);base=set()
  for i,p in enumerate(v):
   if p in eligible:base.add(p)
   for q in range(2*p+1,C,2*p):
    if q in idx:
     edges.append((i,idx[q]))
     if p in base:eligible.discard(q)
  def dual(bonus):
   net=Flow(2*N+2);s=2*N;t=s+1
   w=[(Q+p-1)//p+(-bonus if p in base else bonus) for p in v]
   for i,c in enumerate(w):
    net.edge(s,i,c);net.edge(i+N,t,c)
   for i,j in edges:
    net.edge(i,j+N,Q);net.edge(j,i+N,Q)
   flow=net.solve(s,t)
   # loss of z for omission: z=(residual on s->i + on i'->t)/2
   twice=2*sum(w)-flow+2*bonus*len(base)
   threshold=2*(Q-sum((Q+p-1)//p for p in prefix))
   slack=twice-threshold
   forced=[p for i,p in enumerate(v) if net.cap[4*i]+net.cap[4*i+2]>slack]
   return slack,forced
  slack,force=dual(0)
  print(C,prefix,'slack',slack,'forced',len(force),flush=True)
  if slack<=0:continue
  if not set(force)<=base:
   print('bad baseline force');return
  # CRT: product G over prefix and greedy tail.
  G=prod(prefix)*prod(base);r=0;M=1
  for p in prefix+force:
   u=pow(G//p,-1,p)
   r+=M*((u-r)*pow(M,-1,p)%p);M*=p
  # Bezout: vector v=(rx mod M, x). Find congruent lattice vector (u,v)
  # small in L1, and show all possible (A,B) parallel to v by determinant.
  a,b=M,r;h,k=0,1
  while b>isqrt(M):
   q=a//b;a,b=b,a-q*b;h,k=k,h-q*k
  # Alternatively lower bound using comparable |k| and b and M.
  for bonus in [Q//(2*C),Q//(3*C),Q//(4*C),Q//C-1]:
   gap,_=dual(bonus);d=gap//(2*bonus)
   lim=C**d
   solved=lim*(abs(k)+b)<M and (b>lim or abs(k)>lim or k<=0)
   print('bonus',bonus,'D',d,'Mbits',M.bit_length(),'lattice',b.bit_length(),abs(k).bit_length(),'excluded',solved,flush=True)
run(C)
