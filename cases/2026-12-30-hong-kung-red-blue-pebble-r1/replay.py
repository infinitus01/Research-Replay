"""Small exact red/blue pebble I/O game; Hong & Kung 1981, p.2.
Finite synthetic DAGs, two input vertices, 4 operations, one output.
"""
from itertools import combinations, product
from heapq import heappop, heappush
from collections import deque, defaultdict
import json, pathlib

def graph_roster():
    choices=[tuple(x for k in (1,2) for x in combinations(range(i),k)) for i in range(2,6)]
    out=[]
    for ops in product(*choices):
        ps=((),())+ops
        seen={5}; stack=[5]
        while stack:
            for p in ps[stack.pop()]:
                if p not in seen:seen.add(p);stack.append(p)
        if len(seen)==6:out.append(ps)
    return out

def dijkstra(ps,S):
    n=len(ps); full=(1<<n)-1
    pm=[sum(1<<p for p in v) for v in ps]
    start=(0,3); heap=[(0,*start)]; dist={start:0}
    while heap:
        cost,r,b=heappop(heap)
        if cost!=dist[(r,b)]:continue
        if b&(1<<(n-1)):return cost
        def push(rr,bb,w):
            nd=cost+w
            if nd<dist.get((rr,bb),float('inf')):
                dist[rr,bb]=nd;heappush(heap,(nd,rr,bb))
        for v in range(n):
            bit=1<<v
            if r&bit:
                push(r^bit,b,0)
                if not b&bit:push(r,b|bit,1)
            elif r.bit_count()<S:
                if b&bit:push(r|bit,b,1)
                if v>=2 and r&pm[v]==pm[v]:push(r|bit,b,0)
    return None

def oracle(ps,S):
    # independent object-based state, explicit R4 removal of either color,
    # exact final state (only blue output), 0-1 shortest paths.
    n=len(ps); start=(frozenset(),frozenset([0,1])); goal=(frozenset(),frozenset([n-1]))
    q=deque([start]); d={start:0}
    while q:
        state=q.popleft(); r,b=state
        if state==goal:return d[state]
        nxt=[]
        for v in r:nxt.extend([((r-{v},b),0),((r,b|{v}),1)])
        for v in b:nxt.append(((r,b-{v}),0))
        if len(r)<S:
            for v in b-r:nxt.append(((r|{v},b),1))
            for v in range(2,n):
                if v not in r and set(ps[v])<=r:nxt.append(((r|{v},b),0))
        for s,w in nxt:
            dd=d[state]+w
            if dd<d.get(s,float('inf')):
                d[s]=dd
                if w:q.append(s)
                else:q.appendleft(s)
    return None

def run():
    roster=graph_roster()
    ids=[i*(len(roster)-1)//63 for i in range(64)]
    data=[]
    for idx in ids:
        ps=roster[idx]; results={}
        for s in (2,3,4,5):
            a,b=dijkstra(ps,s),oracle(ps,s)
            if a!=b:raise RuntimeError((idx,s,a,b))
            results[str(s)]=a
        if any(results[str(s)] is not None and (results[str(s+1)] is None or results[str(s+1)]>results[str(s)]) for s in (2,3,4)):
            raise RuntimeError('capacity monotonicity failed')
        data.append(dict(graph_id=idx,parents=ps,edges=sum(map(len,ps)),q=results))
    by=defaultdict(list)
    for d in data:by[d['edges']].append(d)
    witnesses=[]
    for e,group in sorted(by.items()):
        for s in ('3','4'):
            valid=[v for v in group if v['q'][s] is not None]
            if valid:
                lo=min(valid,key=lambda v:v['q'][s]);hi=max(valid,key=lambda v:v['q'][s])
                if lo['q'][s]<hi['q'][s]:witnesses.append(dict(edges=e,S=int(s),low=lo,high=hi))
    return dict(full_roster=len(roster),selection='64 evenly spaced lexicographic indices; no outcome selection',graphs=data,
                checks=len(data)*4,witnesses=witnesses,unreachable_s2=sum(d['q']['2'] is None for d in data),
                capacity_improved_3to4=sum(d['q']['3'] is not None and d['q']['4']<d['q']['3'] for d in data))
if __name__=='__main__':
    res=run()
    pathlib.Path('results.json').write_text(json.dumps(res,indent=2,sort_keys=True)+'\n')
    print({k:v for k,v in res.items() if k not in ('graphs','witnesses')})
    print('first witness:',res['witnesses'][:1])
