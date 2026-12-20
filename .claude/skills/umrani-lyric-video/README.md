# UMRANI SKILL

Ek Sindhi/Urdu lyric video banata hai, **Umrani style** mein.
Tum ek reference video doge, ye us ki lyrics screen se parh kar, usi ki awaz ke saath,
1080×1080 video bana dega.

Is style mein kya kahan se aata hai:

| Hamare apne style se | Reference video se |
|---|---|
| Ajrak background | lyrics ka font, size, jagah |
| lighting (har 5 sec warm flash, baayen kinare ki roshni) | lyrics ka aana-jaana (fade) |
| gold dust, grain, vignette, halki si zoom | shuru wale title ka blink |
| | English naam ka font, size, jagah |
| | dono emoji qatarein (iPhone style) |
| | singer ki tasveer neeche baayen kone mein |

**Sirf EK tasveer lagti hai — singer ki.** Larki ki tasveer is style mein nahi hai.
(Do tasveeron wala style alag skill hai: `sindhi-lyric-video`.)

---

## Install

Zip khol kar `umrani-lyric-video` folder nikaalo, phir:

```bash
cd umrani-lyric-video
bash install.sh
```

`install.sh` folder ko `.claude/skills/` mein rakh deta hai aur bata deta hai ke kaun si cheez
install karni baqi hai. Kuch bhi apne aap install nahi karta — pehle poochhta hai.

Haath se karna ho to bas itna hai: poora folder `.claude/skills/` ke andar rakh do.

Kisi aur AI mein (jahan skills ka system na ho): `SKILL.md` ka poora text paste kar do.
Us mein har cheez likhi hui hai — har layer, har position, har font, har effect ka waqt,
emoji ke codepoints tak — isliye folder ke bagair bhi wahi style ban sakta hai.

---

## Chalane ke liye kya chahiye

| Cheez | Kis liye | Install |
|---|---|---|
| Node + Playwright (Chromium) | frames banane ke liye | `npm i playwright && npx playwright install chromium` |
| ffmpeg | video aur awaz jorne ke liye | `apt install ffmpeg` |
| Noto Color Emoji font | emoji dikhane ke liye | `apt install fonts-noto-color-emoji` |
| Python + rembg, pillow | tasveer ka background hatane ke liye | `pip install "rembg[cpu]" pillow` |

Sab free hain, sab local chalte hain, koi API key nahi chahiye.
4 CPU cores par 22 second ki video takreeban 1 minute mein ban jaati hai.

---

## Kaam ka tareeqa

AI khud ye sab karega, magar jaan lo ke hoga kya:

1. **Tumse 2 cheezein maangega** — singer ki photo aur watermark ka naam.
   In ke bagair wo shuru hi nahi karega (script mein rok lagi hui hai).
2. Tasveer ka background hata kar cut-out banayega.
3. Reference video ki lyrics screen se parhega aur un ki timing **frame gin kar** nikalega.
4. Us video se awaz alag karega (TikTok wala aakhri hissa kaat kar).
5. Pehle chand frames dikhayega. Tum OK karoge to poori video banayega.
6. Aakhir mein `verify.sh` chala kar khud check karega — 17 cheezein: size, fps, awaz, lambai,
   cut-out, emoji font, watermark ka naam, aur ye ke template mein koi chher-chhar to nahi hui.

Poori tafseel `SKILL.md` mein hai: har layer, har naap, har effect ka waqt, font kaise chuna gaya,
emoji ke codepoints, aur kya galat ho sakta hai.

## Kya badalta hai, kya nahi

**Har gaane par badalta hai:** lyrics, un ka waqt, awaz, watermark ka naam, singer ki tasveer,
aur chaho to emoji (`emojiTop` / `emojiBottom` — sirf `lyrics.js` mein).

**Kabhi nahi badalta:** background, layout, fonts, size, jagah, rang, saare effects aur un ka waqt.
Ye saari jagahein reference video se naap kar li gayi hain — andaze se nahi lagayi gayin.

## Ek baat yaad rakhna

Awaz reference video ki asli recording hoti hai. TikTok par upload karte waqt behtar hai ke video
bina awaz ke daalo aur wahi gaana TikTok ki apni sound library se laga lo.
