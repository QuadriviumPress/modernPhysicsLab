#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
exec bash node_modules/@quadriviumpress/myst-tools/check-figures.sh scripts/figures/exp*_figure.py
