---
name: umrani-lyric-video
description: "Umrani Skill — build a Sindhi/Urdu lyric video in the Umrani style: one singer cut-out at the bottom left, bold Noto Naskh Arabic lyrics right of centre, a small plain-sans watermark name and two iPhone-style emoji rows, all over the user's own Ajrak background with his own lighting and effects. Use when the user asks for the Umrani style or the Umrani skill, or gives a reference whose lyrics sit right of centre in a bold naskh face with an emoji row above them and a tiny emoji row under the name. For the Scheherazade + Great Vibes two-cut-out look use the sindhi-lyric-video skill instead. Reads the lyrics off the reference video's own screen, keeps that video's audio, renders 1080x1080."
---

# UMRANI SKILL — Sindhi lyric video, Umrani style

The user calls this **the Umrani skill**. Its folder is `umrani-lyric-video`.

This document is written so that **any** AI — with this folder, or with only this text — produces
the *same* video from the same inputs. Every number below was measured off the reference video,
frame by frame. None of it is taste, and none of it is open to improvement.

---

## 0. THE ONE RULE

**You do not design anything. You run `template.html` exactly as it is.**

**The only file you may edit is `lyrics.js`.**

| You change | You never touch |
|---|---|
| `lyrics.js` — lyrics, their timing, duration, watermark name, the two emoji rows | `template.html` |
| `assets/singer_cut.png` — made from the singer's photo with `cutout.py` | `render.js`, `stills.js`, `cutout.py` |
| `assets/song.wav` — taken from the reference video | the fonts in `assets/fonts/` |

### Do not do any of these

- Do not write your own HTML / CSS / JS / Python / ffmpeg filters to draw the video.
  The renderer already exists. Use it.
- Do not use MoviePy, Remotion, After Effects, a `drawtext` chain, CapCut or an image-generation
  model. Only `render.js`.
- Do not substitute a font, even one that "looks the same". The fonts are in `assets/fonts/`.
- Do not move, resize, recolour or restyle anything. Section 6 lists every position to the pixel.
- Do not add a second cut-out, a logo, a progress bar, a border, a music visualiser or a
  "modern" transition.
- Do not change the aspect ratio. It is 1080 × 1080.
- Do not re-time the effects. The warm flash is at 1.03 s and every 5 s after. Final.
- Do not skip the still check. Do not skip asking the user for the inputs.
- Do not "fix" the small lyric size. 37 px is the reference's own size, deliberately.

If something genuinely looks broken, **ask the user** before changing it. Do not fix it silently.

Sections 6–11 are also a rebuild spec: if these files are ever lost, those numbers are the whole
design. While the files are present, they are not an invitation to reimplement anything.

---

## 1. Which style is this, and which is the other one

The user has **two** locked styles. Picking the wrong one is the most common mistake.

| | **Umrani skill** (this one) | `sindhi-lyric-video` (Style A) |
|---|---|---|
| Cut-outs | **one** — the singer, bottom left, 530 px | two — singer bottom left + girl top right, 500 px each |
| Lyric font | **Scheherazade New 600, 47 px** | Scheherazade New 400, 84 px |
| Lyric position | **centre (580, 450)** — above the cap, clear of TikTok's icons | left side, x ≈ 0.29 |
| Watermark | **Roboto 400, 24 px, plain white** | Great Vibes 34 px, cream, with the singer's Sindhi name above it |
| Emoji | **two rows** | none |
| Background, lighting, effects | identical | identical |

If the user says "Umrani", "Umrani wali", "emoji wali", or points at a reference with emoji above
the lyrics — this skill. If he says "hamari purani wali", "do tasveeron wali" — the other one.

---

## 2. Where every part of this style comes from

Two sources, and nothing else:

| From the user's own style (do not change) | From the Umrani reference video (measured) |
|---|---|
| Ajrak background: base gradient, red pool, drifting block-print tile | the lyric font, its size, its position |
| lighting: warm light leak every 5 s, left-edge fire bar | the lyric fade in and fade out |
| gold dust, film grain, vignette | the blinking opening title |
| slow stage zoom, black fade in / fade out | the English watermark: font, size, position |
| | both emoji rows: which emoji, their size, their position |
| | the single singer cut-out, bottom left, and its size |

Say this back to the user in your own words when you start, so he can catch it early if you have
the two mixed up.

---

## 3. What the user gives you, and what you turn it into

| The user gives | You turn it into |
|---|---|
| a reference lyric video | the lyrics + their timing (read off its screen) → `lyrics.js`, and the audio → `assets/song.wav` |
| a photo of the singer | `assets/singer_cut.png` via `cutout.py` |
| a watermark name | `watermark` in `lyrics.js` |
| (optional) emoji he wants | `emojiTop` / `emojiBottom` in `lyrics.js` |

Nothing else is an input. Nothing else is a decision.

---

## 4. STEP 0 — Collect two things. Do not start without them.

