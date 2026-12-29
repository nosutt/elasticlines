# second pass: the game's own scale and colours
import stage2 as stage,sys,math,json,random,numpy as np,cv2
from shapely.geometry import Polygon,LineString
from shapely.affinity import rotate
from shapely.ops import unary_union
from stage2 import W,tri,smooth,sheet
U=stage.U
LAND=[[-3,34],[11.7,34.8],[15.6,36.0],[17.8,31.4],[19.6,31.7],[21.6,29.2],[22.7,30.2],[19.6,38.1],[22.6,39.4],[24.9,34.0],[30,35.4],[26.1,49.5],[37.6,59.4],[52.1,57.4],[53.4,52],[55.2,52],[55.1,55.6],[58.1,55.6],[59.8,48.2],[67.3,51.2],[68.3,49.2],[63.0,46.4],[64.4,43.5],[70.7,46.3],[71.6,44.4],[67.3,41.7],[68.2,40.7],[74.4,43.2],[75.3,41.4],[71.4,39.3],[77.4,35.5],[82.8,38.1],[83.8,36.4],[80.2,34.0],[81.8,31.2],[87.3,32.8],[88.7,31.4],[86.7,29.4],[98.8,0],[109,-25],[7,-25],[13.5,0],[10.1,12],[12.9,14.1],[9.2,26.7],[13.8,27.5]][1:]
HUB=(45,49)
LN=[('Yellow','#E3AC17',[(16,-25),(17,0),(18,14),(27,26),(36,36),HUB]),('Green','#0E8A4B',[(41,-25),(41,0),(42,18),(44,34),HUB]),('Red','#C81E35',[(66,-25),(65,0),(60,16),(51,32),HUB]),('Blue','#1C52A8',[(135,10),(104,14),(86,20),(70,28),(56,38),HUB])]
def world():
    M=stage.build([(-40,-25),(-41,112)],[(-90,0,-70,20)],[(n,c,P,[P[-1]]) for n,c,P in LN],[])
    for l in M['lines']:l['s']=[[l['s'][0][0],0]]
    M['st']=M['st'][:1];land=Polygon([W(*p) for p in LAND]).buffer(0);M['land'][0]=tri(land)
    line=unary_union([LineString([W(*p) for p in smooth([list(p) for p in P],8)]).buffer(2.9*U) for _,_,P in LN]);tip=Polygon([W(*p) for p in((20,40),(66,40),(66,62),(20,62))])
    B=[];inn=land.buffer(-2.2*U).difference(line).difference(tip)
    for i in range(-2,9):
        for j in range(-1,6):
            x=4+i*12.2;y=-2+j*10.6;q=rotate(Polygon([W(x,y),W(x+8.8,y),W(x+8.8,y+7.2),W(x,y+7.2)]),10,origin=tuple(W(50,20))).intersection(inn)
            for g in getattr(q,'geoms',[q]):
                if g.is_empty or g.geom_type!='Polygon':continue
                g=g.buffer(-.8*U).buffer(.8*U)
                if g.geom_type!='Polygon' or g.is_empty or g.area<17*U*U:continue
                g=g.simplify(.02);c=g.centroid;B.append(dict(tri(g),k='park' if (i,j) in PARK else '',a=round(g.area,2),c=[round(c.x,2),round(c.y,2)],e=[0]))
    M['blocks']=B+M['blocks'];return M
PARK={(2,2),(4,3),(1,1)}
js=stage.JS
def R(a,b):
    global js;assert js.count(a)==1,(js.count(a),a[:60]);js=js.replace(a,b)
R("G.draw();return[","const IK={o:{ink:[.93,.52,.12]},p:{ink:[.80,.27,.57]},w:null};G.craft.forEach((v,i)=>{const q=C.craft[i];v.v=0;v.riders=[...q.c].map(c=>IK[c]?{grp:IK[c]}:{})});C.dots.forEach((d,i)=>{if(d[2])G.people[i].grp=IK[d[2]]});G.homes.forEach(b=>{b.line=b.y0+(b.y1-b.y0)*C.full});G.lines.forEach(l=>l.X=[]);G.trains.forEach(t=>{t.lost=0;t.dark=null});G.draw();return[")
R('G.left=C.left;','for(let L=290;L>0;L-=.25){G.left=L;G.step(1/2400);if((G.front-55)/.84>=C.sea)break}')
stage.JS=js
DOTS=[(31.5,46.5),(36,50),(33,40.5),(56,48.6),(59.5,43.6),(37,55.4,'o'),(43,56,'o'),(49,55,'o')]
CR=dict(A=(49,60),B=(49,130))
BASE=dict(css=250,left=117,sea=15,full=.86,rot=.35,routes=0,r=1.25,trains=[(0,(29,29),1),(1,(43.5,30),1),(2,(57,24),1),(3,(68,29),1)],seats=stage.SEATS,dots=DOTS,dead=[(29,14),(52,12.5),(75,14.5)],craft=[])
if __name__=='__main__':
    M=world();heli=dict(kind='heli',at=(84,52),a=-.45,big=1.75,n=3,c='pwp',**CR)
    boat=dict(kind='boat',at=(46,79),a=-math.pi/2,big=2.6,n=8,c='owopoowo',**CR)
    a=stage.shoot(M,dict(BASE,craft=[heli,boat]));cv2.imwrite('game/q1.png',a);sheet([a],'game/qs.png',1000)
