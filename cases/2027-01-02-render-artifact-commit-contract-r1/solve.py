import itertools,json,hashlib,collections,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
c=json.loads((ROOT/'contract.json').read_text()); sha=lambda b:hashlib.sha256(b).hexdigest()
def dump(name,obj): (ROOT/name).write_text(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n')
class Ledger:
 def __init__(self,frame,generation,payload):
  self.frame=frame;self.current=generation;self.history={generation:payload};self.commits=0
 def commit(self,payload,gates,receipt):
  if not all(gates):return False
  if receipt!=(self.frame,self.current+1,sha(payload)):return False
  self.current+=1;self.history[self.current]=payload;self.commits+=1;return True
rows=[]
for frame,g,mode,bits,rm in itertools.product(c['frames'],c['old_generations'],c['candidate_modes'],itertools.product((False,True),repeat=4),c['receipt_modes']):
 old=f'{frame}|{g}|original'.encode();new=old if mode=='same' else f'{frame}|{g+1}|candidate'.encode();d=sha(new)
 r=(frame,g+1,d)
 if rm=='stale_generation':r=(frame,g,d)
 elif rm=='wrong_frame':r=('B' if frame=='A' else 'A',g+1,d)
 elif rm=='wrong_digest':r=(frame,g+1,sha(new+b'!'))
 l=Ledger(frame,g,old);first=l.commit(new,bits,r);retry=l.commit(new,bits,r)
 rows.append({'frame':frame,'generation':g,'mode':mode,'gates':list(bits),'receipt_mode':rm,'old_sha':sha(old),'candidate_sha':d,'receipt':list(r),'committed':first,'retry_committed':retry,'commit_count':l.commits,'prior_retained':l.history[g]==old,'current_generation':l.current,'current_sha':sha(l.history[l.current]),'save_only':bits[3],'changed_only':old!=new,'same_as_success':old==new})
with (ROOT/'cases.jsonl').open('w') as f:
 for x in rows:f.write(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n')
summary={'cases':len(rows),'valid_commit':sum(r['committed'] for r in rows),'prior_retained':sum(r['prior_retained'] for r in rows),'duplicate_retry':sum(r['retry_committed'] for r in rows),'same_byte_valid':sum(r['mode']=='same' and r['committed'] for r in rows)}
for k in ['save_only','changed_only','same_as_success']:
 summary[k]={'false_accept':sum(r[k] and not r['committed'] for r in rows),'false_reject':sum(not r[k] and r['committed'] for r in rows)}
pairs=collections.Counter()
for a,b in itertools.product((r for r in rows if r['frame']=='A'),(r for r in rows if r['frame']=='B')):
 n=int(a['committed'])+int(b['committed']);pairs[n]+=1
summary['batch']={'total':sum(pairs.values()),'complete':pairs[2],'partial':pairs[1],'none':pairs[0],'any_frame_false_complete':pairs[1]}
dump('summary.json',summary);print(json.dumps(summary,sort_keys=True))
