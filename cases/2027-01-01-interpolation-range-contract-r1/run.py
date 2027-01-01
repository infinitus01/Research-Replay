from fractions import Fraction
import json,csv,sys
from pathlib import Path
p=Path(__file__).resolve().parent
def need(x):
    if not x: raise RuntimeError("invariant violated")
counts={k:0 for k in ['cases','samples','endpoint_pass','range_pass','monotone_pass','exact_pass','reverse_pass','masked_by_basic','clipped','wrong_samples']}
rows=[]
for B in range(1,9):
 for a in range(-B,B+1):
  for b in range(-B,B+1):
   for n in range(1,9):
    d=max(-B,min(B,b-a))
    exact=[Fraction((n-i)*a+i*b,n) for i in range(n+1)]
    cand=[Fraction(a*n+i*d,n) for i in range(n+1)]
    cand[-1]=Fraction(b)
    rev=[Fraction(b*n-i*d,n) for i in range(n+1)];rev[-1]=Fraction(a)
    ep=cand[0]==a and cand[-1]==b
    ran=all(min(a,b)<=v<=max(a,b) for v in cand)
    mono=all((y-x)*(b-a)>=0 for x,y in zip(cand,cand[1:]))
    same=cand==exact
    rs=cand==rev[::-1]
    bad=sum(x!=y for x,y in zip(cand,exact))
    flags=[ep,ran,mono,same,rs,ep and ran and mono and not same,d!=b-a]
    for k,v in zip(['endpoint_pass','range_pass','monotone_pass','exact_pass','reverse_pass','masked_by_basic','clipped'],flags):counts[k]+=v
    counts['cases']+=1;counts['samples']+=n+1;counts['wrong_samples']+=bad
    rows.append([B,a,b,n,*map(int,flags),bad])
with (p/'cases.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['B','a','b','n','endpoint','range','monotone','exact','reverse','masked_by_basic','clipped','wrong_samples']);w.writerows(rows)
(p/'result.json').write_text(json.dumps(counts,sort_keys=True,indent=2)+'\n',encoding='utf-8')
print(json.dumps(counts,sort_keys=True))
