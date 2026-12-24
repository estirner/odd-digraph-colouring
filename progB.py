"""Program B: independent check. Split graph BG(D): vertices (v,'+'),(v,'-'); an odd edge colouring of BG(D)
whose colour sets at (v,'+') and (v,'-') agree when both are non-isolated. Decided by z3 (Boolean SAT)."""
import sys,os,subprocess,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from graphs import *; import time
def z3(txt,T=60):
    r=subprocess.run(['z3','-in',f'-T:{T}'],input=txt,capture_output=True,text=True).stdout.split('\n')[0]
    assert r in('sat','unsat'),r
    return r=='sat'
def side(A):
    S={}
    for e,(t,h) in enumerate(A): S.setdefault((t,'+'),[]).append(e); S.setdefault((h,'-'),[]).append(e)
    return S
def xor(L): return L[0] if len(L)==1 else '(xor '+' '.join(L)+')'
def colourable(A,k):
    S=side(A); L=[f'(declare-const x{e}_{c} Bool)' for e in range(len(A)) for c in range(k)]
    for e in range(len(A)):
        L.append('(assert (or '+' '.join(f'x{e}_{c}' for c in range(k))+'))')
        L+= [f'(assert (not (and x{e}_{c} x{e}_{d})))' for c in range(k) for d in range(c)]
        L+= [f'(assert (not x{e}_{c}))' for c in range(e+1,k)]          # arc e may use colours 0..e only
    for (v,s),E in S.items():
        for c in range(k):
            X=[f'x{e}_{c}' for e in E]; L.append(f'(define-fun u_{v}_{"o" if s=="+" else "i"}_{c} () Bool (or false {" ".join(X)}))')
            L.append(f'(assert (=> u_{v}_{"o" if s=="+" else "i"}_{c} {xor(X)}))')
    for v in {v for v,_ in S}:
        if (v,'+') in S and (v,'-') in S: L+=[f'(assert (= u_{v}_o_{c} u_{v}_i_{c}))' for c in range(k)]
    return z3('\n'.join(L)+'\n(check-sat)\n')
def class_containing(A,e0):
    """Is there any arc set F containing arc e0 that is a possible colour class (independent of the number of colours)?"""
    S=side(A); L=[f'(declare-const x{e} Bool)' for e in range(len(A))]+[f'(assert x{e0})']
    for (v,s),E in S.items():
        n=f'u_{v}_{"o" if s=="+" else "i"}'; X=[f'x{e}' for e in E]
        L+=[f'(define-fun {n} () Bool (or false {" ".join(X)}))',f'(assert (=> {n} {xor(X)}))']
    for v in {v for v,_ in S}:
        if (v,'+') in S and (v,'-') in S: L.append(f'(assert (= u_{v}_o u_{v}_i))')
    return z3('\n'.join(L)+'\n(check-sat)\n')
def theorem4(A):
    """The paper's own criterion (Theorem 4) for odd 2-edge-colourability of an internally even digraph."""
    D=degs(A); odd=lambda v:D[v][0]%2==1 and D[v][1]%2==1
    P=lambda v,s: v if odd(v) else (v,s)
    E=[(P(t,'+'),P(h,'-')) for t,h in A]; deg={}
    for a,b in E: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
    first={x for x in deg if not isinstance(x,tuple) or deg[x]%2==1}
    par={x:x for x in deg}
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    for a,b in E:
        if (a in first)==(b in first): par[f(a)]=f(b)
    Y={f(x) for x in deg if x not in first}; X=sorted({f(x) for x in first},key=str)
    rows=[]
    for y in Y:
        r=sum(1 for x in deg if x not in first and f(x)==y)%2
        for a,b in E:
            for p,q in((a,b),(b,a)):
                if p in first and q not in first and f(q)==y: r^=1<<(1+X.index(f(p)))
        rows.append(r)
    piv=[]                                                       # GF(2) elimination, bit 0 = right side
    for r in rows:
        for p in piv:
            if r>>(p.bit_length()-1)&1: r^=p
        if r==1: return False
        if r: piv.append(r); 
    return True
if __name__=='__main__':
    import progA
    bad=0
    for name,A,exp in CONTROLS+NEW:
        t=time.time()
        if exp is None: r=colourable(A,len(A)); ok=not r; msg=f'colourable with {len(A)} colours: {r}'
        else:
            lo=exp>1 and colourable(A,exp-1); hi=colourable(A,exp); ok=(not lo) and hi; msg=f'{exp-1} colours: {lo}, {exp} colours: {hi}'
        bad+=not ok; print(name,'|',msg,'|','OK' if ok else 'MISMATCH','| %.2fs'%(time.time()-t),flush=True)
    for name,A,e in (('s=>v+3 loops',NEW[-2][1],0),('J=>t=>A',JTA,3),('simple, K5 minus ab plus s',K5mod(),19)):
        print('Conj1',name,'arc',A[e],'can lie in some colour class:',class_containing(A,e),props(A))
    assert class_containing(Dn(5),0)                             # control: must be possible in a colourable digraph
    rnd=random.Random(7); n2=nk=0; seen={}
    while n2<400:
        V=rnd.randint(1,4); A=[(f'a{rnd.randrange(V)}',f'a{rnd.randrange(V)}') for _ in range(rnd.randint(1,9))]
        if not props(A)['internally_even']: continue
        a2=progA.search(A,2)[0] is not None; assert a2==theorem4(A),A; n2+=1; seen[a2]=seen.get(a2,0)+1
    print('Theorem 4 of the paper vs program A, k=2:',n2,'random digraphs agree',seen)
    rnd=random.Random(11); hist={}
    while nk<60:
        V=rnd.randint(2,4); A=[(f'a{rnd.randrange(V)}',f'a{rnd.randrange(V)}') for _ in range(rnd.randint(4,8))]
        if not props(A)['internally_even']: continue
        k=progA.index(A)[0]; 
        if k is None: good=not colourable(A,len(A))
        else: good=colourable(A,k) and (k==1 or not colourable(A,k-1))
        assert good,A; nk+=1; hist[k]=hist.get(k,0)+1
    print('program A vs program B, exact index:',nk,'random digraphs agree',hist); print('mismatches',bad)
