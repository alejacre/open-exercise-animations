"""Write build/meta.json (muscles per exercise). Needs bpy."""
import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exercises import CATALOG
N=dict(quads="quadriceps",hams="hamstrings",glutes="glutes",chest="chest",delts="shoulders",tri="triceps",bi="biceps",lats="back",lowback="lower back",abs="abs",calves="calves",traps="traps",fore="forearms",reardelt="rear shoulders")
out=[]
for i,(fn,en,es,eq) in CATALOG.items():
    _,p,s,_c=fn();out.append(dict(id=i,name=en,name_es=es,equipment=eq,primary_muscles=[N[x] for x in p],secondary_muscles=[N[x] for x in s],video=f"media/{i}.mp4",gif=f"media/{i}.gif",poster=f"media/{i}.jpg"))
os.makedirs("build",exist_ok=True);json.dump(out,open("build/meta.json","w"))
