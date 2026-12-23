import math,random
random.seed(11);K='#0a0809';FP='f/node_modules/@fontsource/tiktok-sans/files/tiktok-sans-latin-900-normal.woff2'
def I(d,w=9,fill='none',c=K,cl=''):return f'<path class="ink {cl}" d="{d}" data-w="{w}" data-c="{c}" fill="{fill}"/>'
def F(d,f,e=''):return f'<path d="{d}" fill="{f}" {e}/>'
def hatch(x,y,n,dx,dy,L,a,w=4):
    s='';
    for i in range(n):
        q=L*random.uniform(.6,1.1);X=x+i*dx+random.uniform(-3,3);Y=y+i*dy+random.uniform(-4,4);s+=I(f'M{X:.0f} {Y:.0f}l{math.cos(a)*q:.0f} {math.sin(a)*q:.0f}',w)
    return s
S='#f4efe9'
# ---- background speed lines aimed at the sparkle
cx,cy=500,1060;bg=''
for i in range(110):
    a=i/110*2*math.pi+random.uniform(-.02,.02);w=random.uniform(.006,.022);r=random.uniform(500,640);R=1700
    bg+=f'<path d="M{cx+r*math.cos(a):.0f} {cy+r*1.15*math.sin(a):.0f}L{cx+R*math.cos(a-w):.0f} {cy+R*math.sin(a-w):.0f}L{cx+R*math.cos(a+w):.0f} {cy+R*math.sin(a+w):.0f}Z" fill="{random.choice(["#ffb300","#7a0300","#ffd84a","#4d0000"])}" opacity=".8"/>'
# ---- body
body=I('M-60 1960C-40 1760 60 1650 250 1590L400 1530H620L770 1590C960 1650 1060 1760 1080 1960Z',12,'#20222b','#0a0809','cl')
body+=I('M392 1400L380 1560C420 1640 470 1670 512 1680C560 1660 610 1620 640 1556L630 1400Z',10,S,K,'cl')
body+=I('M430 1510C440 1580 462 1620 492 1660',9)+I('M592 1500C584 1580 560 1624 530 1660',9)+I('M462 1520C468 1570 480 1600 498 1630',6)+I('M560 1520C556 1570 546 1600 530 1626',6)
body+=I('M610 1500C628 1530 612 1552 634 1580',7,'none','#b3122a')+I('M404 1500C392 1530 412 1552 398 1580',7,'none','#b3122a')
body+=I('M372 1546C330 1600 420 1720 512 1740C610 1716 700 1600 650 1546',13)+I('M440 1722V1880',11,'none','#f3f3f3')+I('M590 1716V1860',11,'none','#f3f3f3')
# ---- cables from the chip in his temple
cab=''.join(I(d,13,'none',c) for d,c in [('M246 856C120 800 70 900 -40 830','#e01a2b'),('M246 880C130 860 110 990 -40 960','#19b8e8'),('M246 900C150 920 150 1080 -40 1090','#ffd21f')])
# ---- head
skin='M232 800C214 930 236 1110 268 1230C300 1350 372 1470 440 1512C486 1538 540 1538 586 1510C656 1464 722 1346 746 1226C772 1100 786 930 764 800C700 620 300 620 232 800Z'
head=F('M226 820C196 740 214 560 330 520C360 470 640 440 730 540C806 600 806 760 774 860L742 740H262Z','#120d10')
head+=I('M236 900C176 860 150 930 170 1000C182 1056 214 1086 250 1070Z',9,S,K,'cl')+I('M762 900C822 860 848 930 828 1000C816 1056 784 1086 748 1070Z',9,S,K,'cl')
head+=I(skin,13,S,K,'cl')
head+=F(skin,'url(#flush)')+F('M764 800C786 930 772 1100 746 1226C722 1346 656 1464 586 1510C560 1528 520 1534 500 1530C600 1480 670 1360 700 1230C726 1100 736 950 720 800Z','#0a0809','opacity=".16"')
head+=hatch(742,960,16,-2.6,24,70,2.75,4)+hatch(260,1010,11,5,24,52,.35,4)+hatch(330,1390,9,18,11,42,-.9,4)+hatch(700,1330,8,-17,17,46,-2.3,4)
# veins, folds
head+=I('M262 960C286 978 276 1002 300 1016M286 984L306 976',7,'none','#b3122a')+I('M736 930C712 950 722 976 698 990',7,'none','#b3122a')
head+=I('M446 1088C380 1110 322 1160 304 1262',11)+I('M560 1088C632 1108 684 1160 704 1258',11)+I('M282 1190C274 1240 282 1290 304 1330',6)+I('M726 1180C732 1236 722 1290 702 1326',6)
head+=I('M470 836C462 860 464 884 474 904',9)+I('M500 826C496 856 498 880 502 902',9)+I('M530 836C538 860 536 884 526 904',9)
# eyes
def eye(x,y,s):
    v='';
    for i in range(15):
        a=i/15*2*math.pi+random.uniform(-.15,.15);r1=74;r2=random.uniform(34,50);m=(r1+r2)/2;v+=I(f'M{x+r1*math.cos(a):.0f} {y+r1*.86*math.sin(a):.0f}L{x+m*math.cos(a+.13):.0f} {y+m*.86*math.sin(a+.13):.0f}L{x+r2*math.cos(a):.0f} {y+r2*.86*math.sin(a):.0f}',4.5,'none','#d8071f')
    return f'<ellipse cx="{x}" cy="{y}" rx="80" ry="68" fill="#fff"/>'+v+f'<circle cx="{x+40}" cy="{y-14}" r="13" fill="{K}"/>'+I(f'M{x-80} {y+4}C{x-60} {y-78} {x+58} {y-84} {x+80} {y-6}C{x+66} {y+76} {x-58} {y+82} {x-80} {y+4}Z',9,'none',K,'cl')+I(f'M{x-66} {y+84}C{x-30} {y+110} {x+36} {y+108} {x+68} {y+78}',7)+I(f'M{x-50} {y+106}C{x-20} {y+124} {x+26} {y+122} {x+50} {y+102}',5)
