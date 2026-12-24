import numpy as np, itertools as I
from collections import defaultdict
np.set_printoptions(precision=3,suppress=True)
add=lambda c,o:tuple(int(x+y) for x,y in zip(c,o))
def dh(ab,ap,aq,bp,bq,pq):
    dp=(ab**2+ap**2-bp**2)/2; dq=(ab**2+aq**2-bq**2)/2; x=(ap**2+aq**2-pq**2)/2
    return np.arccos((x-dp*dq/ab**2)/np.sqrt((ap**2-dp**2/ab**2)*(aq**2-dq**2/ab**2)))
# (b) pattern test: extra removal of squares facing the mass -> rings short for their radius
M=1e-3
def run(c0,mode,N=6):
    c0=2*np.round(np.array(c0,float)/2);gx,gw=np.polynomial.legendre.leggauss(5)
    def h(x,t):
        r=np.linalg.norm(x);n=x/r;tn=t@n
        if mode=='facing': return -(2*M*np.log(r/3)/r)*(1-tn*tn)
        if mode=='radial': return (2*M/r)*tn*tn
        if mode=='A': return -(2*M/r)*(1-tn*tn)
        if mode=='A2': return -(2*M*40/r**2)*(1-tn*tn)
        if mode=='C': return 2*M/r
        if mode=='Cneg': return -2*M/r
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

for m in('A','A2','C','Cneg'): run((36,12,20),m)
