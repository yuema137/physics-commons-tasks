#!/bin/bash
# Download the documented subset of record 30522 (Run2016G DoubleMuon NanoAOD) into ../data.
# eospublic.cern.ch presents a CERN Grid CA certificate; the CA bundle is from cafiles.cern.ch.
# Integrity is checked afterwards against the record's adler32 and the SHA-256 in data_manifest.json.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
DATA="$HERE/../data"; mkdir -p "$DATA"
BASE=https://eospublic.cern.ch//eos/opendata/cms/Run2016G/DoubleMuon/NANOAOD/UL2016_MiniAODv2_NanoAODv9-v2/2430000
FILES="8E86856A-A894-CE4E-8D07-060C9633C368 3B20EB8F-4FD1-D041-9513-1A82351756E1 78FA0801-28AF-3A45-A36A-AB7CC9A5506E 8FA6C301-684B-9E46-B901-87FCD68FC02F D535680D-169D-094E-B424-D79C59C6687F EF0619CE-F699-5942-BA8B-206D2D434A33 E243437A-C5B2-E543-AD00-931CE36A3935 58749C91-2895-334A-8546-D163C2E05718 2631F9B1-3B3E-7E4A-BE75-FC57E322C981"
for f in $FILES; do
  ( curl -sSL --retry 5 -C - --cacert "$HERE/cern_ca_bundle.pem" -o "$DATA/$f.root" "$BASE/$f.root" && echo "done $f" ) &
done
wait
curl -sS -o "$DATA/Cert_271036-284044_13TeV_Legacy2016_Collisions16_JSON.txt" https://opendata.cern.ch/record/14220/files/Cert_271036-284044_13TeV_Legacy2016_Collisions16_JSON.txt
