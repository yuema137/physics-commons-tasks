#!/bin/zsh
# Re-runs every verification, test and solver log with the final code.  Usage: zsh run_all.sh [A|B]
py() { uv run --python 3.12 --with numpy,scipy,python-flint python -u "$@"; }
if [[ "$1" == "A" ]]; then
  export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
  py -c "
import sys, numpy, scipy, flint, platform
print('python', sys.version.split()[0]); print('numpy', numpy.__version__); print('scipy', scipy.__version__); print('python-flint', flint.__version__); print(platform.platform())" > logs/ENV.txt
  py verify.py dual cert/dual_4x4.json.gz > logs/verify_dual_4x4.log 2>&1
  py verify.py primal cert/primal_4x4.json > logs/verify_primal_4x4.log 2>&1
  py verify.py primal cert/primal_d3.json > logs/verify_primal_d3.log 2>&1
  py verify.py dual cert/dual_d3.json.gz > logs/verify_dual_d3.log 2>&1
  py tests/lemma_inclusion.py > logs/lemma_inclusion.log 2>&1
  py tests/test_bruteforce.py 2 > logs/test_bruteforce_4sites.log 2>&1
  py tests/test_bruteforce_d3.py > logs/test_bruteforce_8sites.log 2>&1
  (py tests/ed.py 2; py tests/ed.py 3) > logs/ed.log 2>&1
  py tests/spin_s2.py cert/primal_4x4.json > logs/spin_s2.log 2>&1
  py tests/independent_check_partner.py > logs/independent_check_partner.log 2>&1
  echo A-done > logs/.A_done
else
  export VECLIB_MAXIMUM_THREADS=2 OMP_NUM_THREADS=2
  py sdp.py 2 0 > logs/sdp_d2.log 2>&1
  py sdp.py 3 0 > logs/sdp_d3.log 2>&1
  py sdp.py 4 0 g1,h1,Paa,Pab,Qaa,Qab,G00,Gpm d4_PQG 1e-10 > logs/sdp_d4_PQG.log 2>&1
  py sdp.py 4 0 g1,h1,Paa,Pab,Qaa,Qab,G00,Gpm,T1aaa,T1aab d4_PQGT1 1e-10 > logs/sdp_d4_PQGT1.log 2>&1
  py sdp.py 4 0 all d4_ph0 1e-10 > logs/sdp_d4_ph0.log 2>&1
  py sdp.py 4 1 all d4_ph1 1e-9 > logs/sdp_d4_ph1.log 2>&1
  py sdp.py 4 0 g1,h1,Paa,Pab,Qaa,Qab,G00,Gpm,T2a,T2b d4_PQGT2 1e-9 > logs/sdp_d4_PQGT2.log 2>&1
  echo B-done > logs/.B_done
fi
