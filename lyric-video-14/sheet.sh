rm -rf out/stills; PNG=1 node stills.js .8 1.65 3.2 6.5 9.5 12 15.5 18.6 24.8 27.5 | tail -1; python3 -I - <<'PY'
from PIL import Image
c=Image.new('RGB',(5*484,2*484))
for i,n in enumerate(['0.8','1.65','3.2','6.5','9.5','12','15.5','18.6','24.8','27.5']):
    import os;p=next(q for q in(f'out/stills/t_{n}.png',f'out/stills/t_{n[1:]}.png') if os.path.exists(q))
    c.paste(Image.open(p).convert('RGB').resize((480,480)),(i%5*484,i//5*484))
c.save('/tmp/claude-0/s/876284571242/scratchpad/p14.jpg',quality=90)
PY
