import cv2,numpy as np
im=cv2.imread('art/james.jpg');h,w=im.shape[:2];y0=int(h*.2);k=int(w*.62)/1000
c=im[y0:int(h*.85),0:int(w*.62)].copy();H,W=c.shape[:2]
body=[(97,190),(100,155),(140,135),(170,150),(190,178),(224,180),(212,215),(238,232),(262,232),(300,240),(340,240),(420,262),(468,276),(490,215),(520,175),(570,162),(612,182),(628,225),(622,300),(660,325),(690,365),(698,402),(740,440),(772,480),(792,530),(790,580),(812,650),(820,740),(808,800),(770,820),(764,930),(724,965),(732,1080),(700,1140),(660,1190),(655,1240),(596,1262),(598,1310),(560,1322),(520,1300),(470,1300),(410,1290),(380,1312),(330,1316),(318,1290),(312,1240),(345,1170),(365,1100),(368,1000),(372,935),(330,870),(300,800),(280,745),(222,712),(232,620),(240,500),(243,420),(215,370),(196,330),(200,290),(165,235),(130,205)]
staff=[(784,130),(800,126),(814,138),(808,160),(800,190),(824,215),(850,240),(868,290),(850,288),(832,240),(800,215),(790,270),(780,290),(764,350),(735,480),(722,560),(712,600),(720,480),(752,350),(764,288),(735,282),(727,250),(745,232),(776,215),(780,180)]
S=lambda p:(np.array(p,float)*k).astype(np.int32)
P=np.zeros((H,W),np.uint8);cv2.fillPoly(P,[S(body)],255);cv2.fillPoly(P,[S(staff)],255)
r=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
m=np.full((H,W),cv2.GC_BGD,np.uint8);m[cv2.dilate(P,r(15))>0]=cv2.GC_PR_BGD;m[P>0]=cv2.GC_PR_FGD;m[cv2.erode(P,r(25))>0]=cv2.GC_FGD
st=np.zeros_like(P);cv2.line(st,tuple(S((796,150)).tolist()),tuple(S((722,590)).tolist()),255,int(9*k));m[st>0]=cv2.GC_FGD
sm=cv2.bilateralFilter(c,9,30,9)
cv2.grabCut(sm,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
g=np.where((m==1)|(m==3),255,0).astype(np.uint8)
# lower half is dark-on-dark: trust the hand-drawn outline there
yy=np.arange(H)[:,None]/k
low=yy>420
g=np.where(low,P,g).astype(np.uint8)
lw=(cv2.GaussianBlur(P,(0,0),9*k)>127)*255;g=np.where(yy>560,lw,g).astype(np.uint8)
f=c.astype(int);xx=np.arange(W)[None]/k                       # drop the sky showing between the fingers
sky=(f[...,0]>f[...,2]-12)&(yy<222)&(xx<226);g[sky]=0
g=cv2.morphologyEx(cv2.morphologyEx(g,cv2.MORPH_OPEN,r(5)),cv2.MORPH_CLOSE,r(3))
n,l,s,_=cv2.connectedComponentsWithStats(g);g=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8)
e=cv2.erode(g,r(5));hd=(xx>440)&(xx<650)&(yy<330);e=np.where(hd,cv2.erode(g,r(13)),e).astype(np.uint8)
n,l,s_,_=cv2.connectedComponentsWithStats(e);e=np.where(np.isin(l,1+np.where(s_[1:,4]>4000)[0]),255,0).astype(np.uint8)
a=np.where(hd,cv2.GaussianBlur(e,(0,0),4),cv2.GaussianBlur(e,(0,0),1.8)).astype(np.uint8)
cv2.imwrite('fig.png',np.dstack([c,a]))
t=np.full_like(c,(120,150,170));A=a[...,None]/255;o=(c*A+t*(1-A)).astype(np.uint8);cv2.imwrite('figprev.png',cv2.resize(o,None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
