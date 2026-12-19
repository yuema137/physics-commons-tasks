#!/bin/bash
# Fetch selected members of a JetClass tar from Zenodo by HTTP byte range (no full-archive download).
# Usage: fetch_members.sh <tar name, e.g. JetClass_Pythia_test_20M.tar> <index json> <out dir> <regex on member name>
# Byte offsets come from tar_index.py. Each member is written as a plain file and its size is checked.
set -euo pipefail
TAR="$1"; INDEX="$2"; OUT="$3"; PAT="$4"
URL="https://zenodo.org/api/records/6619768/files/${TAR}/content"
mkdir -p "$OUT"
python3 -I -c "
import json,re,sys
for m in json.load(open(sys.argv[1])):
    if m['type']=='0' and re.search(sys.argv[2], m['name']):
        print(m['name'].split('/')[-1], m['data_offset'], m['bytes'])
" "$INDEX" "$PAT" | while read -r name off size; do
  f="$OUT/$name"
  if [ -f "$f" ] && [ "$(stat -f%z "$f")" = "$size" ]; then continue; fi
  end=$((off + size - 1))
  echo "$name" >&2
  # a ranged response cannot be resumed with -C, so retry the whole member
  for attempt in 1 2 3 4 5; do
    curl -sfL -r "${off}-${end}" -o "$f.part" "$URL" && [ "$(stat -f%z "$f.part")" = "$size" ] && break
    sleep 5
  done
  mv "$f.part" "$f"
done
