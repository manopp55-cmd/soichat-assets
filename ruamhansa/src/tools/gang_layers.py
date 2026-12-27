from PIL import Image
import numpy as np, cv2, json
im=Image.open('/home/user/soichat-assets/ruamhansa/gang.webp').convert('RGBA'); a=np.array(im); A=a[...,3]
L=np.load('labels2.npy')
names={1:'cowboy',2:'robot',3:'cowgirl',4:'horse',5:'dino'}; order=[4,1,3,2,5]
masks={i:(L==i) for i in names}; info={}
for pos,i in enumerate(order):
    m=masks[i].astype(np.uint8); lay=a.copy(); lay[...,3]=np.where(m>0,A,0)
    front=np.zeros_like(m)
    for j in order[pos+1:]: front|=masks[j].astype(np.uint8)
    band=(cv2.dilate(m,np.ones((3,3),np.uint8),iterations=16)>0)&(front>0)&(A>8)&(m==0)
    if band.sum():
        rgb=cv2.cvtColor(np.ascontiguousarray(lay[...,:3]),cv2.COLOR_RGB2BGR)
        fill=cv2.cvtColor(cv2.inpaint(rgb,(m==0).astype(np.uint8)*255,7,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB)
        lay[band,:3]=fill[band]; lay[band,3]=A[band]
    ys,xs=np.where(lay[...,3]>8); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    Image.fromarray(lay[y0:y1,x0:x1]).save(f'L_{names[i]}.png')
    info[names[i]]=dict(x=int(x0),y=int(y0),w=int(x1-x0),h=int(y1-y0))
json.dump(info,open('layers.json','w')); print(info)
ns=['cowboy','robot','cowgirl','horse','dino']; ims=[Image.open(f'L_{n}.png') for n in ns]
c=Image.new('RGBA',(sum(i.width for i in ims)+50,522),(255,0,255,255)); x=0
for i in ims: c.alpha_composite(i,(x,522-i.height)); x+=i.width+10
c.convert('RGB').save('layers_sheet.png')
