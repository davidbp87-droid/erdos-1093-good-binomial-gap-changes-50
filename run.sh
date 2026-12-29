#!/bin/sh
# Clean-copy reproduction: recompute classification, then verify.
set -e
cd "$(dirname "$0")"
rm -f checkpoint.json
nice -n 10 python3 classify.py --hmax 50
nice -n 10 python3 verify.py
echo "RUN.SH PASS"
