#!/usr/bin/env bash
# Publish site/publication to the gh-pages branch, which GitHub Pages serves at
# https://adarshmishra0004.github.io/format-parity/ (Settings -> Pages -> Deploy from a branch: gh-pages, root).
# Run from anywhere in the repository after main is committed and pushed. Checks first: a complete real
# claims.json, real film copies (not symlinks) and all 15 films. Leaves out the tools, the placeholder claims
# file and the working notes (README.md, OUTREACH.md, package.json).
set -eu
cd "$(git rev-parse --show-toplevel)"
SITE=site/publication
node "$SITE/tools/check_claims.mjs" "$SITE/data/claims.json"
if [ -n "$(find "$SITE/media" -type l -print -quit)" ]; then
  echo "media/ holds symlinks: run node $SITE/tools/make_media.mjs --copy first"; exit 1
fi
n=$(find "$SITE/media" -maxdepth 1 -name '*.mp4' | wc -l | tr -d ' ')
[ "$n" -ge 15 ] || { echo "media/ has $n films, expected 15: run node $SITE/tools/make_media.mjs --copy"; exit 1; }

src=$(git rev-parse --short HEAD)
tmp=$(mktemp -d)
cleanup() { git worktree remove --force "$tmp" 2>/dev/null || true; rm -rf "$tmp"; git branch -D gh-pages-first 2>/dev/null || true; }
trap cleanup EXIT
if git ls-remote --exit-code --heads origin gh-pages >/dev/null 2>&1; then
  git fetch -q origin gh-pages
  git worktree add -q --detach "$tmp" origin/gh-pages
else
  git worktree add -q --detach "$tmp"
  git -C "$tmp" checkout -q --orphan gh-pages-first
  git -C "$tmp" rm -rfq .
fi
rsync -a --delete --exclude .git --exclude tools/ --exclude data/claims.placeholder.json --exclude README.md \
  --exclude OUTREACH.md --exclude package.json --exclude .gitignore --exclude .DS_Store "$SITE/" "$tmp/"
touch "$tmp/.nojekyll"   # serve the files as they are, without Jekyll
git -C "$tmp" add -A
if git -C "$tmp" diff --cached --quiet; then echo "gh-pages is already up to date"; exit 0; fi
git -C "$tmp" commit -q -m "Publish the site from main $src"
git -C "$tmp" push -q origin HEAD:refs/heads/gh-pages
echo "gh-pages updated from main $src"
