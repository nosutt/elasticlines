# turns the paper photos and the Procreate brush tips into the game's textures
import cv2,glob,numpy as np
R='/mnt/user-data/uploads/Square/';OUT='/home/claude/elasticlines/island/art/';rng=np.random.default_rng(7);S444=[cv2.IMWRITE_JPEG_QUALITY,86,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]
def norm(a,s=.33):return np.clip((a-a.mean())/a.std()*s,-1,1)
def seamless(g,n,m):
    c=g[:n+m,:n+m].copy();sh=(1,m)+(1,)*(g.ndim-2);r=np.linspace(0,1,m,dtype=np.float32).reshape(sh);c[:,:m]=c[:,:m]*r+c[:,n:n+m]*(1-r);c=c[:,:n];r=r.reshape((m,1)+(1,)*(g.ndim-2));c[:m]=c[:m]*r+c[n:n+m]*(1-r);return c[:n]
def noise(n,cell):
    z=np.pad(rng.normal(size=(n//cell,n//cell)),2,mode='wrap').astype(np.float32);k=cv2.resize(z,None,fx=cell,fy=cell,interpolation=cv2.INTER_CUBIC);p=2*cell;return k[p:p+n,p:p+n]
P={'cold':'10 Seamless Watercolor Paper Texture/2.jpg','grain':'10 Seamless Watercolor Paper Texture/Untitled_Artwork.jpg','rag':'10 Seamless Watercolor Paper Texture/6.jpg','soft':'10 Seamless Watercolor Paper Texture/8.jpg','laid':'10 Seamless Watercolor Paper Texture/5.jpg','smooth':'10 Seamless Watercolor Paper Texture/1.jpg','ripple':'Watercolor Paper/Watercolor_10.jpeg','weave':'Watercolor Paper/Watercolor_2.jpeg','fleck':'Sketchbook Paper/Sketchbook_3.jpeg','colourdeckle':'Deckled  Paper/Colorful Deckle.jpeg','warmdeckle':'Deckled  Paper/Green Deckle.JPG'}
def paper(k,f):
    a=cv2.imread(R+f).astype(np.float32);a=cv2.resize(a,(1500,1500),interpolation=cv2.INTER_AREA);low=cv2.resize(cv2.resize(a,(24,24),interpolation=cv2.INTER_AREA),(1500,1500),interpolation=cv2.INTER_CUBIC);a=seamless(a/np.maximum(low,1),1024,170)
    g=a.mean(2);sp=np.percentile(np.abs(g-1),84)                      # how strong the bumps are, leaving flecks out of it
    fl=np.clip((np.abs(a-1).max(2)-6*sp)/(6*sp),0,1)[...,None];lit=1+np.clip((g-1)/sp,-4,4)*.032;m=a.mean(2,keepdims=True);v=np.clip(m,.60,1.05);hue=v+(a-m)*2.6;c=lit[...,None]*(1-fl)+fl*np.clip(hue,.38,1.15)
    if k=='warmdeckle':c*=np.array([.985,.995,1.01],np.float32)
    cv2.imwrite(OUT+k+'.jpg',np.clip(c*200,0,255).astype(np.uint8),S444)
    b=cv2.GaussianBlur(np.pad(np.clip(g,1-4*sp,1+4*sp),30,mode='wrap'),(0,0),2.6)[30:-30,30:-30];dx=norm(norm(np.roll(b,-2,1)-np.roll(b,2,1))+.8*norm(noise(1024,16)),.36);dy=norm(norm(np.roll(b,-2,0)-np.roll(b,2,0))+.8*norm(noise(1024,16)),.36)
    cv2.imwrite(OUT+k+'-push.jpg',(np.dstack([dx*0,dy,dx])*127+128).astype(np.uint8),S444)
def tip(i,m):return cv2.imread(glob.glob(f'/tmp/bs/x/{i}*/Shape.png')[0],0).astype(np.float32)/m
def stamp(T,t,s,ang,x,y,o):
    n=len(T);c=t.shape[0]/2;m=cv2.getRotationMatrix2D((c,c),ang,s/t.shape[0]);m[:,2]+=s/2-c;a=cv2.warpAffine(t,m,(s,s),flags=cv2.INTER_AREA);T[np.ix_((y+np.arange(s))%n,(x+np.arange(s))%n)]+=a*o
def flat(T,k):
    p=3*k;return T-cv2.GaussianBlur(np.pad(T,p,mode='wrap'),(0,0),k)[p:-p,p:-p]
def brushes():
    n=1024;w=cv2.resize(tip('C3321CD4',207.),(1024,1024),interpolation=cv2.INTER_AREA);full=tip('0DB88BAD',70.);sm=cv2.resize(full,(1024,1024),interpolation=cv2.INTER_AREA)
    # 1 long strokes: the wash tip dragged sideways, close together, pressing harder and softer as it goes
    A=np.zeros((n,n),np.float32)
    for l in range(26):
        y,s,g=int(rng.integers(0,n)),int(rng.uniform(90,190)),rng.uniform(0,360);pr=np.interp(np.arange(0,n,7),np.linspace(0,n,9),np.append(q:=rng.uniform(.45,1,8),q[0]))
        for x,o in zip(range(0,n,7),pr):stamp(A,w,s,g+rng.normal()*2,x,y+int(rng.normal()*1.5),o)
    A=norm(flat(A,90))
    # 2 gritty and mottled: small dabs of the grainy tip over the wash tip, and the grain of the tip itself
    B=np.zeros((n,n),np.float32);C=B.copy()
    for i in range(900):stamp(B,w,int(rng.uniform(90,240)),rng.uniform(0,360),*rng.integers(0,n,2),rng.uniform(.3,1))
    for i in range(500):stamp(C,sm,int(rng.uniform(140,330)),rng.uniform(0,360),*rng.integers(0,n,2),rng.uniform(.3,1))
    e=full[800:1440,640:1400];e=cv2.resize(e,(1200,1200));e=seamless(e,1024,170);grit=norm(flat(e,14));B=norm(.75*norm(flat(B,110))+.55*norm(flat(C,90))+.75*grit,.36)
    # 3 broad washes for water: the same tip, large and faint
    D=np.zeros((n,n),np.float32)
    for i in range(420):stamp(D,w,int(rng.uniform(330,760)),rng.uniform(0,360),*rng.integers(0,n,2),rng.uniform(.4,1))
    D=norm(flat(D,150))
    cv2.imwrite(OUT+'brushes.jpg',(np.dstack([D,B,A])*127+128).astype(np.uint8),S444)
for k,f in P.items():paper(k,f)
brushes()
