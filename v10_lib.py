import sys, time, random, collections
from pathlib import Path
R=Path(__file__).resolve().parent
for p in (R,R/"v9_engine",R/"governor"): sys.path.insert(0,str(p))
import v10_core as K, v9_clue_inventor as CI
from v9_domains import all_v9_domains, generate_v9_tasks, build_textbook_benchmark_suite
from v9_organism import deterministic_seed
BASES={"string_rewrite_v9":9101,"matrix_2x2_v9":9201,"stack_vm_v9":9301,"poly_seq_v9":9401}
CANDS=CI.enumerate_candidate_clue_programs(); BY={c["expr"]:c for c in CANDS}
def uniform(cs): return [(1/len(cs),c) for c in cs]
def seed_of(dom,batch): return BASES[dom.name]+batch*1000
def prepare(dom,batch):
    """Tasks plus everything learned before evaluation (same steps and RNG order as V9-CTRL-1)."""
    seed=seed_of(dom,batch); tk=generate_v9_tasks(dom,seed,8,8,24,24)
    rng=random.Random(deterministic_seed(seed,f"{dom.name}:v9_disc")); vals=dom.sample_inputs(rng,24)
    L=K.V9Ledger(); have=set()
    g1=K.discover_single_inverses_v9(dom,vals,rng,L,[],None,have,1000,stage="R1")
    laws,comp=K.discover_laws_and_compile_inverses(dom,vals,rng,L,have)
    r2=K.discover_single_inverses_v9(dom,vals,rng,L,list(g1)+list(comp),laws,have,1200,stage="R2")
    g2=list(g1)+list(comp)+list(r2); usage={}; cnt=collections.Counter()
    for t in tk["train"]:
        ast,_=K.solve_v9(dom,t["train"],(dom.primary_type,),regs=g2,laws=laws,max_reg_depth=2,budget=950,max_cost=4,reg_usage_out=usage)
        if ast is not None:
            for nm in K.extract_ast_ops(ast): cnt[nm]+=1
    g3=K.soft_eb_rank_regs(g2,usage); order=[n for n,_ in cnt.most_common()] if cnt else None
    t0=time.process_time(); h4=K.discover_human4_weights(dom,g3,vals,rng,K.V9Ledger()); th=time.process_time()-t0
    t0=time.process_time(); cl,_=CI.invent_symbolic_clues(dom,g3,vals,rng,K._eval_combiner,K.eval_ast,lambda n:None,top_k=6,n_probes=36,max_corr=0.85); tc=time.process_time()-t0
    return dict(seed=seed,tasks=tk,laws=laws,regs=g3,order=order,h4=h4,clues=cl,t_h4=th,t_clues=tc)
def guide(arm,dom,P):
    """(human weights, clues, depth, discovery seconds charged to this arm)"""
    if arm=="G3": return None,None,2,0.0
    if arm=="BF_NO_CLUE": return None,[],3,0.0
    if arm=="V8_HUMAN4": return P["h4"],None,3,P["t_h4"]
    if arm=="SELECTED6": return None,P["clues"],3,P["t_clues"]
    if arm=="ONE_CLUE": return None,uniform([BY["multiset(id(x))"]]),3,0.0
    if arm.startswith("RANDOM6_"):
        r=random.Random(deterministic_seed(P["seed"],f"{dom.name}:v10_{arm}")); return None,uniform(r.sample(CANDS,6)),3,0.0
    raise KeyError(arm)
def evaluate(dom,P,tasks,arm,budget,scale,max_cost=5,max_goals=None):
    hw,wc,d,td=guide(arm,dom,P); om={o.name:o for o in dom.ops()}
    vec=[]; fp=ops=0; secs=0.0
    for t in tasks:
        t0=time.process_time()
        ast,st=K.solve_v9(dom,t["train"],(dom.primary_type,),regs=P["regs"],laws=P["laws"],op_order=P["order"],human4_weights=hw,weighted_clues=wc,
            max_reg_depth=d,budget=budget,max_cost=max_cost,expand_scale=scale,max_goals=max_goals or int(420*max(1,scale)))
        secs+=time.process_time()-t0; ops+=st["ops"]; ok=False
        if ast is not None:
            ok=all((lambda p:p is not None and dom.eq(p,y))(K.eval_ast(ast,x,om,dom)[0]) for x,y in t["test"]); fp+=not ok
        vec.append(int(ok))
    return dict(arm=arm,budget=budget,scale=scale,max_cost=max_cost,n=len(tasks),solved=sum(vec),vec=vec,fp=fp,ops=ops,cpu_s=round(secs,4),discovery_s=round(td,4))
