import csv,json,itertools,pathlib,sys
from collections import Counter
root=pathlib.Path(sys.argv[1])
grid=list(itertools.product(range(4),repeat=2))
counts=Counter()
def enc(xs):return ';'.join(f'{x}:{y}' for x,y in xs)
with (root/'worlds.csv').open(newline='') as f:
    for mask,row in enumerate(csv.DictReader(f),1):
        pool=[p for bit,p in enumerate(grid) if mask&(1<<bit)]
        front=[];lowest=4
        for p in pool:
            if p[1]<lowest:
                front.append(p);lowest=p[1]
        hull=[]
        for p in front:
            while len(hull)>=2:
                a,b=hull[-2:]
                cross=(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
                if cross<0:hull.pop()
                else:break
            hull.append(p)
        expected=[str(mask),str(len(pool)),str(len(front)),enc(hull),enc(front),str(len(front)-len(hull))]
        if list(row.values())!=expected: raise ValueError((mask,expected,row))
        counts['worlds']+=1;counts['front_points']+=len(front);counts['supported_points']+=len(hull);counts['missing_occurrences']+=len(front)-len(hull);counts['worlds_missing']+=len(front)>len(hull)
if counts['worlds']!=65535:raise ValueError('coverage')
report=json.loads((root/'result.json').read_text())
for field,v in counts.items():
    if report[field]!=v:raise ValueError(field)
print('independent monotone records and lower hull:',counts['worlds'],'worlds;',counts['worlds']*6,'fields; exact')
