import numpy as np, itertools as I
from collections import defaultdict
np.set_printoptions(precision=3,suppress=True)
TH=np.arccos(1/3)
def dh(ab,ap,aq,bp,bq,pq):
    dp=(ab**2+ap**2-bp**2)/2; dq=(ab**2+aq**2-bq**2)/2; x=(ap**2+aq**2-pq**2)/2
    return np.arccos((x-dp*dq/ab**2)/np.sqrt((ap**2-dp**2/ab**2)*(aq**2-dq**2/ab**2)))
add=lambda c,o:tuple(int(x+y) for x,y in zip(c,o))
# (i) face diagonals only: octahedra kept flat inside (no brace hinge)
M=1e-3
def run(c0,N=6):
    c0=2*np.round(np.array(c0,float)/2)
    gx,gw=np.polynomial.legendre.leggauss(5)
    U=lambda x:M/np.linalg.norm(x)
    def L(a,b):
        a=np.array(a,float)+c0;b=np.array(b,float)+c0
        return np.linalg.norm(b-a)*sum(w/2*np.sqrt(1+2*U(a+(b-a)*(g+1)/2)) for g,w in zip(gx,gw))
    ca={}
    def l(a,b):
        k=(a,b) if a<b else (b,a)
        if k not in ca: ca[k]=L(a,b)
        return ca[k]
    ang=defaultdict(float); key=lambda a,b:(a,b) if a<b else (b,a)
    def addtet(t,ov=None):
        ll=lambda a,b:ov[1] if ov and key(a,b)==ov[0] else l(a,b)
        for i,j in I.combinations(range(4),2):
            k,m=[x for x in range(4) if x not in(i,j)]; a,b,p,q=t[i],t[j],t[k],t[m]
            if ov and key(a,b)==ov[0]: continue
            ang[key(a,b)]+=dh(ll(a,b),ll(a,p),ll(a,q),ll(b,p),ll(b,q),ll(p,q))
    worst=0
    for c in I.product(range(-N,N),repeat=3):
        addtet([v for v in (add(c,o) for o in I.product((0,1),repeat=3)) if sum(v)%2==0])
        if sum(c)%2:
            z0,z1=add(c,(0,0,-1)),add(c,(0,0,1)); r=[add(c,o) for o in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0))]
            f=lambda d:sum(dh(d,l(z0,r[i]),l(z0,r[(i+1)%4]),l(z1,r[i]),l(z1,r[(i+1)%4]),l(r[i],r[(i+1)%4])) for i in range(4))-2*np.pi
            d0=2.0;d1=2.01
            for _ in range(30):
                f0,f1=f(d0),f(d1)
                if abs(f1)<1e-13 or f1==f0: break
                d0,d1=d1,d1-f1*(d1-d0)/(f1-f0)
            worst=max(worst,abs(f(d1)))
            for i in range(4): addtet([z0,z1,r[i],r[(i+1)%4]],(key(z0,z1),d1))
    G=np.zeros((3,3));K=N-3
    for (a,b),s in ang.items():
        mid=(np.array(a)+np.array(b))/2
        w=np.prod([1 if abs(x)<K-1e-9 else(.5 if abs(abs(x)-K)<1e-9 else 0) for x in mid])
        if w:
            d=np.array(b,float)-a; G+=w*(2*np.pi-s)*np.outer(d,d)/np.linalg.norm(d)
    r=np.linalg.norm(c0);n=c0/r;u=(2*K)**3*M/r**3
    print('mass dir',np.round(n,2),'brace residual',worst,'\nface-diagonal joins only:\n',G/u,'\nEinstein:\n',3*np.outer(n,n)-np.eye(3))
run((0,0,40));run((28,28,0));run((24,24,24));run((36,12,20))
# (ii) remove a square = shrink one face diagonal A-B of the web to a point
A=(0,0,0);B=(1,1,0);mp=lambda v:'P' if v in(A,B) else v
pos=lambda v:np.array((.5,.5,0)) if v=='P' else np.array(v,float)
ang=defaultdict(float);fk=lambda a,b:frozenset((mp(a),mp(b)))
for c in I.product(range(-4,5),repeat=3):
    t=[v for v in (add(c,o) for o in I.product((0,1),repeat=3)) if sum(v)%2==0]
    if not(A in t and B in t):
        for a,b in I.combinations(t,2): ang[fk(a,b)]+=TH
    if sum(c)%2:
        ax=[(add(c,tuple(-x for x in e)),add(c,e)) for e in((1,0,0),(0,1,0),(0,0,1))]
        vs=[v for p in ax for v in p]
        if A in vs and B in vs:
            ap=[p for p in ax if A not in p and B not in p][0]; eq=['P']+[v for v in vs if v not in ap and v not in(A,B)]
            for a,b in I.combinations(eq,2): ang[frozenset((a,b))]+=2*TH
            for a in ap:
                for b in eq: ang[frozenset((a,b))]+=TH
        else:
            for p,q in I.combinations(range(3),2):
                for a in ax[p]:
                    for b in ax[q]: ang[fk(a,b)]+=np.pi-TH
T=np.zeros((3,3));tot=0;rows=defaultdict(int)
for k,s in ang.items():
    a,b=tuple(k); pa,pb=pos(a),pos(b)
    if max(abs(pa).max(),abs(pb).max())>2.5: continue
    e=np.degrees(2*np.pi-s)
    if abs(e)>1e-6:
        d=pb-pa; rows[round(e,1)]+=1; tot+=e; T+=e*np.outer(d,d)/(d@d)
print('\nremove one square: joins changed (deficit deg: how many links)',dict(rows),'total',round(tot,1))
print('pattern (x,y,z axes; removed diagonal lies along x=y):\n',T)
w,v=np.linalg.eigh(T);print('principal values',w,'\naxes\n',v)
