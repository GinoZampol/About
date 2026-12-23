import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread('rage_raw.png').astype(np.float32)/255;H,W=im.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rng=np.random.default_rng(2)
# bulge the scream toward the viewer
def bulge(im,cx,cy,R,k):
    d=np.hypot(xx-cx,(yy-cy))/R;s=np.where(d<1,1-k*(1-d)**2,1).astype(np.float32);return cv2.remap(im,cx+(xx-cx)*s,cy+(yy-cy)*s,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
im=bulge(im,505,1150,620,.26)
im=np.clip(im,0,1)
L=im.mean(2,keepdims=True);im=np.clip(L+(im-L)*1.45,0,1);im=np.clip((im-.5)*1.28+.5,0,1)
im=np.clip(im+1.1*(im-cv2.GaussianBlur(im,(0,0),2.2)),0,1)
bl=cv2.GaussianBlur(np.where(im.mean(2,keepdims=True)>.82,im,0).astype(np.float32),(0,0),22);im=1-(1-im)*(1-bl*.22)
im=np.clip(im+rng.normal(0,.045,(H,W,1)),0,1)
s=1.006;Mx=lambda k:cv2.warpAffine(im,np.float32([[k,0,505*(1-k)],[0,k,1100*(1-k)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
im=np.dstack([Mx(1/s)[...,0],im[...,1],Mx(s)[...,2]])
o=(im*255).astype(np.uint8)
for q in(26,18,30):o=cv2.imdecode(cv2.imencode('.jpg',cv2.resize(o,None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA) if q==26 else o,[1,q])[1],1)
o=cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR)
p=Image.fromarray(o[...,::-1]);d=ImageDraw.Draw(p);d.rectangle([0,0,W,418],fill='white')
from fontTools.ttLib import TTFont
t=TTFont('f/node_modules/@fontsource/tiktok-sans/files/tiktok-sans-latin-800-normal.woff2');t.flavor=None;t.save('tt800.ttf');f=lambda z:ImageFont.truetype('tt800.ttf',z)
for s_,y in(('i support all technology',272),('except the most recent one',370)):d.text((60,y),s_,font=f(70),fill='black',anchor='ls')
p.save('rage.png')
