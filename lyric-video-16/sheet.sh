rm -rf out/stills; PNG=1 node stills.js 1.4 4.2 6.2 8.6 10.8 13.3 15.4 17.4 19.5 21.5 22.8 23.6 >/dev/null; python3 -I -c "
from PIL import Image
c=Image.new('RGB',(4*604,3*454))
for i,n in enumerate('1.4 4.2 6.2 8.6 10.8 13.3 15.4 17.4 19.5 21.5 22.8 23.6'.split()):c.paste(Image.open(f'out/stills/t_{n}.png').convert('RGB').resize((600,450)),(i%4*604,i//4*454))
c.save('/tmp/claude-0/s/876284571242/scratchpad/p16.jpg',quality=90)"
