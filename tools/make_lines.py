# script.json + tts/SS_LL.mp3 → lines.json (각 줄 길이)
import json,subprocess
S=json.load(open('script.json'));out=[]
for i,s in enumerate(S):
    for j,l in enumerate(s['lines']):
        fn=f"tts/{i:02d}_{j:02d}.mp3"
        d=float(subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",fn]))
        out.append({"scene":s["id"],"si":i,"li":j,"text":l,"file":fn,"dur":d})
json.dump(out,open("lines.json","w"),ensure_ascii=False,indent=1)
for o in out: print(round(o["dur"],2),o["file"],o["text"])
