"""Verify this extracted bundle then reproduce saved synthetic data exactly."""
import hashlib, os, subprocess, sys, tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
entries={}
for line in (root/'SHA256SUMS').read_text().splitlines():
    h,name=line.split('  ',1)
    require('/' not in name and '\\' not in name and name not in entries,'bad manifest name')
    entries[name]=h
expected={'CONTRACT.md','REPORT_zh-TW.md','generate.py','audit.py','replay.py','cases.csv','summary.json'}
require(set(entries)==expected,'manifest roster')
require(set(p.name for p in root.iterdir() if p.is_file())==expected|{'SHA256SUMS'},'unexpected files')
for name,h in sorted(entries.items()):
    require(hashlib.sha256((root/name).read_bytes()).hexdigest()==h,'hash mismatch '+name)
flags=['-I','-O','-B'] if sys.flags.optimize else ['-B']
with tempfile.TemporaryDirectory(prefix='qem_r1_replay_') as t:
    out=Path(t)
    subprocess.run([sys.executable,*flags,str(root/'generate.py'),'--out',str(out)],check=True,stdout=subprocess.DEVNULL)
    for name in ('cases.csv','summary.json'):
        require((root/name).read_bytes()==(out/name).read_bytes(),'replay differs '+name)
    subprocess.run([sys.executable,*flags,str(root/'audit.py'),str(out/'cases.csv')],check=True)
print('clean replay and manifest PASS')
