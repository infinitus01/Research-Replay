import csv, json, sys, itertools, copy
from collections import Counter
from pathlib import Path

def require(ok,message):
    if not ok:raise ValueError(message)
def expected_rows():
    out={}
    for cols,rows in [(2,2),(2,3),(3,2),(3,3),(4,3),(4,4),(5,4)]:
      points=[(x,y) for y in range(0,2*rows+1,2) for x in range(0,2*cols+1,2)]
      idx={p:i for i,p in enumerate(points)}
      for mode in range(2):
        fs=[]
        for x,y in itertools.product(range(cols),range(rows)):
            A,B,C,D=(idx[p] for p in ((2*x,2*y),(2*x+2,2*y),(2*x+2,2*y+2),(2*x,2*y+2)))
            fs.extend(((A,B,C),(C,D,A)) if mode==0 or (x+y)%2==0 else ((A,B,D),(B,C,D)))
        pairs=sorted({tuple(sorted(pair)) for f in fs for pair in itertools.combinations(f,2)})
        ref=Counter()
        for y in (0,2*rows):
            for x in range(2*cols):ref[((x,y),(x+1,y))]+=1
        for x in (0,2*cols):
            for y in range(2*rows):ref[((x,y),(x,y+1))]+=1
        for left,right in pairs:
            a,b=points[left],points[right]
            for label,dest in [('M',tuple((p+q)//2 for p,q in zip(a,b))),('U',a),('V',b)]:
                mm=points.copy();mm[left]=dest
                ff=[]
                for face in fs:
                    g=[left if t==right else t for t in face]
                    if len(set(g))==3:ff.append(g)
                vals=[]
                for f in ff:
                    xx,yy=zip(*(mm[i] for i in f))
                    vals.append(sum(xx[i]*yy[(i+1)%3]-yy[i]*xx[(i+1)%3] for i in range(3)))
                ec=Counter(tuple(sorted(e)) for f in ff for e in itertools.combinations(f,2))
                remaining=[set(f) for f in ff]
                connected=[]
                while remaining:
                    cc=remaining.pop()
                    changed=True
                    while changed:
                        changed=False
                        for i in reversed(range(len(remaining))):
                            if cc & remaining[i]:
                                cc |= remaining.pop(i);changed=True
                    connected.append(cc)
                nverts=len(set(itertools.chain.from_iterable(ff)))
                covered=Counter();off=False
                for (i,j),count in ec.items():
                    if count!=1:continue
                    (x,y),(X,Y)=mm[i],mm[j]
                    if x==X and x in (0,2*cols) and y!=Y:
                        for yy in range(min(y,Y),max(y,Y)):covered[((x,yy),(x,yy+1))]+=1
                    elif y==Y and y in (0,2*rows) and x!=X:
                        for xx in range(min(x,X),max(x,X)):covered[((xx,y),(xx+1,y))]+=1
                    else:off=True
                bpass=not off and covered==ref
                # Separately evaluate original point-to-plane distance sum for p=(0,0,1,0).
                z2=0
                cost=sum(z2*z2 for f in fs for end in (left,right) if end in f)
                result={'nx':cols,'ny':rows,'pattern':mode,'u':left,'v':right,'target':label,'x2':dest[0],'y2':dest[1],'qem':cost,'faces':len(ff),'deleted':len(fs)-len(ff),'negative':sum(x<0 for x in vals),'zero':sum(x==0 for x in vals),'area2':sum(vals),'expected_area2':8*cols*rows,'overfull':sum(v>2 for v in ec.values()),'components':len(connected),'euler':nverts-len(ec)+len(ff),'boundary':int(bpass)}
                result['gate']=int(all((all(v>0 for v in vals),sum(vals)==8*cols*rows,not any(n>2 for n in ec.values()),len(connected)==1,result['euler']==1,bpass)))
                key=(cols,rows,mode,left,right,label);require(key not in out,'duplicate expected');out[key]=result
    return out
def validate(rr,expected):
    keys=set()
    for raw in rr:
        row={k:(v if k=='target' else int(v)) for k,v in raw.items()}
        ident=tuple(row[k] for k in ('nx','ny','pattern','u','v','target'))
        require(ident not in keys,'duplicate');keys.add(ident)
        require(ident in expected,'unknown key')
        require(row==expected[ident],f'field mismatch: {ident}')
    require(keys==set(expected),'missing keys')
def main():
    rr=list(csv.DictReader(Path(sys.argv[1] if len(sys.argv)>1 else 'cases.csv').open()))
    expected=expected_rows();validate(rr,expected)
    mutations=[]
    for name in ('missing','duplicate','target','cost','gate'):
        v=copy.deepcopy(rr)
        if name=='missing':v.pop()
        elif name=='duplicate':v.append(v[0])
        elif name=='target':v[0]['x2']=str(int(v[0]['x2'])+1)
        elif name=='cost':v[0]['qem']='1'
        else:v[0]['gate']=str(1-int(v[0]['gate']))
        try: validate(v,expected)
        except ValueError:mutations.append(name)
        else:raise RuntimeError(f'tamper was accepted: {name}')
    print(json.dumps({'checked':len(rr),'all_metrics_match':True,'tamper_rejected':mutations},sort_keys=True))
if __name__=='__main__':main()
