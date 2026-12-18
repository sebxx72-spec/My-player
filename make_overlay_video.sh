#!/usr/bin/env bash
# Usage: make_overlay_video.sh <clip.mp4> <overlay.png> <out.mp4> [start] [duration]
# Fills the transparent box of the 1080x1920 overlay (x=9,y=821, 1062x806; content block vertically centered) with the clip,
# scaled to cover and center-cropped so there are no black bars.
set -euo pipefail
# CROPX=0..1 picks which part of a wider clip is kept (0=left, 0.5=center, 1=right)
CROPX=${CROPX:-0.5}
CLIP=$1; OVL=$2; OUT=$3; SS=${4:-0}; DUR=${5:-}
BX=9; BY=821; BW=1062; BH=806
DARGS=(); [ -n "$DUR" ] && DARGS=(-t "$DUR")
ffmpeg -y -ss "$SS" "${DARGS[@]}" -i "$CLIP" -loop 1 -i "$OVL" -filter_complex "
color=black:s=1080x1920:r=30[bg];
[0:v]scale=${BW}:${BH}:force_original_aspect_ratio=increase,crop=${BW}:${BH}:(iw-ow)*${CROPX}:(ih-oh)/2,setsar=1,fps=30[v];
[bg][v]overlay=${BX}:${BY}:shortest=1[b];
[b][1:v]overlay=0:0:shortest=1,format=yuv420p[out]" \
 -map "[out]" -map 0:a? -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
