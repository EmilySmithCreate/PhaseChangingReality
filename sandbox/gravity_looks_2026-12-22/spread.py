import numpy as np, itertools as I
L=128; k=2*np.pi*np.fft.fftfreq(L); KX,KY,KZ=np.meshgrid(k,k,k,indexing='ij')
D=[d for d in I.product((-1,0,1),repeat=3) if sum(map(abs,d))==2]
hop=sum(np.cos(KX*d[0]+KY*d[1]+KZ*d[2]) for d in D)
def green(loss):
    den=12*(1+loss)-hop; bad=np.abs(den)<1e-9; den[bad]=1
    g=1/den; g[bad]=0; return np.fft.ifftn(g).real*2
for loss in (0,0.004):
    G=green(loss); print('loss per hop',loss)
    pts=[(4,0,0),(6,0,0),(4,4,2),(8,0,0),(12,0,0),(8,8,4),(16,0,0),(24,0,0),(16,16,8)]
    ref=G[4,0,0]-G[24,0,0] if loss==0 else None
    for p in pts:
        r=np.linalg.norm(p); v=G[p]
        if loss==0: print(p,'r=%.0f'%r,'level-level(24) over (1/r-1/24): %.5f'%((v-G[24,0,0])/(1/r-1/24)) if r!=24 else '')
        else: print(p,'r=%.0f'%r,'level*r = %.5f'%(v*r))
print('continuum value for nothing lost: %.5f'%(1/(16*np.pi)),' reach for 0.4%% loss: %.1f links'%np.sqrt(4/(12*0.004)))
G=green(0); f=[(r,(G[r,0,0]-G[r+2,0,0])/2) for r in(6,12,24)]
print('net outward flow x r^2:',[round(a*(r+1)**2,5) for r,a in f])
