"""One pre-reserved pilot call. Stage next to the verified AETHER adapter and prompt."""
import sys, hashlib, json
from pathlib import Path
import responses_canary as rc
from budget_ledger import Ledger, amount

def run(i):
    if i not in range(1,6): raise ValueError('slot')
    raw=Path('prompt.txt').read_bytes()
    if hashlib.sha256(raw).hexdigest()!='0291e9f75e05ade0a82dde4dbe8963d7a538781e4c783005c40b3136fd232e11':
        raise ValueError('prompt')
    if rc.MODEL!='gpt-6-luna': raise ValueError('model')
    slot=Path('slot'+str(i))
    slot.mkdir(mode=0o700)
    ledger=Ledger(Path('pilot.sqlite'),46080,46080)
    rc.OUTPUT_CAP=8192
    post=rc.transport(rc.read_key())
    def guarded(path,body):
        result=post(path,body)
        if path.endswith('input_tokens') and amount(result['input_tokens'],positive=True)>1024:
            raise ValueError('input ceiling')
        if path=='/v1/responses':
            (slot/'response.json').write_text(json.dumps(result))
        return result
    try:
        r,receipt=rc.bounded_request(ledger,guarded,{'model':rc.MODEL,'input':raw.decode()},
                                    'solo','cognition-001-v1-'+str(i))
        answer=''.join(c['text'] for m in r['output'] if m['type']=='message'
                       for c in m['content'] if c['type']=='output_text')
        (slot/'answer.txt').write_text(answer)
        (slot/'receipt.json').write_text(json.dumps(receipt))
        print(json.dumps({k:v for k,v in receipt.items() if k!='response_id'}))
        print('answer_digest',hashlib.sha256(answer.encode()).hexdigest())
    except Exception as e:
        print(type(e).__name__,getattr(e,'diagnostic',{}))
        print('retain reservation and reconcile locally')
        raise SystemExit(1)

if __name__=='__main__':
    run(int(sys.argv[1]))
