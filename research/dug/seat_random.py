import json, random,sys
for line in sys.stdin:
 m=json.loads(line)
 if m["type"]=="init":rng=random.Random(m["seed"])
 print(json.dumps({"action":rng.choice(m["legal"])} if m["type"]=="act" else {"ok":True}),flush=True)
