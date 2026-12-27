import re,base64,io,numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
from scipy import ndimage as nd
SVG='/home/user/soichat-assets/ruamhansa/bg-live.svg'
s=open('bg-live.before-jar.svg').read()
plate=Image.open('plate_cur.png').convert('RGB')
box=(80,120,260,300)
empty=Image.open('empty.png').convert('RGB').resize((180,180),Image.LANCZOS)
# feathered mask: marble zone only
m=Image.new('L',(180,180),0); d=ImageDraw.Draw(m); d.rounded_rectangle((125-80,204-120,207-80,271-120),radius=7,fill=255)
m=m.filter(ImageFilter.GaussianBlur(1.6))
crop=plate.crop(box); crop.paste(empty,(0,0),m); plate2=plate.copy(); plate2.paste(crop,box[:2])
plate2.save('plate_jar.png')
# glass highlights over marbles (from empty jar)
L=np.asarray(empty.convert('L')).astype(float); hp=L-nd.gaussian_filter(L,5)
a=np.clip((hp-3)*9,0,110); a*=np.asarray(m)/255.
hl=np.zeros((180,180,4),np.uint8); hl[...,:3]=255; hl[...,3]=a.astype(np.uint8)
hlim=Image.fromarray(hl).crop((119-80,198-120,214-80,278-120))
# marble sprites
sheet=Image.open('marbles.png').convert('RGBA'); W=sheet.width//3
spr=[]
for r in range(3):
  for c in range(3):
    cell=sheet.crop((c*W,r*W,(c+1)*W,(r+1)*W)); cell=cell.crop(cell.split()[3].point(lambda v:255 if v>30 else 0).getbbox())
    cell=cell.resize((48,48),Image.LANCZOS)
    rgb=cell.convert('RGB'); rgb=ImageEnhance.Color(rgb).enhance(.78); rgb=ImageEnhance.Contrast(rgb).enhance(.82)
    arr=np.asarray(rgb).astype(float)*np.array([1.0,.95,.84])+np.array([10,6,0]); arr=np.clip(arr,0,255).astype(np.uint8)
    al=np.asarray(cell.split()[3]).astype(float)*.88
    out=Image.fromarray(np.dstack([arr,al.astype(np.uint8)])).filter(ImageFilter.GaussianBlur(.9))
    spr.append(out)
# names in sheet order: green lime amber / orange chart red / cobalt golden royal
pos={0:(142.5,219,10.5),1:(166,217.5,10.5),2:(194,229,10.5),3:(131,234,10),4:(154,238,10.8),5:(178,240,10.8),6:(135,251,10.2),7:(167.5,258,11),8:(192,257.5,11.4)}
order=[1,0,2,3,4,5,6,7,8]
def b64(img,fmt='WEBP',**kw):
    b=io.BytesIO(); img.save(b,fmt,**kw); return base64.b64encode(b.getvalue()).decode()
# motion: two nudges per 11s cycle, damped; (dx,dy,rot) peak per marble
D=11
mv={0:(9,3,60),1:(5,2,30),2:(1.5,.5,8),3:(2,0,12),4:(2.5,.6,14),5:(2,.4,11),6:(1.5,0,9),7:(2,0,10),8:(1.2,0,7)}
css=''; g=''
for i in order:
    x,y,r=pos[i]; dx,dy,rt=mv[i]; dl=[0,.10,.05,.16,.08,.12,.14,.03,.18][i]
    # keyframes: rest 0-12%, roll right to peak at 22%, damped back/forth, settle at 40%; reverse 62-90%
    k=(f"@keyframes m{i}{{0%,12%,48%,58%,96%,100%{{transform:translate(0,0) rotate(0deg)}}"
       f"22%{{transform:translate({dx}px,{-dy}px) rotate({rt}deg)}}28%{{transform:translate({dx*.8:.2f}px,{-dy*.3:.2f}px) rotate({rt*.8:.1f}deg)}}"
       f"33%{{transform:translate({dx*1.05:.2f}px,{-dy*.6:.2f}px) rotate({rt*1.05:.1f}deg)}}40%{{transform:translate({dx*.95:.2f}px,0) rotate({rt*.95:.1f}deg)}}"
       f"45%{{transform:translate({dx}px,0) rotate({rt}deg)}}"
       f"72%{{transform:translate({-dx*.15:.2f}px,{-dy*.5:.2f}px) rotate({-rt*.15:.1f}deg)}}79%{{transform:translate({dx*.1:.2f}px,0) rotate({rt*.1:.1f}deg)}}86%{{transform:translate({-dx*.04:.2f}px,0) rotate({-rt*.04:.1f}deg)}}}}")
    # hold displaced between 45% and 58%? make it hold
    k=k.replace("48%,58%,","").replace("45%{",f"45%,58%{{")
    css+=k
    g+=(f'<g style="transform-box:fill-box;transform-origin:center;animation:m{i} {D}s cubic-bezier(.45,0,.4,1) {dl:.2f}s infinite">'
        f'<image x="{x-r*1.22:.1f}" y="{y-r*1.22:.1f}" width="{2.44*r:.1f}" height="{2.44*r:.1f}" href="data:image/webp;base64,{b64(spr[i],quality=90)}"/></g>')
# contact shadow strip + highlights on top
g=(f'<ellipse cx="166" cy="268.5" rx="40" ry="3.2" fill="#3a2410" opacity=".28"/>'+g+
   f'<image x="119" y="198" width="{hlim.width}" height="{hlim.height}" href="data:image/png;base64,{b64(hlim,"PNG")}"/>')
# clip marbles to jar interior so nothing pokes out
clip='<clipPath id="jr"><rect x="124.5" y="196" width="83" height="76" rx="7"/></clipPath>'
g=f'<g clip-path="url(#jr)">{g}</g>'
# replace base image + inject
mm=re.search(r'(<image x="0" y="0" width="1024" height="1536" href="data:image/webp;base64,)([^"]+)(")',s)
oldlen=len(mm.group(2))
q=84
newb=b64(plate2,quality=q)
assert s[mm.end():mm.end()+2]=='/>'
s2=s[:mm.start()]+mm.group(1)+newb+mm.group(3)+'/>'+clip+g+s[mm.end()+2:]
s2=s2.replace('@media (prefers-reduced-motion',css+'@media (prefers-reduced-motion',1)
open(SVG,'w').write(s2); print('base b64',oldlen,'->',len(newb),'svg',len(s),'->',len(s2))
