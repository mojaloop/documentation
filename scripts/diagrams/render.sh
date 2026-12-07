#!/bin/bash
# Render redrawn diagram sources to SVG (and optional PNG previews for checking).
#
#   scripts/diagrams/render.sh path/to/a.puml [more.puml ...]
#   PREVIEW_DIR=/some/dir scripts/diagrams/render.sh a.puml   # also writes PNG previews via headless Chrome
#
# .puml files are posted to a PlantUML server (default: the pinned local server used by
# scripts/_build_plantuml.sh, started with:
#   docker run -d --rm --name puml-local -p 9999:8080 plantuml/plantuml-server:jetty-v1.2024.7 )
# and the SVG is written next to the source with the same root name.
set -euo pipefail
PUML_BASE_URL=${PUML_BASE_URL:-http://localhost:9999}
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

for src in "$@"; do
  out="${src%.*}.svg"
  case "$src" in
    *.puml|*.plantuml)
      curl -sf -X POST --data-binary @"$src" "$PUML_BASE_URL/svg" -o "$out"
      if grep -q "Syntax Error" "$out"; then echo "SYNTAX ERROR: $src" >&2; fi
      ;;
    *) out="$src" ;;
  esac
  if [[ -n "${PREVIEW_DIR:-}" ]]; then
    read -r w h < <(python3 -I -c 'import re,sys;s=open(sys.argv[1]).read(2000);m=re.search(r"viewBox=\"[\d.]+ [\d.]+ ([\d.]+) ([\d.]+)\"",s);print(int(float(m[1]))+2,int(float(m[2]))+2)' "$out")
    "$CHROME" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$PREVIEW_DIR/.chrome" \
      --window-size="$w,$h" --screenshot="$PREVIEW_DIR/$(basename "${out%.svg}").png" "file://$(cd "$(dirname "$out")" && pwd)/$(basename "$out")" >/dev/null 2>&1
  fi
  echo "$out"
done
