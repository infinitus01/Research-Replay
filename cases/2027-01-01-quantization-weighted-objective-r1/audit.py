import itertools,json,collections
from pathlib import Path
def req(x,m):
 if not x:raise ValueError(m)
def main():
 data=list(map(json.loads,open('rows.jsonl')))
 codes=list(itertools.product(range(1,9),range(-2,3),range(-2,3),range(-2,3)))
 weights=list(itertools.product((0,1,4),repeat=3))
 agg=collections.defaultdict(lambda:[0]*7);n=0;witness={}
 for x in itertools.product(range(-4,5),repeat=3):
  candidates=[]
  for k,a,b,c in codes:
   v=[(2*x[0]-k*a)**2,(2*x[1]-k*b)**2,(2*x[2]-k*c)**2]
   candidates.append((k,[a,b,c],v))
  # enumeration ordered by exact tie rule, min() keeps first equal objective
  baseline=min(candidates,key=lambda c:sum(c[2]))
  for w in weights:
   r=data[n];req(r[0]==list(x) and r[1]==list(w),'roster')
   p=min(candidates,key=lambda c:c[2][0]*w[0]+c[2][1]*w[1]+c[2][2]*w[2])
   req(r[2]==list(baseline) and r[3]==list(p),'global oracle')
   e=baseline[2];f=p[2]
   values=[sum(e),sum(f),e[0]*w[0]+e[1]*w[1]+e[2]*w[2],f[0]*w[0]+f[1]*w[1]+f[2]*w[2],e[0]*w[2]+e[1]*w[1]+e[2]*w[0],f[0]*w[2]+f[1]*w[1]+f[2]*w[0]]
   req(values==r[4],'metric')
   req(values[3]<=values[2] and values[1]>=values[0],'objective')
   s='positive' if min(w)>0 else 'all_zero' if max(w)==0 else 'mixed_zero'
   better=values[3]<values[2];worse=values[5]>values[4]
   for g in ('all',s):
    vals=[1,better,worse,better and worse,values[1]>values[0],baseline==p,values[2]==values[3]]
    agg[g]=[a+int(b) for a,b in zip(agg[g],vals)]
   if better and worse:witness.setdefault(s,r)
   n+=1
 result=json.load(open('summary.json'))
 req(n==len(data)==result['rows']==19683,'count')
 req(dict(agg)==result['groups'] and witness==result['witness'],'summary')
 Path('audit.json').write_text(json.dumps({'cases':n,'candidates_each':len(codes),'weighted_oracle_candidate_scores':n*len(codes),'metric_and_tie':'PASS','aggregation':'PASS'},sort_keys=True)+'\n')
 print('PASS',n,n*len(codes))
if __name__=='__main__':main()