**Stop and ask before doing any other work.** Do not analyse the video, do not write any file, do
not render anything until both are in hand. No photo is bundled with this skill on purpose — if one
is missing, ask; never substitute, never generate, never silently use somebody else's.

Ask both in one message:

> **1. Singer ki photo** — jiska gaana hai. Jitni saaf ho utni achhi.
> **2. Watermark ka naam** — tumhare account ka naam, jo neeche likha aayega.
>
> (Emoji ki do qatarein default lagi hui hain — lyrics ke upar 🥹❤️‍🩹🎧 aur naam ke neeche
> ❤️🦋🥰🌸. Koi aur emoji chahiye to bata dena, warna yehi rahengi.)

Then:

- Run `cutout.py` on the photo → `assets/singer_cut.png` (section 12).
- Put the name in `lyrics.js` as `watermark`, **exactly** as the user typed it, underscores and all.
  The reference's own watermark is `Umrani_lovers`. Roboto renders ALL CAPS fine, so follow his
  spelling; do not "tidy" it. The user's current watermark is **`Minahil Edits`** (it was
  `AQSA EDITS` until December 2026) - use it unless he names another one for that video.

If the user has no photo of the singer at all, you may crop one out of the reference video as a
last resort — a 576 px source gives a visibly soft cut-out. **Tell him before you do it, and offer
to redo it** the moment he has a better photo.

---

## 5. STEP 1 — Read the lyrics off the reference video

The lyrics printed on the reference video's own screen are the best source: read them frame by
frame. If the reference has none, you can still do the job — **5.5** listens to the song with a
local speech model and you write the Sindhi yourself. Only ask the user to type the lyrics out if
both of those fail.

### 5.1 Look at the video first

```bash
V=reference.mp4
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 "$V"
```

### 5.2 Contact sheets — to see the whole song

```bash
ffmpeg -v error -i "$V" -vf "fps=2,scale=240:240,\
drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=6x4" sheet_%02d.png
```

Open them. You now know roughly which line is on screen when, and where the platform's own outro
starts.

### 5.3 Blow up the lyric band — to read the spelling

```bash
# crop=W:H:X:Y — Y is the top of the lyric band. For the Umrani reference: crop=576:40:0:258
ffmpeg -v error -ss 10 -i "$V" -frames:v 1 \
  -vf "crop=576:40:0:258,scale=2304:-1:flags=lanczos,eq=brightness=0.1:contrast=1.4" line.png
```

Do this for every line, at a time when it is fully visible. Read it letter by letter. Sindhi has
letters Arabic does not — ڙ ٽ ڻ ڪ ٺ ڃ ڱ ڳ ٿ ڌ ڍ — and at 576 px their dots are 2–3 pixels.
Zoom to at least 8×.

### 5.4 Measure the timings — count frames, do not eyeball

```bash
mkdir -p fr
ffmpeg -v error -i "$V" -vf "crop=576:60:0:245" -q:v 3 fr/%04d.jpg
```

Then, per frame, count bright pixels and take the runs:

```python
from PIL import Image; import numpy as np, glob
fs = sorted(glob.glob('fr/*.jpg'))
v = np.array([int((np.array(Image.open(f).convert('L')) > 200).sum()) for f in fs])
on = v > 90                       # threshold: tune until the runs match what you see
s = None
for i, o in enumerate(on):
    if o and s is None: s = i
    if not o and s is not None:
        if i - s > 8: print(f"{s/30:.2f} -> {(i-1)/30:.2f}")
        s = None
```

Write each run into `lyrics.js` as `s` and `e`. A blinking title shows up as several short runs in
a row — merge them into one line and mark it `title: true`; the template does the blinking.

Repeated lines really do repeat in these songs. Do not merge them; keep each repetition with its
own timing.

**Lines that follow each other with no gap.** The bright-pixel run only breaks when the band goes
dark. Where one line wipes out and the next wipes in without a dark frame, two lines read as one
long run. Catch them by comparing each frame's mask with the current line's: when the overlap
(IoU) drops below about 0.45 while the pixel count is still high, the text changed — break there.
A run of 7 s in a song whose other lines last 2 s is the tell.

### 5.4a The timing is the reference's. Never shift it.

`s` and `e` come from the reference video's own frames and go into `lyrics.js` **unchanged**. No
lead, no delay, no "feels better half a second earlier". The audio is the same file, so the
reference's frame numbers already are the match.

This was learned the hard way on `lyric-video-05`: the measured timing was right, the user said
"thoda fast karo", and shifting it -1.00 s, then -0.30 s, then +1.00 s made it worse every time.
Putting the measured numbers back fixed it.

If the user says the lyrics are out of sync:

1. **Do not shift anything yet.** Measure your own output the same way you measured the reference
   (same crop, same threshold) and put the two lists side by side.
2. If they match within 1-2 frames, the timing is right - say so, with the two lists, and look for
   the real cause (wrong line order, a line that is actually sung twice, a missed line break
   inside a long run).
3. Only shift if the user names a direction **and** an amount after seeing that comparison, and
   then shift only the lines he names.

