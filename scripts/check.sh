#!/bin/bash

set -e

cd "$(dirname "$0")/.."

echo "Running courswork checks"

python3 -m pytest -v
