"""Writes the daily maps. python3 emit.py pool.pkl FIRSTDATE COUNT [offset]"""
import sys,pickle,json,os,datetime
O='/home/claude/elasticlines/island/daily/';os.makedirs(O,exist_ok=True)
SKIP={'Ukraine','Russia','Israel','Palestinian Territory','Lebanon','Yemen','Syria','Sudan','Myanmar','Saudi Arabia','Bangladesh'}
WHAT={'barrier island':'the island','coast island':'the island','island in a river or sound':'the island','peninsula':'the peninsula','spit':'the spit','isthmus or strip':'the strip','fjord land':'the headland'}
ORDER=['flood','fire','kraken','waves','nuke','meteors','flood','ufos','virus','waves','fire','kraken','flood','meteors']
def deal(P,n):
    """his rule: the sea never comes over the land side, so a place joined to the land gets no flood and no waves. They go to islands"""
    O=[ORDER[i%len(ORDER)] for i in range(n)];WET=('flood','waves')
    for i in range(n):
        if P[i]['join'] and O[i] in WET:
            j=next((j for j in sorted(range(n),key=lambda j:abs(j-i)) if not P[j]['join'] and O[j] not in WET),None)
            if j is None:O[i]=['fire','ufos','meteors','nuke'][i%4]
            else:O[i],O[j]=O[j],O[i]
    return O
def entry(m,d,tune=(2,225,8,1)):
    trains,fl,cap,sp=tune
    nm,st,c,km=m['near'];far=km>60;where=(f'on the coast of {st}' if far else f'near {nm}, {st}') if st!=c else (f'on the coast of {c}' if far else f'near {nm}, {c}');short=(st if far else f'{nm}, {st}');short=short if len(short)<=26 else (c if far else nm)
    a,b,x,y=m['home'];I=m.get('isles') or [];va=min([a]+[q[0] for q in I]);vb=min([b]+[q[1] for q in I]);vx=max([x]+[q[2] for q in I]);vy=max([y]+[q[3] for q in I]);S=round(b+y,1);up=m['south'];side='south' if up else 'north';w=WHAT[m['kind']]
    if m.get('twin'):w='the peninsula and the island'
    L=dict(name='Daily',title=([st,c] if st!=c else [c]) if far else [nm,st],short=short,place=f'{w} {where}',data='',sea=f'The sea is coming from the {side}.',over=f'The water is over the {side} end.',leave='Everyone has to leave now.',go='Get everyone across the water.',drop=['across the water']*3+[0],flood=fl,real=1,f=[round(b-3,1),round((y-b)*.99*sp,1)],people=900,each=60,trains=trains,cap=cap,view=[round((va+vx)/2,1),round((vb+vy)/2+8,1),round(1.15*min(1,136/(vy-vb),94/(vx-va)),3)],craft=m['craft'],
      help=f"<p>A real place: {w} {where}. The land and water are real. The streets, trains, bridges and ferries are ours.</p><p><b>Ways out.</b> Three ferries, two helicopters, one train line and two bridges.{' The long island is a second city, and the train runs through both.' if m.get('twin') else ' The small island is part of the city.' if len(I)==1 else ''}</p><p><b>Daily puzzle.</b> Everyone gets this same map and disaster today. Play as often as you like. Your best score counts.</p>")
    if up:L['south']=S
    return 'window.DAILY='+json.dumps(dict(d=d,lat=m['lat'],lon=m['lon'],level=L),ensure_ascii=False,separators=(',',':'))+';\nconst MAP='+json.dumps(m['map'],separators=(',',':'))+';\n'
if __name__=='__main__':
    P=[m for m in pickle.load(open(sys.argv[1],'rb')) if m['near'][2] not in SKIP];d0=datetime.date.fromisoformat(sys.argv[2]);n=min(int(sys.argv[3]),len(P));J=json.load(open('tune.json')) if os.path.exists('tune.json') else {};D=[];DO=deal(P,n)
    for i in range(n):
        k=(d0+datetime.timedelta(i)).isoformat();D.append(k);open(O+k+'.js','w').write(entry(P[i],DO[i],J.get(k,(2,225,8,1))));print(k,DO[i],P[i]['near'],P[i]['kind'],'south' if P[i]['south'] else 'north')
    open(O+'days.js','w').write('window.DAYS='+json.dumps(dict(first=D[0],maps=D,preview=True))+';\n')
