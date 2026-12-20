# غلام حسين عمراڻي — "اي رب چاٽي وسريا ناهن"

Reference: 1080x1350, 30 fps, 24.33 s (HEVC). Koi platform outro nahi, isliye poora 24.33 s rakha.
Style: `.claude/skills/umrani-lyric-video`. Sirf lyrics badli hain.

Font: Scheherazade New 400 @ 44px. Watermark: AQSA EDITS, Roboto 24px. Emoji 33px / 14px.
Poora text column 60px daayen shift kiya gaya hai taake lyrics Umrani ki topi par na chadhein.

Lyric animation: reference wala typing wipe (1100 px/s, 55px narm kinara).

Topi cut-out me x 78..376 (canvas par) hai. Sab se lambi line "ڪجهه پنهنجن جو هٿ شامل آ"
11.396 em chaudi hai -> 44px par 501px -> markaz 678 -> baayan kinara 427. Clearance 51px.
Agar aur bara font chahiye to limit 48px hai (us se aage line topi ko chhoo legi).

## Timings (frame gin kar, 30 fps)

| # | s | e |
|---|---|---|
| 1 (title) | 0.00 | 2.13 |
| 2 | 2.50 | 5.40 |
| 3 | 6.07 | 9.90 |
| 4 | 10.47 | 13.33 |
| 5 | 13.67 | 17.23 |
| 6 | 17.80 | 19.70 |
| 7 | 20.47 | 24.30 |

Reference ka title bahut tezi se blink karta hai (~0.17 s on, 0.10 s off). Hamare template ka
blink 0.567/0.400 hai — ye style ka hissa hai, isliye waise hi chhoda.

## Jin lafzon par shak hai (user confirm kare)

- Line 2 aur 6 user ne khud theek karwayin: `چاٽي` -> `ڄاڻي`, aur `چنڊ ۾ ڪجهه ڏارين` ->
  `ڇنڻ ۾ ڪجهه ڌارين`. Screen se padhne me ye dono galat nikle the.
- Line 3: `اک` me plain ک hai, jabke `ڪجهه` me Sindhi ڪ — dono alag alag shakal ke hain, isliye
  waise hi likhe.
