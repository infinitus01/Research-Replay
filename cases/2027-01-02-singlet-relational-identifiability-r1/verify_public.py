import json,shutil,subprocess,sys,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
jobs=[
    ("prefix_law_probe.py","prefix_law_results.json",[],False,False),
    ("r12_glue.py","R12_glue_result.json",["CONTRACT_R12.json"],True,False),
    ("r20_cone.py","R20_cone_result.json",[],False,False),
    ("A14_erased_observer.js","A14_erased_observer.json",[],False,True),
]
for src,out,inputs,elapsed,stdout_json in jobs:
    with tempfile.TemporaryDirectory(prefix="relational-replay-") as t:
        tmp=Path(t)
        for f in [src,*inputs]: shutil.copyfile(here/f,tmp/f)
        cmd=["node",src] if stdout_json else [sys.executable,src]
        result=subprocess.run(cmd,cwd=tmp,check=True,capture_output=True,text=True,timeout=300)
        actual=json.loads(result.stdout) if stdout_json else json.loads((tmp/out).read_text())
        expected=json.loads((here/out).read_text())
        if elapsed:
            actual.pop("elapsed_s",None); expected.pop("elapsed_s",None)
        if actual != expected: raise RuntimeError(f"Mismatch: {out}")
        print("PASS",out,"(elapsed_s ignored)" if elapsed else "(exact JSON)")
print("PASS all 4 finite replays")
