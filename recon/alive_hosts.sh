#!/usr/bin/env bash
# Probe hostnames from stdin with curl; print those that respond.
set -euo pipefail

timeout_s="${1:-5}"

while IFS= read -r host; do
  [[ -z "$host" || "$host" == \#* ]] && continue
  url="$host"
  if [[ "$url" != http://* && "$url" != https://* ]]; then
    url="https://$host"
  fi
  if curl -k -sS -o /dev/null -m "$timeout_s" -w "%{http_code}" "$url" | grep -Eq '^[2-5][0-9][0-9]$'; then
    echo "$host"
  fi
done
