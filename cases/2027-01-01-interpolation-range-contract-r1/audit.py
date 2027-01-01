import csv,json
from pathlib import Path
p=Path(__file__).resolve().parent
def check(x):
 if not x: raise RuntimeError('audit discrepancy')
rows=list(csv.DictReader((p/'cases.csv').open()))
S=json.loads((p/'result.json').read_text())
expected=sum((2*B+1)**2*8 for B in range(1,9))
check(len(rows)==expected==S['cases'])
total_bad=masked=clipped=0
seen=set()
for r in rows:
 B,a,b,n=map(int,(r[k] for k in ('B','a','b','n')))
 key=(B,a,b,n);check(key not in seen);seen.add(key)
 absdiff=abs(b-a); clip=absdiff>B; bad=(n-1) if clip else 0
 # Independent error magnitude: recurrence of residual numerator E_i = i*(absdiff-B)_+.
 # The two endpoint-pinned sequences differ at every interior position iff clip.
 test={'endpoint':1,'range':1,'monotone':1,'exact':int(not bad),'reverse':int(not bad),'masked_by_basic':int(bool(bad)),'clipped':int(clip),'wrong_samples':bad}
 check(all(int(r[k])==v for k,v in test.items()))
 total_bad+=bad; masked+=bool(bad);clipped+=clip
# For integer ordered endpoints on length 2B+1, distance>B count B*(B+1)
check(clipped==sum(B*(B+1)*8 for B in range(1,9)))
check(masked==sum(B*(B+1)*7 for B in range(1,9)))
check(total_bad==sum(B*(B+1)*28 for B in range(1,9)))
check((S['wrong_samples'],S['masked_by_basic'],S['clipped'])==(total_bad,masked,clipped))
print(f'PASS independent integer count and per-row flags: {len(rows)} rows; {total_bad} wrong interior samples')
