#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lake build PutnamAxiom
echo "All PutnamAxiom Lean 4 modules built cleanly."
