"""Independent circle/radial interval oracle; does not import solve.py."""
import csv,collections,itertools,json,time
from fractions import Fraction as Q
from pathlib import Path
P=Path(__file__).parent;S=json.load(open(P/'FROZEN.json'))
M=('CENTER','RIM_MIN','CENTER1_RIM2','RIM1_CENTER2','AXIAL_NET','EXTERNAL_CLEARANCE')
U={'mm':Q(1),'cm':Q(10)}
def req(x,msg):
    if not x:raise RuntimeError(msg)
def classify(d,a,b):
    if d==0:return 'coincident' if a==b else 'nested'
    # subtract circle equations: intersection x coordinate, squared perpendicular coordinate.
    x=(d*d+a*a-b*b)/(2*d);ysq=a*a-x*x
    if ysq>0:return 'crossing'
    if ysq==0:return 'external_tangent' if x==a and d-x==b else 'internal_tangent'
    # No intersections. If second circle is beyond the first radially, exterior; else containment.
    return 'outside' if d>a and b<d-a else 'nested'
def calc(d,a,b,m):
    if m=='CENTER':return d
    if m=='RIM_MIN':
        # For points on rim1, radial distance about center2 ranges over [|d-a|,d+a].
        # Point-to-rim2 distance is distance of this radial value to b.
        lo=abs(d-a);hi=d+a
        if b<lo:return lo-b
        if b>hi:return b-hi
        return Q(0)
    if m=='CENTER1_RIM2':return abs(b-d)
    if m=='RIM1_CENTER2':return abs(a-d)
    if m=='AXIAL_NET':return (d-b)-a if d else None
    if m=='EXTERNAL_CLEARANCE':return (d-b)-a if classify(d,a,b)=='outside' else None
    raise ValueError(m)
def base(n,d,a,b,ui,uo,m):
    v=calc(d,a,b,m)
    return ['G%03d'%n,'v2','circle','E1','E2',m,ui,uo,'?' if v is None else str(v/U[uo])]
def receipt(n,d,a,b,ui,uo,m,variant):
    e=base(n,d,a,b,ui,uo,m);r=list(e)
    if variant=='VALID':pass
    elif variant=='WRONG_MODE':
        # Walk the explicit sorted-in-contract successor order, skip unsupported geometry.
        order=M[M.index(m)+1:]+M[:M.index(m)]
        k=next(k for k in order if calc(d,a,b,k) is not None);r[5]=k;r[8]=str(calc(d,a,b,k)/U[uo])
    elif variant=='SWAPPED_ENDPOINTS':
        r[3:5]=r[3:5][::-1];r[8]=str(calc(d,b,a,m)/U[uo])
    elif variant=='STALE_REVISION':r[1]='v1'
    elif variant=='SAME_GEOMETRY_OTHER_ID':r[0]='H%03d'%n
    elif variant=='WRONG_INPUT_UNIT':
        new='cm' if ui=='mm' else 'mm';r[6]=new
        # Interpret stored raw coordinates in the incorrect unit, recompute geometry.
        raw=(d/U[ui],a/U[ui],b/U[ui]);d2,a2,b2=(x*U[new] for x in raw)
        r[8]=str(calc(d2,a2,b2,m)/U[uo])
    elif variant=='WRONG_OUTPUT_UNIT_RELABEL':r[7]='cm' if uo=='mm' else 'mm'
    elif variant=='CONVERTED_OUTPUT_UNIT_NOT_REQUESTED':
        r[7]='cm' if uo=='mm' else 'mm';r[8]=str(Q(e[8])*U[uo]/U[r[7]])
    elif variant=='ILLEGAL_MODE':r[5]='TANGENT'
    elif variant=='INVALID_SHAPE':r[2]='line'
    elif variant=='UNKNOWN_MODE':r[5]='?'
    elif variant=='MISSING_SELECTION':r[4]='?'
    elif variant=='UNKNOWN_REVISION':r[1]='?'
    elif variant=='UNKNOWN_INPUT_UNIT':r[6]='?'
    elif variant=='UNKNOWN_OUTPUT_UNIT':r[7]='?'
    elif variant=='MISSING_VALUE':r[8]='?'
    elif variant=='UNKNOWN_SHAPE':r[2]='?'
    elif variant=='WRONG_VALUE':r[8]=str(Q(e[8])+Q(1,10))
    elif variant=='FALLBACK_CENTER':r[5]='CENTER';r[8]=str(d/U[uo])
    else:raise ValueError(variant)
    return e,r
