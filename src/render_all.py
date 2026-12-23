"""Render every exercise, four at a time. Finished ones are skipped."""
import ast,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__))
t=ast.parse(open(os.path.join(here,"exercises.py")).read())
ids=next([k.value for k in n.value.keys] for n in t.body if isinstance(n,ast.Assign) and getattr(n.targets[0],"id","")=="CATALOG")
def run(i):
    if os.path.exists(f"build/frames/{i}/f029.png"):return
    os.makedirs("build",exist_ok=True)
    with open(f"build/{i}.log","w") as log:r=subprocess.run([sys.executable,os.path.join(here,"render.py"),i],stdout=log,stderr=log)
    print("ok  " if r.returncode==0 and os.path.exists(f"build/frames/{i}/f029.png") else "FAIL",i,flush=True)
with ThreadPoolExecutor(4) as p:list(p.map(run,ids))
print(sum(os.path.exists(f"build/frames/{i}/f029.png") for i in ids),"of",len(ids))
