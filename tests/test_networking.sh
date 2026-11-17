#!/usr/bin/env bash
set -euo pipefail
# One bounded Python integration runner owns startup, readiness, and cleanup.
cd "$(dirname "$0")/.."
exec python3 tests/networking_integration.py
