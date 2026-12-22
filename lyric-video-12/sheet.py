from PIL import Image,ImageDraw,ImageFont
c=Image.new('RGB',(3*820+20,890),(24,24,24));d=ImageDraw.Draw(c)
for i,(n,l) in enumerate([('khat','1  KHAT'),('diya','2  DIYA'),('dhago','3  DHAGO')]):
    c.paste(Image.open(f'out/idea_{n}.png').convert('RGB').resize((810,810),Image.LANCZOS),(10+i*820,10));d.text((20+i*820,832),l,fill=(255,255,255),font=ImageFont.load_default(38))
c.save('out/ideas2.png')
