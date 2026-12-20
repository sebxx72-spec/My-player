---
name: sindhi-lyric-video
description: Build a Sindhi/Urdu lyric video in the user's own locked "Ajrak" style from a reference video the user supplies. Use whenever the user gives a lyric video (TikTok/Reels/Shorts, usually Sindhi in Arabic script) and asks for the same song, or the same lyrics, remade in their style. Reads the lyrics off the reference video's own screen, keeps that video's audio, and renders a 1080x1080 video with a fixed layout, fixed fonts and fixed effects that must not be redesigned.
---

# Sindhi lyric video (locked style)

Make a square lyric video in **one fixed visual style that is already approved and must not be changed**.
The only things that change per song are: the lyrics, their timing, the audio, the singer's name, and the watermark name.

Everything else — background, layout, fonts, colours, effects, timings of effects — is locked. Do not
"improve" it, do not substitute fonts, do not move things. If you think something looks wrong, ask the
user before changing it.

---

## STEP 0 — Ask the user this, before anything else

> **"Watermark mein kaunsa naam likhun? (tumhara account / page ka naam)"**

Nothing renders until you have it. Put the answer in `lyrics.js` as `singerEn`.
It appears as the second line of the centre watermark, in the Great Vibes script font.
Write it exactly as the user types it, normal title case (ALL CAPS breaks this font — the
letters stop joining and it looks wrong).

Also confirm, if not obvious from the reference video:
- the singer's name in Arabic script (`singerAr`)
- whether they want a TikTok/Instagram handle under it (`handle`, optional, usually empty)

---

## STEP 1 — Read the lyrics off the reference video

You **cannot** hear a song and transcribe it. You read the lyrics that are already printed on the
reference video's screen, frame by frame. That is the only reliable source. If the reference video has
no on-screen lyrics, stop and ask the user to type the lyrics out.

```bash
# 1. video ki malumat
ffprobe -v error -show_entries format=duration:stream=codec_type,codec_name,width,height,r_frame_rate "$V"

# 2. poore video ka contact sheet, waqt ke saath (lyrics parhne ke liye)
ffmpeg -v error -i "$V" -vf "fps=2,scale=240:240,\
drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=6x4" sheet_%02d.png

# 3. sirf lyrics wale hisse ki patti, 5fps, waqt likha hua (timing theek karne ke liye)
#    crop ke numbers reference ke hisaab se badlo
ffmpeg -v error -i "$V" -vf "fps=5,crop=330:70:0:125,scale=220:-1,\
drawtext=text='%{pts\:flt}':x=2:y=2:fontsize=11:fontcolor=yellow,tile=8x14" strip.png
```

