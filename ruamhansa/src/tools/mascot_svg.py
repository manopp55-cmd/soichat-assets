from PIL import Image
import base64,io
m=eval(open('meta.txt').read())
def b64(img,q=88):
    b=io.BytesIO(); img.save(b,'WEBP',quality=q,method=6,alpha_quality=92); return base64.b64encode(b.getvalue()).decode()
p1=Image.open('p1.png'); p2=Image.open('p2.png'); key=Image.open('key.png')
key=key.resize((62,round(key.height*62/key.width)),Image.LANCZOS)
W,H=230,300; bx,by=34,H-p1.height-6
x2=bx+round(m['c1']-m['c2'])
kx,ky=bx+p1.width-34,by+122
skin='#%02x%02x%02x'%tuple(int(v) for v in m['skin'])
eyes=''
for (x0,y0,x1,y1) in m['E']:
    cx=(x0+x1)/2+bx; cy=(y0+y1)/2+by; rx=(x1-x0)/2+2.5; ry=(y1-y0)/2+2.5
    eyes+=f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{skin}"/><path d="M{cx-rx+1.5:.1f},{cy:.1f} Q{cx:.1f},{cy+ry*.8:.1f} {cx+rx-1.5:.1f},{cy:.1f}" fill="none" stroke="#2a1608" stroke-width="2.6" stroke-linecap="round"/>'
D=9
css="""g,path,ellipse,image{transform-box:view-box}
@keyframes br{0%,100%{transform:scale(1,1)}50%{transform:scale(1.025,.975)}}
@keyframes ky{0%{transform:scale(1,1)}50%{transform:scale(1,-1)}100%{transform:scale(1,1)}}
@keyframes bl{0%,28%,31%,33%,36%,89%,92%,100%{opacity:0}29%,30%,34%,35%,90%,91%{opacity:1}}
@keyframes p1{0%,68%,84%,100%{opacity:1}69%,83%{opacity:0}}
@keyframes p2{0%,68%,84%,100%{opacity:0}69%,83%{opacity:1}}
@keyframes b1{0%,36%,54%,100%{opacity:0;transform:scale(.2)}40%{opacity:1;transform:scale(1.15)}43%,50%{opacity:1;transform:scale(1)}}
@keyframes b2{0%,70%,86%,100%{opacity:0;transform:scale(.2)}74%{opacity:1;transform:scale(1.15)}77%,83%{opacity:1;transform:scale(1)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.w{opacity:0}}"""
def bubble(anim,sym,col):
    return (f'<g style="transform-origin:52px 70px;animation:{anim} {D}s ease-out infinite;opacity:0">'
            f'<path d="M20,14 h52 a14,14 0 0 1 14,14 v14 a14,14 0 0 1 -14,14 h-18 l-6,12 l-4,-12 h-24 a14,14 0 0 1 -14,-14 v-14 a14,14 0 0 1 14,-14z" fill="#FFFDF6" stroke="#E8B676" stroke-width="3"/>'
            f'<text x="46" y="45" text-anchor="middle" font-family="sans-serif" font-weight="700" font-size="26" fill="{col}">{sym}</text></g>')
svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><style>{css}</style>'
 f'<ellipse cx="{bx+p1.width/2:.0f}" cy="{H-6}" rx="52" ry="7" fill="#5a2a08" opacity=".22"/>'
 f'<g style="transform-origin:{bx+p1.width/2:.0f}px {H-6}px;animation:br 1.8s ease-in-out infinite">'
 f'<g style="transform-origin:0 {ky+key.height/2:.1f}px;animation:ky 1.2s linear infinite"><image x="{kx}" y="{ky}" width="{key.width}" height="{key.height}" href="data:image/webp;base64,{b64(key)}"/></g>'
 f'<g style="animation:p1 {D}s step-end infinite"><image x="{bx}" y="{by}" width="{p1.width}" height="{p1.height}" href="data:image/webp;base64,{b64(p1)}"/>'
 f'<g style="opacity:0;animation:bl {D}s step-end infinite">{eyes}</g></g>'
 f'<g class="w" style="opacity:0;animation:p2 {D}s step-end infinite"><image x="{x2}" y="{by}" width="{p2.width}" height="{p2.height}" href="data:image/webp;base64,{b64(p2)}"/></g>'
 f'</g>'+bubble('b1','&#9834;','#E2483D')+bubble('b2','&#9829;','#F2668B')+'</svg>')
open('/home/user/soichat-assets/ruamhansa/mascot.svg','w').write(svg); print(len(svg),'key',kx,ky,key.size,'pose2 x',x2)
