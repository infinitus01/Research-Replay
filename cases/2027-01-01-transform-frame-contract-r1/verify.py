import csv,json
from pathlib import Path
D=Path(__file__).parent
def req(ok,msg):
    if not ok:raise SystemExit("FAIL "+msg)
def parse(s):return tuple(int(v) for v in s.split(';'))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
ids=set();detc={-1:0,1:0};nz=0;rows=list(csv.DictReader((D/'maps.csv').open()))
for r in rows:
    q=[parse(r['q'+str(i)]) for i in range(4)]
    v=[sub(x,q[0]) for x in q[1:]]
    # Recover columns using known independent labelled anchor differences.
    cols=[]
    for b,scale in zip(v,[2,3,5]):
        req(all(x%scale==0 for x in b),"integer column")
        cols.append(tuple(x//scale for x in b))
    req([dot(c,c) for c in cols]==[1]*3 and all(dot(cols[i],cols[j])==0 for i,j in [(0,1),(0,2),(1,2)]),"orthogonality")
    t=tuple(q[0][i]-sum(cols[j][i]*[1,2,3][j] for j in range(3)) for i in range(3))
    perm=tuple(next(j for j in range(3) if cols[j][i]) for i in range(3))
    sign=tuple(cols[perm[i]][i] for i in range(3))
    req((perm,sign,t)==tuple(parse(r[k]) for k in ('perm','sign','translation')),"semantic frame")
    det=dot(cross(cols[0],cols[1]),cols[2]);req(det==int(r['det']),"oriented volume")
    detc[det]+=1;nz+=t!=(0,0,0)
    ids.add((tuple(cols),t))
n=len(rows);req(n==len(ids)==240 and detc=={-1:120,1:120},"unique maps")
ori=sum(x*x for x in detc.values())
expected=dict(total=n*n,same_shape=n*n,same_abs_volume=n*n,same_orientation=ori,same_labelled=n,same_shape_wrong_label=n*n-n,same_orientation_wrong_label=ori-n,point_wrong_w=4*nz,vector_wrong_w=3*nz,inverse_pass=n)
got=json.loads((D/'summary.json').read_text());req(got==expected,"summary")
print("PASS independent landmark reconstruction, 240 distinct maps, orientation and counts",got)
