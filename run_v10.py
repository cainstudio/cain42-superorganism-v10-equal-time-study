#!/usr/bin/env python3
"""V10 confirmatory run. Resumable: finished batches are skipped. Stops between batches if space is low."""
import json,time
from v10_lib import *
import guard
ARMS=["G3","BF_NO_CLUE","ONE_CLUE","V8_HUMAN4","SELECTED6","RANDOM6_0","RANDOM6_1","RANDOM6_2"]
BUD=json.load(open(R/"BUDGETS.json")); OUT=R/"raw"; OUT.mkdir(exist_ok=True)
tb=build_textbook_benchmark_suite()
for b in range(300,320):
    f=OUT/f"batch_{b}.jsonl"
    if f.exists(): continue
    sp=guard.check(); t0=time.time(); rows=[]
    for d in all_v9_domains():
        p=prepare(d,b)
        for suite,tasks in (("synthetic",p["tasks"]["eval"]),("textbook",tb[d.name])):
            cells=[(l,a) for l in ("short","long") for a in ARMS]
            random.Random(f"order:{b}:{d.name}:{suite}").shuffle(cells)
            for l,a in cells:
                B=BUD[f"{l}:{'RANDOM6_0' if a.startswith('RANDOM6_') else a}"]["budget"]
                e=evaluate(d,p,tasks,a,B,max(1,B/1600)); e.update(suite=suite,domain=d.name,batch=b,level=l); rows.append(e)
    tmp=f.with_suffix(".tmp"); tmp.write_text("".join(json.dumps(r)+"\n" for r in rows)); tmp.rename(f)
    print(f"batch {b} {time.time()-t0:.0f}s {sp}",flush=True)
print("ALL DONE")
