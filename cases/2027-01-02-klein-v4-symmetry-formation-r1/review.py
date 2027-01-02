from collections import Counter
from itertools import product
from math import gcd,comb,isqrt,factorial
from pathlib import Path
import json
p=Path(__file__).resolve().parent
d=json.loads((p/'RESULT.json').read_text())
def req(x,m):
 if not x:raise RuntimeError(m)
# Independent prime oracle: trial division by small primes found without the candidate sieve.
small=[q for q in range(2,1025) if all(q%i for i in range(2,isqrt(q)+1))]
def isp(n):
 return n>=2 and all(n%q for q in small if q*q<=n)
def circle(n,a):
 s=bin(n)[2:];req(len(s)==a+1,'width')
 c='1'+s[1:-1].translate(str.maketrans('01','10'))+'1'
 return tuple(sorted(set(map(lambda x:int(x,2),(s,s[::-1],c,c[::-1])))))
# direct orbit enumeration label each separately, using alternative string transform.
full_cnt=Counter();sparse=[]
for a in range(3,20):
 vals=range(2**a+1,2**(a+1),2)
 # classify each member exactly once, then aggregate each four-orbit.
 p_by_n={n:isp(n) for n in vals}
 r=next(x for x in d['floors'] if x['a']==a)
 sz=Counter();k_cnt=Counter();filtered=Counter();zero3=0
 rs={m:Counter(n%m for n in vals) for m in (30,210)}
 ps={m:Counter(n%m for n in vals if p_by_n[n]) for m in (30,210)}
 expectation={30:0.,210:0.}
 for n in vals:
  o=circle(n,a)
  if n!=o[0]:continue
  sz[str(len(o))]+=1
  if len(o)!=4:continue
  k_cnt[str(sum(p_by_n[x] for x in o))]+=1
  zero3+=int(all(x%3==0 for x in o))
  for m in (3,30,210):filtered[str(m)]+=int(all(gcd(x,m)==1 for x in o))
  for m in (30,210):
   prob=1.
   for q,k in Counter(x%m for x in o).items():
    prob*=comb(ps[m][q],k)/comb(rs[m][q],k)
   expectation[m]+=prob
 req(dict(sz)==r['orbit_sizes'] and dict(k_cnt)==r['four_orbits_by_prime_count'] and {str(m):filtered[str(m)] for m in (3,30,210)}==r['four_orbit_eligible'] and zero3==r['mod3_all_fail'],('floor',a))
 # Burnside and stabilizers, independent of orbit construction
 nbits=a-1;fr=2**((nbits+1)//2);frc=2**(nbits//2) if nbits%2==0 else 0
 req(sz['2']==(fr+frc)//2 and sz['4']==(2**nbits-fr-frc)//4,('Burnside',a))
 for m in (30,210):req(abs(expectation[m]-r['stratified_expected_all_prime'][str(m)])<1e-9,('conditional expectation',a,m))
 for b in range(1,(a+1)//2):
  o=circle(2**a+2**b+1,a)
  if len(o)==4 and all(p_by_n[x] for x in o):sparse.append((a,b,o))
 full_cnt.update(k_cnt)
req([{'a':a,'b':b,'orbit':list(o),'primes':4,'size':4,'full4':True} for a,b,o in sparse]==d['sparse']['full4'],'sparse')
# Jacobi algorithm independent of residue-table rules.
def jacobi(a,n):
 req(n%2 and n>0,'jacobi domain')
 a%=n;s=1
 while a:
  while a%2==0:
   a//=2
   if n%8 in (3,5):s=-s
  a,n=n,a
  if a%4==n%4==3:s=-s
  a%=n
 return s if n==1 else 0
checks=0
for w in d['characters']['witnesses']:
 for n in w['residues_mod120']+[w['prime'],w['composite']]:
  req([jacobi(x,n) for x in (2,3,5)]==w['vector'],'Jacobi')
  checks+=1
 req(isp(w['prime']) and not isp(w['composite']),'witness prime')
for n,v in d['characters']['balanced_incomplete_distinct_composites']:
 req(not isp(n) and [jacobi(x,n) for x in (2,3,5)]==v,'balanced witness')
req(d['characters']['zero_sum_ordered_with_replacement']==comb(8,4)**3 and d['characters']['all_vertices_ordered']==factorial(8),'balanced seq')
# Recheck mod3 all rotations via direct running powers from integer exponents.
counts=Counter()
for bits in product((1,2),repeat=7):
 if bits==(2,)*7:continue
 vals=[]
 for j in range(7):
  a=1;e=0;sig=1
  for g in bits[j:]+bits[:j]:e+=g;a+=2**e;sig+=1 if e%2==0 else -1
  vals.append((a,sig))
 counts['actual']+=all(n%3 for n,s in vals)
 counts['zero_only']+=all(s for n,s in vals)
req(counts['actual']==21 and counts['zero_only']==28,'cyclic')
out={'status':'PASS','floors':17,'primality_trial_members':524284,'burnside_checks':17,'stratified_null_checks':34,'jacobi_checks':checks,'sparse_full4':len(sparse),'cyclic_cases':127,'counts':dict(counts)}
(p/'REVIEW.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
