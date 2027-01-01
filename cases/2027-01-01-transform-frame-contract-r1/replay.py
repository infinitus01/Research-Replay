import itertools,json,csv
from pathlib import Path
def req(ok,msg):
    if not ok:raise SystemExit("FAIL "+msg)
P=[(1,2,3),(3,2,3),(1,5,3),(1,2,8)]
V=[(1,0,0),(0,1,0),(2,-1,3)]
T=[(0,0,0),(1,2,3),(-2,4,0),(5,0,-1),(-3,-2,6)]
def tr(x,p,s,t,w=1):return tuple(s[i]*x[p[i]]+w*t[i] for i in range(3))
def det(p,s):return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))*s[0]*s[1]*s[2]
def dist(a,b):return sum((x-y)**2 for x,y in zip(a,b))
def shape(q):return tuple(dist(q[i],q[j]) for i,j in itertools.combinations(range(4),2))
def inverse(y,p,s,t):
    result=[0]*3
    for i in range(3):result[p[i]]=s[i]*(y[i]-t[i])
    return tuple(result)
maps=[]; hom_point=hom_vec=inv=0
for p,s,t in itertools.product(itertools.permutations(range(3)),itertools.product((-1,1),repeat=3),T):
    q=tuple(tr(x,p,s,t) for x in P)
    d=det(p,s)
    req(shape(q)==shape(P),"distance")
    req(all(inverse(y,p,s,t)==x for x,y in zip(P,q)),"inverse")
    inv+=1
    hom_point+=sum(tr(x,p,s,t,0)!=y for x,y in zip(P,q))
    hom_vec+=sum(tr(x,p,s,t,1)!=tr(x,p,s,t,0) for x in V)
    maps.append((p,s,t,q,d))
out=Path(__file__).parent
counts=dict(total=0,same_shape=0,same_abs_volume=0,same_orientation=0,same_labelled=0,same_shape_wrong_label=0,same_orientation_wrong_label=0)
with (out/'maps.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['perm','sign','translation','q0','q1','q2','q3','det'])
    for p,s,t,q,d in maps:
        w.writerow([';'.join(map(str,x)) for x in (p,s,t,*q)]+[d])
for a,b in itertools.product(maps,repeat=2):
    sa=shape(a[3])==shape(b[3]); va=abs(a[4]*30)==abs(b[4]*30); ori=a[4]==b[4]; same=a[3]==b[3]
    for key,val in zip(counts,[True,sa,va,ori,same,sa and not same,ori and not same]):counts[key]+=val
counts.update(point_wrong_w=hom_point,vector_wrong_w=hom_vec,inverse_pass=inv)
req(counts["same_labelled"]==240,"uniqueness")
(out/'summary.json').write_text(json.dumps(counts,sort_keys=True,indent=2)+'\n');print(json.dumps(counts,sort_keys=True))
