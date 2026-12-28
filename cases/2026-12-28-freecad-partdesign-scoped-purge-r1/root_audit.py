"""Independent bitmask audit of the fixed source-derived four-object model."""
import json, itertools, hashlib, pathlib, collections, zipfile, sys

def main():
    p=pathlib.Path(sys.argv[1])
    want="58001bc728887b3c3828e8489b3d888587ae836462a8b4565f59ba8df8eae80d"
    if hashlib.sha256(p.read_bytes()).hexdigest()!=want: raise RuntimeError("archive SHA")
    with zipfile.ZipFile(p) as z:
        data=z.read("raw/results.jsonl")
    if hashlib.sha256(data).hexdigest()!="02ed316f4272da8ad81558ed881086cdb6225c55bfb84f6c78d77cc6a9e78d64": raise RuntimeError("raw SHA")
    rows=[json.loads(x) for x in data.splitlines() if x]
    keys=itertools.product(range(16),range(8),range(2),range(2),(10,20,50))
    if sorted(tuple(r["key"]) for r in rows)!=sorted(keys): raise RuntimeError("keys")
    variants=["old","candidate","scoped_before_valid","whole_after_valid","no_purge","omit_parent_touch"]
    counts=collections.Counter(); diffs=collections.Counter()
    for row in rows:
        m,p,v,b,L=row["key"]; par=p<<1
        for name in variants:
            if b: dirty,redo=0,m
            elif not v: dirty,redo={"old":0,"scoped_before_valid":m&14}.get(name,m),0
            else: dirty,redo=0,{"old":par,"candidate":(m&14)|par,"scoped_before_valid":(m&14)|par,"whole_after_valid":par,"no_purge":m|par,"omit_parent_touch":m&14}[name]
            h=[L+5 if (redo>>i)&1 or (i==0 and not b) else 15 for i in range(4)]
            expected=["accepted" if v else "rejected",dirty,redo,h]
            if row[name]!=expected: raise RuntimeError((row["key"],name,row[name],expected))
            counts[name]+=1
            if row[name]!=row["candidate"]: diffs[name]+=1
    print("PASS",len(rows),sum(counts.values()),dict(diffs))
if __name__=="__main__":main()
