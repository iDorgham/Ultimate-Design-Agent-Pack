#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if command -v python3 >/dev/null 2>&1; then
  exec python3 "$script_dir/scripts/install.py" "$@"
elif command -v python >/dev/null 2>&1; then
  exec python "$script_dir/scripts/install.py" "$@"
else
  echo 'ERROR: Python 3 is required to run the installer.' >&2
  exit 1
fi
