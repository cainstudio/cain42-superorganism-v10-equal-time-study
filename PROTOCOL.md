# V10 protocol: do clues help at equal measured time?

Frozen before any confirmatory seed (batches 300-319) was generated or run. Development used batches 200-201,
calibration used 210-212. Development already suggested that clues do not help at larger budgets.

Engine: V9's solver with the best-first expansion and goal limits scaled to budget, and input-side clue signatures
computed once per task. Neither changes a clue's score. `make_v10_core.py` lists every edit.

Arms: G3; best-first with no clues; one fixed clue (multiset overlap with the input, chosen from V9-CTRL-1 results);
V8's four human features; V9's six selected clues; six random clues (mean of 3 draws).
Each arm has its own operation budget, in BUDGETS.json, so that all take about 26 ms (short) or 65 ms (long)
of CPU time per task, including clue scoring and the arm's own clue-selection time.

Unit: seed batch (4 domains x 24 tasks), n=20. Test: exact two-sided sign-flip. Alpha 0.05.
Primary family, synthetic tasks, 10 contrasts, Holm-corrected: at each time level,
selected-no clues, one clue-no clues, V8 human-no clues, selected-random, no clues-G3.
A contrast counts as equal-time only if the measured time ratio is between 0.90 and 1.10. Otherwise it is reported as
unmatched and supports no equal-time claim. The textbook suite (32 project-written tasks) is secondary.
No batch is dropped or added. Results are published whatever they show. Non-significant means not detected, not equal.
