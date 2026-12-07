#!/usr/bin/env python3
"""Exact integer tests of the definitions; NumPy is used only for integer arrays.
For equal cells, median costs are computed by sorting the values. The minimization
over translated half-circles reduces to grid starts: between such starts each cost
for fixed heights is affine, so the infimum over heights is concave and has an
endpoint minimum. Equality predicates are implemented from the theorem statements.
No sampling test purports to prove the general BV theorems.
"""
import json
from fractions import Fraction as F
import numpy as np


def median_cost(x):
    m=np.partition(x,(x.shape[1]-1)//2,axis=1)[:,(x.shape[1]-1)//2]
    return np.abs(x-m[:,None]).sum(axis=1,dtype=np.int64)


def batches(n,b):
    for first in range(0,b**n,8192):
        q=np.arange(first,min(first+8192,b**n),dtype=np.int64)
        cols=[]
        for _ in range(n):cols.append(q%b);q=q//b
        yield np.stack(cols,axis=1).astype(np.int16)


def check_family(n,b):
    counts=dict(circle_equality=0,interval_equality=0,circle_first_equality=0,interval_first_equality=0)
    checksum=[0,0,0,0]
    for v in batches(n,b):
        m=len(v);half=n//2;quarter=n//4
        d=median_cost(v)
        vi=np.abs(np.diff(v,axis=1)).sum(axis=1,dtype=np.int64)
        vc=vi+np.abs(v[:,0]-v[:,-1])
        di=median_cost(v[:,:half])+median_cost(v[:,half:])
        dc=np.full(m,10**9,dtype=np.int64)
        first_circle=np.zeros(m,dtype=bool)
        quarter_class=np.zeros(m,dtype=bool)
        for start in range(n):
            z=np.roll(v,-start,axis=1)
            cost=median_cost(z[:,:half])+median_cost(z[:,half:])
            dc=np.minimum(dc,cost)
            first_circle|=(np.all(z[:,:half]==z[:,0,None],axis=1)&np.all(z[:,half:]==z[:,half,None],axis=1))
            vals=z[:,[0,quarter,2*quarter,3*quarter]]
            blocks=np.all(z.reshape(m,4,quarter)==vals[:,:,None],axis=(1,2))
            quarter_class|=blocks&(np.minimum(vals[:,0],vals[:,2])>=np.maximum(vals[:,1],vals[:,3]))
        low=v.min(axis=1);high=v.max(axis=1)
        plateaux=(4*np.sum(v==low[:,None],axis=1)>=n)&(4*np.sum(v==high[:,None],axis=1)>=n)
        unimodal=np.ones(m,dtype=bool); profile=np.zeros(m,dtype=np.int64)
        for level in range(b-1):
            mask=v>level;q=mask.sum(axis=1);k=np.sum(mask!=np.roll(mask,1,axis=1),axis=1)//2
            unimodal&=k<=1;s=np.minimum(q,n-q)
            profile+=np.where(k==1,np.minimum(s,half-s),np.where(k>=2,s,0))
        circ_class=(low==high)|(unimodal&plateaux)|quarter_class
        diff=np.diff(v,axis=1);monotone=np.all(diff>=0,axis=1)|np.all(diff<=0,axis=1)
        mid=v[:,quarter];left=v[:,0];right=v[:,-1]
        triplet=(np.all(v[:,:quarter]==left[:,None],axis=1)&np.all(v[:,quarter:3*quarter]==mid[:,None],axis=1)&np.all(v[:,3*quarter:]==right[:,None],axis=1))
        central_extremum=(mid>=np.maximum(left,right))|(mid<=np.minimum(left,right))
        int_class=(low==high)|(monotone&plateaux)|(triplet&central_extremum)
        ce=4*(d+dc)==n*vc;ie=2*(d+di)==n*vi
        first_interval=np.all(v[:,:half]==v[:,0,None],axis=1)&np.all(v[:,half:]==v[:,half,None],axis=1)
        tests={'circle_inequality':4*(d+dc)<=n*vc,'interval_inequality':2*(d+di)<=n*vi,'profile_bound':dc<=profile,'circle_classification':ce==circ_class,'interval_classification':ie==int_class,'circle_first_equality':(4*d==n*vc)==first_circle,'interval_first_equality':(2*d==n*vi)==first_interval}
        for label,valid in tests.items():
            if not np.all(valid):
                j=int(np.flatnonzero(~valid)[0]);raise AssertionError((label,n,b,v[j].tolist()))
        counts['circle_equality']+=int(ce.sum());counts['interval_equality']+=int(ie.sum())
        counts['circle_first_equality']+=int(first_circle.sum());counts['interval_first_equality']+=int(first_interval.sum())
        for j,c in enumerate([d,dc,di,vc]):checksum[j]+=int(c.sum())
    return {'cells':n,'values':list(range(b)),'profiles':b**n,**counts,'integer_cost_checksums':checksum,'all_assertions_pass':True}


def intersection(a,b,c,d):return max(F(0),min(b,d)-max(a,c))
def window(start,intervals):
    return sum(h*intersection(start,start+F(1,2),a+k,b+k) for a,b,h in intervals for k in [-1,0,1])
def selection_control():
    parts=[(F(0),F(3,10),F(1)),(F(11,20),F(13,20),F(2))]
    starts=sorted({(x+shift)%1 for a,b,h in parts for x in[a,b] for shift in[F(0),F(1,2)]})
    weighted=[window(t,parts) for t in starts]
    minima=[]
    for height in [0,1]:
        level=[(a,b,F(1)) for a,b,h in parts if h>height]
        q=sum(b-a for a,b,h in level);max_overlap=max(window(t,level) for t in starts)
        minima.append(F(1,2)+q-2*max_overlap)
    integral=sum((b-a)*h for a,b,h in parts)
    separate=sum(minima);common=1+integral-2*max(weighted)
    assert separate<common
    return {'starts':[str(t) for t in starts],'window_integrals':[str(x) for x in weighted],'levelwise_minima':[str(x) for x in minima],'integral_of_minima':str(separate),'minimum_of_integral':str(common),'false_interchange_rejected':True}


def controls():
    anti=np.array([[1,0,1,0]],dtype=np.int16)
    assert np.sum((anti>0)!=np.roll(anti>0,1,axis=1))==4
    # Directly enumerate cut and height choices for the negative witnesses.
    def small(v,circle):
        n=len(v);D=min(sum(abs(x-c) for x in v) for c in set(v));V=sum(abs(v[i+1]-v[i]) for i in range(n-1))+(abs(v[0]-v[-1]) if circle else 0)
        costs=[]
        for st in (range(n) if circle else [0]):
            z=v[st:]+v[:st];costs.append(min(sum(abs(x-a) for x in z[:n//2])+sum(abs(x-b) for x in z[n//2:]) for a in set(v) for b in set(v)))
        return F(D,n),F(min(costs),n),F(V)
    d,delta,v=small([1,0,1,0],True);assert delta==v/4-d and delta>0
    d2,delta2,v2=small([1,0,0,0],True);assert delta2>F(3,16)*(v2-4*d2)
    d3,delta3,v3=small([0,1,1,0],False);assert delta3==v3/2-d3 and delta3>0
    return {'false_unimodal_only_circle_class_rejected':True,'false_monotone_only_interval_class_rejected':True,'false_three_sixteenths_circle_coefficient_rejected':True,'circle_quarter_indicator':[str(d2),str(delta2),str(v2)],'interval_central_half_indicator':[str(d3),str(delta3),str(v3)]}

if __name__=='__main__':
    families=[check_family(n,b) for n,b in [(4,5),(8,4),(12,3),(16,2),(8,3)]]
    print(json.dumps({'arithmetic':'exact integers and fractions','historical_four_family_profiles':sum(x['profiles'] for x in families[:4]),'families':families,'selection_counterexample':selection_control(),'negative_controls':controls(),'scope':'Finite exhaustive controls; no claim to a proof for all BV functions.'},indent=2,sort_keys=True))
