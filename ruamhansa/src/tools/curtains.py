import re,base64,io,numpy as np
from PIL import Image
from scipy import ndimage as nd
SVG='/home/user/soichat-assets/ruamhansa/bg-live.svg'
s=open('bg-live.before-cur.svg').read()
P=np.asarray(Image.open('../jar/plate_jar.png').convert('RGB')).astype(np.float32)
H,W=P.shape[:2]
def b64(img,**kw):
    b=io.BytesIO(); img.save(b,'WEBP',**kw); return base64.b64encode(b.getvalue()).decode()
fillall=np.zeros((H,W),bool); layers=''; css=''
cfg={'L':dict(tie=470,rodx=300,tiex=275,d1=6.4,d2=4.3,dl1=0,dl2=-1.1,a1=.6,a2=2.2),
     'R':dict(tie=486,rodx=675,tiex=700,d1=7.1,d2=4.9,dl1=-2.3,dl2=-3.0,a1=.55,a2=2.0)}
for k,c in cfg.items():
    m=np.load(f'{k}c.npy'); m=nd.binary_fill_holes(m)
    lab,n=nd.label(m); sz=nd.sum(m,lab,range(1,n+1)); m=lab==(np.argmax(sz)+1)
    md=nd.binary_dilation(m,iterations=1)
    al=nd.gaussian_filter(md.astype(np.float32),0.8)
    fillall|=nd.binary_dilation(m,iterations=5)
    ys,xs=np.nonzero(md); top=ys.min()
    parts=''
    for part,(y0,y1) in (('u',(top-3,c['tie'])),('l',(c['tie'],ys.max()+3))):
        sub=np.zeros((H,W),np.float32); sub[y0:y1]=al[y0:y1]
        yy,xx=np.nonzero(sub>0.01); bx0,bx1,by0,by1=xx.min()-1,xx.max()+2,yy.min(),yy.max()+1
        rgba=np.dstack([P[by0:by1,bx0:bx1],sub[by0:by1,bx0:bx1,None]*255]).clip(0,255).astype(np.uint8)
        img=f'<image x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" href="data:image/webp;base64,{b64(Image.fromarray(rgba,"RGBA"),quality=84,alpha_quality=90,method=6)}"/>'
        if part=='u': parts+=img
        else: parts+=(f'<g style="transform-origin:{c["tiex"]}px {c["tie"]}px;animation:c{k}2 {c["d2"]}s ease-in-out {c["dl2"]}s infinite alternate">{img}</g>')
    layers+=f'<g style="transform-origin:{c["rodx"]}px {top}px;animation:c{k}1 {c["d1"]}s ease-in-out {c["dl1"]}s infinite alternate">{parts}</g>'
    a1,a2=c['a1'],c['a2']
    css+=(f'@keyframes c{k}1{{0%{{transform:skewX({-a1}deg)}}100%{{transform:skewX({a1}deg)}}}}'
          f'@keyframes c{k}2{{0%{{transform:skewX({-a2}deg) scale(1,1)}}50%{{transform:skewX(0deg) scale(1.018,.997)}}100%{{transform:skewX({a2}deg) scale(1.006,1)}}}}')
# clean plate under curtains
bgm=(~fillall).astype(np.float32); R=P.copy(); done=bgm>0
for sg in (3,6,12,24,48,96):
    num=np.dstack([nd.gaussian_filter(P[...,ch]*bgm,sg) for ch in range(3)]); den=nd.gaussian_filter(bgm,sg)[...,None]
    est=num/np.maximum(den,1e-4); mm=(~done)&(den[...,0]>0.05); R[mm]=est[mm]; done|=mm
R+=np.random.default_rng(3).normal(0,2.0,R.shape)*(1-bgm[...,None])
plate=Image.fromarray(R.clip(0,255).astype(np.uint8)); plate.save('plate_cur2.png')
mm=re.search(r'(<image x="0" y="0" width="1024" height="1536" href="data:image/webp;base64,)([^"]+)(")',s)
s2=s[:mm.start()]+mm.group(1)+b64(plate,quality=84)+mm.group(3)+s[mm.end():]
k='<svg x="0" y="1008"'; assert s2.count(k)==1
s2=s2.replace(k,layers+k,1)
s2=s2.replace('@media (prefers-reduced-motion',css+'@media (prefers-reduced-motion',1)
open(SVG,'w').write(s2); print('svg',len(s),'->',len(s2))
