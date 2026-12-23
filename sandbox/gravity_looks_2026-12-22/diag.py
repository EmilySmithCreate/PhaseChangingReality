import itertools as I, math
from collections import Counter,defaultdict
V=list(I.product((0,1),repeat=3)); col=lambda v:sum(v)%2
class U:
    def __init__(s,x): s.p={a:a for a in x}
    def f(s,a):
        while s.p[a]!=a:a=s.p[a]
        return a
    def u(s,a,b): s.p[s.f(a)]=s.f(b)
    def cl(s):
        d=defaultdict(list)
        for x in s.p:d[s.f(x)].append(x)
        return list(d.values())
n=lambda a,b:(a,b) if a<b else (b,a)
def screw(ax):
    a,b=(ax+1)%3,(ax+2)%3;m={}
    for v in V:
        if v[ax]==0:
            w=[0]*3;w[ax]=1;w[a],w[b]=1-v[b],v[a];m[v]=tuple(w)
    return m
def stat(c,maps,fold=False):
    N=[v for v in V if col(v)==c]; L=[n(a,b) for a,b in I.combinations(N,2)]
    nu,lu=U(N),U(L)
    for m in maps:
        k=[v for v in m if col(v)==c]
        for v in k: nu.u(v,m[v])
        lu.u(n(*k),n(m[k[0]],m[k[1]]))
    if fold:
        for v in N: nu.u(v,N[0])
    A,B=len(nu.cl()),len(lu.cl()); return dict(nodes=A,links=B,loops=B-A+1)
for c in (0,1): print('black' if c==0 else 'white','before',stat(c,[]),'twist+meet',stat(c,[screw(2)]),'fold',stat(c,[screw(2)],1),'all walls',stat(c,[screw(i) for i in range(3)]))
print('angle round each face diagonal after gluing: 180+180=360')
# tetra removal
th=math.degrees(math.acos(1/3)); T=range(4); E=[n(a,b) for a,b in I.combinations(T,2)]; F=list(I.combinations(T,3)); R=Counter()
for p in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
  for q in I.product(I.permutations(range(3)),repeat=2):
    nu,lu,o=U(T),U(E),U([(a,b) for a in T for b in T if a!=b])
    for (f,g),r in zip(p,q):
        m={F[f][i]:F[g][r[i]] for i in range(3)}
        for a in m: nu.u(a,m[a])
        for a,b in I.permutations(m,2): lu.u(n(a,b),n(m[a],m[b])); o.u((a,b),(m[a],m[b]))
    if any(o.f((a,b))==o.f((b,a)) for a,b in E): continue
    v,e=len(nu.cl()),[len(c) for c in lu.cl()]
    if v-len(e)+1: continue
    d=[round(360-(360-th)*k,1) for k in sorted(e)]; R[(v,len(e),tuple(d),round(sum(d),1),tuple(round(360-th*k,1) for k in sorted(e)))]+=1
for k,c in R.items(): print('tetra closure nodes,links,outside deficits,total,inside deficits',k,c)
FD=[v for v in I.product((-1,0,1),repeat=3) if sum(map(abs,v))==2]; BD=list(I.product((-1,1),repeat=3)); D=FD+BD
print('triangles using a body diagonal',sum(1 for a in D for b in D if tuple(x+y for x,y in zip(a,b)) in D and (a in BD or b in BD)))
print('fcc check',2*th+2*(180-th))
