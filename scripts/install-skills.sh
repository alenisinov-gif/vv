#!/usr/bin/env bash
# Installs the 5 Claude Code skills from the reel into a skills folder (default: ~/.claude/skills,
# which makes them available in every project). Pinned to the commits that were reviewed.
set -euo pipefail
DEST="${1:-$HOME/.claude/skills}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
mkdir -p "$DEST"
fetch() { # repo sha -> $TMP/<name>
  local dir="$TMP/${1//\//_}"
  git init -q "$dir" && git -C "$dir" fetch -q --depth 1 "https://github.com/$1.git" "$2" && GIT_LFS_SKIP_SMUDGE=1 git -C "$dir" checkout -q FETCH_HEAD
}
fetch DietrichGebert/ponytail ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10
fetch mattpocock/skills b2fb44151ea2afdfc7a15b5928eff495285e2dc4
fetch LuD1161/codex-review-skill 75bcb50a5632d4d61c2dddd9114fd1e4c86f9ad1
fetch heygen-com/hyperframes 76014856b9ffd466f5daf7b3c40a652eddf29df2
fetch mvanhorn/last30days-skill 7b4eb89f74979945734c6c8601ef25f78e5ce476
# 1. Ponytail (smallest change that works)
cp -r "$TMP"/DietrichGebert_ponytail/skills/* "$DEST"/
# 2. Grill Me (Matt Pocock) + the "grilling" skill it calls
cp -r "$TMP"/mattpocock_skills/skills/productivity/{grill-me,grilling} "$DEST"/
# 3. Codex Review (plan + code review loops with OpenAI Codex CLI)
for s in plan code; do
  rm -rf "$DEST/codex-review-$s"; cp -r "$TMP/LuD1161_codex-review-skill/skills/$s" "$DEST/codex-review-$s"
  sed -i "0,/^---$/s//---\nname: codex-review-$s/" "$DEST/codex-review-$s/SKILL.md"
done
# 4. HyperFrames (HTML -> video) and its companion skills
cp -r "$TMP"/heygen-com_hyperframes/skills/* "$DEST"/
# 5. last30days (research Reddit / X / YouTube etc. from the last 30 days)
rm -rf "$DEST/last30days"; cp -r "$TMP"/mvanhorn_last30days-skill/skills/last30days "$DEST"/
rm -f "$DEST/plugin.json"
echo "Installed skills into $DEST:"; ls "$DEST"
