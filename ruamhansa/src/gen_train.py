import re
TE,DW,MV,EX,RS=2.6,2.6,1.3,2.6,0.8
START=8.2
NMAX=9
def pc(t,D): return f"{t/D*100:.2f}%"
out=[]
G='.imglist-container.imglist-container'
T=f'{G} .tile'
out.append("/* gallery: toy train, each photo rides in a wagon */")
out.append(f"{G}{{container-type:inline-size;--w:min(44cqw,200px);--g:16px;--lw:calc(var(--w) * 1.18);--d:calc(var(--w) * .25);--p:calc(var(--w) + var(--g));--E:calc(50cqw + var(--w) / 2 + var(--lw) + 30px);position:relative!important;display:flex!important;flex-wrap:nowrap!important;justify-content:flex-start!important;align-items:flex-end!important;gap:var(--g)!important;padding:58px 0 calc(var(--d) * .55 + 30px)!important;overflow-x:auto!important;overflow-y:hidden!important;scroll-snap-type:x mandatory!important;scrollbar-width:none;background:linear-gradient(180deg,transparent 60%,rgba(122,170,90,.28)) ,repeating-linear-gradient(90deg,rgba(95,199,154,.9) 0 14px,rgba(255,246,230,.9) 14px 28px) top/100% 12px no-repeat,var(--rh-paper)!important}}")
out.append(f"{G}::-webkit-scrollbar{{display:none}}")
out.append(f"{G}::before{{content:'\\1F682  ขบวนรถไฟของเล่น \\00B7 GALLERY';position:absolute;left:0;right:0;top:14px;margin:0!important}}")
# rails + sleepers, static
out.append(f"{G}::after{{content:'';position:sticky;flex:0 0 0;align-self:flex-end;display:none}}")
out.append(f"{G}{{background-image:linear-gradient(#8A5A34,#8A5A34),linear-gradient(#C9C2B8,#9C948A),repeating-linear-gradient(90deg,transparent 0 6px,#A8764A 6px 20px,transparent 20px 26px),linear-gradient(180deg,transparent 60%,rgba(122,170,90,.28)),repeating-linear-gradient(90deg,rgba(95,199,154,.9) 0 14px,rgba(255,246,230,.9) 14px 28px),var(--rh-paper-img,linear-gradient(#FFF8EC,#FFF8EC))!important;background-size:100% 3px,100% 4px,100% 12px,100% 100%,100% 12px,100% 100%!important;background-position:0 calc(100% - 30px),0 calc(100% - 38px),0 calc(100% - 26px),0 0,0 0,0 0!important;background-repeat:no-repeat!important;background-attachment:local,local,local,scroll,scroll,scroll!important}}")
out.append(f"{T}{{--c1:#F0574A;--c2:#B8322A;position:relative!important;box-sizing:border-box!important;flex:0 0 var(--w)!important;width:var(--w)!important;max-width:none!important;height:calc(var(--w) * .9)!important;aspect-ratio:auto!important;margin:0!important;padding:9px 9px 17px!important;overflow:visible!important;border:0!important;border-radius:14px 14px 8px 8px!important;scroll-snap-align:center;rotate:none;transform:none!important;transform-origin:50% 100%;background:radial-gradient(circle at 50% 50%,#FFE7A0 0 2.2px,#C8962E 2.6px 3.4px,transparent 3.8px) 6px calc(100% - 4px)/14px 9px repeat-x,linear-gradient(180deg,rgba(255,255,255,.35),transparent 30%,transparent 70%,rgba(0,0,0,.18)),linear-gradient(var(--c1),var(--c1))!important;box-shadow:inset 0 0 0 3px var(--c2),inset 0 -12px 0 var(--c2),0 3px 0 #6B3E1E,0 10px 14px rgba(70,35,10,.3)!important}}")
out.append(f"{T}:nth-child(4n+2){{--c1:#F7C531;--c2:#C9921A}}")
out.append(f"{T}:nth-child(4n+3){{--c1:#5AA9E6;--c2:#2E77B8}}")
out.append(f"{T}:nth-child(4n){{--c1:#6CC48F;--c2:#3C8E5E}}")
out.append(f"{T}:first-child{{margin-left:calc(50cqw - var(--w) / 2)!important}}")
out.append(f"{T}:last-child{{margin-right:calc(50cqw - var(--w) / 2)!important}}")
out.append(f"{T} :is(.img,soi-profile-image,.wrap,.image-wrapper){{position:static!important;width:100%!important;height:100%!important;overflow:visible!important;display:block}}")
out.append(f"{T} .img{{position:relative!important}}")
out.append(f"{T} img{{width:100%!important;height:100%!important;object-fit:cover!important;display:block;border-radius:8px!important;box-shadow:0 0 0 3px #FFF6E2,0 0 0 4px rgba(0,0,0,.12)}}")
# wheels
W='.imglist-container.imglist-container .tile .img'
out.append(f"{W}::before,{W}::after{{content:''!important;position:absolute!important;z-index:2;bottom:calc(-17px - var(--d) * .5);left:12%;width:var(--d);height:var(--d);border-radius:50%;pointer-events:none;background:radial-gradient(circle,#FFE08A 0 14%,#C8962E 16% 22%,transparent 24%),repeating-conic-gradient(from 0deg,#B8322A 0 9deg,transparent 9deg 45deg),radial-gradient(circle,#F0574A 0 60%,#B8322A 62% 74%,#7A1F18 76%);box-shadow:0 2px 3px rgba(0,0,0,.35)}}")
out.append(f"{W}::after{{left:auto;right:12%}}")
# coupler and locomotive
out.append(f"{T}::before{{content:''!important;position:absolute!important;z-index:0;left:calc(-1 * var(--g) - 4px);bottom:14px;width:calc(var(--g) + 8px);height:7px;margin:0!important;top:auto!important;border-radius:4px;pointer-events:none;background:linear-gradient(#6B4A2E,#3E2A18)!important;box-shadow:none!important}}")
out.append(f"{T}:first-child::before{{left:calc(-1 * var(--lw) - 8px);bottom:calc(-1 * var(--d) * .5 - 2px);width:var(--lw);height:calc(var(--lw) * .67);border-radius:0;background:url(\"@A/loco.webp\") center/contain no-repeat!important;filter:drop-shadow(0 6px 6px rgba(70,35,10,.3))}}")
# smoke on first tile
out.append(f"{T}:first-child soi-profile-image::before{{content:'';position:absolute;pointer-events:none;z-index:3;left:calc(-1 * var(--lw) - 17px + var(--lw) * .05);bottom:calc(var(--lw) * .62 - var(--d) * .5 + 2px);width:calc(var(--lw) * .34);height:calc(var(--lw) * .4);background:radial-gradient(circle at 30% 85%,rgba(255,255,255,.95) 0 10%,transparent 11%),radial-gradient(circle at 45% 55%,rgba(255,255,255,.85) 0 14%,transparent 15%),radial-gradient(circle at 65% 22%,rgba(255,255,255,.7) 0 17%,transparent 18%);opacity:.9}}")
# sheen + sparkles overlay on photo
out.append(f"{T}::after{{content:''!important;position:absolute!important;inset:9px 9px 17px!important;z-index:3;border-radius:8px;pointer-events:none;opacity:0;background:radial-gradient(circle at 12% 18%,#fff 0 2px,transparent 3px),radial-gradient(circle at 86% 26%,#FFF3B0 0 2.5px,transparent 3.5px),radial-gradient(circle at 78% 82%,#fff 0 2px,transparent 3px),radial-gradient(circle at 20% 76%,#FFE08A 0 2.5px,transparent 3.5px),linear-gradient(115deg,transparent 35%,rgba(255,255,255,.55) 48%,transparent 62%) -150% 0/250% 100% no-repeat!important}}")
# animated part
anim=[]
A='.imglist-container.imglist-container'
anim.append(f"{A}:has(.tile):not(:has(.tile:nth-child({NMAX+1}))){{overflow:hidden!important;scroll-snap-type:none!important}}")
for k in range(1,NMAX+1):
    anim.append(f"{A} .tile:nth-child({k}){{--k:{k-1}}}")
