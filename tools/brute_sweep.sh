#!/bin/sh
# Submits each new rung's Brute.java to the judge and prints one verdict per slug.
# Part B of a book expansion asks that every new brute be too slow (Time Limit Exceeded),
# apart from the rungs where an O(n) brute is the natural one to write.
# Usage: sh tools/brute_sweep.sh <topic> <slug-file>
topic="$1"
while read -r slug; do
  [ -n "$slug" ] || continue
  dir=$(ls -d problems/"$topic"/[0-9][0-9]-"$slug" 2>/dev/null)
  if [ -z "$dir" ]; then
    printf '%-32s NO SUCH RUNG\n' "$slug"
    continue
  fi
  # The judge replies with a JSON report; only its "status" matters here, and the
  # full report carries every test case, so keep the status and drop the rest.
  out=$(java -cp build/cli dev.dsaladder.cli.JudgeCli judge problems "$slug" submit < "$dir"/Brute.java 2>&1)
  verdict=$(printf '%s' "$out" | sed -n 's/.*"status":"\([A-Z_]*\)".*/\1/p' | head -1)
  printf '%-32s %s\n' "$slug" "${verdict:-UNKNOWN}"
done < "$2"