```python
# apni video ko ussi tarah naapo, phir dono fehristein saath rakho
ffmpeg -v error -i out/video.mp4 -vf "crop=1080:70:300:420,scale=540:35" mine/m_%04d.png
```

### 5.5 When the reference has no Sindhi text — listen to it

Earlier versions of this skill said a song cannot be transcribed. That is no longer true. A local,
free speech model does most of the work, and **you** fix its spelling.

```bash
pip install -q faster-whisper
export HF_HUB_DISABLE_XET=1          # zaroori: xet wala host band hai, iske baghair download fail hota hai
ffmpeg -v error -i assets/song.wav -ac 1 -ar 16000 -y /tmp/s16.wav
```

```python
import os, wave, numpy as np
os.environ["HF_HUB_DISABLE_XET"] = "1"
from faster_whisper import WhisperModel
w = wave.open('/tmp/s16.wav')
a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
segs, info = m.transcribe(a, language="sd", beam_size=5, vad_filter=False,
                          condition_on_previous_text=False, word_timestamps=True)
for s in segs:
    for wd in s.words:
        print(f"{wd.start:6.2f} {wd.end:6.2f}  {wd.word}")
```

Three things that are not obvious and cost an hour each to find out:

- **`vad_filter=False`.** With VAD on, a live recording with a loud crowd returns *nothing at all* —
  the filter decides there is no speech. Leave it off.
- **Pass the samples, not the path.** `m.transcribe("file.wav")` crashes on this box
  (`av.open() got an unexpected keyword argument 'metadata_errors'`). Decode with ffmpeg and hand it
  the numpy array.
- **`language="sd"` returns Devanagari**, not Arabic script, e.g. `मा साइब नाही साह जो`. That is
  normal. `language="ur"` returns the single word `موسیقی`, and auto-detect lands on English —
  neither is usable. Keep `sd`.

First run downloads ~3 GB and takes about two minutes; after that a 25-second song takes ~35 s.

#### Turning Devanagari into Sindhi

This part is yours, not the model's. Read the Devanagari out loud in your head and write the Sindhi
word it stands for. On the song this was built from, that gave **7 of 9 lines exactly right**:

| Whisper | What it is |
|---|---|
| असर आहे अलाह जो | آسرو آهي الله جو |
| पाथल आहा वाह जो | ڦاٿل آهيان واه جو |
| आर देवी तुस | يار ڏي ويندس |
| महुब समल तुस | محبوب سان ملندس |
| एसर वन्ये भल्वन्ये | هر سر وڃي پل وڃين |

What it cannot fix: a word the model **mis-heard**. It wrote `साइब` where the singer sang `سانگو`,
and no amount of care turns one into the other. So:

- **A word that lasts several seconds is not a word.** When the singer holds a note, Whisper still
  has to name it, and it names it wrongly — on `lyric-video-07` it reported `ਧਾਗਾ` for a 5.6-second
  melisma where the singer was in fact repeating the previous line. Any word whose `end - start` is
  over about 1.5 s is a sustained note: do not trust what it says there. Look at what the song
  repeats, and ask the user.

- Where two sources exist, use both. On-screen text (Sindhi **or Roman** — TikTok karaoke edits often
  print Roman) gives the spelling; Whisper gives the timing. Together they are close to exact.
- Where only the audio exists, write your best Sindhi and **list every line you are unsure of** for
  the user, with the alternatives. He is a native speaker; fixing two lines costs him nothing,
  finding a wrong word in a finished video costs him a repost.

#### Timing from the audio

`word_timestamps=True` gives every word's start and end. A lyric line's `s` is its first word's
start, `e` is its last word's end. Whisper's word starts sit slightly before the on-screen text of
the same line (the text follows the voice), so **do not mix the two sources for one line** — take all
timings from one or the other, and if the reference has printed lyrics, take them from the reference (see 5.4a).

### 5.6 Cut a platform outro by measuring, not guessing

TikTok appends its own watermark jingle. Find it in the energy profile instead of eyeballing the
contact sheet:

```python
import wave, numpy as np
w = wave.open('/tmp/s16.wav'); sr = 16000
a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
win = int(sr * 0.1)
e = np.array([np.abs(a[i:i+win]).mean() for i in range(0, len(a)-win, win)]); e /= e.max()
for i, v in enumerate(e): print(round(i*0.1, 1), round(float(v), 3))
```

The jingle shows as **a short silence, then a loud burst, then silence to the end** — e.g. song to
19.10, nothing 19.10-19.30, jingle 19.30-20.10, nothing after. Cut at the start of the silence
(19.10) and use that same number as `duration` in `lyrics.js`. A song that simply fades out has no
such gap; do not cut it.

### 5.7 Tell the user

Say plainly that you read the spelling off a low-resolution screen and he should check it. List the
words you are unsure about, with your best guess and the alternatives. Put the same list in a
`NOTE.md` next to the project.

---

## 6. STEP 2 — Take the audio

