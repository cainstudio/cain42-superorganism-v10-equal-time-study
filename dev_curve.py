import sys,json,collections
from v10_lib import *
P={(d.name,b):(d,prepare(d,b)) for b in (200,201) for d in all_v9_domains()}
# parity: at V9 settings the edited core must equal V9-CTRL-1 behaviour
acc=collections.defaultdict(lambda:[0,0,0.0,0,0])
with open("dev_curve.jsonl","w") as fh:
  for B in (1600,4000,10000,25000):
    for arm in ("G3","BF_NO_CLUE","ONE_CLUE","V8_HUMAN4","SELECTED6","RANDOM6_0"):
      for sc in ((1,) if arm=="G3" else (1,B/1600) if B>1600 else (1,)):
        for mg in ((None,) if arm!="G3" else (420,)if B==1600 else (420,int(420*B/1600))):
          tot=[0,0,0.0,0,0]
          for d,p in P.values():
            e=evaluate(d,p,p["tasks"]["eval"],arm,B,sc,max_goals=mg)
            e.update(domain=d.name,goals=mg); fh.write(json.dumps(e)+"\n")
            for i,k in enumerate(("solved","n","cpu_s","ops","fp")): tot[i]+=e[k]
          print(f"B={B:6d} {arm:11s} scale={sc:<5.1f} goals={mg} {100*tot[0]/tot[1]:5.1f}% fp={tot[4]} cpu/task={1000*tot[2]/tot[1]:6.1f}ms ops/task={tot[3]/tot[1]:.0f}",flush=True)
