import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as ni
HEAP=sys.argv[1];W,H=1536,2732;K=W/1080;rng=np.random.default_rng(3)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);px,py=xx/K,yy/K
blur=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
lum=lambda a:(a@np.array([.114,.587,.299],np.float32))[...,None]
scr=lambda a,b:1-(1-a)*(1-b)
def kuw(img,r):                                   # generalised Kuwahara: turns a render into flat, edge-keeping dabs
    n=8;g=np.arange(-r,r+1);X,Y=np.meshgrid(g,g);d=np.hypot(X,Y);A=np.arctan2(Y,X);num=0;den=0;I2=img*img
    for i in range(n):
        da=np.abs((A-i*2*np.pi/n+np.pi)%(2*np.pi)-np.pi);k=((d<=r)&(da<=np.pi/n*1.15))*np.exp(-(d/(r*.7))**2);k=(k/k.sum()).astype(np.float32)
        m=cv2.filter2D(img,-1,k);v=(cv2.filter2D(I2,-1,k)-m*m).sum(2,keepdims=True);w=1/(1+(np.maximum(v,0)*900)**2.2);num=num+m*w;den=den+w
    return (num/den).astype(np.float32)
def flow(img,s=9):
    g=blur(lum(img)[...,0],1.5);gx=cv2.Sobel(g,cv2.CV_32F,1,0);gy=cv2.Sobel(g,cv2.CV_32F,0,1)
    return .5*np.arctan2(blur(2*gx*gy,s),blur(gx*gx-gy*gy,s))+np.pi/2
