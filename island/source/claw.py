# the crab's claw in three pieces, right hand: palm, hooked finger, small finger. Added as a second row under the brush stamps.
import cv2,numpy as np
T='/home/claude/elasticlines/island/art/tips.jpg';base=cv2.imread(T)[:512]
S=512
def spline(P,n=26):
    # P: (x,y[,1]) - 1 marks a sharp corner
    out=[];N=len(P)
    for i in range(N):
        p0,p1,p2,p3=[np.array(P[(i+k)%N][:2],float) for k in(-1,0,1,2)]
        if len(P[i])>2:p0=2*p1-p2
        if len(P[(i+1)%N])>2:p3=2*p2-p1
        for t in np.linspace(0,1,n,endpoint=False):out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return np.array(out),n
def cell(P,c,h,teeth=None,depth=.07,cnt=7):
    Q,n=spline(P)
    if teeth:   # saw teeth along the inner edge, bigger near the hinge
        a,b=teeth[0]*n,teeth[1]*n;seg=Q[a:b];d=np.gradient(seg,axis=0);nr=np.stack([d[:,1],-d[:,0]],1);nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-9
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(seg,axis=0),axis=1))];f=L/L[-1];s=(f*cnt)%1;saw=np.where(s<.62,s/.62,(1-s)/.38);w=np.minimum(1,np.minimum(f*9,(1-f)*4));k=teeth[2]
        cen=Q.mean(0);Q[a:b]=seg+k*nr*(depth*(saw-.35)*w)[:,None]
    big=4;m=np.zeros((S*big//2,S*big//2),np.uint8);R=S*big//2;u=((Q-np.array(c))/h*.5*.94+.5)*R;cv2.fillPoly(m,[u.astype(np.int32)],255,cv2.LINE_AA)
    m=cv2.resize(m,(S,S),interpolation=cv2.INTER_AREA).astype(np.float32)/255;r=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)
    p=np.clip(.16+.60*np.exp(-r/13)+.34*np.exp(-r/46),0,1)
    return m,p,r
yy,xx=np.mgrid[0:S,0:S]/S*2-1
PALM=[(-.24,.10,1),(.30,.04,1),(.56,-.40),(.50,-.92),(.17,-1.30,1),(-.18,-1.04),(-.56,-.66,1),(-.44,-.24)]
HOOK=[(.22,-1.16,1),(.27,-1.66),(-.04,-2.16),(-.58,-2.36),(-1.10,-2.14),(-1.42,-1.46,1),(-1.10,-1.68),(-.80,-1.76),(-.52,-1.64),(-.36,-1.34),(-.26,-.96,1)]
SMALL=[(-.20,-1.04,1),(-.46,-1.00),(-.78,-1.05),(-1.02,-1.22),(-1.17,-1.56,1),(-1.27,-1.16),(-1.12,-.80),(-.84,-.60),(-.48,-.56,1)]
C=[cell(PALM,(0,-.60),.80),cell(HOOK,(-.56,-1.66),.92,(5,10,1),.095,8),cell(SMALL,(-.73,-1.06),.68,(0,4,1),.085,6)]
row=[]
for k,(m,p,r) in enumerate(C):
    # thick and wet at the points and joints, washed pale through the belly
    if k==0:p=np.clip(p+.22*np.clip(yy-.35,0,1)+.18*np.clip(xx,0,1)-.10*np.exp(-((xx+.05)**2+(yy+.0)**2)/.12),0,1)
    if k==1:p=np.clip(p+.55*np.exp(-((xx+.92)**2+(yy-.15)**2)/.10)+.25*np.exp(-((xx-.7)**2+(yy-.6)**2)/.10),0,1)
    if k==2:p=np.clip(p+.55*np.exp(-((xx+.65)**2+(yy+.75)**2)/.12)+.2*np.exp(-((xx-.7)**2+(yy-.4)**2)/.14),0,1)
    row.append(np.dstack([m*0,m,p*(m>.02)]))
row.append(row[0]*0)
row=(np.hstack(row)*255).astype(np.uint8);out=np.vstack([base,row]);cv2.imwrite(T,out,[cv2.IMWRITE_JPEG_QUALITY,92,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]);print(out.shape)
cv2.imwrite('/tmp/cal/claw.png',cv2.resize(row[:,:,2],None,fx=.7,fy=.7))
