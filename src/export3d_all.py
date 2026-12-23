"""Export the body, every exercise and every mistake for the 3D viewer. Run src/meta.py first."""
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
C=json.load(open("build/meta.json"));jobs=[["body"]]+[[e["id"]] for e in C]+[[e["id"],m["id"]] for e in C for m in e["mistakes"]]
def run(a):
    f="3d/"+"--".join(a)+".glb"
    r=subprocess.run([sys.executable,"src/export3d.py",*a],capture_output=True,text=True)
    if r.returncode or not os.path.exists(f):print("FAIL",a,r.stderr[-300:])
with ThreadPoolExecutor(4) as t:list(t.map(run,jobs))
print(sum(os.path.exists("3d/"+"--".join(a)+".glb") for a in jobs),"of",len(jobs))
