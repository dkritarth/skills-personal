#!/usr/bin/env bash
# Build a paper into one fixed PDF, without leaving build files in the checkout.
# Usage: preview.sh [-m main.tex] [-f fixes.sh] <source-folder> <preview.pdf>
#   -m  main file, default main.tex
#   -f  shell script run inside the scratch copy before the build, for errors
#       that Overleaf tolerates and tectonic does not
# Adds line numbers if the paper has none, so the user can cite lines.
# A failed build leaves the last good PDF in place. The .tex and .bib files of
# each good build are kept in <preview folder>/.history/.
set -euo pipefail
main=main.tex fixes=
while getopts m:f: flag; do
  case $flag in
    m) main=$OPTARG ;;
    f) fixes=$(cd "$(dirname "$OPTARG")" && pwd -P)/$(basename "$OPTARG") ;;
    *) exit 2 ;;
  esac
done
shift $((OPTIND - 1))
[ $# -eq 2 ] || { sed -n '3,5p' "$0"; exit 2; }
mkdir -p "$(dirname "$2")"
source_dir=$(cd "$1" && pwd -P) pdf=$(cd "$(dirname "$2")" && pwd -P)/$(basename "$2")
name=$(basename "$pdf" .pdf)
PATH=$HOME/.local/bin:$PATH:/opt/homebrew/bin:/usr/local/bin

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tar -C "$source_dir" --exclude=.git --exclude=.history -cf - . | tar -C "$work" -xf -
cd "$work"
[ -z "$fixes" ] || bash "$fixes"
if ! grep -rqs --include='*.tex' '\\linenumbers' .; then
  awk '!done && /^\\begin\{document\}/ { print "\\usepackage{lineno}\\linenumbers"; done = 1 } 1' \
    "$main" >main.numbered && mv main.numbered "$main"
fi

mkdir out
if ! tectonic -X compile --keep-logs --outdir out "$main" >build.log 2>&1; then
  echo "BUILD FAILED. The PDF at $pdf is the last good build."
  grep -E '^error' build.log | sort -u | head -20
  exit 1
fi

history=$(dirname "$pdf")/.history
stamp=$(date +%Y%m%d-%H%M%S)
mkdir -p "$history"
(cd "$source_dir" && find . -name .git -prune -o -name .history -prune -o \
  \( -name '*.tex' -o -name '*.bib' \) -print0 | tar --null -czf "$history/$name-$stamp.tar.gz" -T -)
mv -f "out/$(basename "$main" .tex).pdf" "$pdf"

echo "PDF: $pdf ($(pdfinfo "$pdf" | awk '/^Pages/{print $2}') pages)"
echo "Source of this build: $history/$name-$stamp.tar.gz"
grep -hoE "(Citation|Reference|entry) .*(undefined|be found)|database entry for .*" out/*.log out/*.blg 2>/dev/null | sort -u || true
# In a git checkout, look only at lines that are not committed yet.
if git -C "$source_dir" rev-parse HEAD >/dev/null 2>&1; then
  new_text=$(git -C "$source_dir" diff -U0 HEAD -- '*.tex' | grep -E '^\+[^+]' | cut -c2- || true)
else
  new_text=$(cd "$source_dir" && find . -name '*.tex' -not -path './.history/*' -exec cat {} +)
fi
dashes=$(grep -E '^[^%]*(---|—)' <<<"$new_text" | grep -oE '.{0,50}(---|—).{0,50}' || true)
[ -z "$dashes" ] || { echo "Em dashes in new text:"; echo "$dashes"; }
