import json,itertools,sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
R=Path(__file__).resolve().parent
cases=json.loads((R/'cases.json').read_text());reported=json.loads((R/'rows.json').read_text());scenarios=json.loads((R/'scenarios.json').read_text());summary=json.loads((R/'summary.json').read_text())

def require(ok,msg):
 if not ok:raise ValueError(msg)
def dist(p,q):return sum((x-y)**2 for x,y in zip(p,q))
def clip(poly,a,b):
 if not poly:return []
 def side(x):return dist(x,a)-dist(x,b)
 out=[]
 for u,v in zip(poly,poly[1:]+poly[:1]):
  du,dv=side(u),side(v)
  if du<=0:out.append(u)
  if (du<0<dv) or (dv<0<du):
   z=du/(du-dv);out.append(tuple(x+z*(y-x) for x,y in zip(u,v)))
 return list(dict.fromkeys(out))
def cell(P,B,i):
 x0,y0,x1,y1=B;poly=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
 for j,b in enumerate(P):
  if i!=j:poly=clip(poly,P[i],b)
 return poly
rows=[];scenario=[];counts=Counter();groups=defaultdict(list)
for c in cases:
 P=[tuple(map(F,p)) for p in c['points']];B=tuple(map(F,c['bounds']));cid=c['id']
 if len(set(P))!=len(P) or B[0]>=B[2] or B[1]>=B[3]:scenario.append(dict(id=cid,status='HOLD'));continue
 cells=[cell(P,B,i) for i in range(len(P))];g=[[0,0,0] for _ in P];normalized=[]
 for i,j in itertools.combinations(range(len(P)),2):
  a={p for p in cells[i] if dist(p,P[i])==dist(p,P[j])};b={p for p in cells[j] if dist(p,P[i])==dist(p,P[j])}
  # independently obtained polygons may have redundant collinear vertices; compare longest endpoint distance and both faces' coverage.
  require(bool(a)==bool(b),f'face existence disagreement {cid,i,j}')
  pts=a|b;L=max((dist(x,y) for x,y in itertools.product(pts,repeat=2)),default=F(0));dim=1 if L else (0 if pts else -1)
  if pts:
   require(max((dist(x,y) for x,y in itertools.product(a,repeat=2)),default=0)==L and max((dist(x,y) for x,y in itertools.product(b,repeat=2)),default=0)==L,f'face span mismatch {cid,i,j}')
  q=[int(dim>=0),int(dim==1),int(dim==1 and L>=F(1,16))]
  for k,x in enumerate(q):g[i][k]+=x;g[j][k]+=x
  rows.append(dict(case=cid,i=i,j=j,dimension=dim,length2=str(L),policies=q));counts[str(dim)]+=1;counts['point_edge']+=q[0]!=q[1];counts['edge_threshold']+=q[1]!=q[2]
  normalized.append((i,j,dim,L/F(c['scale'])**2))
 groups[c['family']].append((cid,normalized));scenario.append(dict(id=cid,status='PASS',degrees=g,edges=[sum(d[k] for d in g)//2 for k in range(3)]))
require(rows==reported,'pair rows differ');require(scenario==scenarios,'scenario rows differ')
expected=dict(cases=len(cases),valid_cases=len(cases)-2,hold_cases=2,pairs=len(rows),counts=dict(counts),scaled_topology_length_errors=sum(u!=g[0][1] for g in groups.values() for _,u in g),threshold_scale_variant_families=sum(len({tuple(scenario[i]['edges']) for i,_ in g})>1 for g in groups.values()))
require(expected==summary and expected['scaled_topology_length_errors']==0,'summary or invariance mismatch')
# Independent square lattice topology count, interior vertex degree 4 vs 8 under two policies.
for c in cases:
 if c['family'].startswith('grid'):
  n=int(c['family'][4:]);s=scenario[c['id']];require(s['edges'][:2]==[2*n*(n-1)+2*(n-1)**2,2*n*(n-1)],'lattice count incorrect')
  if n>=3:require(s['degrees'][n+1][:2]==[8,4],'interior degree mismatch')
result={'status':'PASS','audited_pairs':len(rows),'audited_cases':len(cases),'independent_method':'polygon clipping with exact squared-distance differences; explicit lattice combinatorics','counts':dict(counts)}
(R/'audit.json').write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n');print(json.dumps(result,sort_keys=True))
