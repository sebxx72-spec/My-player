rm -rf out/stills; PNG=1 node stills.js 1.1 3.5 6.8 9.6 12.6 15.8 19 22 25 28 31.3 34 >/dev/null; python3 -I -c "
from PIL import Image
c=Image.new('RGB',(4*604,3*454))
for i,n in enumerate('1.1 3.5 6.8 9.6 12.6 15.8 19 22 25 28 31.3 34'.split()):c.paste(Image.open(f'out/stills/t_{n}.png').convert('RGB').resize((600,450)),(i%4*604,i//4*454))
c.save('/tmp/claude-0/s/876284571242/scratchpad/p15.jpg',quality=90)"
