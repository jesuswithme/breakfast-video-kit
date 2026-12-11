# 사용법: python3 verify.py 01_00 02_00 ...  → 받아쓰기 + 단어 시작 시각(dt, nameT 계산용)
import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",compute_type="int8")
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.check_output(["ffmpeg","-v","0","-i",f"tts/{f}.mp3","-f","f32le","-ac","1","-ar","16000","-"]),np.float32)
    for s in m.transcribe(a,language="ko",word_timestamps=True)[0]:
        print(f,s.text); print([(w.word,round(w.start,2)) for w in s.words])