head+=eye(380,968,-1)+eye(616,964,1)
head+=I('M262 836C330 840 410 862 468 912L460 938C400 896 330 876 268 872Z',7,K,K,'cl')+I('M738 822C668 830 590 856 530 910L538 936C598 890 670 868 736 860Z',7,K,K,'cl')
for x,y in((380,968),(616,964)):head+=f'<circle cx="{x}" cy="{y}" r="103" fill="#cfefff" fill-opacity=".12"/>'+I(f'M{x-103} {y}A103 103 0 1 1 {x+103} {y}A103 103 0 1 1 {x-103} {y}Z',15,'none',K,'cl')
head+=I('M482 956C492 942 504 942 514 954',14)+I('M278 950L240 934',13)+I('M718 948L758 932',13)+I('M318 1016L372 900M346 1034L398 916',11,'none','#fff')+I('M556 1010L608 898',11,'none','#fff')
head+=I('M512 990C520 1040 548 1066 556 1092C560 1124 524 1134 498 1124',11)+I('M470 1100C446 1108 448 1132 474 1132',9)
# the scream
m='M322 1226C352 1176 430 1160 504 1160C580 1158 660 1174 688 1222C700 1290 676 1384 626 1428C580 1464 440 1468 392 1430C340 1386 312 1300 322 1226Z'
head+=I(m,14,'#3c0308',K,'cl')+F('M398 1424C420 1350 470 1330 506 1352C548 1328 598 1350 616 1424C580 1454 440 1458 398 1424Z','#e2384a')+I('M506 1362C502 1390 504 1410 506 1430',6)
head+=I('M336 1222C372 1184 440 1176 504 1176C572 1174 642 1186 676 1220L664 1262C610 1244 560 1240 506 1240C450 1240 396 1246 348 1266Z',8,'#fffbe8',K,'cl')+''.join(I(f'M{x} {1184+abs(x-504)*.10:.0f}L{x+(504-x)*.03:.0f} {1240+abs(x-504)*.10:.0f}',5) for x in(392,436,480,526,572,618))
head+=I('M404 1432C450 1402 566 1402 612 1430C570 1456 446 1460 404 1432Z',7,'#fffbe8',K,'cl')+''.join(I(f'M{x} {1412}L{x} {1446}',4.5) for x in(446,486,528,568))
head+=I('M392 1262C388 1300 396 1330 390 1372',5,'none','#e9f6ff')+I('M610 1256C618 1300 606 1340 614 1376',5,'none','#e9f6ff')
for x,y,r in((730,1300,9),(768,1262,6),(756,1350,7),(800,1318,5),(268,1356,8),(236,1310,6),(222,1378,5)):head+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{K}" stroke-width="4"/>'
for _ in range(120):
    x,y=random.uniform(300,710),random.uniform(1330,1520)
    if ((x-508)/205)**2+((y-1290)/225)**2<1 and not(((x-506)/200)**2+((y-1310)/152)**2<1.0):head+=I(f'M{x:.0f} {y:.0f}l{random.uniform(-3,3):.0f} {random.uniform(9,15):.0f}',4)
