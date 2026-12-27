"""Measure verification amplification for independent receipts supporting one obligation."""
from kernel import Run,need
from tempfile import TemporaryDirectory
from pathlib import Path

def run(n,memo):
    calls=[]
    def checked(value,parents):
        calls.append(1)
        return type(value) is int
    with TemporaryDirectory() as tmp:
        db=Run(Path(tmp)/'log',{'a':[]},{'a':None},{'a':['a']},n,'scale',{'a':checked},memo=memo)
        for i in range(n):
            r=str(i)
            db.step('start',r,'a','a')
            db.step('return',r,'a',value=i)
            need(r in db.step()['live'],'lost')
        need(len(calls)==(n if memo else (3*n*n-n)//2),'count')
        return len(calls)

for n in (8,16,32,64):
    print(n,run(n,False),run(n,True))
