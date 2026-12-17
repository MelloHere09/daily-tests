#!/usr/bin/env bash
# Finish today's exercise:  bash done.sh
# Runs your tests, then saves (commits) and uploads (pushes) them to GitHub.
set -euo pipefail
cd "$(dirname "$0")"

shopt -s nullglob
all_days=(days/[0-9][0-9][0-9]-*)
[ ${#all_days[@]} -gt 0 ] || { echo "No day started yet. Run: bash today.sh"; exit 1; }
dir="${all_days[${#all_days[@]}-1]}"
file="$dir/test_day.py"
if grep -q "TODO" "$file"; then
  echo "Delete the TODO line in $file once your tests are written, then run this again."; exit 1
fi
if ! grep -q "def test_" "$file"; then
  echo "$file has no tests yet (no 'def test_...')."; exit 1
fi

echo "Running your tests..."
uv run pytest "$dir" || { echo; echo "Some tests fail. Fix them (or mark a known bug with @pytest.mark.xfail), then run this again."; exit 1; }

title="$(head -n 1 "$file" | sed 's/"""//g; s/^ *//; s/ *$//')"
[ -n "$title" ] || title="$(basename "$dir")"
git add "$dir"
git commit -q -m "$title"
git push -q
echo
echo "Saved and uploaded: $title"
echo "Your green square for today is on github.com/MelloHere09 (it can take a few minutes)."