# neural chip
chip=I('M226 838L276 832L284 912L234 918Z',8,'#2b8a57',K,'cl')+''.join(I(f'M{220} {850+i*17}l-14 2M{284} {846+i*17}l14 -2',5,'none','#c9c9c9') for i in range(4))+F('M240 854L264 851L268 892L244 895Z','#101010')+'<circle cx="256" cy="872" r="7" fill="#29ff7a"/>'
# VR headset shoved up on the forehead + headphones on top of that + earbud
vr=I('M238 690C236 600 300 570 500 566C704 562 772 590 776 680C778 750 744 792 672 794C590 796 560 762 508 764C452 764 420 800 336 800C268 798 240 760 238 690Z',14,'#d8dbe2',K,'cl')+I('M268 688C270 626 326 606 500 602C680 598 742 620 746 680C746 732 718 762 664 764C592 764 562 734 508 734C450 734 414 768 340 768C290 766 268 738 268 688Z',9,'url(#vr)',K,'cl')+I('M306 660C350 632 420 626 480 626',12,'none','#fff')+I('M690 742C712 734 720 716 722 700',8,'none','#fff')
hp=I('M178 930C120 560 330 440 500 438C680 436 880 560 822 930',40)+I('M178 930C120 560 330 440 500 438C680 436 880 560 822 930',22,'none','#ff3da6')
for x,s in((160,1),(840,-1)):hp+=I(f'M{x-46} 880C{x-50} 860 {x+50} 860 {x+46} 880L{x+48} 1070C{x+50} 1100 {x-50} 1100 {x-48} 1070Z',12,'#26262e',K,'cl')+f'<circle cx="{x}" cy="976" r="30" fill="#ff3da6"/>'+I(f'M{x-18} 960L{x+18} 992',7,'none','#fff')
# ---- fan of phones, left
def phone(x,y,r,c,c2):return f'<g transform="translate({x} {y}) rotate({r})">'+I('M-88 -230C-88 -262 -66 -272 -44 -272H44C66 -272 88 -262 88 -230V180H-88Z',11,c,K,'cl')+I('M-70 -238C-70 -254 -60 -258 -46 -258H46C60 -258 70 -254 70 -238V-150C70 -136 60 -130 46 -130H-46C-60 -130 -70 -136 -70 -150Z',6,c2,K,'cl')+''.join(f'<circle cx="{a}" cy="{b}" r="21" fill="{K}" stroke="#fff" stroke-width="4"/><circle cx="{a-6}" cy="{b-6}" r="5" fill="#fff"/>' for a,b in((-36,-222),(-36,-168),(20,-195)))+'</g>'
ph=phone(24,1560,-30,'#8f8f98','#75757e')+phone(250,1560,20,'#3a57d6','#2c45b4')+phone(136,1530,-5,'#ff7a1f','#e8620a')
ph+=I('M20 1700C-20 1760 -10 1900 40 1960H270C300 1880 296 1760 270 1700Z',11,S,K,'cl')
for i,(x,y) in enumerate(((26,1650),(84,1636),(146,1636),(206,1652))):ph+=I(f'M{x} {y+20}C{x} {y-14} {x+56} {y-14} {x+58} {y+20}V{y+118}C{x+56} {y+146} {x+2} {y+146} {x} {y+118}Z',10,S,K,'cl')+I(f'M{x+14} {y+56}C{x+24} {y+62} {x+36} {y+62} {x+46} {y+56}',5)
# ---- pointing arm, right, wearing three watches
arm=I('M792 1480C772 1640 760 1800 740 1960H1010C1004 1800 990 1640 976 1486Z',12,S,K,'cl')
arm+=I('M786 1330C764 1400 770 1470 800 1516C850 1546 930 1546 972 1510C1004 1460 1004 1380 984 1330Z',12,S,K,'cl')
arm+=I('M812 1350C806 1240 836 1140 858 1066C868 1040 906 1042 908 1072C906 1160 896 1250 892 1350Z',12,S,K,'cl')+I('M862 1082C868 1066 896 1066 900 1086C898 1100 896 1108 894 1116C884 1110 870 1110 858 1114Z',6,'#fff',K,'cl')+I('M836 1210C850 1204 872 1204 890 1212',6)+I('M828 1262C846 1254 870 1256 888 1264',6)
for i,(x,y) in enumerate(((888,1330),(930,1346),(966,1372))):arm+=I(f'M{x-30} {y+16}C{x-32} {y-20} {x+30} {y-22} {x+30} {y+14}V{y+84}C{x+28} {y+108} {x-28} {y+110} {x-30} {y+86}Z',10,S,K,'cl')
arm+=I('M790 1450C820 1400 900 1410 936 1440C950 1470 930 1500 896 1494C860 1484 830 1490 806 1500Z',10,S,K,'cl')
for y,c,t in((1610,'#ff7a1f','3:14'),(1726,'#eeeeee','3:14'),(1842,'#3dff8b','3:14')):arm+=I(f'M764 {y-26}L992 {y-20}L996 {y+30}L758 {y+26}Z',9,c,K,'cl')+I(f'M822 {y-46}C822 {y-58} 934 {y-56} 934 {y-44}V{y+44}C934 {y+56} 822 {y+56} 822 {y+44}Z',10,'#0d0d12',K,'cl')+f'<text x="878" y="{y+15}" font-size="42" text-anchor="middle" fill="#7dffb0">{t}</text>'
star=f'<circle cx="905" cy="800" r="190" fill="url(#gl)"/><g transform="translate(905 800) rotate(6)"><path d="M0 -92C9 -28 28 -9 92 0C28 9 9 28 0 92C-9 28 -28 9 -92 0C-28 -9 -9 -28 0 -92Z" fill="#fffdf0" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><circle cx="-13" cy="-4" r="5.5" fill="{K}"/><circle cx="13" cy="-4" r="5.5" fill="{K}"/><path d="M-8 8Q0 17 8 8" stroke="{K}" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="-25" cy="7" rx="7" ry="4.5" fill="#ff8b9c"/><ellipse cx="25" cy="7" rx="7" ry="4.5" fill="#ff8b9c"/></g><g><path d="M868 560H1012a26 26 0 0 1 26 26v50a26 26 0 0 1 -26 26H956L920 700L916 662H868a26 26 0 0 1 -26 -26v-50a26 26 0 0 1 26 -26Z" fill="#fff" stroke="{K}" stroke-width="7"/><text x="940" y="630" font-size="56" text-anchor="middle" fill="{K}">hi :)</text></g>'
html=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:TT;src:url({FP})}}body{{margin:0}}svg{{display:block}}text{{font-family:TT;font-weight:900}}</style>
<svg id=s xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
<radialGradient id="bg" gradientUnits="userSpaceOnUse" cx="500" cy="1050" r="1050"><stop offset="0" stop-color="#ffe14d"/><stop offset=".45" stop-color="#ff5a0a"/><stop offset="1" stop-color="#8a0400"/></radialGradient>
<radialGradient id="flush" gradientUnits="userSpaceOnUse" cx="500" cy="960" r="480"><stop offset="0" stop-color="#ff2a1a" stop-opacity=".60"/><stop offset=".55" stop-color="#ff3b22" stop-opacity=".34"/><stop offset="1" stop-color="#ff3b22" stop-opacity="0"/></radialGradient>
<radialGradient id="gl"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".4" stop-color="#fff3b0" stop-opacity=".75"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient>
<linearGradient id="vr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a2a66"/><stop offset=".5" stop-color="#0d0d16"/><stop offset="1" stop-color="#19b8e8"/></linearGradient></defs>
<rect width="1080" height="1920" fill="url(#bg)"/>{bg}{body}{hp}{head}{cab}{chip}{vr}{ph}{star}{arm}</svg>
<script>/* turn clean vectors into pressure-sensitive pen strokes */
let sd=5;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
for(const p of [...document.querySelectorAll('.ink')]){{const w=+p.dataset.w,cl=p.classList.contains('cl');const subs=p.getAttribute('d').split(/(?=M)/);const g=document.createElementNS('http://www.w3.org/2000/svg','g');
 for(const d of subs){{const q=document.createElementNS('http://www.w3.org/2000/svg','path');q.setAttribute('d',d);const L=q.getTotalLength();if(!L)continue;const n=Math.max(4,Math.ceil(L/6)),a=[],b=[];const f1=rnd()*9,f2=rnd()*9;
  for(let i=0;i<=n;i++){{const t=i/n,s=t*L,P=q.getPointAtLength(s),A=q.getPointAtLength(Math.max(0,s-2)),B=q.getPointAtLength(Math.min(L,s+2));let nx=-(B.y-A.y),ny=B.x-A.x;const m=Math.hypot(nx,ny)||1;nx/=m;ny/=m;
   const pr=(cl?1:.22+.78*Math.pow(Math.sin(Math.PI*Math.min(1,t*.93+.05)),.55))*(1+.34*Math.sin(s/61+f1)+.16*Math.sin(s/17+f2))+ (rnd()-.5)*.16,j=(Math.sin(s/38+f2)*1.3+Math.sin(s/91+f1)*1.8)*Math.min(1,w/8);const h=w*pr/2;
   a.push([P.x+nx*(h+j),P.y+ny*(h+j)]);b.push([P.x-nx*(h-j),P.y-ny*(h-j)])}}
  const o=document.createElementNS('http://www.w3.org/2000/svg','path');const J=r=>r.map(z=>z[0].toFixed(1)+' '+z[1].toFixed(1)).join('L');o.setAttribute('d',cl?'M'+J(a)+'ZM'+J(b.reverse())+'Z':'M'+J(a)+'L'+J(b.reverse())+'Z');if(cl)o.setAttribute('fill-rule','evenodd');o.setAttribute('fill',p.dataset.c);g.appendChild(o)}}
 p.after(g)}}
</script>'''
open('rage.html','w').write(html)
