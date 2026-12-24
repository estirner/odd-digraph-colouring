"""Extra instances, checked by both programs."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from graphs import *; import progA,progB
E8=[('r','y')]*2+[('s','y')]+[('y','z')]*3+[('t','z')]*2
def DGnd(edges):                       # reduction without deficient vertices
    V=sorted({x for e in edges for x in e}); A=[]
    for v in V:
        d=sum(v in e for e in edges); pad=max(3-d,(d+1)%2); pad+=(d+pad+1)%2
        A+=[(f'J{v}',f'J{v}')]*3+[(f'J{v}',f'v{v}')]*2+[(f's{v}',f'v{v}')]+[(f'v{v}',f'p{v}_{i}') for i in range(pad)]
    for u,v in edges: A+=[(f'v{u}',f't{u}_{v}'),(f'v{v}',f't{u}_{v}')]
    return A
for name,A,k,useA in (('E8',E8,5,1),("D'_K3",DGnd(K(3)),3,1),("D'_C5",DGnd(C(5)),3,0),("D'_K4",DGnd(K(4)),4,0),("D'_K5",DGnd(K(5)),5,0)):
    a=progA.index(A)[0] if useA else 'not run'; b=(not progB.colourable(A,k-1)) and progB.colourable(A,k)
    print(name,'expected',k,'| program A',a,'| program B',b,props(A),flush=True); assert b and (a==k or not useA)
print('K5mod colourable with 3 colours (program B):',progB.colourable(K5mod(),3))
