#!/usr/bin/env bash
# Checks a running copy of the app from the outside. Usage: smoke_test.sh <base url> <expected version>
set -euo pipefail
base="$1"
expected="$2"

for attempt in $(seq 1 30); do
  if curl -fsS "$base/health" >/dev/null 2>&1; then break; fi
  if [ "$attempt" = 30 ]; then echo "App never became healthy"; exit 1; fi
  sleep 1
done

version=$(curl -fsS "$base/health" | python3 -c 'import json,sys; print(json.load(sys.stdin)["version"])')
[ "$version" = "$expected" ] || { echo "Wrong version: got $version, expected $expected"; exit 1; }

code=$(curl -fsS -X POST "$base/links" -H 'Content-Type: application/json' -d '{"url":"https://example.com/"}' \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["code"])')
location=$(curl -fsS -o /dev/null -w '%{redirect_url}' "$base/$code")
[ "$location" = "https://example.com/" ] || { echo "Redirect went to $location"; exit 1; }

echo "Smoke test passed for version $version"
