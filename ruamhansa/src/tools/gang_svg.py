import json,base64,io
from PIL import Image
info=json.load(open('layers.json'))
def b64(n,q=86):
    b=io.BytesIO(); Image.open(f'L_{n}.png').save(b,'WEBP',quality=q,method=6,alpha_quality=90); return base64.b64encode(b.getvalue()).decode(),len(b.getvalue())
# name: pivot, anim, dur, delay
C={'horse':((606,498),'rk',3.0,-.4),'cowboy':((88,516),'cb',2.4,0),'cowgirl':((452,512),'cg',2.8,-1.1),'robot':((268,516),'rb',1.8,-.6),'dino':((796,506),'dn',2.1,-1.5)}
order=['horse','cowboy','cowgirl','robot','dino']
css="""g,path,ellipse{transform-box:view-box}
@keyframes rk{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@keyframes cb{0%,100%{transform:rotate(0) translateY(0)}15%{transform:rotate(-1.6deg) translateY(0)}30%{transform:rotate(-1deg) translateY(-6px)}45%{transform:rotate(0) translateY(0) scale(1.015,.98)}65%{transform:rotate(1.4deg) translateY(0)}80%{transform:rotate(1deg) translateY(-4px)}}
@keyframes cg{0%,100%{transform:rotate(0) translateY(0)}20%{transform:rotate(1.8deg) translateY(-4px)}40%{transform:rotate(0) translateY(0) scale(1.02,.975)}60%{transform:rotate(-1.8deg) translateY(-6px)}80%{transform:rotate(0) translateY(0) scale(1.01,.99)}}
@keyframes rb{0%,100%{transform:translateY(0) scale(1,1)}25%{transform:translateY(0) scale(1.025,.97) rotate(-1deg)}50%{transform:translateY(-6px) scale(.985,1.02) rotate(0)}75%{transform:translateY(0) scale(1.02,.975) rotate(1deg)}}
@keyframes dn{0%,100%{transform:translateY(0) scale(1,1)}30%{transform:translateY(0) scale(1.07,.92)}50%{transform:translateY(-16px) scale(.95,1.06) rotate(-3deg)}68%{transform:translateY(0) scale(1.05,.95)}84%{transform:translateY(-4px) rotate(2deg)}}
@keyframes sh{0%,100%{transform:scale(1)}50%{transform:scale(.82);opacity:.5}}
@keyframes tw{0%,100%{opacity:0;transform:scale(.3) rotate(0)}50%{opacity:1;transform:scale(1) rotate(45deg)}}
@keyframes ht{0%{opacity:0;transform:translateY(0) scale(.5)}20%{opacity:1}100%{opacity:0;transform:translateY(-60px) scale(1.1)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}"""
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 522" width="900" height="522"><style>'+css+'</style>']
out.append('<defs><radialGradient id="sg"><stop offset="0" stop-color="#5a2a08" stop-opacity=".35"/><stop offset="1" stop-color="#5a2a08" stop-opacity="0"/></radialGradient><path id="st" d="M0,-10 C1.5,-2 2,-1.5 10,0 C2,1.5 1.5,2 0,10 C-1.5,2 -2,1.5 -10,0 C-2,-1.5 -1.5,-2 0,-10Z"/><path id="hr" d="M0,4 C-8,-2 -7,-9 -2.5,-9 C-1,-9 0,-7.5 0,-6.5 C0,-7.5 1,-9 2.5,-9 C7,-9 8,-2 0,4Z"/></defs>')
tot=0
for n in order:
    (px,py),k,d,dl=C[n]; i=info[n]; w=max(70,i['w']*0.55)
    out.append(f'<ellipse cx="{px}" cy="{py+3}" rx="{w/2:.0f}" ry="7" fill="url(#sg)" style="transform-origin:{px}px {py+3}px;animation:sh {d}s ease-in-out {dl}s infinite"/>')
for n in order:
    (px,py),k,d,dl=C[n]; i=info[n]; s,sz=b64(n); tot+=sz
    ease='ease-in-out'
    out.append(f'<g style="transform-origin:{px}px {py}px;animation:{k} {d}s {ease} {dl}s infinite"><image x="{i["x"]}" y="{i["y"]}" width="{i["w"]}" height="{i["h"]}" href="data:image/webp;base64,{s}"/></g>')
# sparkles: (x,y,size,color,dur,delay)
S=[(30,60,1.1,'#FFE27A',2.4,0),(205,150,.8,'#fff',2.4,-1.2),(330,120,1,'#FFE27A',1.8,-.3),(150,300,.7,'#fff',1.8,-.9),
   (565,95,1.1,'#FFD1E8',2.8,-.5),(350,260,.7,'#fff',2.8,-1.9),(745,150,1,'#FFE27A',3,-1),(520,250,.8,'#fff',3,-2.2),(880,250,.9,'#fff',2.1,-.4)]
for x,y,s,c,d,dl in S:
    out.append(f'<g transform="translate({x} {y}) scale({s})"><use href="#st" fill="{c}" style="transform-box:fill-box;transform-origin:center;animation:tw {d}s ease-in-out {dl}s infinite"/></g>')
for x,dl,c in [(760,0,'#FF7FA8'),(800,-.8,'#FF9EC0'),(835,-1.5,'#FF6F9A')]:
    out.append(f'<g transform="translate({x} 265)"><use href="#hr" fill="{c}" style="transform-box:fill-box;transform-origin:center;opacity:0;animation:ht 2.4s ease-out {dl}s infinite"/></g>')
out.append('</svg>')
s=''.join(out); open('/home/user/soichat-assets/ruamhansa/gang-live.svg','w').write(s); print('layers',tot,'svg',len(s))
