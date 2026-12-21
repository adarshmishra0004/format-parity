#!/bin/sh
# Phase 5/6 only, after `samebits analyze` has written the real claims file:
# check <repo>/data/claims.json against every id the site reads, and the replay audit report (default: the newest
# <repo>/replay/*.json) for a clean pass, then copy both next to the site (data/claims.json, data/replay.json).
#
#   sh tools/stage.sh [path/to/claims.json] [path/to/replay.json]
#
# Refuses the placeholder file, any file that lacks an id the site reads, and a replay audit that did not pass.
# Never edits the source files.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
src=${1:-"$here/../../data/claims.json"}
replay=${2:-$(ls "$here"/../../replay/*.json | sort | tail -n 1)}
node "$here/tools/check_claims.mjs" "$src" "$replay"
cp "$src" "$here/data/claims.json"
cp "$replay" "$here/data/replay.json"
echo "staged $src -> $here/data/claims.json"
echo "staged $replay -> $here/data/replay.json"
