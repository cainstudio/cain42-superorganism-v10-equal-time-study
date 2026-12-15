"""Derive v10_core.py from V9's v9_core.py by five exact, reviewable replacements."""
from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"v9_engine/v9_core.py").read_text()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("from v9_clue_inventor import batch_clue_similarity","from v9_clue_inventor import batch_clue_similarity, eval_clue_program, COMPARATORS")
rep("    reg_usage_out: dict[str, dict[str, int]] | None = None,\n) -> tuple[tuple | None, dict[str, Any]]:",
    "    reg_usage_out: dict[str, dict[str, int]] | None = None,\n    expand_scale: float = 1.0,\n    max_goals: int = 420,\n) -> tuple[tuple | None, dict[str, Any]]:")
rep("len(goals) >= 420","len(goals) >= max_goals")
rep("max_expand = 18 if c == 2 else 28","max_expand = int((18 if c == 2 else 28) * expand_scale)")
# input-side signatures never change within a task: compute them once (scores are unchanged)
rep("""    def score_vals(v: tuple) -> float:
        if weighted_clues is not None:
            return batch_clue_similarity(v, inp0_vals, weighted_clues)
""","""    sig_k = min(3, nex)
    clue_sigs = [[(w, cl, eval_clue_program(cl, inp0_vals[i]), COMPARATORS[cl["rtype"]]) for w, cl in weighted_clues] for i in range(sig_k)] if weighted_clues else []

    def score_vals(v: tuple) -> float:
        if weighted_clues is not None:
            if not weighted_clues:
                return 0.0
            tot = 0.0
            for i in range(sig_k):
                part = 0.0
                for w, cl, sb, cmp in clue_sigs[i]:
                    part += w * cmp(eval_clue_program(cl, v[i]), sb)
                tot += part
            return tot / sig_k
""")
(R/"v10_core.py").write_text(s)
