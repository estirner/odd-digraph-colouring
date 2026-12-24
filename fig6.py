import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from graphs import *; import progB
A=fig6; D=degs(A); odd=lambda v:D[v][0]%2==1 and D[v][1]%2==1; P=lambda v,s:v if odd(v) else (v,s)
E=[(P(t,'+'),P(h,'-')) for t,h in A]; from collections import Counter
d=Counter(x for e in E for x in e); V1={x for x in d if not isinstance(x,tuple) or d[x]%2}; V2=set(d)-V1
print("V'",V1,"V''",V2,"edges between",sum((a in V1)!=(b in V1) for a,b in E))
F=simple(NEW[-2][1]); print('oriented Conj 1 example',props(F),'2-cycles:',any((h,t) in F for t,h in F),'source arc in a class:',progB.class_containing(F,0),'colourable with 4:',progB.colourable(F,4))
