import pickle,math,re,collections
import numpy as np,shapely
from shapely.geometry import *
from shapely.ops import unary_union,linemerge
F=97.436;OX,OY=968500.,258500.
rows,land,_,_=pickle.load(open('../nyc/stage1.pkl','rb'));_,meta,_,nj=pickle.load(open('../nyc/stage2.pkl','rb'))
t=math.radians(29);C,Sn=math.cos(t),math.sin(t)
def rot(p):p=np.asarray(p,float)[:,:2];return np.c_[p[:,0]*C+p[:,1]*Sn,-p[:,0]*Sn+p[:,1]*C]
px=lambda p:np.c_[(np.asarray(p,float)[:,0]-OX)/F,(OY-np.asarray(p,float)[:,1])/F]
y59=np.mean([rot(px(p))[:,1].mean() for p,ty,td,w,nm,bo in rows if isinstance(nm,str) and nm in('W 59 ST','E 59 ST') and bo=='1'])
parts=[shapely.transform(g,lambda a:rot(px(a))) for g in getattr(land,'geoms',[land])]
man=max((g for g in parts if g.distance(Point(*rot([[200,460]])[0]))==0),key=lambda g:g.area)
low=man.intersection(shapely.box(-1e4,y59-3,1e4,1e4));b=low.bounds;print('59th',y59,'bounds',b)
K=(155-42)/(b[3]-y59);X0=(b[0]+b[2])/2
T=lambda p:(rot(p)-[X0,y59])*K+[50,42]
G=lambda g:shapely.transform(g,lambda a:T(px(a)))
if __name__=='__main__':
    print('units per',K,'width',(b[2]-b[0])*K)
    man2=G(low) if 0 else shapely.transform(low,lambda a:(a-[X0,y59])*K+[50,42])
    print(man2.bounds)
    pickle.dump(dict(K=K,X0=X0,y59=y59),open('fit.pkl','wb'))
    import cv2;S=8
    im=np.full((210*S,160*S,3),(170,180,140),'u1');P=lambda c:np.round((np.asarray(c)[:,:2]+[30,0])*S).astype(int)
    for g in parts:
        h=shapely.transform(g,lambda a:(a-[X0,y59])*K+[50,42]);cv2.fillPoly(im,[P(h.exterior.coords)],(215,235,245))
    for g in getattr(G(nj),'geoms',[G(nj)]):cv2.fillPoly(im,[P(g.exterior.coords)],(190,215,235))
    names=collections.Counter()
    for p,ty,td,w,nm,bo in rows:
        if bo!='1' or ty not in(1,3) or not isinstance(nm,str):continue
        q=T(px(p));
        if q[:,1].min()<41 or q[:,1].max()>156:continue
        names[nm]+=LineString(q).length;cv2.polylines(im,[P(q)],False,(150,150,150),1)
    for r in meta['routes']+meta['rail']:
        q=T(np.array(r['P']));h=r['c'].lstrip('#');cv2.polylines(im,[P(q)],False,(int(h[4:],16),int(h[2:4],16),int(h[:2],16)),2,cv2.LINE_AA);cv2.putText(im,r['n'],tuple(P(q[len(q)//2:len(q)//2+1])[0]),0,.5,(0,0,0),1)
    cv2.rectangle(im,(30*S-13*S,0),(30*S+113*S,155*S),(0,0,255),2);cv2.imwrite('base.png',im);print([(a,round(b)) for a,b in names.most_common(75)])
