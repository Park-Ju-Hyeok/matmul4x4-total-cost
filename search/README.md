# Search and exploration scripts (record, not a push-button pipeline)

Run from this directory. `fmm.py` (decompositions, Kronecker product, exact `verify`, counting greedy CSE) is imported by everything; `wino.py` builds the 2×2 Winograd variant (it prints three reports when imported); all other scripts need `numpy`.
Intermediate output was **not archived**; the exact artifacts are in `../data/` and `../verification/`. Everything here is [H] (heuristic / exploratory) except `make_data.py`, whose output is checked by `../verification/code/`.

| Script | What it does | Outcome (details in `../verification/report_search_2026-12-21.md`) |
|---|---|---|
| `make_data.py` | writes the 10 integer decompositions to `../data/` after `verify` | – |
| `fmm.py`, `wino.py` | classical / Strassen / Winograd decompositions, Kronecker product, `verify`, `paar` (count only), cost report | reproduces the costs in the README table |
| `hybrid.py` | hybrid family and weighted frontier (counting version; includes the two reported points) | superseded by `../verification/code/weighted_frontier.py`, which gives exact thresholds |
| `flip.py` | flip-graph walk with Metropolis acceptance on `P = 2M−16+F`, from the classical decomposition (`python3 flip.py <seconds>`, 4 temperatures) | no `M < 64`, no `P < 112` (1.9–3.1·10⁶ steps per temperature) |
| `diag.py` | the same walk at T = 3, 10, 10⁹; checks that states stay valid | valid; still no `M < 64`; `F` up to 92–98 |
| `calib.py`, `min2.py` | 2×2 calibration: steps to `M ≤ 7`; minimal bound per `M` | `M = 7` found for `T ≥ 2` only; bound 18 (F = 8) at `M = 7` vs 12 classical |
| `gen4.py` | walk from Strassen², Winograd², 56-multiplication hybrid; minimal `P` per `M`; real circuit cost of the best states | Strassen² / Winograd² isolated (stuck at 49); hybrid walk reaches `M = 50…56`, minimal `P` 158…163 |
| `als.py`, `als2.py` | ALS rank-r approximation of `T`; slice singular values | relative error 18.0 % (r = 49) … 43.4 % (r = 40); loose upper bounds |
| `ternary.py`, `cmp.py`, `strip.py` | numpy versions of the ternary matrix–vector circuits; Paar vs Four-Russians; Paar on column strips | ratio to naive 0.33 at 1024² (⅓ zeros); Paar better below ~64²; strips of width 32 slightly better at 256² (count only) |
