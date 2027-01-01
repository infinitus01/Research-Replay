import itertools,csv,json,pathlib,sys
from collections import Counter
OPTIONS=tuple((y,w) for y in range(5) for w in (1,2))
QUANTILES=(1,2,3)

def loss(sample,q,k):
    return sum(w*(q*(2*y-k) if 2*y>=k else (4-q)*(k-2*y)) for y,w in sample)

def weighted_interval(sample,q):
    mass=Counter()
    for y,w in sample:mass[y]+=w
    target=q*sum(mass.values());levels=sorted(mass);cum=0
    for j,y in enumerate(levels):
        cum+=4*mass[y]
        if cum>target:return 2*y,2*y
        if cum==target:return 2*y,2*levels[j+1]
    raise ValueError('unreachable')

def run(dest):
    dest.mkdir(parents=True,exist_ok=True); counts=Counter();example=None
    with (dest/'cases.csv').open('w',newline='') as f:
        out=csv.writer(f);out.writerow(['sample','q_num','lo2','hi2','loss8','grid_optima','ambiguous_thresholds','threshold_count'])
        for n in range(1,5):
            for sample in itertools.product(OPTIONS,repeat=n):
                for q in QUANTILES:
                    lo,hi=weighted_interval(sample,q)
                    costs=[loss(sample,q,k) for k in range(9)];best=min(costs);opts=[k for k,v in enumerate(costs) if v==best]
                    if opts!=list(range(lo,hi+1)):raise ValueError((sample,q,opts,lo,hi))
                    ambiguous=[t for t in range(1,5) if lo<2*t<=hi]
                    row=[';'.join(f'{y}:{w}' for y,w in sample),q,lo,hi,best,';'.join(map(str,opts)),';'.join(map(str,ambiguous)),len(ambiguous)]
                    out.writerow(row)
                    counts['cases']+=1;counts['interval_match']+=1;counts['nonunique']+=lo<hi;counts['threshold_decisions']+=4;counts['ambiguous_threshold_decisions']+=len(ambiguous);counts['worlds_with_ambiguous_threshold']+=bool(ambiguous)
                    counts[f'q{q}_cases']+=1;counts[f'q{q}_nonunique']+=lo<hi
                    if ambiguous and example is None:example=row
    counts['first_example']=example
    (dest/'result.json').write_text(json.dumps(counts,sort_keys=True,indent=2)+'\n')
    print(json.dumps(counts,sort_keys=True))

if __name__=='__main__':run(pathlib.Path(sys.argv[1]))
