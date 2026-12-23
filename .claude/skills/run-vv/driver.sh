#!/usr/bin/env bash
# Driver for The Mind Blueprint reel projects (HyperFrames). Run from the repo root.
# Usage: driver.sh <cmd> <project-dir> [args]
#   new-hook <slug>            scaffold videos/hook-reels/mind-blueprint-hooks/<slug> from its entry in tools/hooks.json
#   setup                      install local TTS deps (kokoro-onnx, soundfile)
#   tts     <proj>             voice lines from <proj>/audio_request.json -> assets/voice, audio_meta.json
#   build   <proj>             regenerate index.html (+ music) from the project's generator script
#   check   <proj>             HyperFrames check; prints ok + finding codes (ignores known-noise codes)
#   snap    <proj> <t1,t2,..>  still frames at those seconds -> prints a strip jpg path to Read
#   render  <proj>             render renders/<name>.mp4 and print duration/streams
#   frames  <mp4> <t1> [t2..]  frames from a rendered mp4 -> prints a strip jpg path to Read
set -euo pipefail
HF="node /root/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
OUT="${TMPDIR:-/tmp}/vv-driver"; mkdir -p "$OUT"
cmd="${1:-}"; p="${2:-}"
name() { basename "$(cd "$1" && pwd)"; }
total() { python3 -c "import re,sys;print(re.search(r'data-composition-id=\"main\"[^>]*data-duration=\"([0-9.]+)\"',open(sys.argv[1]).read()).group(1))" "$1/index.html"; }
case "$cmd" in
  new-hook)
    H=videos/hook-reels/mind-blueprint-hooks; s="$p"; mkdir -p "$H/$s/assets"
    for f in package.json hyperframes.json CLAUDE.md AGENTS.md; do cp "$H/01-shower-ideas/$f" "$H/$s/"; done; cp "$H/01-shower-ideas/assets/logo.svg" "$H/$s/assets/"
    python3 - "$H" "$s" <<'PY'
import json, sys
H, s = sys.argv[1:]; x = {h["slug"]: h for h in json.load(open(f"{H}/tools/hooks.json"))}[s]
json.dump({"voice": "af_heart", "speed": 1.0, "lines": [{"id": "l1", "text": x["l1"]}, {"id": "l2", "text": x["l2"]}], "bgm": {"mode": "none"}}, open(f"{H}/{s}/audio_request.json", "w"), indent=2)
json.dump({"id": f"mind-blueprint-hook-{s}", "name": f"mind-blueprint-hook-{s}"}, open(f"{H}/{s}/meta.json", "w"))
PY
    echo "$H/$s" ;;
  setup) pip install -q kokoro-onnx soundfile numpy && echo "setup ok" ;;
  tts) (cd "$p" && rm -rf assets/voice && timeout 900 $HF --script /root/.claude/skills/media-use/audio/scripts/audio.mjs --provider kokoro --only tts 2>&1 | grep -E "voices:|total voice|✗|rror") ;;
  build)
    n=$(name "$p")
    if [ -f "$p/tools/build.py" ]; then (cd "$p" && python3 -I tools/build.py | tail -1 && python3 -I tools/sound.py assets "$(python3 -c "import math;print(math.ceil($(total .)))")")
    elif [ -f "$p/tools/build_hook.py" ]; then (cd "$p" && python3 -I tools/build_hook.py . && python3 -I tools/pad.py assets/music_dreamy_pad.wav "$(total .)" >/dev/null)
    elif [ -f "$p/../tools/build.py" ]; then (cd "$p" && python3 -I ../tools/build.py ../tools/hooks.json "$n" . && python3 -I ../tools/pad.py assets/music.wav "$(total .)" >/dev/null)
    else echo "no generator found for $p"; exit 1; fi ;;
  check)
    (cd "$p" && $HF check --json >/dev/null 2>&1 || true
     f=$(ls -t .hyperframes/artifacts/checks/*.json | head -1)
     python3 - "$f" <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); noise = {"line_unread", "timeline_track_too_dense", "nested_structure_needs_subcomposition", "composition_file_too_large", "duplicate_media_discovery_risk", "gsap_repeated_fromto_without_baseline"}
seen = {}
def walk(o):
    if isinstance(o, dict):
        c = o.get("code")
        if c and o.get("message") and c not in noise and c not in seen: seen[c] = f'{o.get("severity")} {c}: {str(o.get("message"))[:160]} {o.get("text", "")}'
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(d); print("ok:", d.get("ok")); [print(" ", v) for v in seen.values()]
PY
    ) ;;
  snap)
    (cd "$p" && $HF snapshot --at "$3" >/dev/null 2>&1)
    D=$(ls -td "$p"/.hyperframes/artifacts/snapshots/*/ | head -1); s="$OUT/snap-$(name "$p").jpg"
    ffmpeg -v error -y -pattern_type glob -i "$D/frame-*.png" -vf "crop=1080:1050:0:260,scale=360:350,tile=$(c=$(ls "$D"/frame-*.png | wc -l); [ $c -gt 5 ] && echo 5 || echo $c)x$(( ($(ls "$D"/frame-*.png | wc -l) + 4) / 5 ))" -frames:v 1 "$s" && echo "$s" ;;
  render)
    n=$(name "$p"); (cd "$p" && mkdir -p renders && rm -f "renders/$n.mp4" && timeout 1500 $HF render --output "renders/$n.mp4" > "$OUT/render-$n.log" 2>&1) || { tail -20 "$OUT/render-$n.log"; exit 1; }
    ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact "$p/renders/$n.mp4" ;;
  frames)
    mp4="$p"; shift 2; i=0; args=(); for t in "$@"; do ffmpeg -v error -y -ss "$t" -i "$mp4" -frames:v 1 -vf "crop=1080:1050:0:260,scale=360:350" "$OUT/f$i.png"; args+=(-i "$OUT/f$i.png"); i=$((i+1)); done
    s="$OUT/frames.jpg"; if [ $i -gt 1 ]; then ffmpeg -v error -y "${args[@]}" -filter_complex "hstack=$i" "$s"; else cp "$OUT/f0.png" "$s"; fi; echo "$s" ;;
  *) sed -n '2,13p' "$0"; exit 1 ;;
esac
