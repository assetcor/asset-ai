#!/usr/bin/env bash
# Push main vers un dépôt Cursor Origin (après `origin auth login` interactif).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="${HOME}/.local/bin:${PATH}"

REPO_NAME="${1:-asset-ia}"

if ! command -v origin >/dev/null 2>&1; then
  echo "origin CLI absent — installer : curl -fsSL https://downloads.cursor.com/origin/install.sh | sh" >&2
  exit 2
fi

if ! origin auth status >/dev/null 2>&1; then
  echo "Pas connecté à Origin. Lancer : origin auth login" >&2
  exit 2
fi

if git -C "${ROOT}" remote get-url origin >/dev/null 2>&1; then
  echo "remote origin déjà configuré :" >&2
  git -C "${ROOT}" remote -v
  exit 2
fi

echo "== création dépôt Origin : ${REPO_NAME} =="
CREATE_OUT="$(origin repo create "${REPO_NAME}" 2>&1)" || {
  echo "${CREATE_OUT}" >&2
  exit 1
}
echo "${CREATE_OUT}"

# URL HTTPS clone (dernière ligne https://origin.cursor.com/... ou similaire)
CLONE_URL="$(printf '%s\n' "${CREATE_OUT}" | grep -Eo 'https://[^[:space:]]+\.git' | tail -1 || true)"
if [[ -z "${CLONE_URL}" ]]; then
  CLONE_URL="$(printf '%s\n' "${CREATE_OUT}" | grep -Eo 'https://origin\.cursor\.com/[^[:space:]]+' | tail -1 || true)"
fi
if [[ -z "${CLONE_URL}" ]]; then
  echo "URL clone introuvable dans la sortie origin — ajouter origin à la main :" >&2
  echo "  git -C \"${ROOT}\" remote add origin <URL>" >&2
  exit 1
fi

git -C "${ROOT}" remote add origin "${CLONE_URL}"
git -C "${ROOT}" push -u origin main
echo "pilot_push_origin_main: OK"