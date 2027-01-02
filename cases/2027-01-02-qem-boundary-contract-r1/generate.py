import argparse, csv, itertools, json
from pathlib import Path
from collections import Counter, defaultdict
SIZES=[(2,2),(2,3),(3,2),(3,3),(4,3),(4,4),(5,4)]
FIELDS=['nx','ny','pattern','u','v','target','x2','y2','qem','faces','deleted','negative','zero','area2','expected_area2','overfull','components','euler','boundary','gate']
def mesh(nx,ny,pattern):
    xy={j*(nx+1)+i:(2*i,2*j) for j in range(ny+1) for i in range(nx+1)}
    faces=[]
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i;b=a+1;c=a+nx+1;d=c+1
            faces += [(a,b,d),(a,d,c)] if pattern==0 or (i+j)%2==0 else [(a,b,c),(b,d,c)]
    return xy,faces
def edges(fs):
    return Counter(tuple(sorted(pair)) for face in fs for pair in zip(face,face[1:]+face[:1]))
def det(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def boundary_pass(xy,ec,w,h):
    sides=defaultdict(list)
    for (u,v),k in ec.items():
        if k!=1:continue
        (x,y),(X,Y)=xy[u],xy[v]
        if y==Y==0:sides[0].append(tuple(sorted((x,X))))
        elif y==Y==h:sides[1].append(tuple(sorted((x,X))))
        elif x==X==0:sides[2].append(tuple(sorted((y,Y))))
        elif x==X==w:sides[3].append(tuple(sorted((y,Y))))
        else:return False
    for side,end in enumerate((w,w,h,h)):
        pos=0
        for a,b in sorted(sides[side]):
            if a!=pos or b<=a:return False
            pos=b
        if pos!=end:return False
    return True
def components(ec):
    adjacency=defaultdict(set)
    for u,v in ec:adjacency[u].add(v);adjacency[v].add(u)
    remaining=set(adjacency);n=0
    while remaining:
        n+=1; stack=[min(remaining)]
        while stack:
            p=stack.pop()
            if p not in remaining: continue
            remaining.remove(p);stack.extend(adjacency[p]&remaining)
    return n,len(adjacency)
def metric_form(fs,u,v,target):
    # Explicit 4x4 accumulated Q. Each incident face contributes p p^T to its endpoint.
    p=(0,0,1,0)
    Q=[[0]*4 for _ in range(4)]
    for identity in (u,v):
        for face in fs:
            if identity in face:
                for i,j in itertools.product(range(4),repeat=2):Q[i][j]+=p[i]*p[j]
    q=(*target,0,1)
    return sum(q[i]*Q[i][j]*q[j] for i,j in itertools.product(range(4),repeat=2))
def rows():
    for nx,ny in SIZES:
      for pattern in (0,1):
        xy,fs=mesh(nx,ny,pattern);expected=8*nx*ny
        for u,v in sorted(edges(fs)):
          x,y=xy[u];X,Y=xy[v]
          for label,target in [('U',(x,y)),('V',(X,Y)),('M',((x+X)//2,(y+Y)//2))]:
            qem=metric_form(fs,u,v,target)
            newxy={**xy,u:target}
            tentative=[tuple(u if i==v else i for i in face) for face in fs]
            ff=[face for face in tentative if len(set(face))==3]
            dd=[det(*(newxy[i] for i in face)) for face in ff]
            ec=edges(ff);overfull=sum(k>2 for k in ec.values())
            neg=sum(d<0 for d in dd);zero=sum(d==0 for d in dd);area=sum(dd)
            comp,nverts=components(ec);euler=nverts-len(ec)+len(ff)
            b=boundary_pass(newxy,ec,2*nx,2*ny)
            good=neg==zero==overfull==0 and area==expected and comp==1 and euler==1 and b
            yield dict(zip(FIELDS,(nx,ny,pattern,u,v,label,*target,qem,len(ff),len(fs)-len(ff),neg,zero,area,expected,overfull,comp,euler,int(b),int(good))))
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',default='.');a=p.parse_args()
    dest=Path(a.out);dest.mkdir(parents=True,exist_ok=True)
    rr=list(rows())
    with (dest/'cases.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\n');writer.writeheader();writer.writerows(rr)
    summary={'total':len(rr),'zero_qem':sum(r['qem']==0 for r in rr),'gate_pass':sum(r['gate'] for r in rr),'gate_fail':sum(not r['gate'] for r in rr),'fail_boundary':sum(not r['boundary'] for r in rr),'fail_area':sum(r['area2']!=r['expected_area2'] for r in rr),'fail_negative':sum(r['negative']>0 for r in rr),'fail_zero':sum(r['zero']>0 for r in rr),'fail_overfull':sum(r['overfull']>0 for r in rr),'fail_components':sum(r['components']!=1 for r in rr),'fail_euler':sum(r['euler']!=1 for r in rr)}
    for name in ('gate','boundary','area2','negative','zero'):
        summary['example_'+name+'_fail']=next((r for r in rr if (r[name]!=0 if name in ('negative','zero') else r[name]!=r['expected_area2'] if name=='area2' else not r[name])),None)
    (dest/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    print(json.dumps(summary,sort_keys=True))
if __name__=='__main__':main()
