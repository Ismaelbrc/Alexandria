import json
d=json.load(open('e09.json'))
D=64
rooms=[r for r in d['rooms']]
cov=[r for r in rooms if r['cov'] and r['f']==0]
def X(x): return round(x*100)
def Y(y): return round((D-y)*100)
def P(x,y): return [X(x),Y(y)]
def at(x,y):
    for r in cov:
        if r['x']<x<r['x']+r['w'] and r['y']<y<r['y']+r['h']: return r['id']
    return None
OPEN={frozenset(p) for p in [('r23','r33'),('r23','r14'),('r6','r23')]}
OUT_OPEN={'r24'}  # churrasqueira: aberta exceto divisa
xs=sorted({v for r in cov for v in (r['x'],r['x']+r['w'])}); ys=sorted({v for r in cov for v in (r['y'],r['y']+r['h'])})
eps=0.01
segs=[]  # (orient, fixed, a, b, ext)
def want(A,B,line_is_lot_edge):
    if A==B: return None
    if A and B:
        return None if frozenset((A,B)) in OPEN else 'int'
    o=A or B
    if o in OUT_OPEN and not line_is_lot_edge: return None
    return 'ext'
for y in ys:
    for i in range(len(xs)-1):
        xm=(xs[i]+xs[i+1])/2
        k=want(at(xm,y-eps),at(xm,y+eps),False)
        if k: segs.append(('h',y,xs[i],xs[i+1],k))
for x in xs:
    for i in range(len(ys)-1):
        ym=(ys[i]+ys[i+1])/2
        k=want(at(x-eps,ym),at(x+eps,ym),x==0)
        if k: segs.append(('v',x,ys[i],ys[i+1],k))
# merge collinear contiguous same kind
segs.sort()
merged=[]
for s in segs:
    if merged and merged[-1][0]==s[0] and merged[-1][1]==s[1] and merged[-1][4]==s[4] and abs(merged[-1][3]-s[2])<1e-9:
        merged[-1]=(s[0],s[1],merged[-1][2],s[3],s[4])
    else: merged.append(s)
walls=[]
for o,f,a,b,k in merged:
    pts=[P(a,f),P(b,f)] if o=='h' else [P(f,a),P(f,b)]
    walls.append({'pts':pts,'h':300,'t':20 if k=='ext' else 15})
USE={'intimo':'bedroom','banho':'bathroom','circ':'corridor','servico':'other','ala':'office','social':'living'}
FLOOR={'intimo':'wood','social':'tiles #d9d2c5 90x90','circ':'tiles #d9d2c5 90x90','banho':'tiles #eeeeea 60x60','servico':'tiles #eeeeea 60x60','ala':'concrete'}
def rect(r): x,y,w,h=r['x'],r['y'],r['w'],r['h']; return [P(x,y),P(x+w,y),P(x+w,y+h),P(x,y+h)]
rms=[]
for r in cov:
    u=USE.get(r['cat'],'other')
    n=r['name']
    if 'Cozinha' in n: u='kitchen'
    if 'Closet' in n: u='closet'
    if 'Lavabo' in n: u='bathroom'
    if 'Área de serviço' in n: u='laundry'
    if 'Churrasqueira' in n: u='outdoor'
    rms.append({'name':n,'pts':rect(r),'room_use':u,'floor_mat':FLOOR.get(r['cat'],'concrete')})
COL={'garagem':[150,150,150],'externo':[175,165,145],'verde':[95,145,75],'agua':[70,150,205]}
sol=[{'name':'Terreno (grama)','pts':[P(0,0),P(20,0),P(20,64),P(0,64)],'h':1,'elev':-1,'color':[120,160,90]}]
for r in rooms:
    if not r['cov']:
        c=COL.get(r['cat'],[160,160,160])
        if r['name']=='Deck': sol.append({'name':'Deck','pts':rect(r),'h':5,'mat':'wood'})
        else: sol.append({'name':r['name'],'pts':rect(r),'h':3 if r['cat']!='agua' else 2,'color':c})
# laje de cobertura por cômodo coberto (térreo)
for r in cov:
    sol.append({'name':'Laje '+r['name'],'pts':rect(r),'h':20,'elev':300,'color':[235,232,225]})
json.dump({'walls':walls,'rooms':rms},open('c_walls.json','w'),ensure_ascii=False)
json.dump({'solids':sol},open('c_solids.json','w'),ensure_ascii=False)
print(len(walls),'walls',len(rms),'rooms',len(sol),'solids')
for w in walls: print(w['pts'],w['t'])
