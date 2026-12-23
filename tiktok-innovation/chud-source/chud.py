import math,os,random
random.seed(8)
fp=next((p for p in ['f/node_modules/@fontsource/tiktok-sans/files/tiktok-sans-latin-900-normal.woff2','f/node_modules/@fontsource/tiktok-sans/files/tiktok-sans-latin-800-normal.woff2'] if os.path.exists(p)),'')
K='#0d0b10'
stub=''.join(f'<path d="M{x:.0f} {y:.0f}l{random.uniform(-3,3):.1f} {random.uniform(7,12):.1f}"/>' for x,y in [(random.uniform(165,435),random.uniform(600,735)) for _ in range(150)] if ((x-300)/126)**2+((y-600)/112)**2<1 and not(222<x<385 and y<632))
hair=''.join(f'<path d="{d}"/>' for d in ['M232 122C300 70 400 62 478 118','M240 132C320 96 420 100 492 176','M262 140C340 124 430 140 500 226','M205 112C160 120 126 160 112 226','M212 100C262 58 340 44 410 58','M190 128C160 150 138 190 128 250'])
bell=lambda x:-120*math.exp(-(x/52)**2/2)
curve='M-150 0 '+' '.join(f'L{x} {bell(x):.1f}' for x in range(-150,151,5))
finger=lambda x,y,w:f'<rect x="{x}" y="{y}" width="{w}" height="50" rx="25" fill="#f3efec"/><path d="M{x+w-24} {y+12}q12 13 0 26" stroke-width="4"/>'
chud=f'''
<!-- shoulders / hoodie -->
<path d="M-190 1420C-180 1010 -60 930 120 880L190 846H410L480 880C660 930 780 1010 800 1420Z" fill="#2b2d38"/>
<path d="M190 846C150 890 160 930 300 1010C440 930 452 890 410 846" fill="#1c1d26"/>
<path d="M210 640L196 868C230 930 270 956 300 962C340 952 380 920 404 868L392 640Z" fill="#f3efec"/>
<path d="M212 740C250 800 350 806 394 730L396 768C350 836 250 830 210 776Z" fill="#c9c2cf" stroke="none"/>
<path d="M258 850C270 880 282 900 296 912M344 846C338 876 326 900 312 914" stroke-width="5"/>
<path d="M150 884C130 950 220 1010 300 1024C390 1006 474 950 450 884" stroke-width="7"/><path d="M236 1006V1110M372 1004V1096" stroke="#eee" stroke-width="8"/>
<path d="M-40 1420C-46 1200 -30 1130 -8 1080M640 1420C648 1200 634 1130 612 1080" stroke-width="6"/>
<!-- the shirt: he's proud of it -->
<g transform="translate(536 1140) scale(.92)" stroke="#fff"><path d="{curve}" stroke-width="8"/><path d="M-156 0H156" stroke-width="8"/><circle cx="0" cy="-120" r="15" fill="#ff3b4e" stroke="#fff" stroke-width="6"/><text x="30" y="-126" font-size="52" fill="#ff5a68" stroke="none">me</text></g>
<!-- ears -->
<path d="M96 350C60 326 36 356 46 404C54 450 78 476 104 466Z" fill="#f3efec"/><path d="M84 372C64 372 62 400 74 420C80 432 78 442 86 448" stroke-width="5"/>
<path d="M504 350C540 326 564 356 554 404C546 450 522 476 496 466Z" fill="#f3efec"/>
<g stroke-width="5"><path d="M500 392C520 380 544 388 544 408C544 424 532 430 526 432L530 500C530 514 510 514 509 500L506 428C496 420 492 404 500 392Z" fill="#fff"/><path d="M520 396q12 2 12 12" /></g>
<!-- head -->
<path d="M94 250C88 340 92 440 112 520C130 596 176 668 232 712C274 744 326 744 368 712C424 668 470 596 488 520C508 440 512 340 506 250C480 130 120 130 94 250Z" fill="#f3efec"/>
<path d="M506 270C512 360 506 450 488 520C470 596 424 668 368 712C340 734 306 740 280 734C360 700 420 640 440 560C456 490 466 420 462 300Z" fill="#cfc8d6" stroke="none"/>
<g stroke="{K}" stroke-width="3.2" opacity=".75">{stub}</g>
<!-- hair -->
<path d="M104 366C74 330 62 230 84 160C104 96 168 66 214 78C262 22 430 16 494 84C546 132 540 250 498 366C500 300 494 250 470 212C420 214 300 206 222 146C200 178 150 196 128 232C110 266 112 320 104 366Z" fill="#17131a"/>
<g stroke="#554a63" stroke-width="5">{hair}</g>
<!-- forehead, brows -->
<path d="M214 236C260 226 330 226 380 238M232 258C270 250 320 250 362 258" stroke-width="4"/>
<path d="M136 292C168 270 214 272 256 296" stroke-width="15"/><path d="M344 280C380 246 430 244 466 268" stroke-width="15"/>
<!-- eyes: side-eyeing it -->
<path d="M146 366C170 338 230 338 256 366C232 392 172 394 146 366Z" fill="#fff" stroke-width="5"/><path d="M346 364C370 336 430 336 458 364C432 390 372 392 346 364Z" fill="#fff" stroke-width="5"/>
<circle cx="230" cy="366" r="17" fill="{K}" stroke="none"/><circle cx="432" cy="364" r="17" fill="{K}" stroke="none"/><circle cx="236" cy="360" r="5" fill="#fff" stroke="none"/><circle cx="438" cy="358" r="5" fill="#fff" stroke="none"/>
<path d="M142 364C168 330 234 330 260 364L256 350C232 326 170 326 146 348Z" fill="#d9d2dc" stroke-width="5"/><path d="M342 362C368 328 436 328 462 362L458 348C432 324 372 324 346 346Z" fill="#d9d2dc" stroke-width="5"/>
<path d="M152 400C180 420 224 420 248 402M164 418C186 430 212 430 232 420M352 400C380 418 424 418 450 398M368 418C390 428 416 428 436 416" stroke-width="4"/>
<!-- glasses -->
<g stroke-width="13"><rect x="122" y="312" width="152" height="122" rx="44" fill="#8fe9ff" fill-opacity=".20"/><rect x="328" y="310" width="152" height="122" rx="44" fill="#8fe9ff" fill-opacity=".20"/><path d="M274 358C290 342 312 342 328 356M122 352L92 344M480 350L508 342"/></g>
<path d="M148 400L196 326M170 412L226 326M356 398L402 324" stroke="#fff" stroke-width="9" opacity=".8"/>
<!-- nose, mouth -->
<path d="M306 372C314 420 332 466 336 494C336 520 306 524 290 516M268 502C256 512 262 526 276 522" stroke-width="7"/>
<path d="M210 520C196 548 194 574 202 598M404 514C420 544 422 570 412 596" stroke-width="4.5"/>
<path d="M232 594C262 578 284 584 302 590C322 582 350 574 384 556C378 566 382 574 390 576" stroke-width="9"/><path d="M262 622C286 634 322 630 344 616" stroke-width="5"/>
<!-- arm, watch, phone -->
<path d="M-170 1420C-160 1180 -110 1120 -60 1040L84 1096C60 1180 50 1230 60 1420Z" fill="#2b2d38"/>
<path d="M-48 1048L-14 960L104 1000L84 1094Z" fill="#f3efec"/>
<g transform="rotate(20 24 1034)"><rect x="-56" y="1008" width="158" height="44" fill="#ff7a1a"/><rect x="-22" y="982" width="92" height="98" rx="24" fill="{K}"/><text x="24" y="1045" text-anchor="middle" font-size="36" fill="#7dffb0" stroke="none">3:14</text></g>
<path d="M-30 960C-70 880 -60 780 -20 740L150 760V960C130 1000 20 1010 -30 960Z" fill="#f3efec"/>
<g transform="rotate(-7 70 780)"><rect x="-22" y="560" width="222" height="420" rx="44" fill="#ff8a3c"/><rect x="-4" y="578" width="186" height="132" rx="36" fill="#f27622" stroke-width="5"/>
<g fill="{K}" stroke="#ffd2ae" stroke-width="6"><circle cx="38" cy="616" r="21"/><circle cx="38" cy="672" r="21"/><circle cx="92" cy="644" r="21"/></g><circle cx="146" cy="612" r="10" fill="#fff" stroke="none"/></g>
<g>{finger(-62,768,150)}{finger(-68,822,166)}{finger(-62,876,160)}{finger(-46,930,138)}</g>
'''
html=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:TT;src:url({fp})}}body{{margin:0}}svg{{display:block}}text{{font-family:TT,"Liberation Sans";font-weight:900}}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
<linearGradient id="bg" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#3b0f7a"/><stop offset=".5" stop-color="#241a6e"/><stop offset="1" stop-color="#0c0b26"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffb84d" stop-opacity=".45"/><stop offset="1" stop-color="#ff9a3c" stop-opacity="0"/></radialGradient>
<filter id="b1"><feGaussianBlur stdDeviation="26"/></filter><filter id="b2"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="cut" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="9" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="o"/><feGaussianBlur in="d" stdDeviation="22"/><feOffset dy="10" result="s"/><feMerge><feMergeNode in="s"/><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="1080" height="1920" fill="url(#bg)"/>
<g fill="none"><path d="M-20 560L250 640V1500M1100 520L800 640V1500M250 640H800" stroke="#ff2fb0" stroke-width="26" filter="url(#b1)"/><path d="M-20 560L250 640V1500M1100 520L800 640V1500M250 640H800" stroke="#ff9be0" stroke-width="7" filter="url(#b2)"/></g>
<circle cx="898" cy="830" r="270" fill="url(#gl)"/>
<g filter="url(#cut)"><g transform="translate(212 478) scale(1.04)" stroke="{K}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round">{chud}</g></g>
<!-- the most recent one -->
<g transform="translate(898 830) rotate(6)"><path d="M0 -118C12 -36 36 -12 118 0C36 12 12 36 0 118C-12 36 -36 12 -118 0C-36 -12 -12 -36 0 -118Z" fill="#fff6d8" stroke="{K}" stroke-width="8" stroke-linejoin="round"/><circle cx="-17" cy="-6" r="6.5" fill="{K}"/><circle cx="17" cy="-6" r="6.5" fill="{K}"/><path d="M-10 9Q0 20 10 9" stroke="{K}" stroke-width="5.5" fill="none" stroke-linecap="round"/><ellipse cx="-31" cy="8" rx="8" ry="5" fill="#ff9aa8"/><ellipse cx="31" cy="8" rx="8" ry="5" fill="#ff9aa8"/></g>
<g text-anchor="middle" fill="#fff" stroke="{K}" stroke-width="20" stroke-linejoin="round" paint-order="stroke">
<text x="540" y="262" font-size="92" textLength="900" lengthAdjust="spacingAndGlyphs">i support all technology</text><text x="540" y="372" font-size="86" textLength="930" lengthAdjust="spacingAndGlyphs">except the most recent one</text>
<text x="908" y="678" font-size="48" fill="#ff4055" stroke-width="14">DEMONIC</text><g transform="translate(186 988) rotate(-7)"><text font-size="46" fill="#7dffb0" stroke-width="14">how god</text><text y="50" font-size="46" fill="#7dffb0" stroke-width="14">intended</text></g></g></svg>'''
open('chud.html','w').write(html);print(fp)
