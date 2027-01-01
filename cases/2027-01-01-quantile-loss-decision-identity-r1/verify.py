import csv,json,pathlib,sys
from collections import Counter
from itertools import product
root=pathlib.Path(sys.argv[1])
def code(sample):return ';'.join('%s:%s'%p for p in sample)
opts=tuple(product(range(5),[1,2]));counts=Counter()
expected=((sample,q) for n in range(1,5) for sample in product(opts,repeat=n) for q in (1,2,3))
with (root/'cases.csv').open(newline='') as f:
    recs=csv.DictReader(f)
    for sample,q in expected:
        row=next(recs)
        # Expand integer weights into individual observations, then use a
        # different algebraic expression for the same loss. Loss x16.
        expanded=[2*y for y,w in sample for _ in range(w)]
        v=[sum(4*abs(z-k)+(2*q-4)*(z-k) for z in expanded) for k in range(9)]
        best=min(v); ix=[i for i,e in enumerate(v) if e==best];amb=[t for t in range(1,5) if len({i>=2*t for i in ix})==2]
        actual=[code(sample),str(q),str(ix[0]),str(ix[-1]),str(best//2),';'.join(map(str,ix)),';'.join(map(str,amb)),str(len(amb))]
        if best%2 or list(row.values())!=actual:raise ValueError((row,actual))
        counts['cases']+=1;counts['interval_match']+=1;counts['nonunique']+=len(ix)>1;counts['threshold_decisions']+=4;counts['ambiguous_threshold_decisions']+=len(amb);counts['worlds_with_ambiguous_threshold']+=bool(amb)
        counts[f'q{q}_cases']+=1;counts[f'q{q}_nonunique']+=len(ix)>1
    if next(recs,None) is not None:raise ValueError('extra rows')
report=json.loads((root/'result.json').read_text())
if counts['cases']!=33330 or any(report[k]!=v for k,v in counts.items()):raise ValueError('summary')
print('Independent expanded weights and abs-loss oracle',counts['cases'],'rows',counts['cases']*8,'fields exact')
