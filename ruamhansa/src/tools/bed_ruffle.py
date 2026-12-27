import numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
P=np.asarray(Image.open('../jar/plate_jar.png').convert('RGB')).astype(np.float32)
X0,Y0,W,H=0,1008,200,182
R=P[Y0:Y0+H,X0:X0+W].copy()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); gx=xx+X0; gy=yy+Y0
ya=1083-0.40*gx; yh=1173-0.39*gx
u=np.clip((gy-ya)/(yh-ya),0,1.25)
w=np.clip(u,0,1); w=w*w*(3-2*w); w=np.where(u>1,1,w)
r,g,b=R[...,0],R[...,1],R[...,2]; L=.3*r+.59*g+.11*b
br=b/np.maximum(r,1)
cloth=(br>0.405)&(L>100)&(gy<yh+6)&(gx<197)
cloth|=gy<ya+3   # quilt/attach zone counts as cloth (static anyway)
cloth=nd.binary_closing(cloth,iterations=2); cloth=nd.binary_fill_holes(cloth)
lab,n=nd.label(cloth); sz=nd.sum(cloth,lab,range(1,n+1)); cloth=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>400])
Image.fromarray((cloth*255).astype(np.uint8)).save('mask.png')
# soft alpha
a=nd.gaussian_filter(cloth.astype(np.float32),0.7)
# clean plate under cloth: normalized convolution from background pixels
bgm=(~nd.binary_dilation(cloth,iterations=1)).astype(np.float32)
fill=R.copy(); done=bgm>0
for sg in (3,6,12,24,48):
    num=np.dstack([nd.gaussian_filter(R[...,c]*bgm,sg) for c in range(3)]); den=nd.gaussian_filter(bgm,sg)[...,None]
    est=num/np.maximum(den,1e-4); m=(~done)&(den[...,0]>0.08)
    fill[m]=est[m]; done|=m
rng=np.random.default_rng(1); fill+=rng.normal(0,2.2,fill.shape)*(1-bgm[...,None])
plate=np.where(bgm[...,None]>0,R,fill)
N=30; frames=[]
for k in range(N):
    t=k/N; ph=2*np.pi*(t-gx/130)
    dx=w*(2.8*np.sin(ph)+0.9*np.sin(2*np.pi*(2*t-gx/62)+1.0))
    dy=w*(1.3*np.sin(ph+1.3)-0.4)
    mx=(xx-dx).astype(np.float32); my=(yy-dy).astype(np.float32)
    rgba=np.dstack([R,a[...,None]*255])
    wr=cv2.remap(rgba,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    al=wr[...,3:4]/255
    out=wr[...,:3]*al+plate*(1-al)
    frames.append(np.clip(out,0,255).astype(np.uint8))
base=R.astype(np.float32)
diff=np.zeros((H,W),bool)
for f in frames: diff|=np.abs(f.astype(np.float32)-base).max(-1)>3
diff=nd.binary_dilation(diff,iterations=3)
al=(nd.gaussian_filter(diff.astype(np.float32),1.2)*255).clip(0,255).astype(np.uint8)
Image.fromarray(al).save('alpha.png')
strip=np.concatenate([np.dstack([f,al]) for f in frames],axis=1)
Image.fromarray(strip,'RGBA').save('strip.webp',quality=76,alpha_quality=70,method=6)
import os; print('strip',strip.shape,os.path.getsize('strip.webp'))
for k in (0,8,15,23): Image.fromarray(frames[k]).resize((W*3,H*3),Image.LANCZOS).save(f'f{k}.png')
Image.fromarray(plate.astype(np.uint8)).save('cleanplate.png')
