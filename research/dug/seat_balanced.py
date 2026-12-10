import json,random,re,sys
COL="RYGWB"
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
 return out
MODE='balanced'

rng=None
for line in sys.stdin:
 m=json.loads(line)
 if m["type"]=="init":
  rng=random.Random(m["seed"]);out={"ok":True}
 elif m["type"] in ("begin","end"):out={"ok":True}
 elif m["type"]=="act":
  score=hanabi_scores(m["observation"],m["strings"],MODE)
  out={"action":rng.choice([a for a,b in zip(m["legal"],score) if b==max(score)])}
 else:raise ValueError("unknown request")
 print(json.dumps(out),flush=True)