Open those images and read each line. Write every line into `lyrics.js` with:
- `s` = the first moment the line is fully readable, minus ~0.15 s (the blur-in starts before that)
- `e` = the last moment it is still fully readable
- `title: true` on the opening line (usually the singer's name)
- `cta: true` on a "support karo" style line, if the reference has one — it renders gold

Repeat lines really do repeat in these songs. Do not merge them; keep each repetition with its own timing.

Tell the user plainly that you read the spelling off a low-resolution screen and they should check it,
especially unusual Sindhi letters (ڙ ٽ ڻ ھ ۾ ڪ).

## STEP 2 — Take the audio

```bash
# FADE_START = duration - 1.05
ffmpeg -v error -y -i "$V" -t <duration> -vn -ac 2 -ar 44100 \
  -af "afade=t=out:st=<duration-1.05>:d=1.05" assets/song.wav
```

Cut off any platform outro at the end (TikTok's own ending is usually the last ~4 seconds — check the
contact sheet). `duration` in `lyrics.js` must match the length you cut.

Warn the user: the audio is the original copyrighted recording. For TikTok it is safer to upload the
video muted and add the same song from TikTok's own sound library.

## STEP 3 — Fill in lyrics.js

That is the only file that changes per song. Nothing else.

## STEP 4 — Check stills, then render

```bash
# pehle chand frames dekho
node stills.js 2.5 8 20 38

# theek lage to poori video
node render.js 0 <duration> out/video.mp4 3

# upload ke liye halki copy
ffmpeg -v error -y -i out/video.mp4 -c:v libx264 -crf 23 -preset slow -c:a copy \
  -movflags +faststart out/video_light.mp4
```

Show the user stills first, every time. Rendering 44 s takes about 2 minutes on 4 CPU cores.

---

# THE LOCKED STYLE — exact specification

Canvas **1080 × 1080**, 30 fps, H.264, yuv420p.
If you are rebuilding this from scratch (no files), these numbers are the whole design.

## Layers, back to front

1. **Base gradient** — `radial-gradient(110% 80% at 28% 28%, #2a0d12 0%, #160a0e 52%, #07060a 100%)`
2. **Red pool** — `radial-gradient(70% 60% at 86% 80%, rgba(120,18,22,.5), transparent 70%)`
3. **Ajrak pattern** — a hand-built Sindhi block-print tile, 120×120, drawn as SVG (full code in
   `template.html`, `<g id="tile">`). Colours: madder red `#7a1418`, indigo `#1c2152`, cream `#f1e6cf`,
   near-black outline `#120a16`. Each tile is a square + 45°-rotated square + a central circle with a
   cream rosette of dots, plus corner and edge dots. Rendered at `opacity:.10`,
   `mix-blend-mode:screen`, and it **drifts slowly**: `translate(-(t*8)%120 px, -(t*5)%120 px)`.
   There are **no borders or bands** at the top or bottom. The pattern covers the whole frame.
4. **Light leak** — full-frame warm wash, `mix-blend-mode:screen`,
   `linear-gradient(100deg, #d9622b 0%, #e8943f 32%, #efc26a 62%, #f3d68a 100%)`. Normally invisible.
5. **Left edge light** — a warm bar down the left side, 210 px wide, `mix-blend-mode:screen`,
   `linear-gradient(to right, rgba(255,132,44,.95), rgba(226,96,32,.40) 40%, transparent)`,
   masked soft at top and bottom. Almost invisible on its own; it flares with the leak.
6. **Gold dust** — 55 specks on a canvas, drifting upward, each with its own speed (12–38 px/s),
   a slow sideways sway, and a twinkle. Colour `rgba(255, 215–250, 160, ~0.45×twinkle)`.
   Positions come from a hash of the index, never `Math.random()` per frame, so they are identical
   on every re-render.
7. **Girl cut-out** — top-right corner, `right:0; top:4px`, **height 500 px**, width automatic.
   Background removed, no frame, no border. Faded out at the bottom
   (`mask: linear-gradient(to bottom, #000 74%, transparent 98%)`) so she dissolves into the
   background instead of ending on a hard cut. Slow zoom: `scale(1.03 → 1.065)` across the video.
   Filter `contrast(1.04) saturate(1.02) drop-shadow(0 0 22px rgba(0,0,0,.6))`.
8. **Singer cut-out** — bottom-left corner, `left:4px; bottom:0`, **height 500 px**, width automatic.
   Same treatment, no bottom fade, no zoom. **Both cut-outs are exactly the same height.**
9. **Watermark** — dead centre of the frame, in the diagonal gap between the two cut-outs.
   Block centred at **x 48.5 %, y 63.5 %** of the frame (measured off the reference).
   In CSS: `left:289px; top:634px; width:470px; text-align:center`.
   - Line 1: singer's name, Arabic script, Scheherazade New 400, **52 px**, white,
     `text-shadow: 0 0 12px rgba(255,255,255,.22), 0 3px 8px rgba(0,0,0,.9)`
   - Line 2: the **user's watermark name**, Great Vibes, **34 px**, `#f1e7d2`,
     `margin-top:34px` (this gap matters — any less and it collides with the Arabic descenders),
     `text-shadow: 0 0 10px rgba(255,230,180,.35), 0 2px 5px #000`
10. **Lyrics** — left side, upper area. Box `left:10px; top:195px; width:600px; height:200px`,
    contents centred. Scheherazade New 400, **84 px**, white, `direction:rtl`, single line,
    `text-shadow: 0 0 16px rgba(255,255,255,.2), 0 3px 10px rgba(0,0,0,.95)`.
    A line wider than 590 px is scaled down to fit. A `cta` line is `#f4dca0`.
11. **Film grain** — a 540×540 noise canvas scaled to 1080, `mix-blend-mode:overlay`, `opacity:.17`.
    Six pre-made noise frames cycled at 30 fps.
12. **Vignette** — `radial-gradient(92% 82% at 50% 48%, transparent 55%, rgba(0,0,0,.7) 100%)`
13. **Black** — for the fades in and out.

## Fonts — exactly these, no substitutes

| Use | Font | Why |
|---|---|---|
| Lyrics + singer's name | **Scheherazade New** (SIL, free) | Chosen by pixel-matching 110 font/weight combinations against the reference's own frames. It won on shape and its rendered width matched the reference to within 1 %. It is a Naskh face built for extended Arabic, including Sindhi's extra letters. |
| Watermark second line | **Great Vibes** (free) | Matches the English script signature these edits use. |

Bundled in `assets/fonts/`. Otherwise: npm `@fontsource/scheherazade-new`, `@fontsource/great-vibes`,
or Google Fonts. **Lateef, Amiri, Noto Naskh and Markazi all scored worse — do not use them.**

## Motion and timing

| Effect | Behaviour |
|---|---|
| **Lyric in** | 0.30 s. Blur 12 px → 0, opacity 0 → 1, scale 0.97 → 1.00, cubic ease-out. |
| **Lyric out** | 0.30 s. Blur 0 → 12 px, opacity 1 → 0, quadratic ease-in. |
| **Opening title** | The first line (singer's name) flickers: every ~0.15 s it randomly drops to 35 % opacity, and its glow pulses. The flicker stops 0.4 s before the line ends, then it fades out normally and the lyrics begin. |
| **Light leak flash** | Fires at **t = 1.03 s and every 5 s after** (1.03, 6.03, 11.03 …), independent of the beat. 0.13 s rise, 0.37 s fall, peak opacity 0.95. This is the single most recognisable thing about the style — the whole frame washes warm orange for about a third of a second. |
| **Left edge light** | Base opacity ~0.05 with a slow breathing wobble, plus 0.90 × the leak value. So it only really appears during the flash. Measured from the reference: the left edge is brighter than the background in only ~12 % of frames, strongly in ~5 %. **Do not make it a constant glow.** |
| **Camera** | The whole stage scales 1.00 → 1.025 across the video. Nothing else moves. |
| **Open / close** | Black fades out over 0.5 s at the start; fades in over the last 0.55 s. |

## Determinism

`renderFrame(t)` draws the frame for time `t` and depends on nothing but `t`. No `requestAnimationFrame`,
no per-frame randomness. The renderer can therefore run several browser pages in parallel and the output
is byte-identical on a re-run.

---

## Preparing the two cut-outs

Both photos must have their background removed, so they sit on the Ajrak with no box, frame or edge.

```bash
python cutout.py input.jpg assets/girl.png --green build/girl_green.png
```

`cutout.py` uses `rembg` (`u2net_human_seg`) with alpha matting, then crops to the subject.
The `--green` copy is only for you to inspect the edges. Install: `pip install "rembg[cpu]" pillow`.

This also removes any watermark that was sitting in the old background.

Bundled: `assets/singer_cut.png` (Shaman Ali Mirali) and `assets/girl.png`. For a different song,
swap `singer_cut.png`. Use the highest-resolution photo available — a crop from a 576 px video is soft.

---

## Rules

- **Never redesign.** The user approved this look after many rounds. Changing a font, a position,
  a size or an effect without being asked is a mistake, even if you think it looks better.
- **Ask for the watermark name first.** Do not ship a video with a placeholder or someone else's name.
- **Show stills before rendering.** Always.
- **Never claim you transcribed audio.** You read the lyrics off the screen. Say so, and ask the user
  to check the spelling.
- **Be honest about the photo quality.** A cut-out taken from a low-resolution reference video will be
  soft; say so and offer to redo it from a better source image.
- **Mention the music rights** once: the audio is the original recording.

## What you need installed

Node with `playwright` (Chromium), `ffmpeg`, and for cut-outs Python with `rembg` and `pillow`.
All free, all local, no API keys. 4 CPU cores render 44 s in about 2 minutes.

## Files here

| File | What it is |
|---|---|
| `SKILL.md` | this |
| `template.html` | the whole renderer: layout, Ajrak SVG, effects, `renderFrame(t)` |
| `lyrics.js` | **the only file that changes per song** |
| `render.js` | frames → mp4 with audio. `node render.js <start> <end> <out.mp4> [workers]` |
| `stills.js` | a few preview frames. `node stills.js 2.5 8 20 38` |
| `cutout.py` | background removal |
| `assets/fonts/` | Scheherazade New 400/600, Great Vibes |
| `assets/singer_cut.png`, `assets/girl.png` | the two cut-outs |
| `assets/song.wav` | you create this per song (step 2) |
