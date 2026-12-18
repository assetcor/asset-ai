# shellcheck shell=bash
# Helpers partagés pilot_pytest_{quick,full}.sh — log + code retour pytest.
pilot_pytest_bin() {
  local root="$1"
  if [[ -x "${root}/.venv/bin/pytest" ]]; then
    echo "${root}/.venv/bin/pytest"
  else
    echo "python3 -m pytest"
  fi
}

# Usage: pilot_pytest_run <repo_root> <log_path> -- pytest args...
pilot_pytest_run() {
  local root="$1"
  local log="$2"
  shift 2
  [[ "$1" == "--" ]] || {
    echo "pilot_pytest_run: séparateur -- manquant" >&2
    return 2
  }
  shift
  export PYTHONUNBUFFERED=1
  local bin
  bin="$(pilot_pytest_bin "${root}")"
  set +e
  if [[ "${bin}" == python3* ]]; then
    # shellcheck disable=SC2086
    ${bin} "$@" 2>&1 | tee "${log}"
  else
    "${bin}" "$@" 2>&1 | tee "${log}"
  fi
  local rc=${PIPESTATUS[0]}
  set -e
  echo "EXIT:${rc}" >>"${log}"
  return "${rc}"
}