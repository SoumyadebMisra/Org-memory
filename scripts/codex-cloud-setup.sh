#!/usr/bin/env bash
set -euo pipefail

repo_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)

uv sync --locked --project "$repo_root/backend"
npm ci --prefix "$repo_root/frontend"
