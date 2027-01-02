from collections import Counter,defaultdict
from itertools import product
from math import gcd, comb, factorial, prod, isqrt
from pathlib import Path
import json
def req(x,m):
 if not x:raise RuntimeError(m)
A=range(3,20);MAX=2**20
prime=bytearray(b'\x01')*MAX;prime[0:2]=b'\x00\x00'
for d in range(2,isqrt(MAX-1)+1):
 if prime[d]:prime[d*d::d]=b'\x00'*(((MAX-1-d*d)//d)+1)
def R(n,a):
 return int(format(n,f'0{a+1}b')[::-1],2)
def orb(n,a):
 C=3*2**a-n; r=R(n,a)
 return tuple(sorted({n,C,r,3*2**a-r}))
def weight(n):return n.bit_count()
def chars(n):
 req(gcd(n,30)==1,'chars domain')
 return (1 if n%8 in (1,7) else -1,1 if n%12 in (1,11) else -1,1 if n%5 in (1,4) else -1)
out=[];examples={};sparse=[];prime4=[]
for a in A:
 lo=2**a;hi=2**(a+1);vals=list(range(lo+1,hi,2))
 residue={m:Counter(n%m for n in vals) for m in (30,210)}
 p_res={m:Counter(n%m for n in vals if prime[n]) for m in (30,210)}
 sizes=Counter();pc=Counter();eligible=Counter();passes={m:0 for m in (3,30,210)};allfail3=0;full=0;exp={m:0.0 for m in (30,210)}
 def expected(o,m):
  groups=Counter(n%m for n in o);v=1.
  for c,k in groups.items():
   N=residue[m][c];P=p_res[m][c]
   if P<k:return 0.
   for j in range(k):v*=((P-j)/(N-j))
  return v
 for n in vals:
  r=R(n,a);c=3*lo-n;rc=R(c,a)
  req(R(r,a)==n and 3*lo-c==n and rc==3*lo-r,'group')
  req(n+c==3*lo and r+rc==3*lo and weight(n)==weight(r) and weight(n)+weight(c)==a+3,'invariants')
  req((n%3==0)==(r%3==0)==(c%3==0)==(rc%3==0),'mod3')
  if n!=min(n,r,c,rc):continue
  o=tuple(sorted({n,r,c,rc}));sizes[len(o)]+=1
  if len(o)!=4:continue
  K=sum(prime[x] for x in o);pc[K]+=1
  if all(x%3==0 for x in o):allfail3+=1
  for m in (3,30,210):
   if all(gcd(x,m)==1 for x in o):passes[m]+=1
  if K==4:
   full+=1
   if len(prime4)<8:prime4.append({'a':a,'orbit':o})
  if K not in examples:examples[K]={'a':a,'orbit':o,'isprime':[bool(prime[x]) for x in o]}
  for m in (30,210):exp[m]+=expected(o,m)
 for b in range(1,(a+1)//2):
  n=lo+2**b+1;o=orb(n,a);K=sum(prime[x] for x in o)
  sparse.append({'a':a,'b':b,'orbit':o,'primes':K,'size':len(o),'full4':len(o)==4 and K==4})
 out.append({'a':a,'members':len(vals),'orbit_sizes':dict(sorted(sizes.items())),'four_orbits':sizes[4],'mod3_all_fail':allfail3,'four_orbits_by_prime_count':dict(sorted(pc.items())),'four_orbit_eligible':passes,'four_orbits_all_prime':full,'stratified_expected_all_prime':exp})
verts=defaultdict(list)
for n in range(1,120):
 if gcd(n,120)==1:verts[chars(n)].append(n)
req(len(verts)==8 and all(len(x)==4 for x in verts.values()),'120 residues')
witness=[]
for v,rs in sorted(verts.items()):
 p=next(n for n in range(7,MAX,2) if gcd(n,30)==1 and chars(n)==v and prime[n])
 cc=next(n for n in range(7,MAX,2) if gcd(n,30)==1 and chars(n)==v and not prime[n])
 witness.append({'vector':v,'residues_mod120':rs,'prime':p,'composite':cc})
balanced=[]
for v in [(-1,-1,-1),(1,1,1)]:
 balanced.extend(([(n,v) for n in range(7,MAX,2) if gcd(n,30)==1 and chars(n)==v and not prime[n]])[:4])
# sum zero over 8 labelled samples; each of 3 coordinates must have exactly four + signs.
zero_count=comb(8,4)**3;full_count=factorial(8)
# sign vectors with m=0, choose odd gaps 1 and even gaps 2.
seq=[]
for bits in product((1,2),repeat=7):
 if all(x==2 for x in bits):continue
 sums=[];mods=[];ints=[]
 for j in range(7):
  g=bits[j:]+bits[:j];e=0;v=1;s=1
  for i in g:e+=i;v+=2**e;s+=(-1)**e
  sums.append(s);mods.append(v%3);ints.append(v)
 seq.append({'gaps':bits,'sums':sums,'mods3':mods,'integer_values':ints,'nonzero_sum':all(s!=0 for s in sums),'survive_mod3':all(x!=0 for x in mods)})
z=sum(x['nonzero_sum'] for x in seq);actual=sum(x['survive_mod3'] for x in seq)
result={'scope':'finite; a=3..19; bit endpoints fixed; nonprime Jacobi geometry not Frobenius proof','floors':out,'totals':{'members':sum(x['members'] for x in out),'orbits':{str(k):sum(x['orbit_sizes'].get(k,0) for x in out) for k in (1,2,4)},'four_orbits_all_prime':sum(x['four_orbits_all_prime'] for x in out),'four_orbits_by_prime_count':{k:sum(x['four_orbits_by_prime_count'].get(k,0) for x in out) for k in range(5)},'four_orbit_eligible':{m:sum(x['four_orbit_eligible'][m] for x in out) for m in (3,30,210)},'mod3_all_fail':sum(x['mod3_all_fail'] for x in out),'stratified_expected_all_prime':{m:sum(x['stratified_expected_all_prime'][m] for x in out) for m in (30,210)}},'examples_by_prime_count':examples,'first_prime_quartets':prime4,'sparse':{'tested':len(sparse),'full4':[x for x in sparse if x['full4']],'rows':sparse},'characters':{'witnesses':witness,'zero_sum_ordered_with_replacement':zero_count,'all_vertices_ordered':full_count,'ratio':full_count/zero_count,'balanced_incomplete_distinct_composites':balanced},'cyclic':{'tested':len(seq),'formula_zero_only':z,'mod3_actual':actual,'lost_nonzero_multiple':[x for x in seq if x['nonzero_sum'] and not x['survive_mod3']],'rows':seq}}
Path(__file__).with_name('RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ('totals','examples_by_prime_count','first_prime_quartets','characters')},indent=2));print('sparse full4',result['sparse']['full4']);print('cyclic',z,actual)
