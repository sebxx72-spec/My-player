# Gaana 2 — "اکيون موٽي ناز ڪيوسي" (Shaman Ali Mirali)

Sirf `lyrics.js` yahan rakhi hai. Baaqi sab (template, scripts, fonts)
`.claude/skills/sindhi-lyric-video/` mein hai.

Dobara banane ke liye:

```bash
cp -r .claude/skills/sindhi-lyric-video/* lyric-video-02/
cd lyric-video-02
cp ../sindhi-lyric-video/assets/{singer_cut.png,girl.png} assets/
ffmpeg -v error -y -i <reference.mp4> -t 15.2 -vn -ac 2 -ar 44100 \
  -af "afade=t=out:st=14.3:d=0.9" assets/song.wav
node stills.js 1.2 4 7 10 13
node render.js 0 15.2 out/akhiyoon.mp4 3
bash verify.sh out/akhiyoon.mp4
```

Check karna baqi hai: line 4 ka pehla lafz ("لهي" ya "لڪي") aur aakhri lafz
("آپورو" ya "اپورو") — reference video mein dhundla tha.
