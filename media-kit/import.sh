#!/usr/bin/env bash
# Usage: bash media-kit/import.sh <folder of new .mp4/.jpg/.png files named by shot id>
set -euo pipefail
src=${1:?give the folder of new files}
src=$(cd "$src" && pwd)
cd "$(dirname "$0")/.."
command -v ffmpeg >/dev/null || { echo "ffmpeg is needed (Mac: brew install ffmpeg)"; exit 1; }
new=" acl_graft graft_healing "
bad=0
for f in "$src"/*; do
  [ -f "$f" ] || continue
  name=$(basename "$f"); id=${name%.*}
  ext=$(printf '%s' "${name##*.}" | tr 'A-Z' 'a-z')
  if [ ! -f "images/$id.jpg" ] && [[ "$new" != *" $id "* ]]; then
    echo "SKIP  $name: not a known shot id"; bad=1; continue
  fi
  case $ext in
    mp4|mov)
      d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
      if awk "BEGIN{exit !($d < 9.5)}"; then echo "SKIP  $name: only ${d}s, needs 10s"; bad=1; continue; fi
      ffmpeg -nostdin -v error -y -i "$f" -t 10 -an -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p \
        -vf "scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))'" \
        -movflags +faststart ".import.mp4"
      mv .import.mp4 "videos/$id.mp4"; out="videos/$id.mp4" ;;
    jpg|jpeg|png)
      ffmpeg -nostdin -v error -y -i "$f" -frames:v 1 -update 1 -q:v 4 -vf "scale='min(900,iw)':-2" ".import.jpg"
      mv .import.jpg "images/$id.jpg"; out="images/$id.jpg" ;;
    *) echo "SKIP  $name: unsupported type"; bad=1; continue ;;
  esac
  echo "OK    $out ($(($(wc -c < "$out") / 1024)) KB)"
done
exit $bad
