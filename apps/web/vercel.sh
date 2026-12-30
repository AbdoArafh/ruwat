#!/bin/bash
# Builds the website on Vercel into dist/. Run from the base directory by vercel.json.
# The mushaf files and the font are not in this repository, so they come from a private
# GitHub repository. Set these in Vercel, under Settings > Environment Variables:
#   INPUTS_REPO    owner/name of the private repository; its "inputs" branch holds the three files
#   INPUTS_TOKEN   a GitHub token that can only read that repository
set -euo pipefail
: "${INPUTS_REPO:?is not set in the Vercel environment variables}"
: "${INPUTS_TOKEN:?is not set in the Vercel environment variables}"
work=$(mktemp -d)
mkdir "$work/inputs"
for f in mushaf.bin hafs.json names.ttf; do
  echo "Getting $f"
  curl -fsSL --retry 3 -o "$work/inputs/$f" -H "Accept: application/vnd.github.raw+json" -H @- \
    "https://api.github.com/repos/$INPUTS_REPO/contents/$f?ref=inputs" <<< "Authorization: Bearer $INPUTS_TOKEN"
done
python3 -m venv "$work/python"
"$work/python/bin/pip" install -q fonttools brotli
"$work/python/bin/python" apps/web/build.py "$work/inputs" dist
