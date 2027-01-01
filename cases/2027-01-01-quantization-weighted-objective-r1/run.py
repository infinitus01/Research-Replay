import itertools,json,collections
from pathlib import Path
def require(x,m):
 if not x: raise RuntimeError(m)
X=range(-4,5); W=(0,1,4); Q=range(-2,3)
def opt(x,w):
 best=None
 for k in range(1,9):
  q=tuple(min(Q,key=lambda z:(wi*(2*xi-k*z)**2,z)) for xi,wi in zip(x,w))
  e=tuple((2*xi-k*zi)**2 for xi,zi in zip(x,q))
  key=(sum(wi*ei for wi,ei in zip(w,e)),k,q)
  if best is None or key<best[0]:best=(key,e)
 return [best[0][1],list(best[0][2]),list(best[1])]
def metrics(base,alt,w):
 e,f=base[2],alt[2];h=w[::-1]
 return [sum(e),sum(f),sum(a*b for a,b in zip(e,w)),sum(a*b for a,b in zip(f,w)),sum(a*b for a,b in zip(e,h)),sum(a*b for a,b in zip(f,h))]
def main():
 agg=collections.defaultdict(lambda:[0]*7);n=0;witness={}
 with open('rows.jsonl','w') as f:
  for x in itertools.product(X,repeat=3):
   b=opt(x,(1,1,1))
   for w in itertools.product(W,repeat=3):
    a=opt(x,w);m=metrics(b,a,w);s='positive' if all(w) else 'all_zero' if not any(w) else 'mixed_zero'
    improve=m[3]<m[2];reverse=m[5]>m[4];plain=m[1]>m[0];same=b==a
    require(m[3]<=m[2],'cal optimum');require(m[1]>=m[0],'uniform optimum')
    if len(set(w))==1 and w[0]>0:require(same,'uniform weight equals baseline')
    if w==w[::-1]:require(not reverse,'same eval weights')
    for k in (s,'all'):
     v=agg[k];terms=(1,improve,reverse,improve and reverse,plain,same,m[3]==m[2])
     for j,y in enumerate(terms):v[j]+=int(y)
    if improve and reverse:witness.setdefault(s,[x,w,b,a,m])
    f.write(json.dumps([x,w,b,a,m],separators=(',',':'))+'\n');n+=1
 Path('summary.json').write_text(json.dumps({'rows':n,'labels':['cases','cal_strict_better','holdout_strict_worse','both','plain_strict_worse','same_encoding','cal_tie'],'groups':dict(agg),'witness':witness},sort_keys=True,separators=(',',':'))+'\n')
 print(n)
if __name__=='__main__': main()