```bash
# DUR = the length you are keeping (NOT the file's full length)
ffmpeg -v error -y -i "$V" -t <DUR> -vn -ac 2 -ar 44100 \
  -af "afade=t=out:st=<DUR-1.05>:d=1.05" assets/song.wav
```

Cut the platform outro off the end — TikTok's own ending ("TikTok / @user" on a dark blue card) is
usually the last 3–4 seconds and must not be in your video. The contact sheet shows exactly where
it starts. `duration` in `lyrics.js` must equal the length you cut.

Warn the user **once**: the audio is the original copyrighted recording. For TikTok it is safer to
upload the video muted and add the same song from TikTok's own sound library.

---

## 7. STEP 3 — Fill in lyrics.js

That is the only file that changes per song.

```js
window.CONFIG = {
  watermark: "Umrani_lovers",   // user ka naam, jaisa usne likha
  duration: 22.00,              // seconds, audio ki lambai ke barabar

  emojiTop:    "\u{1F979}\u2764\uFE0F\u200D\u{1FA79}\u{1F3A7}",  // 🥹 ❤️‍🩹 🎧
  emojiBottom: "\u2764\uFE0F\u{1F98B}\u{1F970}\u{1F338}",        // ❤️ 🦋 🥰 🌸
};
window.LYRICS = [
  { s: 0.20,  e: 3.70,  t: "محبوب سائين", title: true },
  { s: 3.93,  e: 5.93,  t: "يلي ڪر جدائي" },
  // ...
];
```

- `title: true` → that line blinks (0.567 s on, 0.400 s off). Use it on the opening line only.
- Write emoji as `\u{...}` escapes, not as raw characters — a file that loses its encoding
  somewhere in the chain then still renders correctly.
- To drop a row entirely, set it to `""`. Do not delete the key.

## 8. STEP 4 — Stills first, then render

```bash
node stills.js 1 5 11 17 20.5
# dekh lo, theek lage to:
node render.js 0 <duration> out/video.mp4 3
ffmpeg -v error -y -i out/video.mp4 -c:v libx264 -crf 24 -preset slow -c:a copy \
  -movflags +faststart out/video_light.mp4
```

**Show the user stills first, every time.** Pick one frame on a warm flash (t = 1.03 + 5k) and one
between flashes, so he sees both looks. 4 CPU cores render 22 s in about a minute.

## 9. STEP 5 — Verify before you hand it over

```bash
bash verify.sh out/video.mp4
```

17 checks: 1080 × 1080, 30 fps, audio present, length matches `duration`, the cut-out exists,
**no** `girl.png` (this style has one cut-out), the watermark name is not empty, a colour emoji font
is installed, eight template constants are untouched, and the lyric timings run forward and stay
inside the duration.

If anything comes back `[GHALAT]`, fix it and render again. Do not hand over a video that fails,
and **do not edit `verify.sh` to make it pass.**

---

# THE LOCKED STYLE — exact specification

Canvas **1080 × 1080**, 30 fps, H.264, yuv420p.
The reference was **576 × 576**, so every measured position below is *reference fraction × 1080*
(the scale factor is 1.875).

## 10. Layers, back to front

