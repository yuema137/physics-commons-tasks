#!/bin/sh
# Compile the second implementation in a temporary directory and check the conformance vectors.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/score2.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
"${CXX:-c++}" -O2 -std=c++17 -o "$tmp/score2" "$here/score2.cpp"
"$tmp/score2" "$here/../../reference/constants.json" "$here/../vectors.json"
