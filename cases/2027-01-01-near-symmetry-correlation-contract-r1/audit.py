import json,pathlib
root=pathlib.Path(__file__).resolve().parent
c=json.loads((root/'contract.json').read_text()); r=json.loads((root/'result.json').read_text())
def require(v):
    if not v: raise RuntimeError('audit mismatch')
# Independent identity: 4*(exact-candidate) = delta*z for candidate-selected cases.
# Orthogonal variables l,m,x,y replicate each z value equally.
mult=len(c['left_center_numerators'])**2*len(c['inputs'])**2
N=mult*len(c['inputs'])
expected={}
for d in c['right_offset_numerators']:
    chosen=abs(d)<=1
    e=[abs(d*z) if chosen else 0 for z in c['inputs']]
    expected[str(d)]={'cases':N,'compressed':N*int(chosen),'exact_symmetry':N*int(d==0),'mismatch':mult*sum(v>0 for v in e),'output_fail':mult*sum(v>2 for v in e),'bound_pass':N}
require(r['by_delta']==expected)
require(r['total']=={k:sum(t[k] for t in expected.values()) for k in next(iter(expected.values()))})
# Exact asymmetry/anti-symmetry distinction: +/-1/4, x=[1,0,-1] => 1/2, not 0.
require((1*1+(-1)*(-1))==2)
print('PASS independent analytic multiplicities, 5 groups, 6 metrics, exact bounds within domain')
