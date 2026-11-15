#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

VERIFY=0
CHECK_INTEGRITY=0
for arg in "$@"; do
    case "$arg" in
        --verify) VERIFY=1 ;;
        --check) CHECK_INTEGRITY=1 ;;
        *) echo "Unknown option: $arg" >&2; exit 2 ;;
    esac
done

python3 -B process_all.py

if [[ "$VERIFY" -eq 1 ]]; then
    python3 -B tools/verify_parity.py
fi

if [[ "$CHECK_INTEGRITY" -eq 1 ]]; then
    python3 -B tools/check_module_integrity.py
fi
