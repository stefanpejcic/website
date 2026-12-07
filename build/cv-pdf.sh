#!/usr/bin/env bash
# Make site/cv/stefan-pejcic-cv.pdf from the /cv/ page (its print styles: white A4, no nav or button).
# GitHub Actions runs it (.github/workflows/cv-pdf.yml) whenever site/cv/index.html changes and commits the PDF.
# Run it by hand only to preview the PDF locally. Needs Python 3 and Chrome or Chromium.
set -euo pipefail
cd "$(dirname "$0")/.."
chrome=$(command -v google-chrome || command -v chromium || command -v chromium-browser) || { echo "Chrome or Chromium not found" >&2; exit 1; }
port=8799
python3 -m http.server "$port" --bind 127.0.0.1 --directory site >/dev/null 2>&1 &
server=$!
trap 'kill $server' EXIT
sleep 1
"$chrome" --headless --disable-gpu --no-sandbox --no-pdf-header-footer --virtual-time-budget=5000 \
  --print-to-pdf="$PWD/site/cv/stefan-pejcic-cv.pdf" "http://127.0.0.1:$port/cv/" 2>/dev/null
echo "wrote site/cv/stefan-pejcic-cv.pdf"
