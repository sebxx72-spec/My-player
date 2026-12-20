# lyric-video-06 — "Maan tuhnjo hussan yaar"

Reference: `ab0775e7-1000111669.mp4` — 576x576, 30 fps, 21.20 s.
Reference par lyrics **Roman** me likhi hui thin (Sindhi script me nahi).

## TikTok ki awaz

Audio ka energy profile: gaana **19.10 s** par khatam, phir 19.10-19.30 khamoshi,
phir **19.30-20.10 TikTok ki watermark jingle**, phir khamoshi. Audio 19.10 par
kaat diya gaya; `duration` bhi 19.10.

## Lyrics kaise nikalin

1. Reference ke Roman alfaz parhe (karaoke ki tarah lafz ba lafz aate hain).
2. `faster-whisper large-v3` se gaana sunaa (language `sd`) — har lafz ka waqt mila.
   Whisper Devanagari me likhta hai; maine usey Sindhi script me likha.
3. Dono ko milaya: Roman ne spelling di, Whisper ne waqt diya.

| Reference (Roman) | Whisper | Jo likha |
|---|---|---|
| Maan tuhnjo hussan Yaar | मा तोह जोह सुन यारे | مان تنهنجو حسن يار |
| Ditham dunniya khatam aaw | रिठमो दुनिया खतमवा | ڏٺم دنيا ختم آ |
| Jheen paida kayoo ahyee | पैदा कयो आहे उन्ही | جنهن پيدا ڪيو آهي |
| Rab joo kasam | रब जो पसमवा | رب جو قسم |
| duniya khatam aaw | दुनिया खतमवा | دنيا ختم آ |

## Jin par shak hai

| Jo likha | Shak |
|---|---|
| `مان تنهنجو حسن يار` | `مان` ya `ماڻ`; `حسن` ya `حُسن` |
| `ڏٺم دنيا ختم آ` | `aaw` ko `آ` likha — `آهه` bhi ho sakta hai |
| `جنهن پيدا ڪيو آهي` | Whisper ne `اُنهيءَ` bhi suna — shayad `اُن رب جو قسم` |

## Baqi

- Title line (singer ka naam) nahi lagi: gaana 0.25 s par shuru ho jata hai.
- Cut-out wahi Umrani ka hai.
