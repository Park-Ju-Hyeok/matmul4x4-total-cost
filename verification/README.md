# Verification artifacts

Scripts are in `code/`, run logs in `logs/`, the history of the work (incl. dead ends and one correction) in `report_search_2026-12-21.md`.
Run everything: `bash verification/run_all.sh` (about 10 seconds). **All scripts need only the Python standard library.**

## What was re-run (2026-12-21 KST = 2026-12-20T15:50Z, see `logs/environment.txt`; Python 3.12.3) — all reproduced

| Script | Result | Log |
|---|---|---|
| `verify_decomp.py` | all 10 decompositions in `data/`: 0 failures out of 4096 identities each, exact over ℤ; coefficients in {0,1} (classical) or {−1,0,1} (all others); `F` and the bound `2M−16+F` as in the README table | `logs/verify_decomp_py.log` |
| `verify_cost.py` | for each decomposition explicit additions-only circuits (greedy CSE) were built; evaluating them on all unit vectors gives **exactly** `U`, `V` and `Wᵀ`; the whole algorithm returns `A@B` on 20 random integer matrix pairs; `C = M + L_in + L_out` as in the README table (classical 112, hybrid_k6 202, …) | `logs/verify_cost_py.log` |
| `lemma_slice.py` | all 16 B-index slices and all 16 A-index slices of `T` have rank 4 and are 0/1 partial permutation matrices ⇒ Lemma 2 (`M ≥ 64`); singular values all 1 and `‖T‖_F² = 64` ⇒ relative error ≥ 1/8 (Lemma 3) | `logs/lemma_slice_py.log` |
| `weighted_frontier.py` | lower envelope of `w·M + adds` over the verified algorithms: classical `w ≤ 5`; hybrid_k0 from `w = 5`; hybrid_k6 from `w = 10.667`; hybrid_k7 from `w = 15` | `logs/weighted_frontier_py.log` |
| `weighted_frontier.py --with-external` | same plus two reported, **not re-verified** points (fused 56 = `(56, 84)`, 48-multiplication = `(48, 204)`): thresholds 4.5 / 11.333 / 15 / 37 | `logs/weighted_frontier_py_--with-external.log` |
| `ternary_fr.py` | ternary matrix–vector circuits: n = 32, 64: greedy Paar (319 / 1164 additions) beats the Four-Russians-style circuit (397 / 1435); n = 128, 256, 512 Four-Russians-style: ratio to naive 0.46 / 0.42 / 0.36 (⅓ zeros) and 0.58 / 0.52 / 0.47 (½ zeros); exact check for n ≤ 256, 3 random integer vectors for n = 512 | `logs/ternary_fr_py.log` |
| `../scripts/multiply_hybrid50.py` | 50-multiplication algorithm equals `A@B` directly and through its 152-addition circuits | `logs/multiply_hybrid50_py.log` |

`verify_decomp.py` and `lemma_slice.py` build `T` from the definition `A·B` (`common.py`); none reads a coefficient from the search code.

## What was NOT re-run / not claimed

- The searches in `../search/` (flip-graph walks, ALS approximations, calibrations, numpy versions of the ternary experiments). They were run interactively on 2026-12-20/21 on one CPU core; their output was not archived as logs, so `../search/README.md` is a record, not a one-command reproduction. Several of them import from each other and `wino.py` prints reports on import.
- Any algorithm with `C < 112` at `w = 1`: **none found**, and none excluded (the lower bound only excludes the structures in the table and the "one side monomial" class).
- **Optimality of circuit costs**: all `L_in`, `L_out` are produced by a greedy heuristic and are upper bounds on the optimal circuit cost; only the weak lower bound `2M−16+F` is proved.
- The **fused 56-multiplication circuit (140 total)** is an author-provided figure and the **48-multiplication / 204-operation algorithm** is a literature figure (arXiv:2609.12027, from a search snippet); neither was reproduced here. They enter only the `--with-external` run.
- Ternary circuits were tested on **random** matrices only (no trained model weights); no wall-clock or hardware measurements; a similar technique may already exist in the literature (not checked).
- Approximate (APA) algorithms beyond Lemma 3; numerical stability of any algorithm here.
- Comparison with the literature: **not done**.

## To finish

1. Decide `C < 112` at `w = 1`: either a proof (strengthen Lemma 2 to wide-support forms) or a structured search beyond the flip graph (plus transitions, isotropy moves; the Strassen⊗Strassen / Winograd⊗Winograd points are isolated for flips).
2. Better circuit synthesis for the hybrids (alternative basis, better CSE) — lowers `L` and widens the `hybrid_k6` interval.
3. Reproduce the fused 140-operation circuit and add it to `data/` with a certificate; add a certificate for the 48-multiplication algorithm.
4. Test the ternary circuits on real trained weights; compare with existing lookup-table kernels.
5. Literature search; archive the search state or turn `search/` into a seeded one-command pipeline.
