#!/usr/bin/env python3
"""V10 analysis. Stdlib only, no engine imports, exact integer sign-flip tests."""
import collections,json
from pathlib import Path
R=Path(__file__).resolve().parent; RND=["RANDOM6_0","RANDOM6_1","RANDOM6_2"]
rows=[json.loads(l) for f in sorted((R/"raw").glob("batch_*.jsonl")) for l in f.open()]
BATCHES=list(range(300,320)); DOMS=sorted({r["domain"] for r in rows}); ARMS=["G3","BF_NO_CLUE","ONE_CLUE","V8_HUMAN4","SELECTED6"]+RND
keys={(r["suite"],r["domain"],r["batch"],r["level"],r["arm"]) for r in rows}
assert len(keys)==len(rows)==2*4*20*2*8 and {r["batch"] for r in rows}==set(BATCHES),"incomplete or duplicate data"
assert all(sum(r["vec"])==r["solved"] and len(r["vec"])==r["n"] for r in rows)
PAIRS=[("selected clues - no clues","SELECTED6","BF_NO_CLUE"),("one clue - no clues","ONE_CLUE","BF_NO_CLUE"),("V8 human clues - no clues","V8_HUMAN4","BF_NO_CLUE"),
 ("selected clues - random clues","SELECTED6","RND"),("no clues - G3","BF_NO_CLUE","G3")]
def flip(d):
    dist={0:1}
    for x in d:
        n=collections.Counter()
        for s,c in dist.items(): n[s+x]+=c; n[s-x]+=c
        dist=n
    return sum(c for s,c in dist.items() if abs(s)>=abs(sum(d)))/2**len(d)
rep={}
for suite in ("synthetic","textbook"):
    S=collections.Counter(); T=collections.defaultdict(collections.Counter); D=collections.Counter(); n=96 if suite=="synthetic" else 32
    for r in rows:
        if r["suite"]!=suite: continue
        S[r["level"],r["arm"],r["batch"]]+=r["solved"]; D[r["level"],r["arm"],r["domain"]]+=r["solved"]
        t=T[r["level"],r["arm"]]
        for k in ("solved","n","fp","ops"): t[k]+=r[k]
        t["sec"]+=r["cpu_s"]+(r["discovery_s"] if suite=="synthetic" else 0)
    val=lambda l,a,b: sum(S[l,x,b] for x in RND) if a=="RND" else 3*S[l,a,b]
    sec=lambda l,a: sum(T[l,x]["sec"] for x in RND)/3 if a=="RND" else T[l,a]["sec"]
    out={"arms":{},"contrasts":[]}
    for l in ("short","long"):
        for a in ARMS:
            t=T[l,a]; out["arms"][f"{l}:{a}"]={"solved":t["solved"],"n":t["n"],"rate":round(t["solved"]/t["n"],4),"fp":t["fp"],"ms_per_task":round(1000*t["sec"]/t["n"],2),"ops_per_task":round(t["ops"]/t["n"]),"by_domain":{d:D[l,a,d] for d in DOMS}}
        for nm,a,b in PAIRS:
            d=[val(l,a,k)-val(l,b,k) for k in BATCHES]; q=sec(l,a)/sec(l,b)
            out["contrasts"].append({"level":l,"contrast":nm,"diff_pp":round(100*sum(d)/(3*n*20),2),"p":flip(d),"wtl":[sum(x>0 for x in d),sum(x==0 for x in d),sum(x<0 for x in d)],"time_ratio":round(q,3),"time_matched":.9<=q<=1.1})
    cs=out["contrasts"]; prev=0
    for i,c in enumerate(sorted(cs,key=lambda c:c["p"])): prev=min(1,max(prev,c["p"]*(len(cs)-i))); c["p_holm"]=round(prev,6)
    for c in cs: c["p"]=round(c["p"],6)
    rep[suite]=out
(R/"ANALYSIS.json").write_text(json.dumps(rep,indent=1)+"\n")
for s,o in rep.items():
    print("\n==",s)
    for k,v in o["arms"].items(): print(f"  {k:18s} {100*v['rate']:6.2f}% {v['solved']}/{v['n']} fp={v['fp']} {v['ms_per_task']}ms ops={v['ops_per_task']} {list(v['by_domain'].values())}")
    for c in o["contrasts"]: print("  ",c)
