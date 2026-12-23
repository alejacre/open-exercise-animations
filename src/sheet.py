import subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
ids=sys.argv[2:];py=sys.executable
def r(i):
    p=subprocess.run([py,"src/render.py",i,"--at","0,1","--width","320"],capture_output=True,text=True);o=p.stdout+p.stderr
    return "\n".join(l for l in o.splitlines() if l.startswith("REACH") or "Error" in l)
for x in T(6).map(r,ids):
    if x:print(x)
f=[f"build/frames/{i}/t00{k}.png" for i in ids for k in(0,1)]
n=len(ids);cols=4;subprocess.run(["ffmpeg","-v","error","-y",*sum((["-i",x] for x in f),[]),"-filter_complex","".join(f"[{i}]" for i in range(len(f)))+f"xstack=inputs={len(f)}:fill=0xE9EAE7:layout="+"|".join(f"{(j%cols)*320}_{(j//cols)*180}" for j in range(len(f)))+"[a];color=0xE9EAE7:s=1280x%d[b];[b][a]overlay=shortest=1"%(-(-len(f)//cols)*180),"-frames:v","1",sys.argv[1]],check=True)
