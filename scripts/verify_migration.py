"""Validate original-tree mapping (structure only; no scientific rerun)."""
import argparse
import csv
import subprocess
from pathlib import Path
root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--ref", default="HEAD", help="Migration snapshot commit to validate.")
args = parser.parse_args()
def tree(ref):
    out = subprocess.check_output(["git","-C",str(root),"ls-tree","-r","-z",ref])
    ans = {}
    for entry in out.split(b"\0"):
        if not entry:
            continue
        left,path = entry.decode("utf-8").split("\t",1)
        mode,typ,sha = left.split(" ")
        if typ == "blob":
            ans[path] = sha
    return ans
base = "99bbd1751c73c0777bf30daf3606d25decb1e2e3"
old = tree(base)
current = tree(args.ref)
registry = subprocess.check_output(["git","-C",str(root),"show",args.ref+":reports/ARTIFACT_REGISTRY.csv"],text=True)
rows = list(csv.DictReader(registry.splitlines()))
assert len(rows) == len(old) == 2241
assert {r["original_path"] for r in rows} == set(old)
for r in rows:
    assert old[r["original_path"]] == r["original_blob_sha"],r["original_path"]
    if r["action"] == "archive_only":
        continue
    dest = r["destination"]
    assert dest in current,dest
    if r["action"] != "updated":
        assert current[dest] == r["original_blob_sha"],dest
print("PASS: all 2,241 originals mapped; unmodified blobs match. Updated paths explicitly recorded.")