| # | Layer | Exactly what it is |
|---|---|---|
| 1 | **Base gradient** | `radial-gradient(110% 80% at 28% 28%, #2a0d12 0%, #160a0e 52%, #07060a 100%)` — a deep maroon-black, lit from the upper left |
| 2 | **Red pool** | `radial-gradient(70% 60% at 86% 80%, rgba(120,18,22,.5), transparent 70%)` — a dull red glow in the lower right |
| 3 | **Ajrak pattern** | hand-built Sindhi block-print tile, 120 × 120, drawn as SVG (`<g id="tile">` in `template.html`). Madder red `#7a1418`, indigo `#1c2152`, cream `#f1e6cf`, outline `#120a16`. Each tile: a square, a 45°-rotated square, a central circle, a cream rosette of dots, plus corner and edge dots. Rendered at `opacity:.10`, `mix-blend-mode:screen`, drawn 1380 × 1380 at `left:-150px; top:-150px` and **drifting**: `translate(-(t*8)%120 px, -(t*5)%120 px)`. **No borders, no bands, no frame.** |
| 4 | **Light leak** | full-frame warm wash, `mix-blend-mode:screen`, `linear-gradient(100deg, #d9622b 0%, #e8943f 32%, #efc26a 62%, #f3d68a 100%)`. Opacity 0 almost always — see section 11. |
| 5 | **Left edge light** | warm bar down the left, `left:0; top:0; width:210px; height:1080px`, `mix-blend-mode:screen`, `linear-gradient(to right, rgba(255,132,44,.95), rgba(226,96,32,.40) 40%, transparent 100%)`, masked soft top and bottom (`linear-gradient(to bottom, transparent, #000 18%, #000 82%, transparent)`). Also scales horizontally: `scaleX(1 + 0.14·sin(1.7t + 0.6))`. |
| 6 | **Gold dust** | 55 specks on a canvas, drifting upward, each with its own speed (12–38 px/s), a slow sideways sway (±18 px), and a twinkle. Colour `rgba(255, 215–250, 160, 0.45 × twinkle)`, radius 1–3.2 px. **Positions come from a hash of the index, never `Math.random()` per frame** — that is what makes re-renders identical. |
| 7 | **Singer cut-out** | `left:0; bottom:0; height:530px; width:auto`. Background removed, no frame, no border, no bottom fade, **no zoom**. Filter `contrast(1.03) saturate(1.02) drop-shadow(0 0 24px rgba(0,0,0,.65))`. Reference: he sits at x 0 and is 0.538 of the frame tall → 580 px; the user then asked for 530 px so the cap drops clear of the lyrics. |
| 8 | **Top emoji row** | Noto Color Emoji **35 px**, `drop-shadow(0 2px 6px rgba(0,0,0,.85))`. CSS box `left:98px; top:320px; width:700px; height:50px`, flex-centred → centre **(448, 345)**. It sits left of the lyric centre — that is where the reference's editor put it. Do not "align" it. |
| 9 | **Lyrics** | **Scheherazade New 600, 47 px** with `-webkit-text-stroke:0.35px #fff`, white, `direction:rtl`, **`line-height:2`** (see "Why line-height 2"), `white-space:nowrap`, `text-align:center`, `text-shadow: 0 0 10px rgba(255,255,255,.12), 0 2px 6px rgba(0,0,0,.95)`. CSS box `left:230px; top:350px; width:700px; height:200px`, flex-centred → centre **(580, 450)**; lines stacked absolutely inside it. |
| 10 | **Watermark name** | Roboto **400, 25 px**, pure white, `text-shadow: 0 1px 4px rgba(0,0,0,.95)`. CSS box `left:234px; top:523px; width:700px; height:40px` → centre **(584, 543)**. Plain — no glow, no script face, no letter-spacing. |
| 11 | **Bottom emoji row** | Noto Color Emoji **15 px**, `drop-shadow(0 1px 3px rgba(0,0,0,.9))`. CSS box `left:233px; top:556px; width:700px; height:30px` → centre **(583, 571)**, 28 px under the name. |

### Why the text column sits where it does

The reference put its text at x 0.572, y 0.487. Two measured constraints moved it:

- **The cap.** At `height:580px` the cut-out was 483 px wide and its cap started at **y 503**,
  about 20 px under the lyrics - too close, and the user said so. At **530 px** the cut-out is
  441 px wide and the cap starts at **y 553**, so the gap is ~70 px.
- **TikTok's right-hand icons.** Profile, comment and share sit over the right of the frame.
  Text that reaches into them gets covered, and the user has had videos fail to reach For You
  because of it.

- **The dots.** At 44 px the two dots under a final ي are one or two pixels and read as missing on a
  phone. They are part of the glyph - no font feature, `locl` or language tag changes this; only size
  and weight do.

