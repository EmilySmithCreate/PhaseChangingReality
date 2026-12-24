import numpy as np, itertools as I
from collections import defaultdict
np.set_printoptions(precision=3,suppress=True)
add=lambda c,o:tuple(int(x+y) for x,y in zip(c,o))
def dh(ab,ap,aq,bp,bq,pq):
    dp=(ab**2+ap**2-bp**2)/2; dq=(ab**2+aq**2-bq**2)/2; x=(ap**2+aq**2-pq**2)/2
    return np.arccos((x-dp*dq/ab**2)/np.sqrt((ap**2-dp**2/ab**2)*(aq**2-dq**2/ab**2)))
# (a) one removed square, links free to change length: does space re-knit flat?
A=(0,0,0);B=(1,1,0);P=np.array((.5,.5,0.))
pos=lambda v:P if v in(A,B) else np.array(v,float)
vol=lambda t:np.linalg.det(np.array([pos(t[i])-pos(t[0]) for i in(1,2,3)]))
bad=0;n=0
for c in I.product(range(-3,4),repeat=3):
    t=[v for v in (add(c,o) for o in I.product((0,1),repeat=3)) if sum(v)%2==0]
    if not(A in t and B in t):
        n+=1; bad+=vol(t)*np.linalg.det(np.array([np.array(t[i],float)-t[0] for i in(1,2,3)]))<=1e-9
    if sum(c)%2:
        z=[add(c,(0,0,-1)),add(c,(0,0,1))]; r=[add(c,o) for o in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0))]
        for i in range(4):
            t=z+[r[i],r[(i+1)%4]]
            if A in t and B in t: continue
            n+=1; bad+=vol(t)*np.linalg.det(np.array([np.array(t[k],float)-t[0] for k in(1,2,3)]))<=1e-9
print('pieces checked',n,'flipped or crushed',bad)
nb=[v for v in I.product(range(-2,4),repeat=3) if sum(v)%2==0 and v not in(A,B) and min(np.linalg.norm(np.array(v)-A),np.linalg.norm(np.array(v)-B))<1.5]
ch=sorted(round((np.linalg.norm(np.array(v)-P)/np.sqrt(2)-1)*100) for v in nb)
print('links at merged node',len(nb),'length change % if only it moves',ch)
# spring relaxation: every link prefers its old length, nodes free in flat space
R=4;nodes=[v for v in I.product(range(-R,R+2),repeat=3) if sum(v)%2==0 and v!=B]
ix={v:i for i,v in enumerate(nodes)};X=np.array([pos(v) for v in nodes]);X0=X.copy()
L=set()
for v in nodes+[B]:
    for d in I.product((-1,0,1),repeat=3):
        if sum(map(abs,d))==2:
            w=add(v,d);a=A if v==B else v;b=A if w==B else w
            if a!=b and a in ix and b in ix: L.add((min(ix[a],ix[b]),max(ix[a],ix[b])))
L=np.array(sorted(L));fix=np.array([max(abs(np.array(v)-P))>R-.6 for v in nodes])
for it in range(4000):
    d=X[L[:,0]]-X[L[:,1]];l=np.linalg.norm(d,axis=1);f=((l-np.sqrt(2))/l)[:,None]*d
    g=np.zeros_like(X);np.add.at(g,L[:,0],f);np.add.at(g,L[:,1],-f);g[fix]=0;X-=.08*g
l=np.linalg.norm(X[L[:,0]]-X[L[:,1]],axis=1)/np.sqrt(2)-1
print('after springs settle: largest stretch %.0f%%, largest squeeze %.0f%%, links off by >5%%: %d, >1%%: %d of %d'%(l.max()*100,l.min()*100,(abs(l)>.05).sum(),(abs(l)>.01).sum(),len(l)))
# (b) pattern test: extra removal of squares facing the mass -> rings short for their radius
M=1e-3
def run(c0,mode,N=6):
    c0=2*np.round(np.array(c0,float)/2);gx,gw=np.polynomial.legendre.leggauss(5)
    def h(x,t):
        r=np.linalg.norm(x);n=x/r;tn=t@n
        if mode=='facing': return -(2*M*np.log(r/3)/r)*(1-tn*tn)
        if mode=='radial': return (2*M/r)*tn*tn
    def Lg(a,b):
        a=np.array(a,float)+c0;b=np.array(b,float)+c0;d=np.linalg.norm(b-a);t=(b-a)/d
        return d*sum(w/2*np.sqrt(1+h(a+(b-a)*(g+1)/2,t)) for g,w in zip(gx,gw))
    ca={};key=lambda a,b:(a,b) if a<b else (b,a)
    def l(a,b):
        k=key(a,b)
        if k not in ca: ca[k]=Lg(a,b)
        return ca[k]
    ang=defaultdict(float)
    def addtet(t,ov=None):
        ll=lambda a,b:ov[1] if ov and key(a,b)==ov[0] else l(a,b)
        for i,j in I.combinations(range(4),2):
            k,m=[x for x in range(4) if x not in(i,j)];a,b,p,q=t[i],t[j],t[k],t[m]
            if ov and key(a,b)==ov[0]: continue
            ang[key(a,b)]+=dh(ll(a,b),ll(a,p),ll(a,q),ll(b,p),ll(b,q),ll(p,q))
    for c in I.product(range(-N,N),repeat=3):
        addtet([v for v in (add(c,o) for o in I.product((0,1),repeat=3)) if sum(v)%2==0])
        if sum(c)%2:
            z0,z1=add(c,(0,0,-1)),add(c,(0,0,1));r=[add(c,o) for o in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0))]
            f=lambda d:sum(dh(d,l(z0,r[i]),l(z0,r[(i+1)%4]),l(z1,r[i]),l(z1,r[(i+1)%4]),l(r[i],r[(i+1)%4])) for i in range(4))-2*np.pi
            d0,d1=2.0,2.01
            for _ in range(30):
                f0,f1=f(d0),f(d1)
                if abs(f1)<1e-13 or f1==f0: break
                d0,d1=d1,d1-f1*(d1-d0)/(f1-f0)
            for i in range(4): addtet([z0,z1,r[i],r[(i+1)%4]],(key(z0,z1),d1))
    G=np.zeros((3,3));K=N-3
    for (a,b),s in ang.items():
        mid=(np.array(a)+np.array(b))/2
        w=np.prod([1 if abs(x)<K-1e-9 else(.5 if abs(abs(x)-K)<1e-9 else 0) for x in mid])
        if w: d=np.array(b,float)-a;G+=w*(2*np.pi-s)*np.outer(d,d)/np.linalg.norm(d)
    r=np.linalg.norm(c0);n=c0/r
    print(mode,'mass dir',np.round(n,2),'\n',G/((2*K)**3*M/r**3),'\nEinstein\n',3*np.outer(n,n)-np.eye(3))
run((0,0,40),'facing');run((36,12,20),'facing');run((36,12,20),'radial')
G=6.674e-11;c=2.998e8
for nm,m,r in(('Earth',5.972e24,6.371e6),('Sun',1.989e30,6.957e8)): print(nm,'price m',8*np.pi*G*m/c**2,'share GM/c2r',G*m/c**2/r,'excess radius m',G*m/3/c**2)
print('per kg',8*np.pi*G/c**2)
