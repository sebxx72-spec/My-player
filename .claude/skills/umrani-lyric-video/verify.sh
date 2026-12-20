#!/usr/bin/env bash
# Bani hui video ko check karta hai ke style theek hai ya nahi.
# User ko video dene se PEHLE chalao.
#
# Usage:  bash verify.sh out/video.mp4
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
V="${1:-out/video.mp4}"
[ -f "$V" ] || { echo "Video nahi mili: $V"; exit 1; }

FAIL=0
say() { if [ "$1" = ok ]; then echo "  [theek]  $2"; else echo "  [GHALAT] $2"; FAIL=1; fi; }

echo "Check kar raha hoon: $V"
echo

# --- video ki shakl ---
read -r W H FPS < <(ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$V" | tr ',' ' ')
[ "$W" = 1080 ] && [ "$H" = 1080 ] && say ok "1080x1080" || say no "1080x1080 hona chahiye, mila ${W}x${H}"
[ "${FPS%%/*}" = 30 ] && say ok "30 fps" || say no "30 fps hona chahiye, mila $FPS"

# --- awaz maujood hai ---
A=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of csv=p=0 "$V")
[ -n "$A" ] && say ok "awaz maujood hai ($A)" || say no "awaz nahi hai"

# --- lambai lyrics.js ke duration se milti hai ---
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
WANT=$(grep -o 'duration:[^,]*' "$HERE/lyrics.js" | grep -o '[0-9.]*')
python3 - "$D" "$WANT" <<'PY' && say ok "lambai lyrics.js se milti hai" || say no "lambai nahi milti"
import sys
d, w = float(sys.argv[1]), float(sys.argv[2])
sys.exit(0 if abs(d - w) < 0.3 else 1)
PY

# --- setup poora tha ---
[ -f "$HERE/assets/singer_cut.png" ] && say ok "assets/singer_cut.png maujood" \
  || say no "assets/singer_cut.png nahi mili"
[ -f "$HERE/assets/girl.png" ] && say no "assets/girl.png yahan nahi honi chahiye — is style me sirf EK cut-out hai" \
  || say ok "sirf ek cut-out (larki ki tasveer nahi)"
NAME=$(grep -o 'watermark:[^,]*' "$HERE/lyrics.js" | sed 's/.*"\(.*\)".*/\1/')
[ -n "${NAME// /}" ] && say ok "watermark ka naam: $NAME" || say no "watermark ka naam khali hai"

# --- template chhera to nahi gaya (naapi hui jagahein) ---
for k in 'height:580px' 'left:196px;top:399px' 'left:328px;top:426px' '400 44px/1.4 Sch' 'const SPEED=1100, SOFT=55' \
         'left:332px;top:593px' '400 24px/1 Sans' 'left:331px;top:625px' 'width:1080px;height:1080px'; do
  grep -qF "$k" "$HERE/template.html" && say ok "template wahi hai ($k)" \
    || say no "template badal diya gaya hai, ye nahi mila: $k"
done

# --- rangeen emoji font maujood hai (warna emoji khali dabbe banenge) ---
fc-list 2>/dev/null | grep -qi "NotoColorEmoji" && say ok "rangeen emoji font maujood hai" \
  || say no "Noto Color Emoji font nahi mila (Ubuntu: apt install fonts-noto-color-emoji)"

# --- lyrics ka waqt aage barhta hai aur duration ke andar hai ---
node -e '
const fs=require("fs"),vm=require("vm");const w={};w.window=w;vm.createContext(w);
vm.runInContext(fs.readFileSync(process.argv[1],"utf8"),w);
let bad=[],last=-1;
for(const l of w.LYRICS){
  if(l.e<=l.s) bad.push(`"${l.t}" ka e, s se bara nahi`);
  if(l.s<last) bad.push(`"${l.t}" peeche chala gaya`);
  if(l.e>w.CONFIG.duration+0.01) bad.push(`"${l.t}" duration se aage hai`);
  last=l.s;
}
if(bad.length){console.error(bad.join("; "));process.exit(1)}
' "$HERE/lyrics.js" && say ok "lyrics ka waqt theek hai" || say no "lyrics ke waqt mein gharbar"

echo
if [ "$FAIL" = 0 ]; then echo "Sab theek. Video user ko di ja sakti hai."
else echo "Kuch theek nahi. Upar [GHALAT] wali cheezein durust karo, phir dobara render karo."; exit 1; fi
