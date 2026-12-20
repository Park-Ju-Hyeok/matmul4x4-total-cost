#!/usr/bin/env bash
# Runs every verification script.  All of them use the Python standard library only (no numpy / mpmath needed).
# Logs go to verification/logs/.  Total about 10 seconds.
set -u
cd "$(dirname "$0")/code"; mkdir -p ../logs
{ date -u +%FT%TZ; python3 --version; } | tee ../logs/environment.txt
rc=0
run() { n=$(echo "$*" | tr ' .' '__'); echo "== $*"; ( time python3 "$@" ) > "../logs/$n.log" 2>&1; e=$?; echo "   exit=$e"; [ $e -ne 0 ] && rc=1; }
run verify_decomp.py                    # 4096 identities per decomposition over Z (exact), 10 files
run verify_cost.py                      # explicit additions-only circuits, exact linear-form check + A@B test, C = M + L_in + L_out
run lemma_slice.py                      # slice ranks / partial-permutation structure behind Lemma 2 and Lemma 3
run weighted_frontier.py                # lower envelope of w*M + adds over the verified algorithms
run weighted_frontier.py --with-external   # same, plus two reported (NOT re-verified) points
run ternary_fr.py                       # additions-only circuits for ternary matrix-vector products (exact / randomized checks)
echo "== scripts/multiply_hybrid50.py (usage example)"
( cd ../../scripts && python3 multiply_hybrid50.py ) > ../logs/multiply_hybrid50_py.log 2>&1; cat ../logs/multiply_hybrid50_py.log
[ $rc -eq 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECK FAILED"
exit $rc
