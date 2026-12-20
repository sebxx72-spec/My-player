"""User ki di hui kisi bhi tasveer ko overlay cut-out mein badalta hai:
background hata kar, aur hamesha ek hi framing (head + shoulders) mein.

Chahe tasveer full-body ho, close-up ho, ya kisi bhi shape ki — natija har baar
ek jaisa banta hai, taake video ka style na badle.

Usage:
  python cutout.py photo.jpg assets/singer_cut.png
  python cutout.py photo.jpg assets/girl.png --green build/girl_green.png
  python cutout.py photo.jpg out.png --no-frame      # framing mat badlo
  python cutout.py photo.jpg out.png --model isnet-general-use

--green sirf tumhare dekhne ke liye hai: kinare flat green par saaf nazar aate hain.
"""
import sys
from PIL import Image
from rembg import remove, new_session

# Approved style: cut-out ka anupaat. height = RATIO x width (head + shoulders).
# Ye asli video ki dono tasveeron se liya gaya hai (1.16 aur 1.22).
RATIO = 1.20

a = sys.argv
src, dst = a[1], a[2]
green = a[a.index("--green") + 1] if "--green" in a else None
model = a[a.index("--model") + 1] if "--model" in a else "u2net_human_seg"
do_frame = "--no-frame" not in a

im = Image.open(src).convert("RGB")
if max(im.size) < 1100:                       # chhoti tasveer pehle bari karo
    s = 1300 / max(im.size)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)

out = remove(im, session=new_session(model), alpha_matting=True,
             alpha_matting_foreground_threshold=235,
             alpha_matting_background_threshold=12,
             alpha_matting_erode_size=8)

box = out.getchannel("A").getbbox()
if box is None:
    sys.exit("Koi subject nahi mila. Doosri tasveer try karo, ya --model isnet-general-use.")
out = out.crop(box)                           # khali kinare kaato

if do_frame:
    # subject ke upar se shuru kar ke, height = RATIO x width. Full-body tasveer
    # is tarah head+shoulders ban jaati hai; already-bust tasveer waisi hi rehti hai.
    want = round(out.width * RATIO)
    if out.height > want:
        out = out.crop((0, 0, out.width, want))
    elif out.height < want * 0.92:
        # tasveer chaurai ke hisaab se chhoti hai: daayen-baayen se barabar kaato
        w = round(out.height / RATIO)
        off = (out.width - w) // 2
        out = out.crop((off, 0, off + w, out.height))

out.save(dst)
print(f"saved {dst}  {out.size[0]}x{out.size[1]}  (h/w = {out.height/out.width:.2f})")

if green:
    bg = Image.new("RGB", out.size, (0, 255, 0))
    bg.paste(out, mask=out.getchannel("A"))
    bg.save(green)
    print("saved", green, "(sirf kinare check karne ke liye)")
