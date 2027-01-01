import pathlib,json,hashlib,itertools,sys,collections
p=pathlib.Path(__file__).resolve().parent
f=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else p/'cases.jsonl'
manifest=json.loads((p/'contract.json').read_text())
rows=[json.loads(line) for line in f.read_text().splitlines()]
# Independent oracle: derive permitted input tuple set by a Cartesian truth table.
valid={(f,g,m,15,'exact') for f in 'AB' for g in (1,2) for m in ('same','different')}
expected={(f,g,m,k,r) for f in 'AB' for g in (1,2) for m in ('same','different') for k in range(16) for r in ('exact','stale_generation','wrong_frame','wrong_digest')}
seen=set();counts=collections.Counter();per_frame=collections.Counter();controls=collections.Counter()
def check(x,msg):
 if not x:raise SystemExit('FAIL '+msg)
for r in rows:
 f,g,m,rm=r['frame'],r['generation'],r['mode'],r['receipt_mode'];k=sum(2**i for i,v in enumerate(r['gates']) if v);key=(f,g,m,k,rm)
 check(key in expected and key not in seen,'identity');seen.add(key)
 old=(f+'|'+str(g)+'|original').encode('ascii');new=old if m=='same' else (f+'|'+str(g+1)+'|candidate').encode('ascii')
 h0=hashlib.new('sha256',old).hexdigest();h1=hashlib.new('sha256',new).hexdigest();right=key in valid
 receipt_f,receipt_g,receipt_h=r['receipt'];check((receipt_f,receipt_g,receipt_h)==({'wrong_frame':('B' if f=='A' else 'A')}.get(rm,f),g if rm=='stale_generation' else g+1,hashlib.new('sha256',new+b'!').hexdigest() if rm=='wrong_digest' else h1),'bound receipt')
 check(r['old_sha']==h0 and r['candidate_sha']==h1,'payload identity');check(r['committed']==right and r['commit_count']==int(right) and not r['retry_committed'],'commit/retry');check(r['prior_retained'] and r['current_generation']==g+int(right) and r['current_sha']==(h1 if right else h0),'preservation/current')
 expect_ctrl={'save_only':bool(k&8),'changed_only':m=='different','same_as_success':m=='same'}
 for n,v in expect_ctrl.items():
  check(r[n]==v,'control');controls[n,'fa']+=int(v and not right);controls[n,'fr']+=int(not v and right)
 counts['commit']+=int(right);counts['same']+=int(right and m=='same');per_frame[f,'all']+=1;per_frame[f,'pass']+=int(right)
check(seen==expected,'coverage')
s=json.loads((p/'summary.json').read_text());a,b=per_frame['A','all'],per_frame['B','all'];x,y=per_frame['A','pass'],per_frame['B','pass'];partial=x*(b-y)+(a-x)*y
want={'cases':len(expected),'valid_commit':counts['commit'],'prior_retained':len(expected),'duplicate_retry':0,'same_byte_valid':counts['same'],'batch':{'total':a*b,'complete':x*y,'partial':partial,'none':(a-x)*(b-y),'any_frame_false_complete':partial}}
for n in ('save_only','changed_only','same_as_success'):want[n]={'false_accept':controls[n,'fa'],'false_reject':controls[n,'fr']}
check(s==want,'summary');out={'status':'PASS','rows':len(seen),'batch_pairs':a*b,'method':'independent truth-table set + payload digest + analytic batch counts, no import of solver'}
if len(sys.argv)==1:(p/'audit.json').write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps(out,sort_keys=True))
