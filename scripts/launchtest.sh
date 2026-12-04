#!/bin/sh
# launchtest: builds this repo's image next to two common alternatives and
# prints REAL measured numbers (size, user, shipped tooling).
# Runs on a GitHub runner. Nothing to install on your machine.
set -u
cd "$(dirname "$0")/.."

build() { docker build -q -f "$2" -t "lt-$1" . >/dev/null 2>&1; }
size_mb() { docker image inspect "lt-$1" --format '{{.Size}}' | awk '{printf "%.0f", $1/1048576}'; }
uid() { docker run --rm --entrypoint id "lt-$1" -u 2>/dev/null || echo "?"; }
has_npm() { docker run --rm --entrypoint sh "lt-$1" -c 'command -v npm >/dev/null && echo yes || echo no' 2>/dev/null || echo no; }
has_shell_pkg() { docker run --rm --entrypoint sh "lt-$1" -c 'command -v apk >/dev/null && echo yes || echo no' 2>/dev/null || echo no; }

build naive    examples/single-stage-node/Dockerfile   || { echo "build failed: naive"; exit 1; }
build alpine   examples/single-stage-alpine/Dockerfile || { echo "build failed: alpine"; exit 1; }
build secure   Dockerfile                              || { echo "build failed: secure"; exit 1; }

n=$(size_mb naive); a=$(size_mb alpine); s=$(size_mb secure)

echo "## launchtest results (measured just now on a GitHub runner)"
echo
echo "| Image | Size (MB) | Runs as UID | npm shipped | apk shipped |"
echo "|---|---:|---:|:---:|:---:|"
echo "| Single stage, node:26 | $n | $(uid naive) | $(has_npm naive) | $(has_shell_pkg naive) |"
echo "| Single stage, node:26-alpine | $a | $(uid alpine) | $(has_npm alpine) | $(has_shell_pkg alpine) |"
echo "| **This repo (multi-stage)** | **$s** | **$(uid secure)** | **$(has_npm secure)** | **$(has_shell_pkg secure)** |"
echo
echo "- Smaller than the full image: $((n - s)) MB saved ($(( (n - s) * 100 / n ))%)"
echo "- Compared to the alpine single stage: $((a - s)) MB difference"
echo "- UID 0 means root. Anything else is an unprivileged user."
echo
echo "Numbers come from this run, not from the README."