So the whole column - top emoji, lyrics, watermark, bottom emoji - is one block, moved **38 px
left and 76 px up** from the reference position, and the type went **44 px → 47 px** (the emoji and
the watermark moved with it, 33→35, 24→25, 14→15, so the proportions hold). The lyrics now pass
**above** the cap (glyphs land at y ~427-481; the cut-out's cap starts at y 553) and the longest
line (563 px at 47 px) ends at x ≈ 856, leaving **~220 px** clear on the right. If you must move the block, move **all four** parts together and re-check both
numbers.
| 12 | **Film grain** | 540 × 540 noise canvas scaled to 1080 × 1080, `mix-blend-mode:overlay`, `opacity:.17`. Six noise frames made once, cycled at 30 fps (`grains[floor(t*30) % 6]`). |
| 13 | **Vignette** | `radial-gradient(92% 82% at 50% 48%, transparent 55%, rgba(0,0,0,.7) 100%)` |
| 14 | **Black** | the fades in and out. |

### Why line-height 2

`.line` carries `line-height:2`, which looks wasteful and is not. The typing wipe is a CSS mask,
and a mask **clips to the element's border box** (`mask-clip: border-box`). At `line-height:1.4`
the box is shorter than the ink: in words where the final ي sits low - `پنهنجي`, `سچائي` - its two
dots fall outside the box and the mask erases them, while the same ي in `اي` keeps its dots because
there it sits higher. The user reported this twice and it was mistaken for a font problem both
times. `line-height:2` makes the box tall enough to hold the descenders. The lines are flex-centred,
so a taller box does not move the text.

**The test:** render one line with the mask at `line-height:1.4` and at `2`, side by side, and look
under the ي. If the dots appear only in the second, the mask is the cause.

### The uniform lyric size

All lines get **one** size. The widest line is measured first; if it passes **570 px**, *every* line
shrinks by the same factor:

```js
const BASE = 47, MAXW = 570;
let maxw = 0; for (const d of els) maxw = Math.max(maxw, d.getBoundingClientRect().width);
const size = maxw > MAXW ? BASE * MAXW / maxw : BASE;
for (const d of els) d.style.fontSize = size.toFixed(2) + 'px';
```

**Never size lines individually.** A short line rendered big next to a long line rendered small is
the single thing the user has rejected most often.

---

## 11. Motion and timing — frame by frame

| Effect | Behaviour | Where it comes from |
|---|---|---|
| **Lyric in** | **A typing wipe, not a fade.** The line's right edge is fixed; a soft-edged mask sweeps right → left and uncovers the text letter by letter at a **constant 1100 px/s**, with a **55 px** soft leading edge. A long line therefore takes longer than a short one. | measured on the reference, line 4: the right edge stays at x = 453 while the left edge runs 453 → 196 over frames 261–274 — 257 px in 13 frames = 19.8 px/frame = 593 px/s at 576, i.e. 1112 px/s at 1080 |
| **Lyric out** | The same wipe, reversed: the mask sweeps back left → right at the same speed, so the line un-types toward its own start and is gone exactly at `e`. | measured: frames 413–427, 196 → 453, same speed |
| **Title line** | Does **not** wipe. It appears whole and blinks. | measured: frame 0 is already at full brightness |
| **Opening title** | Blinks for its whole length: **0.567 s on, 0.400 s off**, repeating, on top of the normal fade in / out. | measured: on-runs at 0.20–0.77, 1.17–1.73, 2.10–2.70, 3.07–3.67 s |
| **Warm light leak** | Fires at **t = 1.03 s and every 5 s after** (1.03, 6.03, 11.03, 16.03, 21.03 …), independent of the beat. 0.13 s rise, 0.37 s fall, peak opacity **0.95**. The whole frame washes warm orange for about a third of a second. This is the most recognisable thing in the style. | user's own style |
| **Left edge light** | `0.05 + 0.02·sin(2.3t) + 0.015·sin(5.7t + 1.3)` **plus 0.90 × the leak value**. So it is nearly invisible on its own and only really appears during the flash. **Do not make it a constant glow.** | user's own style |
| **Camera** | the whole stage scales `1.00 → 1.025` linearly across the video. Nothing else moves. | user's own style |
| **Ajrak drift** | `translate(-(8t mod 120) px, -(5t mod 120) px)` — one tile every 15 s horizontally. | user's own style |
| **Emoji + watermark** | fade in between 0.30 s and 0.90 s, fade out over the last 0.9 s, fully on screen the rest of the time. They never move. | reference |
| **Open / close** | black fades out over the first 0.5 s; fades back in over the last 0.55 s. | user's own style |

### Timeline of one frame

`renderFrame(t)` does exactly this, in this order:

1. `stage.transform = scale(1 + 0.025·t/duration)`
2. `ajrakBg.transform = translate(-(8t%120), -(5t%120))`
3. `lk = leakAt(t)`; `leak.opacity = 0.95·lk`
4. `fire.opacity = 0.05 + 0.02·sin(2.3t) + 0.015·sin(5.7t+1.3) + 0.90·lk`;
   `fire.transform = scaleX(1 + 0.14·sin(1.7t+0.6))`
5. redraw the 55 gold specks for time `t`
6. for each lyric line: a `linear-gradient(to left, …)` mask whose boundary comes from its own
   `s`/`e` and its own width; a `title` line gets no mask, only the blink
7. `emTop`, `emBot`, `wmName` opacity = the shared in/out curve
8. `grain` ← noise frame `floor(30t) % 6`
9. `black.opacity = max(1 − ease(t/0.5), easeIn((t − (duration−0.55))/0.55))`

### Determinism — why every AI gets the same file

`renderFrame(t)` depends on **nothing but `t`**. No `requestAnimationFrame`, no per-frame
randomness, no reading the clock. That is what lets `render.js` drive three browser pages in
parallel safely, and what makes a re-run byte-identical. If you ever add randomness per frame, you
break both.

---

## 12. Fonts — exactly these, no substitutes

| Use | Font | Why this one |
|---|---|---|
| Lyrics | **Scheherazade New 600** | The user chose this face from his other skill. **Weight 600, not 400**: at 44 px on a dark background 400's dots (final ي, ن, ڄ) are two or three pixels and vanish - the user reported exactly that, twice. Weight **600 at 47 px**, plus a 0.35 px text-stroke **and `line-height:2`**, is what finally made them read. Pixel-matching the original reference had picked Noto Naskh Arabic 700 (table below); the user overrode that choice, so the table is kept only as the record of how the match was done. |
| Watermark name | **Roboto 400, 24 px** | The reference's watermark is a plain grotesque, not a script face. Its width/height ratio is **7.67**; Roboto's is **7.47**. Nothing script-like fits. |
| Emoji | **Noto Color Emoji** (system font) | Not bundled — the file is ~10 MB. Ubuntu: `apt install fonts-noto-color-emoji`. Without it the emoji render as empty boxes. `verify.sh` checks for it. |

### The pixel-match result, in full

| Rank | Font | IoU | width ratio |
|---|---|---|---|
| **1** | **Noto Naskh Arabic 700** | **0.354** | **0.99** |
| 2 | Noto Naskh Arabic 600 | 0.342 | 0.98 |
| 3 | Noto Sans Arabic 700 | 0.331 | 0.98 |
| 4 | Noto Sans Arabic 600 | 0.325 | 0.99 |
| 5 | Mada 700 | 0.321 | 0.99 |
| 6 | Vazirmatn 700 | 0.307 | 1.01 |
| 7 | Noto Naskh Arabic 400 | 0.303 | 0.97 |
| 8 | IBM Plex Sans Arabic 600 | 0.294 | 0.93 |
| 9 | Markazi Text 700 | 0.293 | 0.93 |
| 10 | Rubik 600 | 0.289 | 1.02 |

**Scheherazade, Lateef, Amiri, Cairo, Almarai, Tajawal, Changa, El Messiri, Harmattan, Reem Kufi,
Noto Kufi and Gulzar all scored worse. Do not use them in this style.**

### How to repeat that match for a new reference

1. Crop the lyric line out of a clear frame, threshold it to a binary mask, trim to a tight bbox.
2. Write an HTML file **to disk** with one `@font-face` per candidate and the same string in each,
   and open it with `page.goto('file://' + abs_path)`. **`page.setContent()` does not work** — it
   has no base URL, so the relative font files never load and every candidate renders identically
   in the fallback font. (This exact trap cost a whole round once.)
3. Screenshot each candidate, binarise, trim, scale to the reference's height.
4. Score shift-tolerant IoU: slide ±25 px horizontally, ±3 px vertically, keep the best.
5. The winner should be clear of second place and have a width ratio near 1.00. If nothing is,
   say so rather than picking one.

---

## 13. The emoji — exactly these

| Row | Emoji | Codepoints | Size | Centre |
|---|---|---|---|---|
| Top | 🥹 ❤️‍🩹 🎧 | `U+1F979`, `U+2764 U+FE0F U+200D U+1FA79`, `U+1F3A7` | 33 px | (446, 354) |
| Bottom | ❤️ 🦋 🥰 🌸 | `U+2764 U+FE0F`, `U+1F98B`, `U+1F970`, `U+1F338` | 14 px | (581, 570) |

The second one is **mending heart** ❤️‍🩹 (a red heart with a white bandage), not a plain heart —
it is a ZWJ sequence, so keep the `U+200D`.

These are the defaults. The user can change them through `emojiTop` / `emojiBottom` in `lyrics.js`,
and only there. Their **size and position never change**, whatever emoji go in.

The reference was made on an iPhone, so its emoji are Apple's. Noto Color Emoji is the closest
free match and is what this skill uses; on a Mac the same file will render Apple's instead. Tell
the user that, once — the video is otherwise identical.

---

## 14. Preparing the cut-out

```bash
python cutout.py singer.jpg assets/singer_cut.png --green build/singer_green.png
```

`cutout.py` does three things, and all three matter:

1. **Removes the background** with `rembg` (`u2net_human_seg`) and alpha matting
   (`foreground_threshold=235`, `background_threshold=12`, `erode_size=8`). This also removes any
   watermark that was sitting in the old background.
2. **Normalises the framing**: whatever arrives — full body, wide shot, tight close-up, any aspect
   ratio — the result is cropped from the top of the subject down to a fixed
   **height = 1.20 × width** (head and shoulders). Without this a full-body photo would render with
   a tiny face and the video would not match. A photo too narrow for that ratio is trimmed evenly
   left and right. `--no-frame` skips it; only if the user asks.
3. **Writes a `--green` copy** — the cut-out on flat green. **Look at it before rendering.** Check
   for hair cut off, a halo of old background, a missing hand. If the edge is bad, try
   `--model isnet-general-use`, or ask for a photo with a cleaner background.

Install: `pip install "rembg[cpu]" pillow`.

Because the template sizes the cut-out by **height (530 px)** and `cutout.py` fixes its proportion,
two completely different photos end up the same visual size in the same corner. The user can change
the face; he cannot accidentally change the layout.

---

## 15. Rules

- **Never start without the photo and the watermark name.** No placeholders, no stand-ins, no photo
  of your own choosing. Ask, then wait.
- **Never redesign.** The positions in section 10 are measurements, not opinions. The user approved
  this look after many rounds; changing a font, a size, a position or an effect without being asked
  is a mistake even if you think it looks better.
- **Show stills before rendering.** Always.
- **Say where each word came from.** On-screen text, the speech model, or both. Never present a
  machine transcription as if you had read it. List the words you are unsure about and ask the user
  to check them — every time, even when you are fairly confident.
- **Be honest about photo quality.** A cut-out taken from a 576 px reference will be soft; say so
  and offer to redo it from a better source.
- **Mention the music rights** once: the audio is the original recording.
- **Everything is free and local.** No paid API, no cloud render, no subscription. If something
  seems to need one, stop and ask.

## 16. When something goes wrong

| Symptom | Cause | Fix |
|---|---|---|
| Emoji are empty boxes | no colour emoji font | `apt install fonts-noto-color-emoji` |
| Arabic renders as separate letters or boxes | the woff2 did not load | check the `@font-face` path; never open the template with `setContent` |
| Lines come out different sizes | somebody sized them individually | restore the one-size block in section 10 |
| Lyrics fade instead of typing in | the mask was replaced by an opacity/blur tween | the reveal is a `linear-gradient(to left)` mask at 1100 px/s, section 11 |
| A line still on screen when the next starts | `e` is the moment the un-type **finishes**, not when it starts | give the next line an `s` at or after the previous `e` |
| Text sits in the middle of the frame | somebody "centred" it | its centre is (578, 456); see "Why the text column sits where it does" |
| Dots on ي, ن, ڄ look missing in the finished mp4 | **the wipe's mask was cutting them off** (see "Why line-height 2"), and below ~45 px they are only a pixel or two anyway | `line-height:2`, weight **600**, size **47 px**, `-webkit-text-stroke:0.35px`. Do NOT chase it with `lang="sd"`, `locl` or another font: all were tested and change nothing |
| User kehta hai lyrics audio se match nahi kartin | aksar waqt theek hota hai aur masla kahin aur hai | 5.4a — pehle apni video naapo aur reference se milao; naapne se pehle kuch shift mat karo |
| Ek line 7 s chalti hai jab baqi 2 s ki hain | do lines bina andhere frame ke ek doosri me badal gayin | 5.4 — IoU se break dhoondo |
| Dots missing on **some** words only (پنهنجي, سچائي) but fine on others (اي) | certain proof: that is the mask clipping, not the font | raise `line-height`, never the font size alone |
| Lyrics hidden behind TikTok's buttons | the text column was moved right | the longest line must end by x ≈ 815 |
| The whole frame is orange in a still | you caught a warm flash (1.03 + 5k s) | that is correct; pick another time too |
| Render is slow | too few workers | `node render.js 0 <dur> out.mp4 3` |
| `render.js` exits with RUKO | the cut-out or the watermark name is missing | that guard is deliberate; supply them |

## 17. What you need installed

Node with `playwright` (Chromium), `ffmpeg`, `fonts-noto-color-emoji`, and for the cut-out Python
with `rembg` and `pillow`. All free, all local, no API keys. 4 CPU cores render 22 s in about a
minute.

## 18. Files here

| File | What it is |
|---|---|
| `SKILL.md` | this |
| `README.md` | install steps and a short overview, for the user |
| `install.sh` | copies this folder into `.claude/skills/` and reports missing dependencies |
| `template.html` | the whole renderer: layout, Ajrak SVG, effects, `renderFrame(t)` |
| `lyrics.js` | **the only file that changes per song** |
| `render.js` | frames → mp4 with audio. `node render.js <start> <end> <out.mp4> [workers]` |
| `stills.js` | a few preview frames. `node stills.js 1 5 11 17` |
| `verify.sh` | post-render check, 17 tests. `bash verify.sh out/video.mp4` |
| `cutout.py` | background removal + framing |
| `assets/fonts/` | Scheherazade New 400 + 600, Roboto 400 — the only bundled assets |
| `assets/singer_cut.png` | **you create this** from the singer's photo (step 0) |
| `assets/song.wav` | **you create this** from the reference video (step 2) |

## 19. Worked example — the song this style was built from

Reference: 576 × 576, 30 fps, 25.3 s. TikTok's outro is the last ~3.8 s, so the video is **22.00 s**.

```js
window.CONFIG = { watermark: "Umrani_lovers", duration: 22.00,
  emojiTop: "\u{1F979}\u2764\uFE0F\u200D\u{1FA79}\u{1F3A7}",
  emojiBottom: "\u2764\uFE0F\u{1F98B}\u{1F970}\u{1F338}" };
window.LYRICS = [
  { s: 0.20,  e: 3.70,  t: "محبوب سائين", title: true },
  { s: 3.93,  e: 5.93,  t: "يلي ڪر جدائي" },
  { s: 6.33,  e: 8.47,  t: "هوندي يار هياتي" },
  { s: 8.77,  e: 14.10, t: "اسان يار غريبن جي اهيا هي دعا ٺئي" },
  { s: 14.40, e: 16.23, t: "خوش هجو هميشہ او" },
  { s: 16.60, e: 18.60, t: "ساهہ جا ساٿي" },
  { s: 19.03, e: 21.50, t: "اسان جي دعا ٺي" },
];
```

The longest line is 482 px wide at 37 px, so no shrinking happens and every line renders at 37 px.
Warm flashes land at 1.03, 6.03, 11.03, 16.03 and 21.03 s.

Words that were uncertain and were flagged to the user: `يلي` in line 2 (two dots below are clear,
but `پلي` / `ڀلي` / `ٻلي` are possible), and `ٺي` in line 7 against `ٺئي` in line 4. **Always
produce a list like this.**
