import json,os,re
os.chdir(os.getenv("MAKEFUN_INPUT_DIR","/input"))
f=os.listdir()[0]
n,mood,hist,msg=json.load(open(f,"rb")).values()
W=lambda s:re.findall(r"\w+",s)
N=lambda s:[w for w in W(s) if w[0].isupper() and w!="I"]
m=set(W(msg.lower()))
r=[x for h in hist if h[0]=="u" and m&{w for w in W(h.lower())[1:] if len(w)>2} for x in N(h)]
w="yay hug nap safe vent hype alone game".split()["hstxgelb".index(mood[2*(mood<"b")])]
reply=" ".join([n+",",w,*dict.fromkeys(r)])+"!"
if [W(h.lower())[1:] for h in hist if h[0]=="c"][-1:]==[W(reply.lower())]:
 reply=reply[:-1]+" oh!"
open("../output/"+f[:-2]+"out","w").write(json.dumps({"reply":reply,"remember":[*dict.fromkeys(N(msg))]}))
