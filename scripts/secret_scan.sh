#!/usr/bin/env bash
# Fail if likely secrets appear in tracked or staged files (excluding .env and .env.example).
set -u
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
files=$( (git ls-files; git diff --cached --name-only) 2>/dev/null | sort -u | grep -vE '^\.env(\.example)?$' )
[ -z "$files" ] && { echo "secret_scan: no tracked files"; exit 0; }
pattern='(sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|APP_CERTIFICATE\s*[:=]\s*["'"'"']?[0-9a-f]{32}|CUSTOMER_SECRET\s*[:=]\s*["'"'"']?[0-9A-Za-z]{16,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)'
hits=$(echo "$files" | xargs grep -nIE "$pattern" 2>/dev/null)
if [ -n "$hits" ]; then
  echo "secret_scan: FAIL"; echo "$hits" | sed -E 's/(.{0,60}).*/\1.../'; exit 1
fi
echo "secret_scan: OK ($(echo "$files" | wc -l | tr -d ' ') files)"
