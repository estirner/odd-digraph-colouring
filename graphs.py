"""Digraphs as (name, list of arcs (tail, head)); loops and parallel arcs allowed."""
def assoc(edges):                      # associated digraph D(G): each edge -> two opposite arcs
    return [a for u,v in edges for a in ((u,v),(v,u))]
def shannon(a,b,c):                    # bouquets uv, uw, vw
    return [('u','v')]*a+[('u','w')]*b+[('v','w')]*c
def Dn(n):                             # balanced family, chi'_o = n   (n>=3)
    A=[('x2','x2')]*2 if n==2 else []
    if n==2: return A
    for k in range(3,n+1): A+=[(f'x{k-1}',f'x{k}')]*(k-1)
    A+=[(f'x{n}','x2')]*2+[(f'x{n}',f'x{k}') for k in range(3,n)]+[(f'x{n}',f'x{n}')]
    return A
def simple(A):                         # subdivide until no loops / parallel arcs / 2-cycles remain
    out=[];
    for i,(u,v) in enumerate(A): out+=[(u,f'p{i}'),(f'p{i}',f'q{i}'),(f'q{i}',v)]
    return out
def DG(edges):                         # reduction graph k-colouring -> odd k-edge-colouring
    V=sorted({x for e in edges for x in e}); A=[]
    for v in V:
        d=sum(v in e for e in edges); A.append((f's{v}',f'v{v}'))
        if d%2==0: A.append((f'v{v}',f'p{v}'))
    for u,v in edges: A+=[(f'v{u}',f't{u}_{v}'),(f'v{v}',f't{u}_{v}')]
    return A
K=lambda n:[(i,j) for i in range(n) for j in range(i+1,n)]
C=lambda n:[(i,(i+1)%n) for i in range(n)]
def K5mod():                           # simple, one source, no sink, no deficient vertex
    V='abcde'; A=[(x,y) for x in V for y in V if x!=y and (x,y)!=('a','b')]
    return A+[('s','a'),('s','b')]
NO=None   # "not odd edge-colourable with any number of colours"
fig2=[('a','b')]*2+[('a','c')]+[('b','c')]*2+[('c','d')]
fig3L=[('v','x')]*2+[('v','y')]*2+[('z','v')]*2
fig3R=[('v','x')]*2+[('v','y')]*2
fig6=[('c','TL'),('c','BL'),('c','BR'),('TR','c'),('BL','TL'),('TR','BR'),('TR','BR')]
JTA=[('J','J')]*3+[('J','t')]*2+[('t','A')]*2+[('A','A')]*3
CONTROLS=[('Fig2',fig2,NO),('Fig3 left',fig3L,NO),('Fig6',fig6,NO),('Fig3 right',fig3R,4),
 ('D(Shannon 2,2,1)',assoc(shannon(2,2,1)),4),('D(Shannon 2,2,3)',assoc(shannon(2,2,3)),3),
 ('D(Shannon 2,2,2)',assoc(shannon(2,2,2)),2),('one vertex, 4 loops',[('v','v')]*4,2),
 ('directed triangle',C(3),1)]
NEW=[('D_3',Dn(3),3),('D_4',Dn(4),4),('D_5',Dn(5),5),('D_6',Dn(6),6),
 ('D_G, G=C5',DG(C(5)),3),('D_G, G=K4',DG(K(4)),4),('D_G, G=K5',DG(K(5)),5),
 ('D_5 made simple',simple(Dn(5)),5),
 ('s=>v+3 loops (Conj 1)',[('s','v')]*2+[('v','v')]*3,NO),('J=>t=>A (Conj 1)',JTA,NO)]
def degs(A):
    V=sorted({x for a in A for x in a}); return {v:(sum(h==v for _,h in A),sum(t==v for t,_ in A)) for v in V}
def props(A):
    D=degs(A); internal=[v for v,(i,o) in D.items() if i and o]
    return dict(V=len(D),A=len(A),internally_even=all((D[v][0]+D[v][1])%2==0 for v in internal),
      deficient=[v for v in internal if D[v][0]!=D[v][1] and min(D[v])<=2],
      sources=sum(i==0 for i,o in D.values()),sinks=sum(o==0 for i,o in D.values()),
      balanced=all(i==o for i,o in D.values()),simple=len(set(A))==len(A) and all(t!=h for t,h in A))