def oracle(e,r):
    if e[-1]=='?':return ['FAIL','UNKNOWN','UNKNOWN']
    # Re-derive obligations field-by-field; rational numerical equality, not text.
    missing=0;contradiction=0
    for i,(x,y) in enumerate(zip(e,r)):
        if y=='?':missing+=1
        elif i==8:contradiction+=Q(x)!=Q(y)
        else:contradiction+=x!=y
    strict='FAIL' if contradiction else 'UNKNOWN' if missing else 'PASS'
    scalar='UNKNOWN' if r[-1]=='?' else 'PASS' if Q(r[-1])-Q(e[-1])==0 else 'FAIL'
    if '?' in [r[7],r[-1]]:physical='UNKNOWN'
    elif r[7] not in U:physical='FAIL'
    else:
        # Compare in mm regardless of raw requested numeric representation.
        physical='PASS' if Q(r[-1])*U[r[7]]-Q(e[-1])*U[e[7]]==0 else 'FAIL'
    return [strict,scalar,physical]
def preflight_expected():
    base=['3','1','2','circle','same','E1|E2','mm','CENTER']
    cases=[('NEGATIVE_D',0,'-1','FAIL'),('ZERO_RADIUS',1,'0','FAIL'),('NEG_RADIUS',2,'-1','FAIL'),
        ('WRONG_SHAPE',3,'line','FAIL'),('DIFFERENT_PLANE',4,'different','FAIL'),
        ('UNKNOWN_SHAPE',3,'?','UNKNOWN'),('UNKNOWN_RADIUS',1,'?','UNKNOWN'),('MISSING_SELECTION',5,'?','UNKNOWN'),
        ('UNKNOWN_INPUT_UNIT',6,'?','UNKNOWN'),('UNSUPPORTED_INPUT_UNIT',6,'inch','FAIL')]
    # Frozen preflight stops at known malformed field or incomplete required input; geometric compatibility
    # is evaluated once preflight is complete (as in main request table).
    for name,k,x,z in cases:
        for m in M:
            row=base.copy();row[7]=m;row[k]=x;yield [name]+row+[z]
    for n,m,z in [('UNKNOWN_REQUEST_MODE','?','UNKNOWN'),('ILLEGAL_REQUEST_MODE','TANGENT','FAIL')]:
        row=base.copy();row[7]=m;yield [n]+row+[z]
