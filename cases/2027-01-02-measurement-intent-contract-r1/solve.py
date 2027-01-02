import csv,itertools as it,collections,json,time
from fractions import Fraction as F
from pathlib import Path
P=Path(__file__).parent
S=json.load(open(P/'FROZEN.json'));MOD=list(S['modes']);UN=['mm','cm'];UF={'mm':F(1),'cm':F(10)}
R=['1/2','1','3/2','2','3']
def ck(x,m):
    if not x:raise RuntimeError(m)
def topology(d,a,b):
    if d==0 and a==b:return 'coincident'
    if d>a+b:return 'outside'
    if d==a+b:return 'external_tangent'
    if d<abs(a-b):return 'nested'
    if d==abs(a-b):return 'internal_tangent'
    return 'crossing'
def value(d,a,b,m):
    if m=='CENTER':return d
    if m=='RIM_MIN':return max(F(0),d-a-b,abs(a-b)-d)
    if m=='CENTER1_RIM2':return abs(d-b)
    if m=='RIM1_CENTER2':return abs(d-a)
    if m=='AXIAL_NET':return d-a-b if d>0 else None
    if m=='EXTERNAL_CLEARANCE':return d-a-b if d>a+b else None
    raise ValueError(m)
def geometry():
    for n,(d,a,b) in enumerate(it.product([F(i,2) for i in range(17)],map(F,R),map(F,R))):
        yield n,d,a,b
def request(n,d,a,b,ui,uo,m):
    v=value(d,a,b,m);return ['G%03d'%n,'v2','circle','E1','E2',m,ui,uo,'?' if v is None else str(v/UF[uo])]
def variant(n,d,a,b,ui,uo,m,name):
    e=request(n,d,a,b,ui,uo,m);r=e.copy();v=value(d,a,b,m)
    if name=='VALID':pass
    elif name=='WRONG_MODE':
        j=MOD.index(m);alt=next(MOD[(j+i)%6] for i in range(1,6) if value(d,a,b,MOD[(j+i)%6]) is not None)
        r[5]=alt;r[8]=str(value(d,a,b,alt)/UF[uo])
    elif name=='SWAPPED_ENDPOINTS':r[3],r[4]='E2','E1';r[8]=str(value(d,b,a,m)/UF[uo])
    elif name=='STALE_REVISION':r[1]='v1'
    elif name=='SAME_GEOMETRY_OTHER_ID':r[0]='H%03d'%n
    elif name=='WRONG_INPUT_UNIT':
        r[6]=UN[1-UN.index(ui)];r[8]=str(v*UF[r[6]]/UF[ui]/UF[uo])
    elif name=='WRONG_OUTPUT_UNIT_RELABEL':r[7]=UN[1-UN.index(uo)]
    elif name=='CONVERTED_OUTPUT_UNIT_NOT_REQUESTED':r[7]=UN[1-UN.index(uo)];r[8]=str(v/UF[r[7]])
    elif name=='ILLEGAL_MODE':r[5]='TANGENT'
    elif name=='INVALID_SHAPE':r[2]='line'
    elif name=='UNKNOWN_MODE':r[5]='?'
    elif name=='MISSING_SELECTION':r[4]='?'
    elif name=='UNKNOWN_REVISION':r[1]='?'
    elif name=='UNKNOWN_INPUT_UNIT':r[6]='?'
    elif name=='UNKNOWN_OUTPUT_UNIT':r[7]='?'
    elif name=='MISSING_VALUE':r[8]='?'
    elif name=='UNKNOWN_SHAPE':r[2]='?'
    elif name=='WRONG_VALUE':r[8]=str(F(r[8])+F(1,10))
    elif name=='FALLBACK_CENTER':r[5]='CENTER';r[8]=str(d/UF[uo])
    else:raise ValueError(name)
    return e,r
def judge(e,r):
    if e[8]=='?':return ('FAIL','UNKNOWN','UNKNOWN')
    bad=any(x!='?' and x!=y for x,y in zip(r,e))
    exact='FAIL' if bad else 'UNKNOWN' if '?' in r else 'PASS'
    scalar='UNKNOWN' if r[8]=='?' else 'PASS' if F(r[8])==F(e[8]) else 'FAIL'
    if r[7]=='?' or r[8]=='?':physical='UNKNOWN'
    elif r[7] not in UF:physical='FAIL'
    else:physical='PASS' if F(r[8])*UF[r[7]]==F(e[8])*UF[e[7]] else 'FAIL'
    return exact,scalar,physical
def preflight():
    # d,r1,r2,shape,plane,selection,unit,mode
    base=[F(3),F(1),F(2),'circle','same','E1|E2','mm','CENTER']
    alterations=[('NEGATIVE_D',0,F(-1)),('ZERO_RADIUS',1,F(0)),('NEG_RADIUS',2,F(-1)),('WRONG_SHAPE',3,'line'),('DIFFERENT_PLANE',4,'different'),('UNKNOWN_SHAPE',3,'?'),('UNKNOWN_RADIUS',1,'?'),('MISSING_SELECTION',5,'?'),('UNKNOWN_INPUT_UNIT',6,'?'),('UNSUPPORTED_INPUT_UNIT',6,'inch')]
    for name,i,v in alterations:
        for m in MOD:
            q=base.copy();q[7]=m;q[i]=v;yield name,q,prejudge(q)
    for name,mode in [('UNKNOWN_REQUEST_MODE','?'),('ILLEGAL_REQUEST_MODE','TANGENT')]:
        q=base.copy();q[7]=mode;yield name,q,prejudge(q)
