import jax, jax.numpy as jnp, numpy as np, itertools as I, time, sys
jax.config.update('jax_enable_x64',True)
from scipy.optimize import least_squares
def build(dirs,s,isoSpeed):
    H=np.array(dirs,float); n=len(H); N=n*s*s; E=np.eye(s)
    D=(H[:,None]-H[None]).astype(int).reshape(-1,3); keys,inv=np.unique(D,axis=0,return_inverse=True); inv=inv.reshape(-1); z=[i for i,k in enumerate(keys) if not k.any()][0]; K=len(keys)
    T=np.zeros((K,s,s)); T[z]=E
    def res(x):
        A=(x[:N]+1j*x[N:2*N]).reshape(n,s,s); v=x[-1]
        P=jnp.einsum('aji,bjk->abik',A.conj(),A).reshape(n*n,s,s)
        M=jax.ops.segment_sum(P,inv,K)-T
        out=[M.real.ravel(),M.imag.ravel(),3*(jnp.einsum('hij,hij->h',A.conj(),A).real-s/n)]
        if isoSpeed:
            U0=A.sum(0)-E; out+=[U0.real.ravel(),U0.imag.ravel()]
            B=jnp.einsum('hj,hab->jab',H,A); X=B-jnp.swapaxes(B.conj(),1,2); C=jnp.einsum('iab,jbc->ijac',B,B); C=C+jnp.swapaxes(C,0,1)-2*v*v*jnp.einsum('ij,ab->ijab',jnp.eye(3),E)
            out+=[X.real.ravel(),X.imag.ravel(),C.real.ravel(),C.imag.ravel()]
        return jnp.concatenate(out)
    return H,n,N,jax.jit(res),jax.jit(jax.jacfwd(res))
def go(dirs,s,isoSpeed,budget,seed=0):
    H,n,N,f,J=build(dirs,s,isoSpeed); rng=np.random.default_rng(seed); t=time.time(); best=(9,None); k=0; zero=0
    while time.time()-t<budget:
        k+=1; x0=np.append(rng.normal(size=2*N)/np.sqrt(n*s),0.6)
        r=least_squares(lambda x:np.asarray(f(x)),x0,jac=lambda x:np.asarray(J(x)),max_nfev=150,xtol=1e-15,ftol=1e-15,gtol=1e-15); c=np.sqrt((r.fun**2).sum())
        if c<1e-9 and isoSpeed and abs(r.x[-1])<1e-3: zero+=1; c=8
        if c<best[0]: best=(c,r.x)
        if best[0]<1e-9: break
    x=best[1]; return best[0],k,zero,None if x is None else (x[:N]+1j*x[N:2*N]).reshape(n,s,s),None if x is None else abs(x[-1]),H
face=[d for d in I.product((-1,0,1),repeat=3) if sum(map(abs,d))==2]
for name,s,iso,b in (('2 parts',2,0,25),('3 parts',3,0,40),('4 parts',4,0,30),('4 parts, same speed all ways',4,1,240)):
    c,k,z,A,v,H=go(face,s,iso,b); print(name,'leftover %.1e'%c,'starts',k,'standing-still solutions',z,flush=True)
    if c<1e-8 and iso:
        rng=np.random.default_rng(1); w=0
        for _ in range(200):
            q=rng.uniform(-np.pi,np.pi,3); U=sum(a*np.exp(1j*q@h) for a,h in zip(A,H)); w=max(w,abs(U.conj().T@U-np.eye(s)).max())
        print(' worst loss at 200 random waves %.1e, speed %.4f'%(w,v))
        for kd in ((1,0,0),(1,1,0),(1,1,1),(1,2,3),(3,-1,2)):
            kd=np.array(kd)/np.linalg.norm(kd); print('  ',kd.round(2),np.sort(np.angle(np.linalg.eigvals(sum(a*np.exp(1j*.01*kd@h) for a,h in zip(A,H))))/.01).round(3))
        np.save('face4.npy',A)
