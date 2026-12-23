import base64,io,math,sys
from PIL import Image
f=Image.open('fig.png');f=f.crop(f.getchannel('A').point(lambda v:255*(v>128)).getbbox());f=f.crop((0,0,f.width,int(f.height*.62)));f=f.resize((int(f.width*.46),int(f.height*.46)))
r,g,b,a=f.split();rgb=Image.merge('RGB',(r,g,b)).point(lambda v:min(255,int(v*1.5)));f=Image.merge('RGBA',(*rgb.split(),a));bio=io.BytesIO();f.save(bio,'PNG');P=base64.b64encode(bio.getvalue()).decode()
W,H=1000,900;B=842;top=430
G=lambda x:B-(B-top)*math.exp(-((x-500)/165)**2/2)
def area(x0,x1,c):return f'<path d="M{x0} {B} '+' '.join(f'L{x} {G(x):.1f}' for x in range(x0,x1+1,4))+f' L{x1} {G(x1):.1f} L{x1} {B}Z" fill="{c}"/>'
xs=[20,170,335,500,665,830,980]
cur=''.join(area(a,b,c) for a,b,c in zip(xs,xs[1:],['#cfe0f5','#8fb4e3','#4a7fc9','#4a7fc9','#8fb4e3','#cfe0f5']))+f'<path d="M20 {G(20):.1f} '+' '.join(f'L{x} {G(x):.1f}' for x in range(20,981,4))+f'" fill="none" stroke="#111" stroke-width="5"/><path d="M10 {B}H990" stroke="#111" stroke-width="5"/>'
cur+=''.join(f'<text x="{x}" y="{B+38}" text-anchor="middle" font-size="30">{t}</text>' for x,t in zip(xs[1:-1],['70','85','100','115','130']))+f'<text x="418" y="{B-30}" text-anchor="middle" font-size="38" fill="#fff">34%</text><text x="582" y="{B-30}" text-anchor="middle" font-size="38" fill="#fff">34%</text><text x="270" y="{B-22}" text-anchor="middle" font-size="28">14%</text><text x="730" y="{B-22}" text-anchor="middle" font-size="28">14%</text><text x="52" y="{B+38}" font-size="26" text-anchor="middle">IQ</text>'
mid='''<g transform="translate(322 172) scale(.98)" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M118 340 C116 385 112 400 60 418 C20 432 2 450 -6 480 H372 C362 446 340 432 300 420 C258 408 256 390 256 350Z" fill="#fff"/>
<path d="M150 412 L186 446 L226 410" /><path d="M186 446 L172 480 M186 446 L202 480"/>
<path d="M70 250 C46 170 60 70 150 42 C240 16 312 70 314 160 C316 215 305 250 292 290 C285 334 262 376 215 386 C165 394 120 364 102 320 C92 302 78 290 70 250Z" fill="#ffc4b8"/>
<path d="M310 188 C340 172 346 214 330 246 C321 264 304 262 300 254" fill="#ffc4b8"/><path d="M318 205 C328 206 326 226 316 236"/>
<path d="M112 62 C96 40 120 30 112 12 M150 44 C146 24 168 22 160 2 M196 34 C204 18 190 12 206 -4 M244 50 C262 36 252 26 270 18"/>
<path d="M118 100 C150 88 200 86 250 98 M126 120 C160 108 205 108 244 118" stroke-width="4"/>
<path d="M92 142 L160 166 M284 138 L214 166" stroke-width="9"/>
<circle cx="134" cy="200" r="41" fill="#fff"/><circle cx="238" cy="200" r="41" fill="#fff"/><path d="M175 196 C182 188 190 188 197 196 M279 194 L312 186 M93 196 L74 192"/>
<path d="M104 190 l16 6 M106 212 l14 -4 M164 188 l-14 8 M162 214 l-14 -6 M208 190 l16 6 M210 212 l14 -4 M268 188 l-14 8 M266 214 l-14 -6" stroke="#e02a1f" stroke-width="3"/>
<circle cx="136" cy="201" r="8" fill="#111"/><circle cx="236" cy="201" r="8" fill="#111"/>
<path d="M112 238 C104 270 104 300 112 336 C122 344 130 338 130 326 C126 300 128 270 134 244Z M252 242 C262 270 262 300 256 340 C266 348 274 340 276 330 C284 300 280 266 266 236Z" fill="#7cc7ff" stroke-width="3.5"/>
<path d="M186 214 C178 236 170 250 180 259 C190 266 204 262 206 252"/>
<path d="M140 296 C162 276 216 276 240 296 C250 340 226 368 190 368 C154 368 132 340 140 296Z" fill="#5a1010"/><path d="M148 298 C170 284 212 284 233 298 L229 311 C206 303 174 303 152 311Z" fill="#fff" stroke-width="3"/><path d="M162 356 C172 336 208 336 220 356 C204 370 176 370 162 356Z" fill="#ff7a7a" stroke-width="3"/>
</g>'''
grug='''<g transform="translate(-2 520) scale(.767)" stroke="#111" stroke-width="6.5" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M70 330 C40 350 10 372 4 420 H330 C322 372 290 350 256 330Z" fill="#8a5a33"/><path d="M96 352 L228 418 M60 384 l12 14 M118 396 l12 12 M262 372 l12 14" stroke-width="5"/>
<path d="M96 120 C96 66 128 40 170 42 C214 44 238 72 236 122 C262 150 286 206 280 262 C272 326 220 352 164 350 C104 348 52 322 48 260 C44 204 70 148 96 120Z" fill="#f3d2ac"/>
<path d="M92 128 C70 104 84 82 96 84 C88 56 116 40 124 48 C128 18 160 18 164 38 C178 12 208 24 206 46 C232 38 246 68 236 84 C258 92 250 118 238 126 C226 96 204 88 190 96 C168 82 146 84 134 98 C112 92 98 108 92 128Z" fill="#2b1a10"/>
<path d="M104 146 C130 128 200 126 230 144" stroke-width="15"/>
<circle cx="136" cy="172" r="7" fill="#111"/><circle cx="198" cy="170" r="7" fill="#111"/>
<path d="M164 172 C150 196 138 214 150 224 C164 234 188 232 194 220 C200 208 184 194 178 178"/>
<path d="M92 262 C130 296 206 296 244 256"/><path d="M84 254 C88 260 92 264 98 264 M238 250 C244 252 250 254 252 248"/><path d="M146 285 V268 H164 V287" fill="#fff" stroke-width="4"/>
<path d="M226 272 C224 290 220 304 228 312 C238 310 236 292 234 266" fill="#9ad7ff" stroke-width="4"/>
<path d="M88 306 l6 6 M112 320 l5 7 M206 324 l6 -6 M236 304 l7 -5" stroke-width="4"/></g>'''
def T(x,y,ls,z,lh,c='#111'):return ''.join(f'<text x="{x}" y="{y+i*lh}" text-anchor="middle" font-size="{z}" fill="{c}">{l}</text>' for i,l in enumerate(ls))
img=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="background:#fff;display:block" font-family="Liberation Sans,Arial" >
<defs><filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter></defs>
{cur}<image href="data:image/png;base64,{P}" x="{1000-f.width*.60+26:.0f}" y="{842-f.height*.60:.0f}" width="{f.width*.60:.0f}" height="{f.height*.60:.0f}"/>
<g filter="url(#w)">{grug}{mid}</g>
{T(500,54,['NOOOO!! you have to adopt every','new thing IMMEDIATELY or you’ll','get LEFT BEHIND!!!'],41,46)}
{T(158,300,['i support all','innovation','except the most','recent one'],43,48)}{T(842,300,['i support all','innovation','except the most','recent one'],43,48)}</svg>'''
html=f'''<!doctype html><meta charset=utf-8><style>*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1920px;background:#FFFFEE;font-family:"Liberation Sans",Arial;color:#800000;overflow:hidden}}
.p{{position:absolute;background:#F0E0D6;border:3px solid #D9BFB7;border-left:0;border-top:0}}.h{{font-size:29px;white-space:nowrap}}.n{{color:#117743;font-weight:700}}.f{{font-size:27px;margin:8px 0 12px}}u{{color:#000080}}
.t{{font-size:45px;line-height:57px;margin-top:16px}}.g{{color:#5F8113}}</style>
<div class=p style="left:16px;top:142px;width:1048px;padding:16px 21px 24px"><div class=h><span class=n>Anonymous</span> 12/23/26(Wed)03:14:07 No.80414077</div><div class=f>File: <u>midwits_btfo.png</u> (214 KB, 1000x900)</div><div id=im>{img}</div>
<div class=t><div class=g>&gt;be me, 3500 BC<br>&gt;guy invents the wheel<br>&gt;"this will ruin everything"<br>&gt;be me, 2026<br>&gt;guy invents AI</div>no but this one will ACTUALLY ruin everything</div></div>
<div class=p style="left:64px;top:1552px;width:800px;padding:16px 21px 20px"><div class=h><span class=n>Anonymous</span> 12/23/26(Wed)03:15:41 No.80414102</div><div class=t style="margin-top:8px"><u style="font-size:36px">&gt;&gt;80414077</u><br>based and wheelpilled</div></div>'''
open('chan.html','w').write(html)
