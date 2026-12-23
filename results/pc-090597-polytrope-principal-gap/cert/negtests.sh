#!/bin/bash
# Negative tests of the certificate program (not part of the proof).
# Runs cert.py with (alpha, beta) = (25, 1), which must be certified, and then with three
# parameter pairs for which an inequality fails, so that the program must stop with an
# assertion error.  Usage, from anywhere:
#     bash cert/negtests.sh [output directory]
# Without an argument the logs go to a new temporary directory, so that the logs shipped in
# cert/logs/ are not overwritten.  Exit code 0 if and only if all four runs behave as expected.
if [ -n "$1" ]; then mkdir -p "$1"; OUT="$(cd "$1" && pwd)"; else OUT="$(mktemp -d)"; fi
cd "$(dirname "$0")"
HERE="$(pwd)"
R="uv run --no-project --python 3.12 --with python-flint==0.9.0 python -I cert.py"
echo "logs in $OUT" | sed "s|$HERE/|cert/|"
bad=0
$R --alpha 25 --beta 1 > "$OUT/negtests_main.log" 2>&1
e=$?
echo "main exit=$e :: $(tail -1 "$OUT/negtests_main.log" | cut -c1-39)"
[ $e -eq 0 ] || bad=1
while read a b; do
  f="$OUT/neg_a${a}_b${b//\//_}.log"
  $R --alpha $a --beta $b 2>&1 | sed "s|$HERE/||g" > "$f"
  e=${PIPESTATUS[0]}
  echo "alpha=$a beta=$b exit=$e :: $(tail -1 "$f" | cut -c1-220)"
  { [ $e -ne 0 ] && tail -1 "$f" | grep -q "^AssertionError"; } || bad=1
done <<'EOT'
1 1
25 0
200 1/100
EOT
if [ $bad -eq 0 ]; then echo "NEGATIVE TESTS OK"; else echo "NEGATIVE TESTS: UNEXPECTED BEHAVIOUR"; fi
exit $bad
