# four of her brush marks as stamps: wet dab, grainy blot, tapered stroke, broad crusty stroke. red = how much paint, green = where it reaches
import cv2,glob,numpy as np
def shp(i,m):return cv2.imread(glob.glob(f'/tmp/bs/x/{i}*/Shape.png')[0],0).astype(np.float32)/m
def thumb(i):return cv2.imread(glob.glob(f'/tmp/bs/x/{i}*/QuickLook/Thumbnail.png')[0],-1)[...,3].astype(np.float32)/255
C=[]
for a in(shp('C3321CD4',207.),shp('0DB88BAD',70.),thumb('63DA30B9'),thumb('3E7EEE70')):
    ys,xs=np.nonzero(a>.06);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];a=cv2.resize(a,(464,464),interpolation=cv2.INTER_AREA);a=np.pad(a,24)
    m=cv2.GaussianBlur((a>.07).astype(np.float32),(0,0),1.3);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));v=a[m>.5];d=np.clip((a-np.percentile(v,3))/(np.percentile(v,97)-np.percentile(v,3)),0,1)
    r=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);d=np.clip(d*.62+.38*np.exp(-r/16)+.12*np.exp(-r/50),0,1);C.append(np.dstack([m*0,m,d*(m>.02)]))
cv2.imwrite('/home/claude/elasticlines/island/art/tips.jpg',(np.hstack(C)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
cv2.imwrite('/tmp/bs/tips.png',cv2.resize((np.hstack([c[...,2] for c in C])*255).astype(np.uint8),None,fx=.6,fy=.6))