def prejudge(q):
    d,a,b,shape,plane,sel,u,m=q
    invalid=any(x!='?' and x<0 for x in [d]) or any(x!='?' and x<=0 for x in [a,b])
    invalid|=shape not in ('circle','?') or plane not in ('same','?') or sel not in ('E1|E2','?') or u not in (*UN,'?') or m not in (*MOD,'?')
    if invalid:return 'FAIL'
    if '?' in q:return 'UNKNOWN'
    return 'FAIL' if value(d,a,b,m) is None else 'PASS'
def main():
    t0=time.monotonic();top=collections.Counter();modecounts=collections.Counter();stats=collections.defaultdict(collections.Counter);false=collections.Counter();coll=collections.Counter();coll_geom=0;acc_geom=0;witness={};ex={};ng=nr=0
    with (P/'GEOMETRY.csv').open('w',newline='') as gf,(P/'RECEIPTS.csv').open('w',newline='') as rf:
        g=csv.writer(gf,lineterminator='\n');r=csv.writer(rf,lineterminator='\n')
        g.writerow(['case','geometry','physical_d_mm','physical_r1_mm','physical_r2_mm','input_unit','raw_d','raw_r1','raw_r2','output_unit','topology','mode','defined','value','axial_diagnostic_mm'])
        r.writerow(['case','variant']+S['receipt_fields']+['strict','scalar_only','physical_value_only'])
        for n,d,a,b in geometry():
            t=topology(d,a,b);top[t]+=1
            values={m:value(d,a,b,m) for m in MOD};eq=acc=False
            for m,k in it.combinations(MOD,2):
                if values[m] is not None and values[m]==values[k]:
                    eq=True;coll[(m,k)]+=1
                    ext_eq=t=='outside' and m in ('RIM_MIN','AXIAL_NET','EXTERNAL_CLEARANCE') and k in ('RIM_MIN','AXIAL_NET','EXTERNAL_CLEARANCE')
                    if not ext_eq:
                        acc=True
                        ex.setdefault(m+'|'+k,{'d':str(d),'r1':str(a),'r2':str(b),'topology':t,'value_mm':str(values[m])})
            coll_geom+=eq;acc_geom+=acc
            for ui,uo,m in it.product(UN,UN,MOD):
                v=values[m];case=ng;ng+=1;modecounts[m+(' defined' if v is not None else ' incompatible')]+=1
                g.writerow([case,n,str(d),str(a),str(b),ui,str(d/UF[ui]),str(a/UF[ui]),str(b/UF[ui]),uo,t,m,int(v is not None),'?' if v is None else str(v/UF[uo]),str(d-a-b)])
                for name in S['variants'] if v is not None else ['FALLBACK_CENTER']:
                    exp,obs=variant(n,d,a,b,ui,uo,m,name);status=judge(exp,obs);nr+=1
                    expected='PASS' if name=='VALID' else 'UNKNOWN' if name.startswith('UNKNOWN') or name.startswith('MISSING') else 'FAIL'
                    ck(status[0]==expected,(case,name,status))
                    for lab,z in zip(('strict','scalar','physical'),status):
                        stats[name][lab+':'+z]+=1
                        if status[0]!='PASS' and z=='PASS':false[lab+':'+status[0]]+=1
                    r.writerow([case,name]+obs+list(status))
                    if name not in witness and (name!='WRONG_MODE' or status[1]=='PASS'):
                        witness[name]={'case':case,'topology':t,'geometry_mm':[str(d),str(a),str(b)],'expected':exp,'observed':obs,'status':status}
    pf=list(preflight())
    with (P/'PREFLIGHT.csv').open('w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n');wr.writerow(['case','d','r1','r2','shape','plane','selection','input_unit','mode','result'])
        for name,q,z in pf:wr.writerow([name]+list(map(str,q))+[z])
    ck(ng==10200 and nr==169320 and len(pf)==62,'row denominators')
    ck(dict(top)==S['frozen_denominators']['topology_counts'],'topologies')
    out={'geometry_pairs':425,'encoded_requests':ng,'defined_requests':sum(v for k,v in modecounts.items() if k.endswith(' defined')),'receipt_rows':nr,'topology_counts':dict(top),'mode_counts':dict(modecounts),'receipt_variant_counts':{k:dict(v) for k,v in stats.items()},'false_pass_relative_to_strict':dict(false),'preflight_counts':dict(collections.Counter(z for _,_,z in pf)),'geometry_pairs_with_equal_value_different_modes':coll_geom,'geometry_pairs_with_collision_excluding_exterior_equivalence':acc_geom,'equal_value_mode_pair_counts':{'|'.join(k):v for k,v in coll.items()},'collision_examples':ex,'receipt_witnesses':witness,'scope':'finite coplanar circular rims, exact rational semantics only; native CAD/manufacturing HOLD'}
    (P/'SUMMARY.json').write_text(json.dumps(out,indent=2))
    print('geometry',ng,'receipt',nr,'false',dict(false),'collisions',coll_geom,acc_geom,'preflight',out['preflight_counts'],'elapsed',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':main()
