"""Run in a disposable copy. TSC_JS points to TypeScript's lib/tsc.js."""
from pathlib import Path
import subprocess,sys,os
root=Path(__file__).resolve().parents[1]
os.chdir(root)
os.environ['PYTHONUTF8']='1'
tsc=os.environ['TSC_JS']
with open('evidence/replay.log','wb') as log:
    for args in [['node','--version'],['node',tsc,'--version'],
        ['python','02_inputs/generate.py'],['python','04_rubric/truth.py'],
        ['node',tsc,'-p','03_reference_app'],['python','04_rubric/metrics.py'],
        ['python','04_rubric/browser.py'],['python','04_rubric/languages.py'],['python','04_rubric/check.py','--scan']]:
        command=' '.join('$TSC_JS' if x==tsc else x for x in args)
        if args[0]=='python':args[0]=sys.executable
        result=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        output=b'$ '+command.encode()+b'\n'+result.stdout+b'Exit Code '+str(result.returncode).encode()+b'\n'
        log.write(output)
        log.flush()
        sys.stdout.buffer.write(output)
        if result.returncode:sys.exit(result.returncode)
