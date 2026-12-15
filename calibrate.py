"""Choose one budget per arm and time level so all arms use equal CPU time. Calibration seeds only (210-212)."""
import json,math
from v10_lib import *
import guard
print(guard.check())
ARMS=["G3","BF_NO_CLUE","ONE_CLUE","V8_HUMAN4","SELECTED6","RANDOM6_0"]
P=[(d,prepare(d,b)) for b in (210,211,212) for d in all_v9_domains()]; N=sum(len(p["tasks"]["eval"]) for _,p in P)
def ms(arm,B):
    B=int(B); t=0
    for d,p in P:
        e=evaluate(d,p,p["tasks"]["eval"],arm,B,max(1,B/1600)); t+=e["cpu_s"]+e["discovery_s"]
    return 1000*t/N
out={}
for level,T,start in (("short",26,3000),("long",65,18000)):
    for arm in ARMS:
        B=start*(0.5 if arm in("SELECTED6","RANDOM6_0","V8_HUMAN4") else 1); pts=[]
        for _ in range(4):
            m=ms(arm,B); pts.append((math.log(B),math.log(m)))
            if abs(m/T-1)<.02: break
            if len(pts)>1 and abs(pts[-1][0]-pts[-2][0])>.02:
                s=(pts[-1][1]-pts[-2][1])/(pts[-1][0]-pts[-2][0]); s=min(2,max(.35,s))
            else: s=.6
            B=math.exp(math.log(B)+(math.log(T)-math.log(m))/s)
        best=min(pts,key=lambda q:abs(q[1]-math.log(T)))
        out[f"{level}:{arm}"]={"budget":round(math.exp(best[0])),"target_ms":T,"calibration_ms":round(math.exp(best[1]),2)}
        print(level,arm,out[f"{level}:{arm}"],flush=True)
json.dump(out,open("BUDGETS.json","w"),indent=1)
