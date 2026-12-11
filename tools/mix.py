import json,subprocess,numpy as np
SR=48000
def load(fn):
    raw=subprocess.check_output(["ffmpeg","-v","0","-i",fn,"-f","f32le","-ac","2","-ar",str(SR),"-"])
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
TL=json.load(open("tl.json")); END=TL[-1]["end"]; N=int(END*SR)+SR
voice=np.zeros((N,2),np.float32); speech=np.zeros(N,np.float32)
for s in TL:
    for l in s["lines"]:
        a=load(l["file"]); i=int(l["t"]*SR); voice[i:i+len(a)]+=a; speech[i:i+len(a)]=1
def ma(x,k):
    c=np.cumsum(np.concatenate([[0],x])); h=k//2
    i0=np.clip(np.arange(len(x))-h,0,len(x)); i1=np.clip(np.arange(len(x))+h,0,len(x))
    return (c[i1]-c[i0])/k
k=int(0.3*SR); m=ma(ma(speech,k),k); gain=0.9-0.6*np.clip(m*1.6,0,1)
b1=load("bgm1.mp3")[:N]; bgm=np.zeros((N,2),np.float32); bgm[:len(b1)]=b1
tt=np.arange(N)/SR; bgm*=(gain*np.clip(tt/0.8,0,1)*np.clip((END-0.1-tt)/2.5,0,1))[:,None]
voice*=0.17/np.sqrt(np.mean(voice[speech>0]**2))
out=voice+bgm*0.6; pk=np.abs(out).max()
if pk>0.97: out*=0.97/pk
out=out[:int(END*SR)]
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-c:a","aac","-b:a","256k","mix.m4a"],input=out.tobytes(),check=True)
print("mixed",END)
