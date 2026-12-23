"""Encode build/ frames into media/, and write catalog.json and the README table. Needs ffmpeg."""
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
BG="0xE9EAE7";ff=["ffmpeg","-v","error","-y"]
C=json.load(open("build/meta.json"))
def enc(e):
    k=e["id"];hold=3
    seq=list(range(30))+[29]*hold+list(range(28,0,-1))+[0]*hold
    open(f"build/{k}.txt","w").write("".join(f"file 'frames/{k}/f{i:03d}.png'\nduration 0.05\n" for i in seq))
    subprocess.run([*ff,"-f","lavfi","-i",f"color={BG}:s=640x360:r=20","-f","concat","-i",f"build/{k}.txt","-filter_complex","[1]fps=20[a];[0][a]overlay=shortest=1:format=auto,format=yuv420p","-c:v","libx264","-crf","20","-preset","slow","-movflags","+faststart",f"media/{k}.mp4"],check=True)
    subprocess.run([*ff,"-i",f"media/{k}.mp4","-vf","fps=10,scale=320:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=none",f"media/{k}.gif"],check=True)
    subprocess.run([*ff,"-ss","0.9","-i",f"media/{k}.mp4","-frames:v","1","-q:v","3",f"media/{k}.jpg"],check=True)
with ThreadPoolExecutor(6) as t:list(t.map(enc,C))
json.dump(dict(license="CC0-1.0",count=len(C),width=640,height=360,exercises=C),open("catalog.json","w"),indent=1,ensure_ascii=False)
rows=[C[i:i+3] for i in range(0,len(C),3)]
tb="<table>\n"+"\n".join("<tr>"+"".join(f'<td align="center" width="33%"><a href="{e["video"]}"><img src="{e["gif"]}" alt="{e["name"]}" width="260"></a><br>{e["name"]}</td>' for e in r)+"</tr>" for r in rows)+"\n</table>"
s=open("README.md").read();a,b="<!-- table -->","<!-- /table -->"
s=s[:s.index(a)+len(a)]+"\n"+tb+"\n"+s[s.index(b):]
open("README.md","w").write(s)
