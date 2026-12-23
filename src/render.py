"""Render one exercise:  python src/render.py <id> [--frames 30] [--width 640] [--at 0,1] [--out build]"""
import os,sys,math,argparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
ap=argparse.ArgumentParser();ap.add_argument("id");ap.add_argument("--frames",type=int,default=30);ap.add_argument("--width",type=int,default=640);ap.add_argument("--at");ap.add_argument("--out",default="build/frames")
a=ap.parse_args()
from exercises import *
f,prim,sec,(cam,at,lens)=CATALOG[a.id][0]();look(prim,sec,1 if a.width<500 else 2);studio(cam,at,lens,(a.width,a.width*9//16),12 if a.width<500 else 24)
ts=[float(x) for x in a.at.split(",")] if a.at else [(1-math.cos(math.pi*i/(a.frames-1)))/2 for i in range(a.frames)]
d=os.path.join(os.path.abspath(a.out),a.id);os.makedirs(d,exist_ok=True)
for i,t in enumerate(ts):
    P=f(t);pose(P);e=max(P[l+q]["err"] for l in("arm","leg") for q in"LR")
    if e>.012:print(f"REACH {a.id} s={t:.2f} "+" ".join(f"{l}{q}={P[l+q]['err']:.3f}" for l in("arm","leg") for q in"LR"))
    S.render.filepath=os.path.join(d,("t" if a.at else "f")+f"{i:03d}.png");bpy.ops.render.render(write_still=True)
