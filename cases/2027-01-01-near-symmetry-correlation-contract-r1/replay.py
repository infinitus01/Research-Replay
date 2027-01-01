import itertools,json,pathlib,hashlib
from collections import Counter
from fractions import Fraction
root=pathlib.Path(__file__).resolve().parent
c=json.loads((root/'contract.json').read_text())
def require(v):
    if not v: raise RuntimeError('verification failed')
tot=Counter(); groups={}
for l,m,d in itertools.product(c['left_center_numerators'],c['left_center_numerators'],c['right_offset_numerators']):
    for x,y,z in itertools.product(c['inputs'],repeat=3):
        exact=sum(w*v for w,v in zip((Fraction(l,4),Fraction(m,4),Fraction(l+d,4)),(x,y,z)))
        chosen=abs(d)<=1
        result=Fraction(l*(x+z)+m*y,4) if chosen else exact
        err=abs(result-exact)
        bound=Fraction(abs(d)*max(abs(x),abs(y),abs(z)),4) if chosen else Fraction(0)
        require(err<=bound)
        flags={'cases':True,'compressed':chosen,'exact_symmetry':d==0,'mismatch':err!=0,'output_fail':err>Fraction(1,2),'bound_pass':err<=bound}
        g=groups.setdefault(str(d),Counter())
        for k,v in flags.items():
            tot[k]+=int(v);g[k]+=int(v)
out={'total':dict(tot),'by_delta':{k:dict(v) for k,v in groups.items()},'example':{'weights':['1/4','0','1/2'],'input':[0,0,16],'true':'8','approx':'4','error':'4'}}
print(json.dumps(out,sort_keys=True,indent=2))
