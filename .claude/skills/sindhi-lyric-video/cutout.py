"""Kisi bhi photo ka background hata kar cut-out PNG banata hai (green screen jaisa, magar transparent).
Usage: python cutout.py input.jpg assets/girl.png [--green build/girl_green.png]
"""
import sys
from PIL import Image
from rembg import remove, new_session

src, dst = sys.argv[1], sys.argv[2]
green = sys.argv[sys.argv.index("--green") + 1] if "--green" in sys.argv else None

im = Image.open(src).convert("RGB")
if max(im.size) < 1000:                       # chhoti image ko bara karo
    s = 1200 / max(im.size)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)

out = remove(im, session=new_session("u2net_human_seg"), alpha_matting=True,
             alpha_matting_foreground_threshold=235, alpha_matting_background_threshold=12,
             alpha_matting_erode_size=8)
out = out.crop(out.getchannel("A").getbbox())  # khali kinare kaato
out.save(dst)
print("saved", dst, out.size)

if green:
    bg = Image.new("RGB", out.size, (0, 255, 0))
    bg.paste(out, mask=out.getchannel("A"))
    bg.save(green)
    print("saved", green)
