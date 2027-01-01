"""Two cities on one map: a big island beside the city becomes a second city. Built by hand for one place at a time.
python3 twin.py -> writes the map into isles.pkl"""
import pickle,random,math,numpy as np
import daily
from daily import *
from shapely import affinity as AF2
def near(q,x,y):
    e=q.exterior;p=e.interpolate(e.project(Point(x,y)));return(p.x,p.y)
def stung(r):
    X=20;p0=prepare(r);hold={}
    def grab(r_,p,g,tilt):hold.update(p=p,g=g,tilt=tilt);return{}
    o=daily.export;daily.export=grab;daily.level(r,60);daily.export=o
    mv=lambda q:AF2.translate(q,X,0);p=hold['p'];g=hold['g']
    p=dict(p,home=mv(p['home']),D=mv(p['D']),tot=mv(p['tot']),safe=[mv(q) for q in p['safe']],T=p['T'][:4]+[p['T'][4]+X,p['T'][5]])
    west=max([q for q in p['safe'] if q.area<4000 and q.area>2000],key=lambda q:q.area);S=[q for q in p['safe'] if q is not west];home=p['home'];U=[dict(u,l=mv(u['l'])) for u in g['bridges']]
    far=min(S,key=lambda q:q.distance(Point(-14,70)));east=min(S,key=lambda q:q.distance(Point(118,100)));sw=min(S,key=lambda q:q.distance(Point(-16,180)));print('far',[round(x) for x in far.bounds],'sw',sw is far,'west',[round(x) for x in west.bounds])
    end=lambda u:Point(u['l'].coords[1]);mine=[u for u in U if west.distance(end(u))<1];assert len(mine)==1
    a=near(west,0,92);b=near(far,*a);more=[dict(k='bridge',l=LineString([a,b]))];print('new bridge',np.round(a),np.round(b))
    # boats: one from each side of the long island, one from the east side of the city. Each city has its own helicopter
    east_boat=next(f for f in g['ferries'] if f['l'].coords[1][0]>60);a1=near(west,4,150);b1=near(sw,a1[0]-16,a1[1]+12);a2=near(home,51,62);b2=near(far,-14,46)
    fer=[dict(l=LineString([a1,b1])),dict(l=mv(east_boat['l'])),dict(l=LineString([a2,b2]))]
    wet=p['tot'];[print('boat',np.round(f['l'].coords[0]),np.round(f['l'].coords[1]),'over land',round(f['l'].intersection(wet.buffer(-.5)).length,1)) for f in fer]
    ch=[dict(q=Point(77,113),n=Point(121,103)),dict(q=Point(14,164),n=Point(-17,194))];[print('heli lands on safe',any(q.buffer(-2).contains(c['n']) for q in S)) for c in ch]
    # the one train line goes on through the second city
    ST=[(i,mv(q),w) for i,q,w in g['ST']];n=max(i for i,_,_ in ST)+1;ST+=[(n,Point(20.5,146),None),(n+1,Point(12,112),None)];L=dict(g['lines'][0]);L['a']=(L['a'][0]+X,L['a'][1]);L['s']=list(L['s'])+[n,n+1]
    g2=dict(g,bridges=U,ferries=fer,choppers=ch,ST=ST,lines=[L],n=g['n'])
    m=daily.export(r,p,g2,hold['tilt'],dict(got=([(west,mine)],more),kinds=[('school',(10,100)),('church',(17,122))],parks=[(10,140)]));m['twin']=1;m['T']=p['T'];return m,p
if __name__=='__main__':
    F=dict(pickle.load(open('fourteen.pkl','rb')));m,p=stung(F['2026-12-31']);print(m['isles'],m['home'],len(m['map']['blocks']),[(e[4],[round(x) for x in e[5][0]],[round(x) for x in e[5][-1]]) for e in m['map']['edges'] if e[2]>2],m['map']['lines'][0]['s'],m['craft'])
    o=pickle.load(open('isles.pkl','rb'));o=[(k,m if k=='2026-12-31' else v) for k,v in o];pickle.dump(o,open('isles2.pkl','wb'));pickle.dump(p,open('twin_p.pkl','wb'))
    import sk,cv2;cv2.imwrite('/tmp/sk.png',sk.draw(m['map'],m['craft'],'two cities'))