kfs=[]
for n in range(1,NMAX+1):
    D=TE+n*DW+(n-1)*MV+EX+RS
    E='var(--E)'
    X='var(--X)'
    pts=[(0,E,'ease-out',0)]; t=TE; ang=1440
    for k in range(1,n+1):
        v=f'calc({-(k-1)} * var(--p))' if k>1 else '0px'
        pts.append((t,v,'linear',ang)); t+=DW
        pts.append((t,v,'ease-in-out' if k<n else 'ease-in',ang))
        if k<n: t+=MV; ang+=540
    t+=EX; ang+=1440; pts.append((t,X,'linear',ang)); pts.append((D,X,'linear',ang))
    kf=f"@keyframes rhTr{n}{{"+"".join(f"{pc(tt,D)}{{translate:{v} 0;animation-timing-function:{e}}}" for tt,v,e,a in pts)+"}"
    kw=f"@keyframes rhWh{n}{{"+"".join(f"{pc(tt,D)}{{rotate:{-a}deg;animation-timing-function:{e}}}" for tt,v,e,a in pts)+"}"
    a=lambda s: pc(s,D)
    ka=f"@keyframes rhAr{n}{{0%{{scale:1}}{a(.35)}{{scale:1.12}}{a(.7)}{{scale:1.04}}{a(1.0)}{{scale:1.07}}{a(2.3)}{{scale:1.06}}{a(2.6)}{{scale:1}}100%{{scale:1}}}}"
    ks=f"@keyframes rhSp{n}{{0%{{opacity:0;background-position:12% 18%,86% 26%,78% 82%,20% 76%,-150% 0}}{a(.3)}{{opacity:1}}{a(1.6)}{{opacity:1;background-position:12% 18%,86% 26%,78% 82%,20% 76%,250% 0}}{a(2.4)}{{opacity:0}}100%{{opacity:0}}}}"
    kfs+= [kf,kw,ka,ks]
    sel=f"{A}:has(.tile:nth-child({n})):not(:has(.tile:nth-child({n+1})))"
    anim.append(f"{sel}{{--D:{D:.1f}s;--X:calc(-50cqw - var(--w) / 2 - {n-1} * var(--p) - 20px);--tr:rhTr{n};--wh:rhWh{n};--ar:rhAr{n};--sp:rhSp{n}}}")
