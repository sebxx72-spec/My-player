#!/usr/bin/env bash
# Is skill ko .claude/skills/ mein rakhta hai aur batata hai ke kya install karna baqi hai.
# Khud kuch install nahi karta.
set -u

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NAME="$(basename "$HERE")"

# Kahan rakhna hai: project ka .claude agar maujood ho, warna ghar ka ~/.claude
if [ -d ".claude" ] && [ "$(pwd)" != "$HERE" ]; then
  DEST="$(pwd)/.claude/skills"
elif [ -d "$HOME/.claude" ]; then
  DEST="$HOME/.claude/skills"
else
  DEST="$HOME/.claude/skills"
fi

echo "Skill:  $NAME"
echo "Jagah:  $DEST/$NAME"
echo

if [ "$HERE" = "$DEST/$NAME" ]; then
  echo "Pehle se wahin maujood hai, copy karne ki zaroorat nahi."
else
  if [ -e "$DEST/$NAME" ]; then
    printf "Wahan pehle se kuch hai. Badal doon? [y/N] "
    read -r a
    case "$a" in [yY]*) ;; *) echo "Chhod diya."; exit 0 ;; esac
    rm -rf "${DEST:?}/${NAME:?}"
  fi
  mkdir -p "$DEST" && cp -r "$HERE" "$DEST/$NAME" || { echo "Copy nahi ho saki."; exit 1; }
  echo "Rakh di gayi."
fi

echo
echo "Ab ye cheezein check kar raha hoon:"
MISS=0
chk() {  # chk "naam" "command" "install ka tareeqa"
  if eval "$2" >/dev/null 2>&1; then
    echo "  [hai]    $1"
  else
    echo "  [NAHI]   $1   ->  $3"
    MISS=1
  fi
}
chk "node"              "command -v node"                                  "https://nodejs.org"
chk "ffmpeg"            "command -v ffmpeg"                                "apt install ffmpeg  (Mac: brew install ffmpeg)"
chk "python3"           "command -v python3"                               "https://python.org"
chk "playwright + chromium" \
    "node -e \"require('playwright').chromium.executablePath()\"" \
    "npm i playwright && npx playwright install chromium"
chk "rembg + pillow"    "python3 -c 'import rembg, PIL'"                   "pip install \"rembg[cpu]\" pillow"
chk "rangeen emoji font" "fc-list | grep -qi NotoColorEmoji"                  "apt install fonts-noto-color-emoji"
# Sirf tab chahiye jab reference par lyrics likhi hui na hon (SKILL.md 5.5).
# Nahi hai to kaam ruke ga nahi — bas gaana sun kar lyrics nahi ban payengi.
if python3 -c 'import faster_whisper' 2>/dev/null; then
  echo "  [hai]   faster-whisper (gaana sun kar lyrics ke liye)"
else
  echo "  [nahi]  faster-whisper (sirf tab chahiye jab reference par lyrics na hon)"
  echo "          pip install faster-whisper   # aur chalate waqt: export HF_HUB_DISABLE_XET=1"
fi

echo
if [ "$MISS" = "0" ]; then
  echo "Sab taiyar hai."
else
  echo "Upar jo [NAHI] likha hai wo install kar lo, phir sab taiyar hai."
fi
echo
echo "Istemal: AI se kaho \"Umrani skill se lyric video banao\" aur reference video do."
echo "Wo tumse singer ki photo aur watermark ka naam maangega (is style mein larki nahi hai)."
