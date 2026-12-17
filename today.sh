#!/usr/bin/env bash
# Start today's exercise:  bash today.sh
# Makes days/NNN-name/test_day.py with today's prompt at the top, and opens it.
set -euo pipefail
cd "$(dirname "$0")"

shopt -s nullglob
done_days=(days/[0-9][0-9][0-9]-*)   # sorted by the shell, so the last one is the newest
last=""
if [ ${#done_days[@]} -gt 0 ]; then last="${done_days[${#done_days[@]}-1]}"; fi
if [ -n "$last" ] && grep -q "TODO" "$last/test_day.py" 2>/dev/null; then
  echo "You haven't finished $last yet. Opening it."
  dir="$last"
else
  n=$(( ${#done_days[@]} + 1 ))
  line="$(sed -n "${n}p" prompts.txt)"
  [ -n "$line" ] || { echo "All prompts done. Add more lines to prompts.txt."; exit 0; }
  name="${line%% | *}"
  prompt="${line#* | }"
  dir="$(printf 'days/%03d-%s' "$n" "$name")"
  mkdir -p "$dir"
  cat > "$dir/test_day.py" <<PY
"""Day $n: $name

$prompt
"""

# TODO: write your tests below, run them with:  uv run pytest $dir
# Then delete this TODO line and run:  bash done.sh

PY
fi
echo
sed -n '1,/^"""$/p' "$dir/test_day.py" | sed '1s/^"""//; $d'
echo
code "$dir/test_day.py" 2>/dev/null || open "$dir/test_day.py"
