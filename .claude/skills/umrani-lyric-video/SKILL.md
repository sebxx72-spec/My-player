---
name: umrani-lyric-video
description: Build a Sindhi/Urdu lyric video in the "Umrani" style — one singer cut-out at the bottom left, bold Noto Naskh Arabic lyrics right of centre, a small plain-sans watermark name and two iPhone-style emoji rows, all over the user's own Ajrak background with his own lighting and effects. Use when the user asks for the Umrani style, or gives a reference whose lyrics sit right of centre in a bold naskh face with an emoji row above them and a tiny emoji row under the name. For the Scheherazade + Great Vibes two-cut-out look use the sindhi-lyric-video skill instead. Reads the lyrics off the reference video's own screen, keeps that video's audio, renders 1080x1080.
---

# Umrani lyric video (locked style)

## THE ONE RULE

**You do not design anything. You run `template.html` exactly as it is.**

**The only file you may edit is `lyrics.js`.**

| You change | You never touch |
|---|---|
| `lyrics.js` — lyrics, their timing, duration, watermark name, the two emoji rows | `template.html` |
| `assets/singer_cut.png` — made from the singer's photo with `cutout.py` | `render.js`, `stills.js`, `cutout.py` |
| `assets/song.wav` — taken from the reference video | the fonts in `assets/fonts/` |

### Where this style comes from

Two sources, and nothing else:

| From the user's own style | From the reference video |
|---|---|
| the Ajrak background (gradient, red pool, drifting block-print tile) | the lyric font, size and position |
| the lighting (warm light leak every 5 s, left edge fire) | the lyric fade in / fade out |
| the gold dust, film grain, vignette, slow stage zoom, black fades | the blinking opening title |
| | the English watermark name: font, size, position |
| | both emoji rows: which emoji, their size, their position |
| | the singer cut-out at the bottom left and its size |

**There is only one cut-out.** No girl, no second photo. If someone asks for the two-cut-out
layout, that is the other skill (`sindhi-lyric-video`), not this one.

### Do not do any of these

- Do not write your own HTML/CSS/JS/Python/ffmpeg to draw the video. The renderer exists.
- Do not use MoviePy, Remotion, After Effects, `drawtext` chains or an image model. Only `render.js`.
- Do not substitute a font, even one that "looks the same". The fonts are in `assets/fonts/`.
- Do not move, resize or restyle anything — the positions below were measured off the reference
  frame by frame, they are not taste.
- Do not add a second cut-out, a logo, a progress bar or a music visualiser.
- Do not change the aspect ratio. It is 1080 × 1080.
- Do not re-time the effects. The flash is every 5 s starting at 1.03 s.
- Do not skip the still check, and do not skip asking for the inputs.

If something genuinely looks broken, **ask the user** before changing it.

---

## STEP 0 — Collect two things. Do not start without them.

Ask both in one message, then wait:

> **1. Singer ki photo** — jiska gaana hai. Jitni saaf ho utni achhi.
> **2. Watermark ka naam** — tumhara account ka naam, jo neeche likha aayega.
>
> (Emoji ki do qatarein default lagi hui hain — lyrics ke upar aur naam ke neeche.
> Koi aur emoji chahiye to bata dena.)

Then:

- `python cutout.py singer.jpg assets/singer_cut.png --green build/singer_green.png`
- Put the name in `lyrics.js` as `watermark`, exactly as the user typed it, underscores and all.

If the user has no photo of the singer, you may crop one out of the reference video as a last
resort — a 576 px source gives a visibly soft cut-out. **Say so, and offer to redo it** from a
better photo.

---

## STEP 1 — Read the lyrics off the reference video

You **cannot** hear a song and transcribe it. You read the lyrics printed on the reference video's
own screen. If it has none, stop and ask the user to type them out.

```bash
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate "$V"

# poore video ka contact sheet, waqt ke saath
ffmpeg -v error -i "$V" -vf "fps=2,scale=240:240,\
drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=6x4" sheet_%02d.png

# sirf lyrics wali patti, bari kar ke (spelling parhne ke liye)
ffmpeg -v error -ss 10 -i "$V" -frames:v 1 -vf "crop=576:40:0:258,scale=2304:-1:flags=lanczos" line.png
```

**Timings are measured, not guessed.** Crop the lyric band for every frame and count bright pixels;
the on/off runs give you `s` and `e` to the frame:

```bash
ffmpeg -v error -i "$V" -vf "crop=576:60:0:245" -q:v 3 fr/%04d.jpg
```
then threshold each frame (`> 200`) and take runs longer than ~8 frames.

- `title: true` on the opening line — it blinks.
- Keep repeated lines separate, each with its own timing.

Tell the user you read the spelling off a low-resolution screen and they should check it,
especially ڙ ٽ ڻ ھ ۾ ڪ ٺ.

