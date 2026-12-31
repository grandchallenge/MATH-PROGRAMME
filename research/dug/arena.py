"""DUG arena v0.1: OpenSpiel challenges, observation-only built-in players."""
import argparse,json,re,hashlib
from collections import defaultdict
import numpy as np
import pyspiel
from open_spiel.python.algorithms import cfr
COL="RYGWB"; MODES=("safe","balanced","bold")
def project(z):
 a=np.sort(z)[::-1];k=np.flatnonzero(a-(np.cumsum(a)-1)/np.arange(1,len(a)+1)>0)[-1]
 return np.maximum(z-(np.sum(a[:k+1])-1)/(k+1),0)
def hanabi_scores(obs,acts,mode):
 fw={c:int(v) for c,v in re.findall(r"([RYGWB])([0-5])",obs.split("Fireworks:")[1].split("\n")[0])}
 assert len(fw)==5
 hands=obs.split("Hands:\n")[1].split("Deck size:")[0].split("-----")
 assert len(hands)==2
 def hand(z):
  return [(a,b) for a,b in re.findall(r"([RYGWBX][1-5X]) \|\| [RYGWBX][1-5X]\|([RYGWB1-5]+)",z)]
 own,other=map(hand,hands)
 def poss(k):
  c=[x for x in COL if x in k];r=[int(x) for x in "12345" if x in k]
  assert c and r,(k,obs)
  return [(x,y) for x in c for y in r]
 def play(p):return sum(fw[c]+1==r for c,r in p)/len(p)
 def dead(p):return sum(fw[c]>=r for c,r in p)/len(p)
 threshold={"safe":1.,"balanced":.5,"bold":.25}[mode]
 out=[]
 for a in acts:
  typ=a.split()[0][1:]
  if typ=="Play":
   i=int(re.search(r"\d+",a)[0]);v=play(poss(own[i][1]))
   score=10+v if v>=threshold else -10+v
  elif typ=="Discard":
   i=int(re.search(r"\d+",a)[0]);p=poss(own[i][1]);score=2+4*dead(p)-2*play(p)-.02*i
  elif typ=="Reveal":
   v=a.rstrip(")").split()[-1];color=v in COL;score=.1
   for card,k in other:
    p=poss(k);match=card[0]==v if color else card[1]==v
    q=[(c,r) for c,r in p if ((c==v if color else str(r)==v)==match)]
    assert q
    score+=.15*(len(p)-len(q))/len(p)
    if match and fw[card[0]]+1==int(card[1]):score+=4*(play(q)-play(p))+.15*(len(q)<len(p))
    if play(q)==1 and play(p)<1:score+=3
   if score<.2:score=-3
  else:raise ValueError(a)
  out.append(score)
 return np.array(out)
class Player:
 def __init__(self,name,rng,table=None):
  self.name=name;self.rng=rng;self.table=table;self.p=np.ones(3)/3;self.arm=None;self.prob=None
 def begin(self):
  if self.name in ("mirror","euclid"):
   q=.85*self.p+.15/3;self.arm=int(self.rng.choice(3,p=q));self.prob=q[self.arm]
 def act(self,obs,info,legal,strings):
  if self.name=="random":return int(self.rng.choice(legal))
  if self.name=="cfr":
   p=np.array([self.table[info].get(a,0.) for a in legal]);return int(self.rng.choice(legal,p=p/p.sum()))
  if self.name=="kuhn_rule":
   # Public history and private card from information-state string.
   card=int(info[0]);bet=1 in legal and (card==2 or (card==1 and self.rng.random()<.33))
   return 1 if bet else 0
  mode=MODES[self.arm] if self.name in ("mirror","euclid") else self.name
  score=hanabi_scores(obs,strings,mode)
  return int(self.rng.choice(np.array(legal)[score==score.max()]))
 def end(self,reward,learn):
  if not learn or self.arm is None:return
  g=np.zeros(3);g[self.arm]=reward/self.prob
  if self.name=="mirror":
   p=self.p*np.exp(.08*g);p/=p.sum()
   x=np.sqrt(self.p)*np.exp(.04*g);x/=np.linalg.norm(x)
   assert np.allclose(x*x,p,atol=1e-14);self.p=p
  else:self.p=project(self.p+.08*g)
  assert np.all(self.p>=0) and abs(self.p.sum()-1)<1e-12
