"""Restore and verify the unchanged Leo R1 ZIP from the repository text asset."""
from pathlib import Path
import base64, hashlib, zipfile

HERE = Path(__file__).resolve().parent
SRC = HERE / "archive.zip.b64"
OUT = HERE / "20261226_1630_leo_prefix_root_verified.zip"
EXPECTED = "4d8a2f3b9faf56ce987ab4e8c9d04c03b06af888d3666e1234340730ae57ee05"
raw = base64.b64decode(b"".join(SRC.read_bytes().split()), validate=True)
assert len(raw) == 689402, "Unexpected ZIP size"
assert hashlib.sha256(raw).hexdigest() == EXPECTED, "ZIP SHA-256 mismatch"
if OUT.exists():
    if OUT.read_bytes() != raw:
        raise SystemExit("Existing ZIP differs; refusing overwrite")
else:
    with OUT.open("xb") as f:
        f.write(raw)
with zipfile.ZipFile(OUT) as z:
    assert z.testzip() is None, "ZIP CRC failure"
    base = HERE / "unpacked"
    if base.exists():
        raise SystemExit("ZIP verified; unpacked already exists. Remove or rename it manually before extracting again.")
    manifest = z.read("20261226_1630_leo_prefix/SUCCESSOR.sha256").decode().splitlines()
    for row in manifest:
        digest, rel = row.split("  ", 1)
        assert hashlib.sha256(z.read("20261226_1630_leo_prefix/" + rel)).hexdigest() == digest, rel
    for n in z.namelist():
        p = Path(n)
        if p.is_absolute() or ".." in p.parts or "\\" in n or ":" in n:
            raise ValueError("Unsafe archive path")
    z.extractall(base)
print("PASS: ZIP SHA-256, CRC, and", len(manifest), "manifest files")
print("Unpacked:", base / "20261226_1630_leo_prefix")
print("Inspect the scripts first; run review.py and ROOT_AUDIT.py in that folder to replay.")