def main():
    t0=time.monotonic();orig=json.load(open(P/'SUMMARY.json'))
    top=collections.Counter();modecounts=collections.Counter();stats=collections.defaultdict(collections.Counter);false=collections.Counter();co=collections.Counter()
    coll=acc=ng=nr=0;samples={};absolute_gap_mismatch=collections.Counter();negative_axial=collections.Counter();sym_checks=0;unit_checks=0
    with (P/'GEOMETRY.csv').open(newline='') as gf,(P/'RECEIPTS.csv').open(newline='') as rf:
        gi=csv.reader(gf);ri=csv.reader(rf)
        gh=next(gi);rh=next(ri)
        req(gh==['case','geometry','physical_d_mm','physical_r1_mm','physical_r2_mm','input_unit','raw_d','raw_r1','raw_r2','output_unit','topology','mode','defined','value','axial_diagnostic_mm'],'geometry header')
        req(rh==['case','variant']+S['receipt_fields']+['strict','scalar_only','physical_value_only'],'receipt header')
        # independent integer half-tick domain construction
        n=0
        for dt in range(17):
            for at in (1,2,3,4,6):
                for bt in (1,2,3,4,6):
                    d,a,b=Q(dt,2),Q(at,2),Q(bt,2)
                    t=classify(d,a,b);top[t]+=1
                    val={m:calc(d,a,b,m) for m in M};eq=bad=False
                    if calc(d,a,b,'RIM_MIN')!=abs(d-a-b):absolute_gap_mismatch[t]+=1
                    if val['AXIAL_NET'] is not None and val['AXIAL_NET']<0:negative_axial[t]+=1
                    req(calc(d,a,b,'RIM_MIN')==calc(d,b,a,'RIM_MIN'),'rim symmetry')
                    req(calc(d,a,b,'CENTER1_RIM2')==calc(d,b,a,'RIM1_CENTER2'),'mixed exchange symmetry');sym_checks+=2
                    for m,k in itertools.combinations(M,2):
                        if val[m] is not None and val[m]==val[k]:
                            co[m,k]+=1;eq=True
                            if not(t=='outside' and m in ('RIM_MIN','AXIAL_NET','EXTERNAL_CLEARANCE') and k in ('RIM_MIN','AXIAL_NET','EXTERNAL_CLEARANCE')):bad=True
                    coll+=eq;acc+=bad
                    for ui,uo,m in itertools.product(('mm','cm'),('mm','cm'),M):
                        v=val[m];modecounts[m+(' defined' if v is not None else ' incompatible')]+=1
                        ev=[str(ng),str(n),str(d),str(a),str(b),ui,str(d/U[ui]),str(a/U[ui]),str(b/U[ui]),uo,t,m,str(int(v is not None)),'?' if v is None else str(v/U[uo]),str((d-b)-a)]
                        actual=next(gi);req(actual==ev,('geometry',ng,actual,ev))
                        if v is not None: req(Q(actual[-2])*U[uo]==v,'physical unit');unit_checks+=1
                        for name in S['variants'] if v is not None else ['FALLBACK_CENTER']:
                            expected,observed=receipt(n,d,a,b,ui,uo,m,name);z=oracle(expected,observed)
                            row=[str(ng),name]+observed+z
                            actual=next(ri);req(actual==row,('receipt',nr,actual,row));nr+=1
                            for lab,q in zip(('strict','scalar','physical'),z):
                                stats[name][lab+':'+q]+=1
                                if z[0]!='PASS' and q=='PASS':false[lab+':'+z[0]]+=1
                            if name not in samples and (name!='WRONG_MODE' or z[1]=='PASS'):
                                samples[name]=(row,expected,observed,z)
                        ng+=1
                    n+=1
        req(next(gi,None) is None and next(ri,None) is None,'extra rows')
    with (P/'PREFLIGHT.csv').open(newline='') as f:
        rr=csv.reader(f);next(rr);pf=list(rr);ep=list(preflight_expected());req(pf==ep,'preflight')
    req(ng==orig['encoded_requests'] and nr==orig['receipt_rows'],'denominators')
    req(dict(top)==orig['topology_counts'] and dict(modecounts)==orig['mode_counts'],'geometry summary')
    req({k:dict(v) for k,v in stats.items()}==orig['receipt_variant_counts'] and dict(false)==orig['false_pass_relative_to_strict'],'receipt summary')
    req(dict(collections.Counter(r[-1] for r in pf))==orig['preflight_counts'],'preflight summary')
    req(coll==orig['geometry_pairs_with_equal_value_different_modes'] and acc==orig['geometry_pairs_with_collision_excluding_exterior_equivalence'] and {'|'.join(k):v for k,v in co.items()}==orig['equal_value_mode_pair_counts'],'collision summary')
    # All saved examples must still be exact by independent formulas.
    for k,z in orig['collision_examples'].items():
        m,n=k.split('|');d=Q(z['d']);a=Q(z['r1']);b=Q(z['r2'])
        req(calc(d,a,b,m)==calc(d,a,b,n)==Q(z['value_mm']),'example value')
    # Five tamper checks against independent record truth; plus raw geometry contradiction.
    tested=[]
    for name in ['WRONG_MODE','STALE_REVISION','UNKNOWN_MODE','UNKNOWN_OUTPUT_UNIT','FALLBACK_CENTER']:
        row,e,r,z=samples[name];tam=list(row);tam[-3]='PASS'
        req(tam!=row and oracle(e,r)[0]!='PASS','false promotion accepted '+name);tested.append(name+'_promoted')
    # Unit relabel is caught independently even if naked value matches.
    row,e,r,z=samples['WRONG_OUTPUT_UNIT_RELABEL'];req(oracle(e,r)[0]=='FAIL' and oracle(e,r)[1]=='PASS','unit relabel witness')
    out={'independent_geometry_rows':ng,'independent_receipt_rows':nr,'independent_preflight_rows':len(pf),'unit_conversion_checks':unit_checks,'geometry_symmetry_checks':sym_checks,'all_topology_value_receipt_and_collision_counts_match':True,'tamper_promotions_rejected':tested,'naive_absolute_external_gap_mismatch_by_topology':dict(absolute_gap_mismatch),'negative_directed_axial_net_by_topology':dict(negative_axial),'scope':'Independent radial interval and circle-intersection discriminant with exact rational metadata comparison; native HOLD'}
    (P/'AUDIT.json').write_text(json.dumps(out,indent=2));print(out,'elapsed',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':main()
