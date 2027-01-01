import json,itertools,sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
R=Path(__file__).resolve().parent
cases=json.loads((R/'cases.json').read_text());contract=json.loads((R/'contract.json').read_text());tau=F(contract['threshold_length'])**2

def contact(P,B,i,j):
 a,b=P[i],P[j];nx,ny=b[0]-a[0],b[1]-a[1]; mid=((a[0]+b[0])/2,(a[1]+b[1])/2);v=(-ny,nx)
 lo=hi=None;x0,y0,x1,y1=B
 inequalities=[(-1,0,-x0),(1,0,x1),(0,-1,-y0),(0,1,y1)]
 for q in P:
  if q==a:continue
  inequalities.append((2*(q[0]-a[0]),2*(q[1]-a[1]),q[0]**2+q[1]**2-a[0]**2-a[1]**2))
 for u,w,c in inequalities:
  k=u*v[0]+w*v[1];r=c-u*mid[0]-w*mid[1]
  if not k:
   if r<0:return -1,F(0)
  elif k>0: hi=r/k if hi is None else min(hi,r/k)
  else: lo=r/k if lo is None else max(lo,r/k)
 if lo is None or hi is None:raise ValueError('unbounded intersection in rectangle')
 if hi<lo:return -1,F(0)
 return (0 if hi==lo else 1),(hi-lo)**2*(v[0]**2+v[1]**2)
rows=[];scenarios=[];tot=Counter();groups=defaultdict(list)
for c in cases:
 P=[tuple(map(F,p)) for p in c['points']];B=tuple(map(F,c['bounds']));cid=c['id']
 if len(set(P))!=len(P) or B[0]>=B[2] or B[1]>=B[3]:
  scenarios.append(dict(id=cid,status='HOLD'));continue
 deg=[[0,0,0] for p in P];units=[]
 for i,j in itertools.combinations(range(len(P)),2):
  dim,L=contact(P,B,i,j);flags=[dim>=0,dim==1,dim==1 and L>=tau]
  for k,flag in enumerate(flags):deg[i][k]+=flag;deg[j][k]+=flag
  rows.append(dict(case=cid,i=i,j=j,dimension=dim,length2=str(L),policies=[int(x) for x in flags]))
  units.append((i,j,dim,L/F(c['scale'])**2))
  tot[str(dim)]+=1;tot['point_edge']+=flags[0]!=flags[1];tot['edge_threshold']+=flags[1]!=flags[2]
 groups[c['family']].append((cid,units))
 scenarios.append(dict(id=cid,status='PASS',degrees=deg,edges=[sum(x[k] for x in deg)//2 for k in range(3)]))
identity_errors=sum(u!=g[0][1] for g in groups.values() for _,u in g)
summary=dict(cases=len(cases),valid_cases=len(cases)-2,hold_cases=2,pairs=len(rows),counts=dict(tot),scaled_topology_length_errors=identity_errors,threshold_scale_variant_families=sum(len({tuple(scenarios[i]['edges']) for i,_ in g})>1 for g in groups.values()))
for name,o in [('rows.json',rows),('scenarios.json',scenarios),('summary.json',summary)]: (R/name).write_text(json.dumps(o,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps(summary,sort_keys=True))
