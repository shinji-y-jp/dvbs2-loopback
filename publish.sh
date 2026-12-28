#!/usr/bin/env bash
# Explicit manual publication from a clean copy. Never overwrite an existing repository.
set -euo pipefail
cd "$(dirname "$0")"
target=shinji-y-jp/dvbs2-loopback
if [[ ${1:-} != --public ]]; then
    echo "To create a public GitHub repository at $target run: bash publish.sh --public"
    exit 2
fi
command -v git >/dev/null
command -v gh >/dev/null || { echo 'Install GitHub CLI (gh) first.'; exit 1; }
if ! gh auth status --hostname github.com >/dev/null 2>&1; then
    gh auth login --hostname github.com --web --git-protocol https
fi
login=$(gh api --hostname github.com user --jq .login)
[[ "$login" == "shinji-y-jp" ]] || { echo "Wrong account: $login"; exit 1; }
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp README.md LICENSE .gitignore app.py loopback.py test_loopback.py run.sh setup.sh "$work/"
cd "$work"
chmod +x run.sh setup.sh app.py loopback.py
git init -b main
git add README.md LICENSE .gitignore app.py loopback.py test_loopback.py run.sh setup.sh
git -c user.name="$login" -c user.email="$login@users.noreply.github.com" commit -m 'DVB-S2 software loopback with camera and headless TS verification'
export GH_HOST=github.com
gh repo create "$target" --public --description "DVB-S2 software loopback on Linux with GNU Radio and FFmpeg. No SDR required."
git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push "https://github.com/$target.git" main:main
gh repo view "$target" --json url,visibility
