from giuga_bounds import *
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import numpy as np
Q=10**15; E=256; H=44000;h=(10**H).bit_length();ps=primes_below(560000)
for C in [420000,460000,500000,540000]:
 for K in [270000,300000,325000,350000]:
  v,edges,base=conflict_data(ps,[5,7,13],17,C,K)
  I,J=zip(*edges);m=len(edges);A=coo_matrix((np.ones(2*m),(list(range(m))*2,list(I)+list(J))),shape=(m,len(v))).tocsr()
  v=np.array(v); mask=np.array([p in base for p in v]);lb=np.log2(v); k=1/(C*np.log2(C));Gbits=np.sum(lb*mask)+np.log2(455)
  for z in [0.55,0.7,0.85,1.05]:
   t=z/C
   W=1/v-k*lb-t*mask
   r=linprog(-W,A,np.ones(m),bounds=(0,1),method='highs')
   R=max(0,int((-r.fun +1/5+1/7+1/13-1 + k*(h-np.log2(455))+t*sum(mask))/t))
   Bbits=np.sum(np.sort(lb[mask])[-R:]); spare=2*Gbits-h-4*Bbits
   print(round(spare),C,K,z,R,flush=True)
