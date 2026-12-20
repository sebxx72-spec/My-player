# Sindhi Lyric Video — skill

Ek Sindhi/Urdu lyric video banata hai, ek hi tay-shuda style mein.
Tum ek reference video doge, ye us ki lyrics screen se parh kar, usi ki awaz ke saath,
tumhare apne style mein 1080×1080 video bana dega.

---

## Install

Zip khol kar `sindhi-lyric-video` folder nikaalo, phir:

```bash
cd sindhi-lyric-video
bash install.sh
```

`install.sh` folder ko `.claude/skills/` mein rakh deta hai aur bata deta hai ke kaun si cheez
install karni baqi hai. Kuch bhi apne aap install nahi karta — pehle poochhta hai.

Haath se karna ho to bas itna hai: poora folder `.claude/skills/` ke andar rakh do.

Kisi aur AI mein (jahan skills ka system na ho): `SKILL.md` ka text paste kar do. Us mein saari
naap-jokh likhi hui hai, folder ke bagair bhi style bana sakta hai.

---

## Chalane ke liye kya chahiye

| Cheez | Kis liye | Install |
|---|---|---|
| Node + Playwright (Chromium) | frames banane ke liye | `npm i playwright && npx playwright install chromium` |
| ffmpeg | video aur awaz jorne ke liye | `apt install ffmpeg` |
| Python + rembg, pillow | tasveer ka background hatane ke liye | `pip install "rembg[cpu]" pillow` |

Sab free hain, sab local chalte hain, koi API key nahi chahiye.
4 CPU cores par 44 second ki video takreeban 2 minute mein ban jaati hai.

---

## Kaam ka tareeqa

AI khud ye sab karega, magar jaan lo ke hoga kya:

1. **Tumse 3 cheezein maangega** — singer ki photo, larki ki photo, aur watermark ka naam.
   In ke bagair wo shuru hi nahi karega (script mein rok lagi hui hai).
2. Dono tasveeron ka background hata kar cut-out banayega.
3. Reference video ki lyrics screen se parhega aur un ki timing nikalega.
4. Us video se awaz alag karega.
5. Pehle chand frames dikhayega. Tum OK karoge to poori video banayega.
6. Aakhir mein `verify.sh` chala kar khud check karega ke video theek bani hai —
   size, fps, awaz, lambai, aur ye ke style mein koi chher-chhar to nahi hui.

## Kya badalta hai, kya nahi

**Har gaane par badalta hai:** lyrics, un ka waqt, awaz, singer ka naam, dono tasveerein.

**Kabhi nahi badalta:** background, layout, fonts, rang, saare effects aur un ka waqt.
Ye style kai baar theek karne ke baad final hui hai. AI ko is mein koi tabdeeli nahi karni,
chahe use kuch behtar hi kyun na lage — poochhe bagair kuch nahi badlega.

## Ek baat yaad rakhna

Awaz reference video ki asli recording hoti hai. TikTok par upload karte waqt behtar hai ke video
bina awaz ke daalo aur wahi gaana TikTok ki apni sound library se laga lo.
