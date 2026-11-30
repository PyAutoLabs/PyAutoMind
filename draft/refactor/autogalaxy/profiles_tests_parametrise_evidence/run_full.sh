#!/bin/bash
# usage: run_full.sh LABEL [plugin]
#
# Runs test_autogalaxy/profiles once and writes runs/LABEL.{log,xml}; with
# "plugin" it also writes the three ledgers to $LEDGERS/LABEL/.
#
#   GALAXY   the PyAutoGalaxy checkout whose tests are run
#            (default: the canonical checkout; a slice passes its worktree)
#   LEDGERS  where ledgers and runs/ go (default: this folder)
#
# Check `python -c "import autogalaxy; print(autogalaxy.__file__)"` first: before and
# after must run against the same installed library.
source ~/venv/PyAuto313/bin/activate
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GALAXY="${GALAXY:-$HOME/Code/PyAutoLabs/galaxy/PyAutoGalaxy}"
OUT="${LEDGERS:-$HERE}"
mkdir -p "$OUT/runs"
cd "$GALAXY" || exit 1
export MPLBACKEND=Agg NUMBA_CACHE_DIR=/tmp/numba_cache
EXTRA=""
if [ "$2" = plugin ]; then
  EXTRA="-p check_ledger -o enable_assertion_pass_hook=true"; export PYTHONPATH="$HERE${PYTHONPATH:+:$PYTHONPATH}" CHECK_LEDGER_DIR="$OUT/$1"
fi
start=$(date +%s)
python -m pytest test_autogalaxy/profiles $EXTRA -q -p no:cacheprovider --junitxml="$OUT/runs/$1.xml" > "$OUT/runs/$1.log" 2>&1
rc=$?
echo "$1 rc=$rc wall=$(( $(date +%s) - start ))s $(git -C "$GALAXY" rev-parse --short HEAD) $(tail -1 "$OUT/runs/$1.log")" >> "$OUT/runs/summary.txt"
tail -1 "$OUT/runs/summary.txt"
exit $rc
