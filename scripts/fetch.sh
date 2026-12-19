#!/bin/sh
# Download Cricsheet's men's Test, ODI and T20I JSON zips (archive/raw/, not committed) and its licensing page.
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
mkdir -p raw
for f in tests_male_json.zip odis_male_json.zip t20s_male_json.zip; do
  curl -sSf -A "$UA" -o "raw/$f" "https://cricsheet.org/downloads/$f"
  sleep 1
done
curl -sSf -A "$UA" -o licensing.html https://cricsheet.org/licensing/
shasum -a 256 raw/*.zip licensing.html > SHA256SUMS