dl=f"calc({START+TE}s + var(--k) * {DW+MV}s)"
anim.append(f"{A}:has(.tile):not(:has(.tile:nth-child({NMAX+1}))) .tile{{animation:var(--tr) var(--D) {START}s infinite both,var(--ar) var(--D) {dl} infinite both}}")
anim.append(f"{A}:has(.tile):not(:has(.tile:nth-child({NMAX+1}))) .tile .img::before,{A}:has(.tile):not(:has(.tile:nth-child({NMAX+1}))) .tile .img::after{{animation:var(--wh) var(--D) {START}s infinite both}}")
anim.append(f"{A}:has(.tile):not(:has(.tile:nth-child({NMAX+1}))) .tile::after{{animation:var(--sp) var(--D) {dl} infinite both}}")
anim.append(f"{A} .tile:first-child soi-profile-image::before{{animation:rhPuff 2.2s ease-out infinite}}")
anim.append(f"@media(hover:hover){{{A}:hover .tile,{A}:hover .tile::after,{A}:hover .tile .img::before,{A}:hover .tile .img::after{{animation-play-state:paused!important}}}}")
anim.append(f"{A}:has(.tile:active) .tile,{A}:has(.tile:active) .tile::after{{animation-play-state:paused!important}}")
kfs.append("@keyframes rhPuff{0%{translate:0 10px;scale:.6;opacity:0}25%{opacity:.95}100%{translate:-14px -26px;scale:1.25;opacity:0}}")
block="\n".join(out)+"\n@media(prefers-reduced-motion:no-preference){\n"+"\n".join(anim)+"\n}\n"+"\n".join(kfs)+"\n"
s=open('theme.src.css').read()
a=s.index("/* gallery: polaroids hanging on a string */"); b=s.index("@P .imglist-container .tile:active{transform:scale(.96)}")+len("@P .imglist-container .tile:active{transform:scale(.96)}")
s=s[:a]+block.replace('.imglist-container.imglist-container','@P .imglist-container.imglist-container').replace('{A}','')+s[b:]
for l in ["@P .imglist-container .tile{animation:rhSway 4s ease-in-out infinite}\n","@P .imglist-container .tile:nth-child(2n){animation-delay:-2s}\n","@P .imglist-container .tile::after{animation:rhShine 6s ease-in-out infinite}\n"]:
    assert l in s; s=s.replace(l,'')
open('theme.src.css','w').write(s); print(len(block))
