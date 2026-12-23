import io,json,sys
from PIL import Image
x0,y0,x1,y1=json.loads(sys.argv[1])[0];im=Image.open('chan_raw.png').convert('RGB');c=im.crop((x0,y0,x1,y1));s=c.size
c=c.resize((int(s[0]*.8),int(s[1]*.8)),Image.BILINEAR)          # reposted a few times
for q in(42,30,36):b=io.BytesIO();c.save(b,'JPEG',quality=q);c=Image.open(b).convert('RGB')
im.paste(c.resize(s,Image.BILINEAR),(x0,y0));im.save('chan.png')
