#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR" || exit 1

./build_pdf.sh
STATUS=$?

echo
if [ "$STATUS" -eq 0 ]; then
  echo "Build succeeded."
  echo "PDF: $SCRIPT_DIR/build/article.pdf"
else
  echo "Build failed with status $STATUS."
fi

echo
read -r -p "Press Enter to close..."
exit "$STATUS"
