import pathlib,subprocess,sys,json
p=pathlib.Path(sys.argv[1]).resolve(); exe=str(pathlib.Path(sys.argv[2]).resolve())
c=p/'checker';out=p/'controls';out.mkdir(exist_ok=True)
for name,old,new in [('Sorry','gclForbidden','sorryAx')]:
 s=(c/'control-Forbidden.ndjson').read_text()
 assert s.count('"'+old+'"')==1
 (out/(name+'.ndjson')).write_text(s.replace('"'+old+'"','"'+new+'"'))
s=(c/'control-Valid.ndjson').read_text().splitlines()
i=next(i for i,l in enumerate(s) if '"ie":0' in l)
(out/'Duplicate.ndjson').write_text('\n'.join(s[:i+1]+[s[i]]+s[i+1:])+'\n')
for n,f,expected in [
 ('Valid',c/'control-Valid.ndjson','GCL SPLIT REPLAY ACCEPTED'),
 ('Mismatch',c/'control-Mismatch.ndjson','Challenge and solution theorem statement do not match'),
 ('Forbidden',c/'control-Forbidden.ndjson',"Illegal axiom detected: 'gclForbidden'"),
 ('Sorry',out/'Sorry.ndjson',"Illegal axiom detected: 'sorryAx'"),
 ('Duplicate',out/'Duplicate.ndjson','Non-dense or repeated expression index')]:
 r=subprocess.run([exe,'Control.json','control-Challenge.ndjson',str(f)],cwd=c,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 (out/(n+'.log')).write_text(r.stdout)
 assert expected in r.stdout and (r.returncode==0)==(n=='Valid'),(n,r.returncode,r.stdout[-1000:])
 print('CONTROL',n,'PASS',flush=True)
print('ALL FIVE CONTROLS PASSED',flush=True)
