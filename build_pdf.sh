#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

mkdir -p build

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 is not installed or not on PATH." >&2
  exit 1
fi

if ! command -v latexmk >/dev/null 2>&1; then
  echo "Error: latexmk is not installed or not on PATH." >&2
  exit 1
fi

if ! command -v xelatex >/dev/null 2>&1; then
  echo "Error: xelatex is not installed or not on PATH." >&2
  exit 1
fi

if ! command -v biber >/dev/null 2>&1; then
  echo "Error: biber is not installed or not on PATH." >&2
  exit 1
fi

python3 scripts/generate_css_illustration.py

latexmk -xelatex -interaction=nonstopmode -file-line-error -outdir=build main.tex

if [ ! -f build/main.pdf ]; then
  echo "Error: expected build/main.pdf was not produced." >&2
  exit 1
fi

cp build/main.pdf build/article.pdf
echo "PDF written to: $SCRIPT_DIR/build/article.pdf"
