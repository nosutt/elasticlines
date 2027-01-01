"""lays a hand-simplified map over the real coast: finds the turn, size and place that match best"""
import json,re,math,sys,cv2,numpy as np,subprocess
from scipy.optimize import minimize
from geo import World
import globe
def land(js):
    r=subprocess.run(['node','-e','const fs=require("fs");const M=new Function(fs.readFileSync(process.argv[1],"utf8")+";return MAP")();console.log(JSON.stringify(M.land.map(l=>({p:l.p,t:l.t}))))',js],capture_output=True,text=True);return json.loads(r.stdout)
def fit(W,js,la,lo,g0,view,box,name,dx=.03):
    L=land(js);S=4;x0,y0,x1,y1=box;w,h=int((x1-x0)*S),int((y1-y0)*S);m=np.zeros((h,w),np.uint8)
    for l in L:
        p=np.array(l['p'])
        for a,b,c in np.array(l['t']).reshape(-1,3):cv2.fillConvexPoly(m,np.round((p[[a,b,c]]-[x0,y0])*S*16).astype(np.int32),1,shift=4)
    N=3000;km=60;real=W.around(lo,la,km,N).astype(np.float32);real=cv2.GaussianBlur(real,(0,0),3);mb=cv2.GaussianBlur(m.astype(np.float32),(0,0),3);gx,gy=np.meshgrid(np.arange(w)/S+x0,np.arange(h)/S+y0)
    def warp(q):
        a,b,c,d,ox,oy=q;X,Y=gx-ox,gy-oy;return cv2.remap(real,((a*X+b*Y)*N/km+N/2).astype(np.float32),((c*X+d*Y)*N/km+N/2).astype(np.float32),cv2.INTER_LINEAR)
    cost=lambda q:float(((warp(q)-mb)**2).mean());best=None
    for an in(-10,0,15,29,40):
        t=math.radians(an);s=view;q=[s*math.cos(t),s*math.sin(t),-s*math.sin(t),s*math.cos(t),*g0]
        for st in((.01,6),(.003,2)):q=minimize(cost,q,method='Nelder-Mead',options=dict(maxiter=900,initial_simplex=np.array([q]+[[v+(st[0] if i<4 else st[1])*(i==j) for i,v in enumerate(q)] for j in range(6)]))).x
        c=cost(q);print(an,round(c,4))
        if best is None or c<best[0]:best=(c,q)
    q=best[1];a=warp(q)>.5;cv2.imwrite('/tmp/fit_'+name+'.png',np.dstack([m*200,a.astype(np.uint8)*200,m*0]));M=q[:4];v=200*math.sqrt(abs(M[0]*M[3]-M[1]*M[2]));print('match',round(float((a==(m>0)).mean()),3),'turn',round(math.degrees(math.atan2(M[1],M[0]))),'view km',round(v,1))
    return dict(lat=la,lon=lo,M=[round(float(x),6) for x in M],o=[round(float(x),3) for x in q[4:]],w=globe.zoom(W,la,lo,v,name),img='daily/'+name+'.webp')
if __name__=='__main__':
    W=World();o={}
    o['manhattan']=fit(W,'/home/claude/elasticlines/island/island-data.js',40.735,-73.99,(50,95),.075,(-15,42,115,190),'manhattan')
    o['nyc']=fit(W,'/home/claude/nyc2/out/nyc-data.js',40.70,-73.94,(55,110),.2,(-5,5,110,225),'nyc')
    json.dump(o,open('/home/claude/isl/city_globe.json','w'));print(o)
