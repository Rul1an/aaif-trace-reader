#!/bin/sh
# Fetch the pinned test-kit records and trust key into inputs/. Expected
# answers are fetched into a separate directory the reader never reads.
set -eu
H=afc26fdd2199844bf7dff23879739e941fa81107
cd "$(dirname "$0")/.."
scripts/fetch_kit_at.sh "$H"
shasum -a 256 -c inputs.sha256
