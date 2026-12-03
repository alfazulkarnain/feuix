#!/bin/sh
# Usage: ./install.sh [-y] [target-dir]   (default: ~/.claude/skills/feuix)
set -eu
yes=0
[ "${1:-}" = "-y" ] && { yes=1; shift; }
src=$(cd "$(dirname "$0")" && pwd)
dest=${1:-"$HOME/.claude/skills/feuix"}

if [ -e "$dest" ]; then
  # only ever replace a previous feuix install, never an arbitrary directory or the source
  [ "$(cd "$dest" && pwd -P)" != "$(cd "$src" && pwd -P)" ] || { echo "target is the source folder" >&2; exit 1; }
  [ ! -e "$dest/.git" ] && grep -qx 'name: feuix' "$dest/SKILL.md" 2>/dev/null \
    || { echo "$dest exists and is not a feuix install; not touching it" >&2; exit 1; }
  if [ "$yes" != 1 ]; then
    printf 'Replace %s? [y/N] ' "$dest"; read -r a || a=n
    [ "$a" = y ] || exit 1
  fi
  rm -rf "$dest/modules" "$dest/references" "$dest/examples" "$dest/scripts"
fi

mkdir -p "$dest"
cp -R "$src/SKILL.md" "$src/README.md" "$src/install.sh" "$src/modules" "$src/references" "$src/examples" "$src/scripts" "$dest/"
find "$dest" \( -name .DS_Store -o -name __pycache__ \) -prune -exec rm -rf {} +
echo "Installed feuix to $dest"
