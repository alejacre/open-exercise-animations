"""Write build/meta.json (muscles per exercise). Needs bpy."""
import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exercises import CATALOG,MISTAKES
import muscles
N=dict(quads="quadriceps",hams="hamstrings",glutes="glutes",chest="chest",delts="shoulders",tri="triceps",bi="biceps",lats="back",lowback="lower back",abs="abs",calves="calves",traps="traps",fore="forearms",reardelt="rear shoulders",adductors="adductors",abs2="obliques",shins="shins")
out=[]
for i,(fn,en,es,eq) in CATALOG.items():
    _,p,s,(cam,at,lens)=fn();out.append(dict(id=i,name=en,name_es=es,equipment=eq,primary_muscles=[N[x] for x in p],secondary_muscles=[N[x] for x in s],video=f"media/{i}.mp4",gif=f"media/{i}.gif",poster=f"media/{i}.jpg",model=f"3d/{i}.glb",mistakes=[dict(id=m[0],name=m[1],name_es=m[2],model=f"3d/{i}--{m[0]}.glb") for m in MISTAKES.get(i,[])],camera=dict(position=[cam[0],cam[2],-cam[1]],target=[at[0],at[2],-at[1]],lens=lens)))
os.makedirs("build",exist_ok=True);json.dump(out,open("build/meta.json","w"))
os.makedirs("3d",exist_ok=True);json.dump([N.get(g) for g,_,_ in muscles.M.values()],open("3d/muscles.json","w"))
