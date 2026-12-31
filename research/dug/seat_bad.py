import json,sys
for line in sys.stdin:
 m=json.loads(line);print(json.dumps({"action":-1} if m["type"]=="act" else {"ok":True}),flush=True)
