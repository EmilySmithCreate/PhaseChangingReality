import numpy as np
def run(theta0,g,T=1600,N=6000,sig=60.0):
    x=np.arange(N)-N/2
    env=np.exp(-x**2/(4*sig**2)); env/=np.sqrt((env**2).sum()*2)
    R=env.astype(complex); L=env.astype(complex)      # at rest, positive-energy mix
    th=theta0*(1+g*x); c,s=np.cos(th),np.sin(th)
    xs=[]
    for t in range(T):
        R=np.roll(R,1); L=np.roll(L,-1)               # every step is one link, at light speed
        R,L=c*R-1j*s*L, -1j*s*R+c*L                   # turn, at a rate set by mass x local clock
        if t%100==99:
            p=abs(R)**2+abs(L)**2; xs.append((t+1,(p*x).sum()/p.sum()))
    return np.array(xs)
g=2e-5
print('clock runs slower toward negative x by',g,'per link; Einstein/Newton: every mass accelerates at',-g,'links per tick^2')
for th in (0.1,0.2,0.4):
    d=run(th,g); t,xm=d[:,0],d[:,1]; a=2*np.polyfit(t,xm,2)[0]
    print('mass (turn per tick) %.1f: moved %.2f links in %d ticks, acceleration %.3e (ratio to prediction %.3f)'%(th,xm[-1],t[-1],a,a/-g))
d=run(0.2,0.0); print('no slope: moved %.4f links'%d[-1,1])
# a knot given a push keeps going (inertia) and stays below light speed
def push(theta0,k,T=1200,N=6000,sig=60.0):
    x=np.arange(N)-N/2; env=np.exp(-x**2/(4*sig**2))
    E=np.arccos(np.cos(theta0)*np.cos(k)); 
    # positive-energy spinor for momentum k
    a=np.sin(theta0)*np.exp(0j); b=(np.cos(theta0)*np.exp(-1j*k)-np.exp(-1j*E))/(-1j) if True else 0
    R=env*np.exp(1j*k*x)*(-1j*np.sin(theta0)*np.exp(1j*k)); L=env*np.exp(1j*k*x)*(np.exp(-1j*E)-np.cos(theta0)*np.exp(-1j*k))
    n=np.sqrt((abs(R)**2+abs(L)**2).sum()); R/=n; L/=n
    c,s=np.cos(theta0),np.sin(theta0); out=[]
    for t in range(T):
        R=np.roll(R,1); L=np.roll(L,-1); R,L=c*R-1j*s*L,-1j*s*R+c*L
        if t in (399,799,1199): p=abs(R)**2+abs(L)**2; out.append((p*x).sum()/p.sum())
    return out,np.sin(k)*np.cos(theta0)/np.sin(E)
for k in (0.05,0.2,0.6):
    o,v=push(0.2,k); print('push %.2f: positions at 400,800,1200 ticks'%k,np.round(o,1),' speed %.3f of light (formula %.3f)'%((o[2]-o[0])/800,v))
