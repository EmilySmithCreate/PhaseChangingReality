import itertools as I
from collections import Counter,defaultdict
V=list(I.product((0,1),repeat=3)); col=lambda v:sum(v)%2
E=[(a,b) for a in V for b in V if a<b and sum(x!=y for x,y in zip(a,b))==1]
def face(ax,s):
    o=[i for i in range(3) if i!=ax]; r=[]
    for p in ((0,0),(1,0),(1,1),(0,1)):
        v=[0]*3; v[ax]=s; v[o[0]],v[o[1]]=p; r.append(tuple(v))
    return r
F=[face(a,s) for a in range(3) for s in (0,1)]
class U:
    def __init__(s,xs): s.p={x:x for x in xs}
    def f(s,x):
        while s.p[x]!=x:x=s.p[x]
        return x
    def u(s,a,b): s.p[s.f(a)]=s.f(b)
    def cl(s):
        d=defaultdict(list)
        for x in s.p:d[s.f(x)].append(x)
        return list(d.values())
def glue(maps):
    v=U(V); e=U([(a,b) for a,b in E]+[(b,a) for a,b in E])
    for m in maps:
        for a,b in m.items(): v.u(a,b)
        k=list(m)
        for i in range(4):
            a,b=k[i],k[(i+1)%4]; e.u((a,b),(m[a],m[b])); e.u((b,a),(m[b],m[a]))
    bad=any(e.f((a,b))==e.f((b,a)) for a,b in E)
    und=U(E); n=lambda a,b:(a,b) if a<b else (b,a)
    for m in maps:
        k=list(m)
        for i in range(4):
            a,b=k[i],k[(i+1)%4]; und.u(n(a,b),n(m[a],m[b]))
    return v.cl(),und.cl(),bad
def isos(f,g):
    for r in range(4):
        for s in (1,-1): yield (r,s),{f[i]:g[(r+s*i)%4] for i in range(4)}
rep=lambda t,maps:(lambda v,e,b:print(t,'nodes',len(v),[sorted({col(x) for x in c}) for c in v],'links',len(e),'loops',len(e)-len(v)+1,'edgeclass sizes',sorted(map(len,e)),'deficits',[360-270*len(c) for c in e],'edge reversed',b))(*glue(maps))
# opposite faces, step1 only
for (k,m) in isos(F[4],F[5]):
    ok=all(col(a)==col(b) for a,b in m.items()); v,e,b=glue([m]); print('top/bottom',k,'colour ok',ok,len(v),len(e),'loops',len(e)-len(v)+1)
# consistent right-handed quarter screws on all three axes
def screw(ax,h):
    a,b=(ax+1)%3,(ax+2)%3; m={}
    for v in face(ax,0):
        x,y=v[a],v[b]; w=[0]*3; w[ax]=1
        w[a],w[b]=((1-y,x) if h==1 else (y,1-x)); m[v]=tuple(w)
    return m
for h in I.product((1,-1),repeat=3): rep('screws %s'%(h,),[screw(i,h[i]) for i in range(3)])
rep('no twist',[{v:tuple(1 if i==ax else x for i,x in enumerate(v)) for v in face(ax,0)} for ax in range(3)])
# all colour-preserving gluings
def pair(l):
    if not l: yield []; return
    for i in range(1,len(l)):
        for r in pair(l[1:i]+l[i+1:]): yield [(l[0],l[i])]+r
C=Counter()
for p in pair(list(range(6))):
    ops=[[m for _,m in isos(F[a],F[b]) if all(col(x)==col(y) for x,y in m.items())] for a,b in p]
    opp=sum(a//2==b//2 for a,b in p)
    for ms in I.product(*ops):
        v,e,b=glue(ms)
        C[(opp,len(v),len(e),len(v)-len(e)+2,b,360*len(e)-3240, tuple(sorted(360-270*len(c) for c in e)))]+=1
print('opp-pairs, nodes, links, chi(0=manifold), reversed, total deficit, deficits: count')
for k,c in sorted(C.items(),key=lambda t:-t[0][5]):
    if k[3]==0 and not k[4]: print(k,c)
