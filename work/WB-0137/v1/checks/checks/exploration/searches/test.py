from math import isqrt
from itertools import product
from collections import Counter
import sys
C=int(sys.argv[1]); scale=10**20
sieve=bytearray(b'\1')*C
sieve[0:2]=b'\0\0'
for p in range(2,isqrt(C)+1):
 if sieve[p]:sieve[p*p:C:p]=bytes((C-1-p*p)//p+1)
primes=[n for n in range(C) if sieve[n]]
for prefix,low in (([3],5),([],7),([5],13),([5,7],17),([5,7,13],17)):
 vertices=[p for p in primes if p>=low and all((p-1)%q for q in prefix)]
 vertex=set(vertices);child={p:[] for p in vertices}
 for p in vertices:
  for q in range(2*p+1,C,2*p):
   if q in vertex:child[q].append(p)
 for strategy in ('min','max','balanced'):
  w={p:(scale+p-1)//p for p in vertices}
  par={}; root=set(vertices)
  for q in reversed(vertices):
   if child[q]:
    if strategy=='min':p=min(child[q])
    elif strategy=='max':p=max(child[q])
    else:p=max(child[q],key=lambda i:w[i])
    root.remove(q);par[q]=p;w[p]-=max(0,w[q])
  M=sum(max(0,b) for b in w.values())+sum(scale//p for p in prefix)
  print(prefix,strategy,M/scale, flush=True)
