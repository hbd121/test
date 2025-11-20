#!/usr/bin/env bash
set -euo pipefail

# Simple one-command wrapper to start the Simple Task/Goal Tracker
# Usage:
#   ./run.sh            # uses port 8000 by default
#   ./run.sh 9000       # uses port 9000
# Or set environment variable RUN_PORT to change default port.

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" 
cd "$DIR"

PORT="${1:-${RUN_PORT:-8000}}"

echo "Starting Simple Task/Goal Tracker on port $PORT..."

# Ensure required Python packages are installed. If Flask is not importable,
# install from `requirements.txt`. If `requirements.txt` is missing, create
# a minimal one containing Flask.
if ! python3 - <<'PY' >/dev/null 2>&1
import importlib.util, sys
sys.exit(0 if importlib.util.find_spec('flask') else 1)
PY
then
	echo "Required Python packages not found. Installing from requirements.txt..."
	if [ -f requirements.txt ]; then
		python3 -m pip install --user -r requirements.txt
	else
		echo "requirements.txt not found. Creating minimal requirements.txt with Flask." 
		printf "Flask>=2.0\n" > requirements.txt
		python3 -m pip install --user -r requirements.txt
	fi
fi

# Start the application
exec python3 run.py --port "$PORT"