def game_episode(game,players,seed,learn=False):
 s=game.new_initial_state();rng=np.random.default_rng(seed);moves=0
 for p in players:p.begin()
 while not s.is_terminal():
  if s.is_chance_node():
   a,p=zip(*s.chance_outcomes());action=int(rng.choice(a,p=p))
  else:
   i=s.current_player();legal=s.legal_actions()
   # Built-in policies receive only actor observation, information state if
   # provided, legal actions and strings, not state or partner's hidden cards.
   obs=s.observation_string(i)
   info=s.information_state_string(i) if game.get_type().provides_information_state_string else ""
   action=players[i].act(obs,info,legal,[s.action_to_string(i,a) for a in legal])
   assert action in legal;moves+=1
  s.apply_action(action)
 returns=s.returns()
 for i,p in enumerate(players):p.end(returns[i]/25,learn)
 return returns,moves
def challenge(game_name,a,b,seed,episodes,learn=False,table=None,players=None):
 game=pyspiel.load_game(game_name)
 if players is None:players=[Player(a,np.random.default_rng(seed+1000001),table),Player(b,np.random.default_rng(seed+1000002),table)]
 vals=[];moves=0
 for k in range(episodes):
  r,m=game_episode(game,players,seed+k,learn);vals.append(r);moves+=m
 return {"game":game_name,"agents":[a,b],"seed":seed,"episodes":episodes,"learning":learn,
         "mean_returns":np.mean(vals,axis=0).tolist(),"returns":vals,"actions":moves,
         "final_mixtures":[p.p.tolist() for p in players]},players
def cfr_table():
 game=pyspiel.load_game("kuhn_poker");solver=cfr.CFRSolver(game)
 for _ in range(500):solver.evaluate_and_update_policy()
 policy=solver.average_policy();table={}
 def walk(s):
  if s.is_terminal():return
  if not s.is_chance_node():table[s.information_state_string()]=policy.action_probabilities(s)
  for a in s.legal_actions():walk(s.child(a))
 walk(game.new_initial_state());return table
def league():
 rows=[];train=[]
 for seed in (811,812,813):
  # Episode-local feedback only; equal 80 learning games, frozen evaluation.
  for name in ("mirror","euclid"):
   t,ps=challenge("hanabi",name,name,seed*10000,80,True);train.append(t)
   for partner in ("safe","balanced","bold","random"):
    for seat in (0,1):
     a,b=(name,partner) if seat==0 else (partner,name)
     ev=[Player(a,np.random.default_rng(seed*100+seat+17)),Player(b,np.random.default_rng(seed*100+seat+31))]
     ev[seat].p=ps[seat].p.copy()
     z,_=challenge("hanabi",a,b,9000000+seed*1000,40,players=ev);rows.append(z)
  for name in MODES+("random",):
   for partner in ("safe","balanced","bold","random"):
    for seat in (0,1):
     a,b=(name,partner) if seat==0 else (partner,name)
     z,_=challenge("hanabi",a,b,9000000+seed*1000,40);rows.append(z)
 table=cfr_table()
 for seed in (811,812,813):
  for a,b in (("cfr","random"),("random","cfr"),("cfr","kuhn_rule"),("kuhn_rule","cfr"),("cfr","cfr")):
   z,_=challenge("kuhn_poker",a,b,10000000+seed*1000,400,table=table);rows.append(z)
 # Explicit candidate identity for duplicated seat pairings: evaluation rows
 # ordered by protocol; preserve full returns, no hidden result selection.
 summary={}
 for row in rows:
  key=row["game"]+":"+"/".join(row["agents"])
  a=summary.setdefault(key,[0,0.,0.]);a[0]+=row["episodes"];a[1]+=sum(x[0] for x in row["returns"]);a[2]+=sum(x[1] for x in row["returns"])
 return {"protocol":"DUG-ARENA-001","train":train,"matches":rows,"scoreboard":{k:{"episodes":a[0],"returns":[a[1]/a[0],a[2]/a[0]]} for k,a in sorted(summary.items())}}
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--league",action="store_true");p.add_argument("--game",choices=["hanabi","kuhn_poker"],default="hanabi");p.add_argument("--agents",nargs=2,default=["safe","balanced"]);p.add_argument("--seed",type=int,default=990001);p.add_argument("--episodes",type=int,default=40);p.add_argument("--learn",action="store_true");a=p.parse_args()
 if a.league:z=league()
 else:
  allowed=set(MODES+("random","mirror","euclid")) if a.game=="hanabi" else {"random","cfr","kuhn_rule"}
  assert set(a.agents)<=allowed and a.episodes>0
  z,_=challenge(a.game,*a.agents,a.seed,a.episodes,a.learn,table=cfr_table() if "cfr" in a.agents else None)
 print(json.dumps(z,indent=2,sort_keys=True))