## STEP 2 — Take the audio

```bash
ffmpeg -v error -y -i "$V" -t <duration> -vn -ac 2 -ar 44100 \
  -af "afade=t=out:st=<duration-1.05>:d=1.05" assets/song.wav
```

Cut the platform outro off the end (TikTok's own ending is usually the last ~4 s). `duration` in
`lyrics.js` must match what you cut.

Warn the user once: the audio is the original copyrighted recording. Safer to upload muted and add
the same sound from TikTok's library.

## STEP 3 — Fill in lyrics.js. STEP 4 — Stills, then render.

```bash
node stills.js 1 5 11 17 20.5
node render.js 0 <duration> out/video.mp4 3
ffmpeg -v error -y -i out/video.mp4 -c:v libx264 -crf 24 -preset slow -c:a copy \
  -movflags +faststart out/video_light.mp4
```

Show stills first, every time.

## STEP 5 — Verify

```bash
bash verify.sh out/video.mp4
```

Do not hand over a video that fails it, and do not edit `verify.sh` to make it pass.

---

# THE LOCKED STYLE — exact specification

Canvas **1080 × 1080**, 30 fps, H.264, yuv420p. Reference was 576 × 576, so every measured
position below is the reference fraction × 1080.

## Layers, back to front

1. **Base gradient** — `radial-gradient(110% 80% at 28% 28%, #2a0d12 0%, #160a0e 52%, #07060a 100%)`
2. **Red pool** — `radial-gradient(70% 60% at 86% 80%, rgba(120,18,22,.5), transparent 70%)`
3. **Ajrak pattern** — hand-built Sindhi block-print tile, 120 × 120, SVG (`<g id="tile">` in
   `template.html`). Madder red `#7a1418`, indigo `#1c2152`, cream `#f1e6cf`, outline `#120a16`.
   `opacity:.10`, `mix-blend-mode:screen`, drifting `translate(-(t*8)%120, -(t*5)%120)`.
   No borders, no bands.
4. **Light leak** — full-frame warm wash, `screen`,
   `linear-gradient(100deg,#d9622b,#e8943f 32%,#efc26a 62%,#f3d68a)`. Normally invisible.
5. **Left edge light** — 210 px warm bar down the left, `screen`, soft-masked top and bottom.
6. **Gold dust** — 55 specks drifting up, 12–38 px/s, sway, twinkle. Positions from a hash of the
   index, never per-frame `Math.random()`, so re-renders are identical.
7. **Singer cut-out** — `left:0; bottom:0; **height 580 px**`, width automatic. Background removed.
   Reference has him at x 0, height 0.538 of the frame. No zoom, no bottom fade.
   `contrast(1.03) saturate(1.02) drop-shadow(0 0 24px rgba(0,0,0,.65))`.
8. **Top emoji row** — centred at **x 0.4497, y 0.3924** of the frame (reference measurement; it is
   deliberately left of the lyric centre). Noto Color Emoji **28.5 px**,
   `drop-shadow(0 2px 6px rgba(0,0,0,.85))`. Default 🥹 ❤️‍🩹 🎧.
   In CSS: `left:136px; top:399px; width:700px; height:50px`, flex-centred.
9. **Lyrics** — centred at **x 0.572, y 0.487**. Noto Naskh Arabic **700, 37 px**, white,
   `direction:rtl`, `line-height:1.4`, single line,
   `text-shadow: 0 0 10px rgba(255,255,255,.12), 0 2px 6px rgba(0,0,0,.95)`.
   37 px is the reference's own size: its glyph height was 22 px in a 576 px frame.
   **Every line gets the same size** — the widest line is measured first and, if it passes 660 px,
   all lines shrink by the same factor. Never size lines individually.
   In CSS: `left:268px; top:426px; width:700px; height:200px`, flex-centred.
10. **Watermark name** — centred at **x 0.5764, y 0.5677**. Roboto **400, 21 px**, pure white,
    `text-shadow: 0 1px 4px rgba(0,0,0,.95)`. Plain and small, exactly like the reference.
    In CSS: `left:272px; top:593px; width:700px; height:40px`, flex-centred.
11. **Bottom emoji row** — centred at **x 0.5755, y 0.5894**. Noto Color Emoji **12 px**.
    Default ❤️ 🦋 🥰 🌸. In CSS: `left:271px; top:622px; width:700px; height:30px`, flex-centred.
12. **Film grain** — 540 × 540 noise canvas scaled to 1080, `overlay`, `opacity:.17`, six frames cycled.
13. **Vignette** — `radial-gradient(92% 82% at 50% 48%, transparent 55%, rgba(0,0,0,.7) 100%)`
14. **Black** — the fades in and out.

## Fonts — exactly these, no substitutes

| Use | Font | Why |
|---|---|---|
| Lyrics | **Noto Naskh Arabic 700** | Found by pixel-matching 55 Arabic font/weight combinations against the reference's own frames: shift-tolerant IoU **0.354**, width ratio **0.99**. Runners-up: Noto Naskh 600 (0.342), Noto Sans Arabic 700 (0.331), Mada 700 (0.321). Covers Sindhi's extra letters. |
| Watermark | **Roboto 400** | The reference watermark is a plain grotesque. Its width/height ratio (7.67) matches Roboto's (7.47); a script face is wrong here. |
| Emoji | **Noto Color Emoji** (system) | Not bundled — the file is ~10 MB. Ubuntu: `apt install fonts-noto-color-emoji`. `verify.sh` checks for it. |

**Scheherazade, Lateef, Amiri, Markazi, Cairo, IBM Plex Arabic and Vazirmatn all scored worse
against this reference — do not use them.**

## Motion and timing

| Effect | Behaviour | Where from |
|---|---|---|
| **Lyric in** | 0.50 s, cubic ease-out: opacity 0 → 1, blur 8 px → 0 | measured: the reference's bright-pixel count ramps over ~16 frames |
| **Lyric out** | 0.45 s, quadratic ease-in: opacity 1 → 0, blur 0 → 8 px | measured: ~13 frames |
| **Opening title** | Blinks: **0.567 s on, 0.400 s off**, repeating, for the whole line | measured: on/off runs at 0.20–0.77, 1.17–1.73, 2.10–2.70, 3.07–3.67 s |
| **Light leak flash** | t = **1.03 s and every 5 s after**. 0.13 s rise, 0.37 s fall, peak 0.95 | user's own style |
| **Left edge light** | base ~0.05 with a slow wobble, plus 0.90 × the leak. Only really visible during the flash — **not a constant glow** | user's own style |
| **Camera** | whole stage scales 1.00 → 1.025 across the video | user's own style |
| **Emoji + watermark** | fade in 0.30–0.90 s, fade out over the last 0.9 s, on screen the rest of the time | reference |
| **Open / close** | black fades out over 0.5 s, back in over the last 0.55 s | user's own style |

## Determinism

`renderFrame(t)` depends on nothing but `t`. No `requestAnimationFrame`, no per-frame randomness.
Several browser pages render in parallel and a re-run is byte-identical.

---

## Preparing the cut-out

```bash
python cutout.py singer.jpg assets/singer_cut.png --green build/singer_green.png
```

`cutout.py`:
1. Removes the background with `rembg` (`u2net_human_seg`) + alpha matting.
2. Normalises the framing to **height = 1.20 × width** (head and shoulders), cropped from the top of
   the subject, so any photo — full body, wide, tight — ends up the same visual size in the corner.
   `--no-frame` skips it; only if the user asks.
3. Writes a `--green` copy on flat green so you can inspect the edges. **Look at it before
   rendering**: hair cut off, a halo of old background, a missing hand. If it is bad, try
   `--model isnet-general-use` or ask for a cleaner photo.

Install: `pip install "rembg[cpu]" pillow`.

---

## Rules

- **Never start without the photo and the watermark name.** No placeholders, no stand-ins.
- **Never redesign.** The positions are measurements, not opinions.
- **Show stills before rendering.** Always.
- **Never claim you transcribed audio.** You read the lyrics off the screen; say so and ask the user
  to check the spelling.
- **Be honest about photo quality.** A cut-out taken from a 576 px video is soft; say so.
- **Mention the music rights** once.

## What you need installed

Node with `playwright` (Chromium), `ffmpeg`, `fonts-noto-color-emoji`, and for the cut-out Python
with `rembg` and `pillow`. All free, all local, no API keys. 4 CPU cores render 22 s in about a minute.

## Files here

| File | What it is |
|---|---|
| `SKILL.md` | this |
| `README.md` | install steps, for the user |
| `install.sh` | copies this folder into `.claude/skills/` and reports missing dependencies |
| `template.html` | the whole renderer: layout, Ajrak SVG, effects, `renderFrame(t)` |
| `lyrics.js` | **the only file that changes per song** |
| `render.js` | frames → mp4 with audio. `node render.js <start> <end> <out.mp4> [workers]` |
| `stills.js` | preview frames. `node stills.js 1 5 11 17` |
| `verify.sh` | post-render check. `bash verify.sh out/video.mp4` |
| `cutout.py` | background removal |
| `assets/fonts/` | Noto Naskh Arabic 700, Roboto 400 — the only bundled assets |
| `assets/singer_cut.png` | **you create this** from the singer's photo (step 0) |
| `assets/song.wav` | **you create this** from the reference video (step 2) |
