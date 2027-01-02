from collections import defaultdict,Counter
from math import comb,factorial
import json,time
def matchings(X):
    if not X:yield ();return
    a=X[0]
    for i in range(1,len(X)):
        for T in matchings(X[1:i]+X[i+1:]):yield ((a,X[i]),)+T
def path(P,N):
    D=[0]*N
    for a,b in P:
        a,b=sorted((a,b));D[a]=1;D[b]=-1
    q=0;H=[0]
    for a in D:q+=a;H.append(q)
    return tuple(H)
def dyck(N,steps=(),q=0):
    if len(steps)==N:
        if not q:yield (0,)+steps
        return
    remain=N-len(steps)
    if q<remain:yield from dyck(N,steps+(q+1,),q+1)
    if q:yield from dyck(N,steps+(q-1,),q-1)
def mult(H):
    m=1
    for a,b in zip(H,H[1:]):
        if a>b:m*=a
    return m
def construct(N,points):
    points=[(0,0)]+points+[(N,0)]
    H=[0];P=[];opens=[]
    for (k0,q0),(k1,q1) in zip(points,points[1:]):
        assert k1>k0 and min(q0,q1)>=0 and (k1-q1)%2==0 and abs(q1-q0)<=k1-k0
        up=(k1-k0+q1-q0)//2;down=k1-k0-up
        for _ in range(up):opens.append(len(H)-1);H.append(H[-1]+1)
        for _ in range(down):
            a=opens.pop();P.append((a,len(H)-1));H.append(H[-1]-1)
        assert H[-1]==q1 and len(H)==k1+1
    assert not opens and len(P)==N//2 and H==list(path(P,N))
    return P,H
start=time.monotonic();rows=[]
for N in [4,6,8,10,12]:
    A=Counter(path(P,N) for P in matchings(list(range(N))))
    D=set(dyck(N));assert set(A)==D;assert len(A)==comb(N,N//2)//(N//2+1)
    assert all(A[h]==mult(h) for h in A)
    rows.append(dict(N=N,worlds=sum(A.values()),profiles=len(A),unique_worlds=sum(k==1 for k in A.values()),max_class=max(A.values())))
    print(rows[-1])
N=64**3;K=[l**3 for l in range(2,33,2)]
# Rather than arbitrary up/down interpolation in zeros case, choose adjacent pairs.
P0=[(a,a+1) for a in range(0,N,2)]
H0=path(P0,N)
P1,H1=construct(N,[(l**3,2*l*l) for l in range(2,33,2)])
z0=[H0[k] for k in K];z1=[H1[k] for k in K]
assert z0==[0]*16 and z1==[2*l*l for l in range(2,33,2)]
# Arbitrary nested cube query tuple joint law identical; report edge length differences as possible discriminator.
joint={'N':N,'weights':['1/2','1/2'],'region_sizes':K,'q_vectors':[z0,z1],'joint_law_equal_exact':True,
       'linear_span_max':[max(b-a for a,b in P0),max(b-a for a,b in P1)],
       'ring_distance_max':[max(min(b-a,N-(b-a)) for a,b in P0),max(min(b-a,N-(b-a)) for a,b in P1)],
       'max_open_height':[max(H0),max(H1)]}
print('joint distribution cases',len(K),'exact identical',joint)
json.dump(dict(enumerations=rows,constructed_joint_law=joint),open('prefix_law_results.json','w'),indent=2)
print('seconds',time.monotonic()-start)
