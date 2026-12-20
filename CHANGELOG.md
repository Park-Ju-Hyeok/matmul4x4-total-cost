# Changelog

## 0.1.0 — 2026-12-21
First version.
- **Cost model and lower bound** `C ≥ 2M − 16 + F` (Proposition 1); **Lemma 2** (`M ≥ 64` if one side is all monomial) and its approximate version (Lemma 3, relative error ≥ 12.5 %); exact slice facts in `verification/code/lemma_slice.py`.
- **10 exact integer decompositions** (`classical_r64`, `strassen_sq_r49`, `hybrid_k0_r56 … hybrid_k7_r49`), each 4096/4096 identities exact, each with an explicit additions-only circuit verified exactly (`verify_cost.py`). No algorithm below `C = 112`.
- **Weighted-cost frontier**: the hybrid family beats the classical algorithm for `w > 5`; `hybrid_k6` `(M = 50, 152 additions)` is optimal among verified algorithms for `10.667 ≤ w < 15`.
- **Ternary matrix–vector circuits** (`ternary_fr.py`), verified.
- **Correction relative to an earlier chat-draft note (`main.tex` of 2026-12-20)**: the weight thresholds `4.75 / 11.5 / 15.25 / 37.25` printed there were grid artifacts (a 0.25-step scan reports the first grid point *after* a tie). The exact line intersections are `4.5 / 11.333 / 15 / 37` (with the two reported points) and `5 / 10.667 / 15` (verified algorithms only).
- Layout, README, CITATION, license and integrity files follow the layout of `sym-sym-matmul-rank40` v0.1.0. Zenodo DOI: 10.5281/zenodo.25457249.
