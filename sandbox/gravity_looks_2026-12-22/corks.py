import numpy as np, itertools as I
# closing spirals: 3 body steps vs 4 face steps, each step the last one turned about the travel axis
def spiral(step,axis,deg,n):
    a=np.array(axis,float);a/=np.linalg.norm(a);t=np.radians(deg);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);R=np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
    s=np.array(step,float);out=[]
    for _ in range(n): out.append(s.round(6)+0.);s=R@s
    return np.array(out)
for nm,st,ax,dg,n in(('body',(1,1,-1),(1,1,1),120,3),('face',(1,0,1),(0,0,1),90,4)):
    p=spiral(st,ax,dg,n); net=p.sum(0); print(nm,'steps',p.astype(int).tolist(),'net',net.astype(int),'path %.3f net %.3f ratio %.3f'%(np.linalg.norm(p,axis=1).sum(),np.linalg.norm(net),np.linalg.norm(net)/np.linalg.norm(p,axis=1).sum()))
# averaged over versions: spread of steps is the same in all directions?
for nm,D in(('body',list(I.product((-1,1),repeat=3))),('face',[d for d in I.product((-1,0,1),repeat=3) if sum(map(abs,d))==2])):
    D=np.array(D,float); print(nm,len(D),'directions; spread matrix/len^2:\n',(D.T@D/len(D)/(D[0]@D[0])).round(4))
