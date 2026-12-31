"""Single-host reference semantics. Only trusted host code calls this API."""
from functools import lru_cache
import sqlite3, json, hashlib, inspect
from contextlib import closing
from graphlib import TopologicalSorter

def encode(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)

def digest(v):
    return hashlib.sha256(encode(v).encode()).hexdigest()

def need(b,msg):
    if not b: raise ValueError(msg)

class Run:
    def __init__(self,path,parents,gold,grants,budget,scope,checks=None,*,memo=False):
        need(type(budget) is int and budget>=0,'budget')
        need(set(parents)==set(gold) and all(set(ps)<=set(gold) for ps in parents.values()),'graph')
        need('@host' not in grants and all(type(k) is str and k for k in gold),'names')
        need(all(set(c)<=set(gold) for c in grants.values()),'grant')
        self.order=tuple(TopologicalSorter(parents).static_order())
        self.parents={k:tuple(ps) for k,ps in parents.items()}
        self.gold={k:encode(v) for k,v in gold.items()}
        self.grants={a:frozenset(c) for a,c in grants.items()}
        self.budget=budget
        self.key=digest(['v1',parents,gold,grants,budget,scope])
        self.checks=dict(checks or {})
        need(set(self.checks)<=set(gold),'unknown verifier')
        if self.checks:
            # Include Python function text. The host still versions helper dependencies.
            sources={name:inspect.getsource(fn) for name,fn in self.checks.items()}
            self.key=digest(['source-v2',self.key,sources])
        def verify(k,v,premises):
            return self.checks[k](json.loads(v),[json.loads(p) for p in premises]) is True
        # Per-contract process-local cache only. Never cache support or authorization.
        self.verify=lru_cache(maxsize=256)(verify) if memo else verify
        self.path=path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS log(n INTEGER PRIMARY KEY, event TEXT)')
            db.execute('INSERT OR IGNORE INTO log VALUES(0,?)',(encode(self.key),))
            self.read(db)

    def read(self,db):
        rows=[json.loads(v) for v, in db.execute('SELECT event FROM log ORDER BY n')]
        need(rows and rows[0]==self.key,'contract changed')
        tickets,results,dead={},{},set()
        for action,r,data in rows[1:]:
            if action=='start': tickets[r]=data
            elif action=='return': results[r]=data
            elif action=='withdraw': dead.add(r)
            else: raise ValueError('unknown event')
        live={}
        for r,v in results.items():
            a,k,ps=tickets[r]
            if r in dead or not all(p in live for p in ps):
                continue
            if k in self.checks:
                valid=self.verify(k,v,tuple(results[p] for p in ps))
            else:
                valid=v==self.gold[k]
            if valid is True:
                live[r]=k
        return tickets,results,dead,live

    def step(self,action='view',r='',actor='',node='',parents=(),value=None):
        with closing(sqlite3.connect(self.path,timeout=15)) as db,db:
            db.execute('BEGIN IMMEDIATE')
            ts,rs,dead,live=self.read(db)
            if action=='view':
                waiting=set(ts)-set(rs)-dead
                stale={r for r in waiting if any(p not in live for p in ts[r][2])}
                return dict(live=live,spent=len(ts),pending=sorted(waiting-stale),stale=sorted(stale),
                            missing=[k for k in self.order if k not in live.values()])
            need(type(r) is str and r,'receipt')
            if action=='start':
                need(node in self.grants.get(actor,()),'authority')
                parents=tuple(parents)
                data=[actor,node,list(parents)]
                if r in ts:
                    need(ts[r]==data,'ticket collision')
                    return False
                need(len(ts)<self.budget,'budget')
                need(tuple(live.get(p) for p in parents)==self.parents[node] and
                     all(p in live for p in parents),'premises')
            elif action=='return':
                need(r in ts and ts[r][0]==actor,'actor')
                data=encode(value)
                if r in rs:
                    need(rs[r]==data,'conflicting return')
                    return False
                need(r not in dead and all(p in live for p in ts[r][2]),'stale')
            elif action=='withdraw':
                need(actor=='@host' and r in ts,'withdrawal')
                if r in dead: return False
                data=None
            else: raise ValueError('action')
            db.execute('INSERT INTO log(event) VALUES(?)',(encode([action,r,data]),))
            return True

    def inputs(self,r,actor):
        with closing(sqlite3.connect(self.path)) as db:
            ts,rs,dead,live=self.read(db)
            need(r in ts and ts[r][0]==actor and r not in dead,'access')
            ps=ts[r][2]
            need(all(p in live for p in ps),'stale')
            return [json.loads(rs[p]) for p in ps]