def bristle(ang,L=14):                            # brush-hair relief that follows the forms
    n=blur(rng.standard_normal((H,W)).astype(np.float32),.9);o=np.zeros_like(n);c,s=np.cos(ang).astype(np.float32),np.sin(ang).astype(np.float32)
    for t in range(-L,L+1,2):o+=cv2.remap(n,xx+c*t,yy+s*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return o/o.std()
# ---------- 1. John Martin's sky and fallen city
bg=cv2.imread('art/martin.jpg')[0:2732,1172:2708].astype(np.float32)/255
det=bg-blur(bg,2);det[1250:]=det[1249::-1][:1250].repeat(2,0)[:0].reshape(0,W,3) if False else np.concatenate([det[1249::-1],det[:232]])[:H-1250];det=np.clip(det,-.05,.05)                                  # his real canvas and brush grain, reused over everything later
L=lum(bg);bg=L+(bg-L)*1.55;bg=np.clip(bg,0,1)**1.18*np.array([1.06,.95,.86],np.float32)
# ---------- 2. the star
sx,sy=178*K,585*K;d=np.hypot(xx-sx,yy-sy)/K;th=np.arctan2(yy-sy,xx-sx)
warm=np.array([.60,.84,1.0],np.float32);gold=np.array([.24,.55,.95],np.float32)
halo=np.exp(-d/70)*.95;wide=np.exp(-d/330)*.62
ray=np.zeros(3600,np.float32);p=rng.uniform(0,3600,54)
for a in p:ray+=np.exp(-(((np.arange(3600)-a+1800)%3600-1800)/rng.uniform(26,95))**2)*rng.uniform(.25,1)
rays=ray[((th+np.pi)/(2*np.pi)*3599).astype(int)]*np.exp(-d/520)*np.clip(d/90,0,1);rays=blur(rays,9)
dark=np.clip((d-150)/900,0,1)[...,None];bg=bg*(1-.34*dark)
bg=scr(bg,np.clip(wide[...,None]*gold*.72+halo[...,None]*warm+rays[...,None]*gold*.17,0,1))
# ---------- 3. mountain of inventions
hp=cv2.resize(cv2.imread(HEAP,-1),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255;ha=hp[...,3:];h=hp[...,:3]
base=h*ha+blur(h*ha,6)/np.maximum(blur(ha[...,0],6)[...,None],1e-3)*(1-ha)*(ha>0)
h=kuw(np.clip(base,0,1),6);h=np.where(True,h+.55*(kuw(np.clip(base,0,1),3)-h),h)
L=lum(h);h=L+(h-L)*.86;h=np.clip(h*1.04,0,1)**1.12*np.array([.86,.94,1.02],np.float32)
br=bristle(flow(h));h=np.clip(h*(1+.034*br[...,None])+.006*br[...,None],0,1)
att=np.clip(1.12-np.hypot(px-330,(py-1100)*.9)/1500,.42,1.15)[...,None];h=h*att
haze=np.clip(1-np.hypot(px-60,py-1330)/520,0,1)[...,None]*.30;h=h*(1-haze)+haze*np.array([.42,.55,.68],np.float32)
bz=np.exp(-((px-508)/75)**2-((py-1385)/95)**2);hot=np.clip((lum(h)[...,0]-.60)/.2,0,1)*bz        # filament burns amber
h=h*(1-hot[...,None]*np.array([.45,.16,.0],np.float32));h=scr(h,np.clip(blur(hot,26)*.8,0,.4)[...,None]*gold)
h=scr(h,(np.exp(-((px-520)/120)**2-((py-1375)/120)**2)*.20)[...,None]*gold)
ha=blur(ha[...,0],1.0)[...,None]
ground=np.clip((py-1560)/330,0,1)[...,None]**1.3;bg=bg*(1-ground*.8)
im=bg*(1-ha)+h*ha
# ---------- 4. Coypel's apostle
f=cv2.imread('fig.png',-1).astype(np.float32)/255;ys,xs=np.where(f[...,3]>.5);f=f[ys.min():ys.max()+1,xs.min():xs.max()+1]
FH=int(660*K);s=FH/f.shape[0];f=cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);fh,fw=f.shape[:2]
C=np.zeros((H,W,3),np.float32);A=np.zeros((H,W,1),np.float32);x0,y0=int(376*K),int(1108*K)-fh
C[y0:y0+fh,x0:x0+fw]=f[...,:3];A[y0:y0+fh,x0:x0+fw]=f[...,3:]
F=np.clip(C*1.42,0,1)**.93;L=lum(F);F=np.clip(L+(F-L)*1.12,0,1)
gA=blur(A[...,0],7);rim=np.clip((gA-np.roll(gA,(int(-3*K),int(-6*K)),(0,1)))*-1,0,1)*0+np.clip(np.roll(gA,(int(-3*K),int(-6*K)),(0,1))-0,0,1)*0
sh=np.roll(A[...,0],(int(3*K),int(5*K)),(0,1));rim=blur(np.clip(A[...,0]-sh,0,1),2.2)[...,None]   # edge facing the star
side=np.clip(1.22-(px-380)/620,.62,1.15)[...,None];F=F*side;F=scr(F,np.clip(rim*warm*.20*(1-np.exp(-((px-758)/45)**2-((py-560)/110)**2)[...,None]),0,1))
feet=np.exp(-((px-545)/120)**2-((py-1103)/13)**2)[...,None]*.72;cast=np.exp(-((px-650)/170)**2-((py-1128)/30)**2)[...,None]*.42
im=im*(1-np.maximum(feet,cast)*ha);im=im*(1-A)+F*A
# ---------- 5. star core, drawn last so it burns over the sky
def pt(ax,ay,l,w):return np.exp(-(np.abs(ay)/(w*np.clip(1-np.abs(ax)/l,0,1)**1.9+1e-3))**1.6)*(np.abs(ax)<l)
u,v=px-178,py-585;star=np.maximum.reduce([pt(u,v,96,11),pt(v,u,150,11),.55*pt((u+v)*.707,(u-v)*.707,40,7),.55*pt((u-v)*.707,(u+v)*.707,40,7),np.exp(-(d/17)**2)])
star=blur(star.astype(np.float32),1.6)[...,None];im=scr(im,np.clip(star*np.array([.90,.97,1.0],np.float32)+blur(star[...,0],16)[...,None]*gold*1.1,0,1))
# ---------- 6. one varnish over everything
top=np.clip(1-py/470,0,1)[...,None];im=im*(1-.30*top)
vg=np.clip(1.10-(((px-520)/900)**2+((py-900)/1500)**2)*.52,.34,1)[...,None];im=im*vg
g=blur(rng.standard_normal((H,W)).astype(np.float32),.8);weave=np.sin(xx*2*np.pi/5.2)*.5+np.sin(yy*2*np.pi/5.2)*.5
im=im+det*.8*np.maximum(ha,0)*.8+(.006*g+.0055*weave)[...,None]
im=np.clip(im,0,1);im=im*np.array([.93,.985,1.02],np.float32)+np.array([.012,.012,.016],np.float32);im=np.clip(im,0,1);im=im+.10*(im*im*(3-2*im)-im)
# ---------- 7. inscription
from fontTools.ttLib import TTFont
for w_ in('600','700'):
    t=TTFont(f'f/node_modules/@fontsource/cinzel/files/cinzel-latin-{w_}-normal.woff');t.flavor=None;t.save(f'cinzel{w_}.ttf')
M=Image.new('L',(W,H),0);D=ImageDraw.Draw(M)
def line(s,y,width,wt,size=None,tr=.03):
    fz=100;F_=lambda z:ImageFont.truetype(f'cinzel{wt}.ttf',z);wd=lambda z:sum((F_(z).getlength(s[i:i+2])-F_(z).getlength(s[i+1:i+2]) if i+1<len(s) else F_(z).getlength(s[i]))+tr*z for i in range(len(s)))-tr*z
    z=int(100*width*K/wd(100));x=(W-wd(z))/2;fo=F_(z)
    for i,c in enumerate(s):D.text((x,y*K),c,font=fo,fill=255,anchor='ls');x+=(fo.getlength(s[i:i+2])-fo.getlength(s[i+1:i+2]) if i+1<len(s) else 0)+tr*z
line('I SUPPORT',258,560,'700');line('ALL INNOVATION',352,860,'700');line('EXCEPT THE MOST RECENT ONE',428,880,'700',tr=.02)
m=np.asarray(M,np.float32)/255;sh=blur(np.roll(m,(3,2),(0,1)),5)[...,None];im=im*(1-.62*np.clip(sh,0,1))*(1-.25*np.clip(blur(m,34)*1.6,0,1)[...,None])
gl=np.array([.62,.84,.97],np.float32)*(1.0-.10*np.clip((px-300)/800,0,1))[...,None]*(1+.02*br[...,None]);m=m[...,None]*.97;im=im*(1-m)+gl*m
out=(np.clip(im,0,1)*255+.5).astype(np.uint8);cv2.imwrite('master.png',out);cv2.imwrite('final.png',cv2.resize(out,(1080,1920),interpolation=cv2.INTER_AREA))
