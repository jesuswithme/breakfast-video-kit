import json
CFG=json.load(open("config.json"))
def disp(s):
    for a,b in CFG.get("disp",[]): s=s.replace(a,b)
    return s
L=json.load(open("lines.json"))
LEAD={"intro":1.6,"menu":0.6,"thanks":0.9,"outro":0.5,"verse":1.2,"bless":0.5}; GAP=0.25; TAIL={"outro":0.4,"verse":1.6,"bless":2.6}
scenes=[];t=0.0;cur=None
for l in L:
    if cur is None or cur["id"]!=l["scene"]:
        if cur: cur["end"]=t+TAIL.get(cur["id"],0.4); t=cur["end"]
        cur={"id":l["scene"],"start":round(t,3),"lines":[]}; scenes.append(cur)
        t+=LEAD.get(l["scene"],1.0)
    cur["lines"].append({"t":round(t,3),"e":round(t+l["dur"],3),"text":disp(l["text"]),"file":l["file"]})
    t+=l["dur"]+GAP
cur["end"]=round(t-GAP+TAIL[cur["id"]],3)
for s in scenes: s["end"]=round(s["end"],3)
json.dump(scenes,open("tl.json","w"),ensure_ascii=False,indent=1)
for s in scenes: print(s["id"],s["start"],s["end"],[(x["t"],x["e"]) for x in s["lines"]])
print("TOTAL",scenes[-1]["end"])
