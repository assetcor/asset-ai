#!/usr/bin/env bash
# Dry-run append pour chaque message d'un répertoire prepare_review_bundle (sans écriture).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

BUNDLE_DIR="${1:-}"
if [[ -z "${BUNDLE_DIR}" || ! -f "${BUNDLE_DIR}/bundle.json" ]]; then
  echo "Usage: $0 <out-dir de pilot_e15_prepare_review_bundle.py>" >&2
  exit 2
fi

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

while IFS= read -r item_id; do
  safe="${item_id//\//_}"
  path="${BUNDLE_DIR}/${safe}.json"
  if [[ ! -f "${path}" ]]; then
    echo "fichier manquant: ${path}" >&2
    exit 1
  fi
  echo "dry-run: ${item_id}"
  python3 "${ROOT}/scripts/pilot_review_journal_append.py" --dry-run --message "${path}"
done < <(python3 -c "
import json, sys
from pathlib import Path
bundle = json.loads(Path(sys.argv[1]).read_text())
for row in bundle['items']:
    print(row['item_id'])
" "${BUNDLE_DIR}/bundle.json")

echo "dry-run bundle OK (${BUNDLE_DIR})"