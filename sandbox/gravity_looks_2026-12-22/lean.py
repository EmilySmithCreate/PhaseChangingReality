import numpy as np, itertools as I
np.set_printoptions(precision=4,suppress=True)
# PART 1: the move. tensor = sum angle_change * length-normalised n n^T, removed piece counted
P=np.array([(0,0,0),(1,1,0),(1,0,1),(0,1,1)],float)
nn=lambda a,b:(lambda d:np.outer(d,d)/(d@d))(P[a]-P[b])
Ts=[]
for h in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
    rest=[e for e in I.combinations(range(4),2) if e not in h]
    T=360*sum(nn(*e) for e in h)-720*np.mean([nn(*e) for e in rest],0)
    Ts.append(T); print('hinge pair',h,'\n',T)
print('equal mix\n',sum(Ts)/3)
for e in (.01,): 
    w=np.array([1/3+e,1/3+e,1/3-2*e]); ax=[int(np.argmin(np.diag(T))) for T in Ts]
    print('lean away from z:',np.diag(sum(w[a]*T for a,T in zip(ax,Ts))))
print('off-diagonals reachable by plain weights:',max(abs(T-np.diag(np.diag(T))).max() for T in Ts))
# PART 2: independent Regge check. fcc web near a mass, lengths from Einstein's weak-field space
M=1e-3
def run(c0,N=6):
    c0=np.array(c0,float); c0=2*np.round(c0/2)
    U=lambda x:M/np.linalg.norm(x,axis=-1)
    gx,gw=np.polynomial.legendre.leggauss(5); 
    def L(a,b):
        a=np.array(a,float)+c0;b=np.array(b,float)+c0;d=np.linalg.norm(b-a);return d*sum(w/2*np.sqrt(1+2*U(a+(b-a)*(g+1)/2)) for g,w in zip(gx,gw))
    cache={}
    def l(a,b):
        k=(a,b) if a<b else (b,a)
        if k not in cache: cache[k]=L(*k)
        return cache[k]
    tets=[];R=range(-N,N)
    add=lambda c,o:tuple(int(x+y) for x,y in zip(c,o))
    for c in I.product(R,repeat=3):
        cs=[add(c,o) for o in I.product((0,1),repeat=3)]
        tets.append([v for v in cs if sum(v)%2==0])
        if sum(c)%2:
            z=[add(c,(0,0,s)) for s in(-1,1)]; ring=[add(c,o) for o in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0))]
            for i in range(4): tets.append(z+[ring[i],ring[(i+1)%4]])
    ang={}
    for t in tets:
        for i,j in I.combinations(range(4),2):
            k,m=[x for x in range(4) if x not in(i,j)]
            a,b,p,q=t[i],t[j],t[k],t[m]
            ab,ap,aq,bp,bq,pq=l(a,b),l(a,p),l(a,q),l(b,p),l(b,q),l(p,q)
            dp=(ab**2+ap**2-bp**2)/2; dq=(ab**2+aq**2-bq**2)/2; pq_=(ap**2+aq**2-pq**2)/2
            c=(pq_-dp*dq/ab**2)/np.sqrt((ap**2-dp**2/ab**2)*(aq**2-dq**2/ab**2))
            e=(a,b) if a<b else (b,a); ang[e]=ang.get(e,0)+np.arccos(c)
    G=np.zeros((3,3));Gf=G.copy(); K=N-3
    n0=sum(1 for _ in ()) 
    for (a,b),s in ang.items():
        mid=(np.array(a)+np.array(b))/2
        w=np.prod([1 if abs(x)<K-1e-9 else(.5 if abs(abs(x)-K)<1e-9 else 0) for x in mid])
        if not w: continue
        d=np.array(b,float)-a; ln=np.linalg.norm(d); t=w*(2*np.pi-s)*ln*np.outer(d,d)/ln**2
        G+=t
        if ln<1.5: Gf+=t
    r=np.linalg.norm(c0); n=c0/r; pred=(2*K)**3*M*(3*np.outer(n,n)-np.eye(3))/r**3
    print('\nmass direction',n,'r',r); print('measured/unit\n',G/((2*K)**3*M/r**3)); print('Einstein pattern\n',pred/((2*K)**3*M/r**3)); print('face diagonals only\n',Gf/((2*K)**3*M/r**3))
run((0,0,40)); run((28,28,0)); run((24,24,24))
