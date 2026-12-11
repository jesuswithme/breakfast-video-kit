s=open("tpl.html").read().replace("__TL__",open("tl.json").read()).replace("__CFG__",open("config.json").read())
open("index.html","w").write(s)
