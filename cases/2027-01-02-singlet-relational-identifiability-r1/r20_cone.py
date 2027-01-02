import itertools as it,json,math,random
from fractions import Fraction as F
import numpy as np
def rank(M):
    M=[list(map(F,r)) for r in M];r=0
    for j in range(len(M[0])):
        k=next((i for i in range(r,len(M)) if M[i][j]),None)
        if k is None:continue
        M[r],M[k]=M[k],M[r];x=M[r][j];M[r]=[a/x for a in M[r]]
        for i in range(r+1,len(M)):
            x=M[i][j]
            if x:M[i]=[a-x*b for a,b in zip(M[i],M[r])]
        r+=1
        if r==len(M):break
    return r
idx=list(it.combinations_with_replacement(range(4),2))
def row(u):
    v=(F(1),)+tuple(map(F,u));assert sum(x*x for x in v[1:])==1
    return [v[i]*v[j]*(2 if i!=j else 1) for i,j in idx]
axes=[tuple(s*int(i==j) for i in range(3)) for j in range(3) for s in [-1,1]]
diags=[tuple(F(3,5) if i==a else F(4,5) if i==b else 0 for i in range(3)) for a,b in it.combinations(range(3),2)]
rows=[row(u) for u in axes+diags]
rk=[rank(rows[:i]) for i in range(1,10)]
assert rk==list(range(1,10))
g=[F(-1 if i==j==0 else 1 if i==j else 0) for i,j in idx]
gp=[x+(F(1,4) if i==1 and j==2 else 0) for x,(i,j) in zip(g,idx)]
def val(r,g):return sum(a*b for a,b in zip(r,g))
assert all(val(r,g)==val(r,gp)==0 for r in rows[:6])
held=[val(r,gp) for r in rows[6:]];assert held[0]!=0
M=np.zeros((4,4))
for x,(i,j) in zip(gp,idx):M[i,j]=M[j,i]=float(x)
ev=np.linalg.eigvalsh(M).tolist();assert sum(x<0 for x in ev)==1
eta=(-1,1,1,1)
def delta(i,j):return int(i==j)
def ricci(t,scale):
    # omega=t^-scale: scale=0 flat, scale=1 conformal
    t=F(t);a=[-F(scale)/t,0,0,0]
    def Gam(i,j,k):return delta(i,j)*a[k]+delta(i,k)*a[j]-(eta[j] if j==k else 0)*eta[i]*a[i]
    def dGam(l,i,j,k):return -Gam(i,j,k)/t if l==0 else F(0)
    R=[]
    for a1 in range(4):
        row=[]
        for b1 in range(4):
            val=sum(dGam(c,c,a1,b1)-dGam(b1,c,a1,c) for c in range(4))
            val+=sum(Gam(c,c,d)*Gam(d,a1,b1)-Gam(c,b1,d)*Gam(d,a1,c) for c in range(4) for d in range(4))
            row.append(val)
        R.append(row)
    scalar=sum((t**(2*scale))*eta[i]*R[i][i] for i in range(4))
    return R,scalar
curv=[]
for t in [F(1,2),F(1),F(2),F(3),F(5,2)]:
    A,z=ricci(t,0);B,r=ricci(t,1)
    assert z==0 and all(x==0 for a in A for x in a)
    assert r==12 and all(B[i][j]==(3*eta[i]/(t*t) if i==j else 0) for i in range(4) for j in range(4))
    curv.append({'t':str(t),'flat_scalar':str(z),'conformal_scalar':str(r),'conformal_ricci':[[str(x) for x in row] for row in B]})
rng=random.Random(2020);cnt={'timelike':0,'null':0,'spacelike':0}
for _ in range(10000):
    t1=F(rng.randint(1,10),3);t2=F(rng.randint(1,10),3);dt=t2-t1
    dx=[F(rng.randint(-10,10),3) for j in range(3)]
    val=-dt*dt+sum(x*x for x in dx)
    # common conformal factor at any point preserves pointwise causal tangent sign
    other=val/(t1*t1)
    assert (val>0)==(other>0) and (val<0)==(other<0)
    cnt['timelike' if val<0 else 'spacelike' if val>0 else 'null']+=1
out={'null_sample_ranks':rk,'remaining_quadratic_degrees_after_6_axis':10-rk[5],'remaining_after_9':10-rk[-1],'alternative_form_eigenvalues':ev,'withheld_diagonals_value':list(map(str,held)),'curvature':curv,'same_causal_sign_counts':cnt,'stationary_path_t1_to_t2':{'t1':1,'t2':2,'flat_proper_time':1,'conformal_proper_time':math.log(2)},'proof':'General Lorentz form q2 at vectors (1,u) all unit: a+2b.u+u^T C u=0. u vs -u implies b=0, then C=cI, a=-c. Pointwise positive conformal factor preserves all causal cones and causal curves. Proper time and curvature need extra information.'}
print(json.dumps({k:v for k,v in out.items() if k!='curvature'},indent=2))
json.dump(out,open('R20_cone_result.json','w'),indent=2)
