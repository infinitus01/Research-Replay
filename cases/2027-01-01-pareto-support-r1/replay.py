from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
import csv, json, pathlib, sys

GRID=tuple((x,y) for x in range(4) for y in range(4))

def pareto(pool):
    return tuple(p for p in pool if not any(q != p and q[0]<=p[0] and q[1]<=p[1] for q in pool))

@lru_cache(None)
def support_interval(front):
    found=[]
    for x,y in front:
        lo,hi=F(0),F(1)
        for u,v in front:
            a=x-y-u+v; b=y-v
            if a>0: hi=min(hi,F(-b,a))
            elif a<0: lo=max(lo,F(-b,a))
            elif b>0: lo,hi=F(1),F(0)
        if lo<=hi and hi>0 and lo<1:
            found.append((x,y))
    return tuple(found)

@lru_cache(None)
def support_sweep(front):
    cuts={F(0),F(1)}
    for x,y in front:
        for u,v in front:
            if x-y-u+v:
                z=F(v-y,x-y-u+v)
                if 0<z<1: cuts.add(z)
    cuts=sorted(cuts)
    weights=set(cuts[1:-1])|{(a+b)/2 for a,b in zip(cuts,cuts[1:])}
    hits=set()
    for w in weights:
        scores={p:w*p[0]+(1-w)*p[1] for p in front}
        best=min(scores.values())
        hits.update(p for p,t in scores.items() if t==best)
    return tuple(sorted(hits))

def epsilon(pool):
    return tuple(sorted({min(q for q in pool if q[1]<=cap) for cap in range(4) if any(q[1]<=cap for q in pool)}))

def encode(points):
    return ";".join(f"{x}:{y}" for x,y in points)

def main(dest):
    dest.mkdir(parents=True,exist_ok=True)
    count=Counter()
    smallest=None
    with (dest/'worlds.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['mask','pool_count','pareto_count','weighted_support','epsilon','miss_count'])
        for mask in range(1,1<<len(GRID)):
            pool=tuple(p for j,p in enumerate(GRID) if mask>>j&1)
            front=pareto(pool); supported=support_interval(front)
            swept=support_sweep(front); eps=epsilon(pool)
            if supported!=swept or eps!=front: raise RuntimeError((mask,front,supported,swept,eps))
            missing=len(front)-len(supported)
            count['worlds']+=1;count['front_points']+=len(front);count['supported_points']+=len(supported);count['missing_occurrences']+=missing
            count['worlds_missing']+=bool(missing);count['epsilon_exact']+=eps==front
            count['independent_sweep_exact']+=supported==swept
            if missing and (smallest is None or (len(pool),mask)<(smallest[0],smallest[1])):
                smallest=(len(pool),mask,encode(pool),encode(front),encode(supported))
            w.writerow([mask,len(pool),len(front),encode(supported),encode(eps),missing])
    count['minimal_counterexample']=smallest
    (dest/'result.json').write_text(json.dumps(count,sort_keys=True,indent=2)+'\n')
    print(json.dumps(count,sort_keys=True))

if __name__=='__main__':
    main(pathlib.Path(sys.argv[1]))
