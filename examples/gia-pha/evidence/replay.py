from pathlib import Path
import sys, subprocess, time, os, urllib.request, hashlib, socket, contextlib

def run(project):
    def cmd(*args):
        print("$", " ".join(args),flush=True)
        subprocess.run(args, cwd=project, env=dict(os.environ, LINKEDOM_PATH="../../test-runtime/linkedom.mjs"),check=True)
    cmd("node","--version")
    print("LINKEDOM_PATH=../../test-runtime/linkedom.mjs",flush=True)
    tests=sorted(p.relative_to(project).as_posix() for p in (project/'tests').glob('*.test.mjs'))
    cmd('node','--test',*tests)
    for file in sorted((project/'src').glob('*.mjs')):
        cmd('node','--check',file.relative_to(project).as_posix())
    with socket.socket() as check:
        check.bind(('127.0.0.1',0))
        port=check.getsockname()[1]
    p=subprocess.Popen([sys.executable,'-m','http.server',str(port),'--bind','127.0.0.1','--directory','src'],cwd=project,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for i in range(100):
            try:
                with socket.create_connection(('127.0.0.1',port),timeout=.25):break
            except OSError:time.sleep(.03)
        for target in sorted((project/'src').iterdir()):
            url='http://127.0.0.1:'+str(port)+'/'+('' if target.name=='index.html' else target.name)
            with urllib.request.urlopen(url,timeout=3) as res:
                data=res.read()
                assert res.status==200 and data==target.read_bytes()
                print('HTTP',res.status,target.name,res.headers.get_content_type(),hashlib.sha256(data).hexdigest(),flush=True)
    finally:
        p.terminate()
        p.wait()
if __name__=='__main__':run(Path(sys.argv[1]).resolve())
