#!/usr/bin/env bash
# Requires GitHub CLI: https://cli.github.com/
# Usage: GH_REPO=<owner/repo> ./labels.sh
set -euo pipefail
: "${GH_REPO:?Set GH_REPO like 'user/repo'}"
for row in $(jq -c '.[]' scripts/labels.json); do
  name=$(jq -r '.name' <<<"$row")
  color=$(jq -r '.color' <<<"$row")
  desc=$(jq -r '.description' <<<"$row")
  gh label create "$name" --color "$color" --description "$desc" --repo "$GH_REPO" || true
done
echo "Labels ensured."
