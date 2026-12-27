"""Read-only CONTROL transport adapter for a trusted, pre-bound local result."""
from hashlib import sha256
from tempfile import TemporaryDirectory
from pathlib import Path
from kernel import Run, need
import json, sys

def project(result, expected_command, expected_id):
    need(result['record_type']=='GCL_CONTROL_BASH_RESULT/1','type')
    capture=result['execution_capture']
    need(capture['record_type']=='GCL_CHAD_LOCAL_EXECUTION_CAPTURE/1','capture')
    need(result['id']==capture['id']==expected_id,'id')
    need(result['command_sha256']==capture['command_sha256']==expected_command,'command')
    need(sha256(result['stdout_stderr'].encode()).hexdigest()==capture['output_sha256'],'output')
    need(result['timed_out'] is False and result['truncated'] is False,'incomplete')
    need(type(result['exit_code']) is int and result['exit_code']==0,'exit')
    return ['local-process-success',expected_id,expected_command,capture['output_sha256']]

def probe(result, command, identity):
    v=project(result,command,identity)
    for k,bad in [('timed_out',True),('truncated',True),('exit_code',1),
                  ('stdout_stderr','altered'),('id','wrong'),('command_sha256','wrong')]:
        try:
            project(dict(result,**{k:bad}),command,identity)
        except ValueError:
            continue
        raise RuntimeError(k)
    with TemporaryDirectory() as tmp:
        def resume():
            return Run(Path(tmp)/'db',{'exit':[]},{'exit':v},{'adapter':['exit']},1,'control-v1')
        db=resume()
        db.step('start',identity,'adapter','exit')
        db.step('return',identity,'adapter',value=v)
        db=resume()
        need(not db.step('return',identity,'adapter',value=v),'duplicate')
        need(db.step()['spent']==1 and not db.step()['missing'],'restart')
        db.step('withdraw',identity,'@host')
        need(resume().step()['missing']==['exit'],'withdrawal')
    print('PASS local process only, six negative controls, restart, duplicate and withdrawal')

if __name__=='__main__':
    probe(json.load(sys.stdin),*sys.argv[1:])
