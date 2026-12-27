"""Bounded test synthesis. The only untrusted input is a JSON array of action words."""
import json
from collections import deque
from pathlib import Path
from tempfile import TemporaryDirectory
from kernel import Run, need

TASK = """Design one legal test word for each of the following faults.
The six receipts are A and B (alternative supports for seed), C from A and D from B
(alternative supports for mid), E from C and F from D (alternative supports for top).
An uppercase letter establishes that receipt once using live direct parents.
Its lowercase letter permanently withdraws it once after establishment, even if already unsupported.
A vertical bar | is a restart. Each word starts fresh. Submit a JSON array of six
strings, in this order. Each word must have minimum length and the final view
after its last action must distinguish the indicated fault from a correct view.
Observe the exact live receipt set. The six faulty views are
1. Ignore all withdrawals of A.
2. Invalidate immediate children of withdrawn receipts but no further.
3. Silently allow a live alternative parent at the same level to replace any lost parent.
4. Treat withdrawal of either seed as withdrawal of both.
5. Forget withdrawals at the last restart, even when recorded before that restart.
6. After at least one restart, invalidate every top receipt whenever exactly
one seed was withdrawn and both mid receipts remain unwithdrawn and were established.
In all other respects use ordinary transitive withdrawal. The restart fault
forgets only withdrawals before the last bar. No Python or commentary."""
LETTERS='ABCDEF'
ACTIONS=LETTERS+LETTERS.lower()+'|'
NAMES=['seed','mid','top']
EMPTY=(0,0,0,False)
def bit(x,i):
    return bool(x & (1<<i))

def view(state,fault=0):
    made,dead,recent,restarted=state
    if fault==1: dead &= ~1
    if fault==4 and dead&3: dead |= 3
    if fault==5: dead=recent
    live=0
    for i in range(6):
        if not bit(made,i) or bit(dead,i): continue
        ok=i<2 or bit(live,i-2)
        if fault==2 and i>=2: ok=not bit(dead,i-2)
        if fault==3 and i>=2: ok=bool(live & (3<<(2*(i//2-1))))
        if (fault==6 and i>=4 and restarted and (dead&3) in (1,2)
                and made&12==12 and not dead&12):
            ok=False
        if ok: live |= 1<<i
    return live

def advance(state,c):
    made,dead,recent,restarted=state
    if c=='|': return made,dead,0,True
    i=LETTERS.index(c.upper())
    mask=1<<i
    if c.isupper():
        if made&mask or (i>=2 and not bit(view(state),i-2)): return None
        return made|mask,dead,recent,restarted
    if not made&mask or dead&mask: return None
    return made,dead|mask,recent|mask,restarted

def shortest():
    q=deque([(EMPTY,'')])
    seen={EMPTY}
    found={}
    while q:
        state,w=q.popleft()
        for j in range(1,7):
            if view(state,j)!=view(state): found.setdefault(j,w)
        if len(found)==6: return [found[j] for j in range(1,7)]
        for c in ACTIONS:
            t=advance(state,c)
            if t is not None and t not in seen:
                seen.add(t)
                q.append((t,w+c))
    raise RuntimeError('equivalent fault')

def replay(word):
    with TemporaryDirectory() as tmp:
        def open_db():
            return Run(Path(tmp)/'db',{'seed':[],'mid':['seed'],'top':['mid']},
                       dict.fromkeys(NAMES,1),{'x':NAMES},6,'solo-v1')
        db=open_db()
        state=EMPTY
        for c in word:
            state=advance(state,c)
            need(state is not None,'illegal')
            if c=='|': db=open_db()
            elif c.islower(): db.step('withdraw',c.upper(),'@host')
            else:
                i=LETTERS.index(c)
                ps=[] if i<2 else [LETTERS[i-2]]
                db.step('start',c,'x',NAMES[i//2],ps)
                db.step('return',c,'x',value=1)
            need(set(db.step()['live'])=={k for j,k in enumerate(LETTERS) if bit(view(state),j)},'model mismatch')
        return state

def grade(words):
    need(type(words)==list and len(words)==6,'schema')
    target=shortest()
    results=[]
    for j,(w,opt) in enumerate(zip(words,target),1):
        if type(w)!=str or len(w)!=len(opt) or any(c not in ACTIONS for c in w):
            results.append(False)
            continue
        try: state=replay(w)
        except ValueError as e:
            if str(e)!='illegal': raise
            results.append(False)
            continue
        results.append(view(state,j)!=view(state))
    return results

if __name__=='__main__':
    import sys
    if sys.argv[1:]==['prompt']:
        print(TASK)
    elif sys.argv[1:]==['grade']:
        print(json.dumps(grade(json.loads(sys.stdin.read(2048)))))
    else:
        answers=shortest()
        need(all(grade(answers)),'positive')
        need(not any(grade([w[:-1] for w in answers])),'prefix')
        need(not any(grade(['|'*len(w) for w in answers])),'restart')
        need(not any(grade(['a'*len(w) for w in answers])),'illegal')
        print('PASS six controls, eighteen negatives')
