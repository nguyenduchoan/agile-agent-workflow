"""Run at project root with python3 -B .local/agent-runs/qc/replay.py."""
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from tempfile import TemporaryDirectory
from pathlib import Path
from http.client import HTTPConnection
import json, subprocess

root = Path('.local/agent-runs/qc')
if not __debug__:
    raise RuntimeError('Run without -O')
class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory='app', **kwargs)
    def log_message(self, *args):
        pass

class Index(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tree = []
        self.stack = [self.tree]
    def handle_starttag(self, tag, attrs):
        obj = dict(tag=tag, attrs=dict(attrs), content=[])
        self.stack[-1].append(obj)
        if tag not in {'meta','link','img','input','br','hr'}:
            self.stack.append(obj['content'])
    def handle_endtag(self, tag):
        self.stack.pop()
        assert self.stack[-1][-1]['tag'] == tag
    def handle_data(self, data):
        self.stack[-1].append(data)

def run(*args, **kwargs):
    return subprocess.run(args, check=True, text=True, **kwargs)
run('node', '--test', 'app/test.mjs')
with ThreadingHTTPServer(('127.0.0.1',0), Handler) as server:
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        for name,kind in [('index.html','html'), ('app.mjs','javascript'),('book.mjs','javascript'),('style.css','css'),('tree.svg','svg'),('hills.svg','svg')]:
            conn=HTTPConnection(*server.server_address, timeout=4)
            conn.request('GET', '/' if name=='index.html' else '/'+name)
            res=conn.getresponse()
            data=res.read()
            assert res.status==200 and kind in res.getheader('Content-Type'), (name,res.status,res.getheaders())
            assert data == (Path('app') / name).read_bytes()
            conn.close()
            if name=='index.html':
                page=Index()
                page.feed(data.decode('utf-8'))
                page.close()
                assert len(page.stack)==1
            print(name, res.status, res.getheader('Content-Type'), flush=True)
    finally:
        server.shutdown()
        thread.join()
with TemporaryDirectory(dir=root) as wd:
    phases = ['entry','up','duplicate','detach','stop','correct','negative','retry','long','unchanged','error','recover','restored','deletion','readd','fork','verifyFork']
    for phase in phases:
        run('node','--experimental-webstorage','--localstorage-file='+wd+'/state.sqlite','--no-warnings=ExperimentalWarning',str(root/'inspect.mjs'),phase,input=json.dumps(page.tree))
    print('QC PASS', len(phases), 'independent processes, simulated DOM / disk-backed Node Web Storage')
