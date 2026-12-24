"""Program A: exhaustive search straight from condition (O), colours introduced in order (restricted growth)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from graphs import *; from collections import Counter; import time
def check(A,col):                      # literal condition (O)
    for v in {x for a in A for x in a}:
        out=Counter(c for (t,h),c in zip(A,col) if t==v); inn=Counter(c for (t,h),c in zip(A,col) if h==v)
        for c in set(out)|set(inn):
            if out and out[c]%2==0: return False
            if inn and inn[c]%2==0: return False
    return True
def search(A,k):
    m=len(A); left=Counter(); 
    for t,h in A: left['o',t]+=1; left['i',h]+=1
    tot=Counter(left); cnt={s:Counter() for s in left}; col=[None]*m; nodes=[0]
    def ok(v):
        o,i=('o',v),('i',v)
        for s in (o,i):
            if s in cnt and sum(1 for c in cnt[s].values() if c and c%2==0)>left[s]: return False
        if o in cnt and i in cnt:
            so={c for c,x in cnt[o].items() if x}; si={c for c,x in cnt[i].items() if x}
            if len(so-si)>left[i] or len(si-so)>left[o]: return False
        return True
    def rec(e,used):
        nodes[0]+=1
        if e==m: return True
        t,h=A[e]; left['o',t]-=1; left['i',h]-=1
        for c in range(min(used+1,k)):
            cnt['o',t][c]+=1; cnt['i',h][c]+=1; col[e]=c
            if ok(t) and ok(h) and rec(e+1,max(used,c+1)): return True
            cnt['o',t][c]-=1; cnt['i',h][c]-=1
        left['o',t]+=1; left['i',h]+=1
        return False
    r=rec(0,0)
    if r: assert check(A,col)
    return (list(col) if r else None),nodes[0]
def index(A):
    for k in range(1,len(A)+1):
        c,n=search(A,k)
        if c: return k,c,n
    return None,None,n                 # exhausted with as many colours as arcs
if __name__=='__main__':
    bad=0
    for tag,L in (('CONTROL',CONTROLS),('NEW',NEW)):
        for name,A,exp in L:
            t=time.time(); k,c,n=index(A); bad+=k!=exp
            print(tag,name,'| index',k,'expected',exp,'OK' if k==exp else 'MISMATCH','| nodes',n,'| %.2fs'%(time.time()-t),props(A),flush=True)
    print('mismatches',bad)
