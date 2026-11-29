#!/usr/bin/env bash
# Gera um ZIP por skill em dist/, no formato <skill>-<versao>.zip, para enviar no claude.ai.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir dist
for dir in plugins/vibe-project/skills/*/; do
  skill=$(basename "$dir")
  version=$(grep -m1 '^version:' "$dir/SKILL.md" | awk '{print $2}')
  (cd plugins/vibe-project/skills && zip -qr -X "../../../dist/${skill}-${version}.zip" "$skill" -x '*.DS_Store')
  echo "dist/${skill}-${version}.zip"
done
