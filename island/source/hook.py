"""Sandy Hook, New Jersey: the real land from the world coastline data, made a little fatter at the neck, with our own streets, trains and ferries."""
import sys,cv2;sys.path[:0]=['/home/claude/world','/home/claude/levels']
import os;os.chdir('/home/claude/levels')
import maps,shapely.affinity;from maps import *
from geo import World
src=open('maps.py').read()
LA,LO=40.435,-74.03;KM=70;N=4000
a=World().around(LO,LA,KM,N);r=KM/N
# a km on the map is S units. T turns it: the strip at the top, the bay on the right
S=15.4;T=math.radians(180+27);O=((740-500)*.017,(655-500)*.017);AT=(50,38)
def fwd(x,y):x-=O[0];y-=O[1];c,s=math.cos(T),math.sin(T);return(AT[0]+S*(x*c-y*s),AT[1]+S*(x*s+y*c))
C,H=cv2.findContours(a*255,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);P=[]
for k,c in enumerate(C):
    if H[0][k][3]<0 and len(c)>40:
        q=Polygon([fwd((x+.5-N/2)*r,(y+.5-N/2)*r) for x,y in c[:,0,:]]).buffer(0)
        if q.area>60:P.append(q)
fr=box(-70,-150,170,232);land=unary_union(P).intersection(fr)
big=maps.big
soft=lambda g,a:g.buffer(-a).buffer(2*a).buffer(-a)
# the hook is the piece under the city; the thin water by the neck is real, drawn wider so you can see it
L0=sorted(getattr(land,'geoms',[land]),key=lambda q:-q.area)
cutter=Polygon([(-70,-160),(61,-160),(55,0),(54.6,24),(57,34),(66,60),(78,100),(90,232),(-70,232)])
home=big(unary_union([q.intersection(cutter) for q in L0 if q.intersection(cutter).area>50]))
neck=home.intersection(box(-70,-160,170,66)).buffer(1.5);home=big(soft(unary_union([home,neck]),.9));home=maps.even(home,1.6)
# made wider than life, the way Mini Motorways would, so streets and crowds fit. The strip it hangs from runs on off the top
home=shapely.affinity.affine_transform(home,[1.42,0,0,1,50-50*1.42,0]);home=big(unary_union([home,Polygon([(44,22),(56,26),(58,4),(68,-40),(80,-130),(68,-130),(56,-40),(47,4)])]));home=maps.even(big(soft(home,1)),1.6)
main=big(soft(land.difference(cutter).buffer(1),1).difference(home.buffer(5.5)).intersection(box(0,-130,170,232)));main=maps.even(main,2.1)
# north at the top, the way every map is drawn
turn=lambda g:shapely.affinity.rotate(g,180,origin=(50,100));home,main=turn(home),turn(main)
city=big(home.intersection(box(-70,-30,170,160)))
def streets():
    rng=random.Random(8);o=[];c=city.centroid;a=.13;d=(-math.sin(a),math.cos(a));n=(d[1],-d[0])
    for k in range(-5,6):u=k*7.9+2.2+rng.uniform(-.4,.4);o.append(LineString([(c.x+n[0]*u+d[0]*v+.5*math.sin(v*.06+k),c.y+n[1]*u+d[1]*v) for v in np.arange(-90,91,3)]))
    for k in range(-12,13):v=k*7.3+rng.uniform(-.7,.7);o.append(LineString([(c.x+d[0]*v+n[0]*q,c.y+d[1]*v+n[1]*q) for q in(-50,50)]))
    return o
m=src[src.index('def make('):src.index('RED,BLU')]
def R(a,b):
    global m;assert m.count(a)==1,a;m=m.replace(a,b)
R("D=dict(land=[pl(isles[0][0],1),pl(west),pl(east)]","D=dict(land=[pl(HOME,1),pl(west),pl(east)]");R("an invented island","real land, our own streets");maps.HOME=home;m=m.replace(";assert (west if b[0]<50 else east).contains(Point(b)),n","");exec(m,maps.__dict__)
def mid(y):  # the middle of the hook at this height
    q=city.intersection(LineString([(-70,y),(170,y)]));q=max(getattr(q,'geoms',[q]),key=lambda g:g.length);return(round((q.bounds[0]+q.bounds[2])/2,2),y)
def build():
    Y=[128,110,92,72,51];ST={f'S{i}':mid(y) for i,y in enumerate(Y)}
    LN=[('Red',maps.RED,[('S4',0),('S3',0),('S2',0),('S1',0),('S0',0),(mid(134)[0]-9,138),(22,146),(0,150),(-40,152)])]
    sh=main.exterior;cr=[]
    for nm,y in(('Highlands Bridge',147),('Bay Bridge',116)):
        a=mid(y);B=sh.interpolate(sh.project(Point(a)));v=np.array([B.x,B.y])-np.array(a);v/=np.linalg.norm(v);cr.append((nm,3,a,(B.x+v[0]*5,B.y+v[1]*5)))
    far=Polygon([(-330,380),(-300,380),(-300,410),(-330,410)])
    maps.make('sandyhook',[(city,streets())],main,far,cr,[],ST,LN,[('hospital',mid(100)),('school',mid(120)),('church',mid(62)),('school',mid(82))],[mid(42),mid(136)],seed=6)
    return ST
if __name__=='__main__':
    import cairocffi as cairo
    K=6;sf=cairo.ImageSurface(cairo.FORMAT_RGB24,140*K,220*K);x=cairo.Context(sf);x.scale(K,K);x.translate(20,0);x.set_source_rgb(.6,.74,.8);x.paint()
    ST=build()
    for q in(home,main):
        x.new_path();[x.line_to(*p) for p in q.exterior.coords];x.set_source_rgb(.93,.87,.77);x.fill()
    M=json.loads(open('out/sandyhook.js').read().split('const MAP=')[1].rstrip().rstrip(';'))
    for b in M['blocks']:
        x.new_path();[x.line_to(*p) for p in b['p']];x.set_source_rgb(*{'':(.6,.78,.92),'park':(.7,.8,.62),'hospital':(.9,.5,.5),'school':(.95,.8,.4),'church':(.6,.5,.8)}[b['k']]);x.fill()
    for e in M['edges']:
        if e[2]>2:x.new_path();[x.line_to(*p) for p in e[5]];x.set_source_rgb(.6,.5,.3);x.set_line_width(2);x.stroke()
    for l in M['lines']:x.new_path();[x.line_to(*p) for p in l['p']];x.set_source_rgb(.8,.1,.2);x.set_line_width(.8);x.stroke()
    for p in M['st']:x.new_path();x.arc(p[0],p[1],1.3,0,7);x.set_source_rgb(0,0,0);x.fill()
    x.set_line_width(.15);x.set_source_rgb(.4,.4,.4);x.set_font_size(4)
    for g in range(-20,121,10):x.move_to(g,0);x.line_to(g,220);x.stroke();x.move_to(g,4);x.show_text(str(g))
    for g in range(0,221,10):x.move_to(-20,g);x.line_to(120,g);x.stroke();x.move_to(-20,g);x.show_text(str(g))
    sf.write_to_png('/tmp/hk.png')
