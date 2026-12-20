# Total Operation Count of 4×4 General × General Matrix Multiplication: Cost Lower Bound, Verified Hybrids, and Searches

**Author:** Park JuHyeok ([ORCID 0009-0003-7180-273X](https://orcid.org/0009-0003-7180-273X))  
**Status:** working draft · first version 2026-12-21  
**Paper:** [`paper/main.pdf`](paper/main.pdf) (source: [`paper/main.tex`](paper/main.tex))

## Abstract

For 4×4 matrices `A`, `B` (general, no symmetry) we count **all scalar operations** of an algorithm, `C = M + L_in + L_out` (multiplications + input additions/subtractions + output additions/subtractions; constants and negations free).
The classical algorithm has `C = 112` (`M = 64`, `L_out = 48`). We prove `C ≥ 2M − 16 + F` (`F` = number of distinct non-monomial input linear forms) and a lemma
`M ≥ 64` whenever all A-side (or all B-side) forms are monomials, which also holds for approximate algorithms with relative error below 12.5 %.
Ten explicit **integer** decompositions (`49 ≤ M ≤ 64`) are verified exactly, each with an explicit additions-only circuit that is also verified exactly; **none beats 112**.
A family of hybrids (outer Winograd, inner Winograd on `k` of the 7 block products) beats the classical algorithm as soon as a multiplication costs more than **5 additions**; the
`M = 50` member (152 additions) is the best verified algorithm for `10.667 ≤ w < 15`. Whether `C < 112` is possible at `w = 1` is open.

## Main results

| | |
|---|---|
| Tensor | `T : M₄ × M₄ → M₄`, size 16 × 16 × 16, built from the definition `AB` |
| Cost model | `C = M + L_in + L_out`; classical `C = 112`; weighted `C_w = w·M + L` |
| Lower bound | **`C ≥ 2M − 16 + F`** (Proposition 1, [A]) |
| Lemma | **all B-forms (or all A-forms) monomial ⇒ `M ≥ 64`** (Lemma 2, [A]; slice facts [E]); approximate version: relative Frobenius error ≥ 1/8 (Lemma 3, [A]/[E]) |
| Certificates | 10 integer decompositions in [`data/`](data/): `classical_r64`, `strassen_sq_r49`, `hybrid_k0_r56 … hybrid_k7_r49`; each 4096/4096 identities exact |
| Circuit costs | explicit greedy-CSE circuits, exactly verified: table below; **no algorithm with `C < 112`**; every algorithm with `M < 64` has lower bound ≥ 128 |
| Weighted cost | beats classical for `w > 5` (verified algorithms): `w ≤ 5` classical · `5 ≤ w ≤ 10.667` hybrid_k0 `(56, 88)` · `10.667 ≤ w ≤ 15` **hybrid_k6 `(50, 152)`** · `w ≥ 15` hybrid_k7 `(49, 167)` |
| Reported points (not re-verified) | fused 56-multiplication circuit (140 total, author-provided) and a 48-multiplication algorithm (204 other operations, literature): with them the thresholds are 4.5 / 11.333 / 15 / 37 |
| Ternary matrix–vector | Four-Russians-style additions-only circuits, verified: additions are 0.36–0.58 of the naive count for random 128–512 matrices (random matrices only) |

Circuit costs (`verification/logs/verify_cost_py.log`; `C` = `M + L_in + L_out`):

| algorithm | M | F | 2M−16+F | L_in | L_out | C |
|---|---|---|---|---|---|---|
| classical | 64 | 0 | 112 | 0 | 48 | 112 |
| hybrid_k0 | 56 | 32 | 128 | 32 | 56 | 144 |
| hybrid_k1 | 55 | 40 | 134 | 40 | 59 | 154 |
| hybrid_k2 | 54 | 48 | 140 | 48 | 62 | 164 |
| hybrid_k3 | 53 | 55 | 145 | 61 | 65 | 179 |
| hybrid_k4 | 52 | 62 | 150 | 74 | 68 | 194 |
| hybrid_k5 | 51 | 68 | 154 | 79 | 72 | 202 |
| hybrid_k6 | 50 | 74 | 158 | 79 | 73 | 202 |
| hybrid_k7 (Winograd⊗Winograd) | 49 | 80 | 162 | 91 | 76 | 216 |
| Strassen⊗Strassen | 49 | 90 | 172 | 110 | 88 | 247 |

The data files hold `U`, `V`, `W` (each `M × 16`, **rows = terms**) as integer strings.
Conventions: `a = 4i+k` (entry `A_ik`), `b = 4k+j` (entry `B_kj`), `c = 4i+j` (entry `(AB)_ij`); `(AB)_c = Σ_t (U_t·a)(V_t·b) W_tc`.
`hybrid_kK`: outer 2×2 Winograd on 2×2 blocks; the inner product of outer term `t` uses Winograd for `t < K`, the classical 2×2 algorithm otherwise.

## Proof status — read this first

| Tag | Meaning | Where it applies |
|---|---|---|
| **[E]** | exact computer verification (integer arithmetic), reproducible with the Python standard library | all 10 decompositions (4096/4096 identities each); every circuit computes exactly the required linear forms (evaluation on all unit vectors) and the algorithm returns `A@B` on random integer matrices; slice ranks / partial-permutation structure behind Lemmas 2–3; weighted lower envelope; ternary circuits (exact for n ≤ 256, 3 random vectors for n = 512) |
| **[A]** | analytic argument written in the paper | Proposition 1; Lemmas 2 and 3 |
| **[N]** | high-precision numerical verification | – (none in this version) |
| **[H]** | heuristic / exploratory, no claim depends on it | the flip-graph walks, ALS approximations, calibration runs (`search/`) |
| **[Open]** | not checked | `C < 112` at `w = 1`; lower bounds beyond Proposition 1; **optimal** circuits (all circuit costs are greedy upper bounds); approximate (APA) algorithms beyond Lemma 3; weights of real trained ternary models; comparison with the literature (the 48-multiplication algorithm and its 204-operation count were **not** re-verified, cited from search snippets only); reproduction of the author-provided fused 140-operation circuit |

Reproduction status: every script in `verification/code/` was run (Python 3.12.3, 2026-12-21 KST) and passes; logs are in `verification/logs/`.
**The searches in `search/` are not push-button** (no archived intermediate state); the certificates, circuit costs and lower-bound facts are what is reproducible exactly.
This is not a machine-checked formal proof and **not peer reviewed**. The cost model counts scalar operations only; on hardware with fused multiply–add the classical algorithm is effectively 64 operations and the weighted table does not apply.

## Repository layout

```
paper/main.tex                 LaTeX source
paper/main.pdf                 compiled paper
data/*.json                    10 exact integer decompositions (U, V, W; rows = terms)
scripts/multiply_hybrid50.py   usage example: A@B with 50 products, directly and through the verified circuits
verification/code/             verification scripts (standard library only)
verification/logs/             run logs and environment
verification/run_all.sh        re-run everything (about 10 seconds)
verification/README.md         what was re-run / not re-run
verification/report_search_2026-12-21.md   how the numbers were found, incl. dead ends and one correction
search/                        exploratory scripts (numpy; not push-button), search/README.md lists every script; make_data.py regenerates data/
```

## Reproduce

```bash
# build the paper
cd paper && latexmk -pdf main.tex

# verify everything (standard library only)
bash verification/run_all.sh

# or one at a time
python3 verification/code/verify_decomp.py        # 4096 exact identities per decomposition
python3 verification/code/verify_cost.py          # explicit circuits, exact check, C = M + L_in + L_out
python3 verification/code/lemma_slice.py          # facts behind Lemmas 2-3
python3 verification/code/weighted_frontier.py     # w-dependent optimum  (add --with-external for the two reported points)
python3 verification/code/ternary_fr.py           # ternary matrix-vector circuits

# use the algorithm
python3 scripts/multiply_hybrid50.py
```

## Citation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25457249.svg)](https://doi.org/10.5281/zenodo.25457249)

DOI: [`10.5281/zenodo.25457249`](https://doi.org/10.5281/zenodo.25457249). See also [`CITATION.cff`](CITATION.cff) (GitHub's *Cite this repository* button):

> Park JuHyeok. *Total operation count of 4×4 general matrix multiplication: cost lower bound, verified hybrids, and searches* (v0.1.0, working draft). 2026. https://doi.org/10.5281/zenodo.25457249

## AI-assistance statement

This work was produced with substantial AI assistance. The cost model, the lower bound and lemmas, the hybrid constructions, the circuit synthesis and verification code, the searches, the LaTeX note and this repository's structure were prepared with Claude (Anthropic).
The author takes responsibility for the contents. The paper has **not been peer reviewed**; the [E] claims rest on short scripts that readers should re-run, the [H] claims are exploratory.
Errors are possible — please open an issue if you find one.

## License

- **Code** (`scripts/`, `verification/code/`, `search/`): MIT — see [`LICENSE`](LICENSE).
- **Paper text** (`paper/`): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/ (share and adapt with attribution to Park JuHyeok).
- **Data** (`data/`): CC0 / public domain (lists of numbers).

## Integrity

`CHECKSUMS.sha256` lists SHA-256 digests of the compiled paper, the data files and the verification scripts. Verify with `sha256sum -c CHECKSUMS.sha256` (Linux/macOS) or
`Get-FileHash paper\main.pdf -Algorithm SHA256` (PowerShell).
