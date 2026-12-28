"""Từ gốc worktree chạy python3 -B .local/agent-runs/qc/check.py"""
import http.server
import json
import pathlib
import re
import subprocess
import threading
import urllib.request
from html.parser import HTMLParser
from functools import partial

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

class Layout(HTMLParser):
    def __init__(self):
        super().__init__()
        self.html = ['root',{},[]]
        self.stack = [self.html]
    def handle_starttag(self,tag,attrs):
        node = [tag,dict(attrs),[]]
        self.stack[-1][2].append(node)
        if tag not in ('meta','input','link','br'): self.stack.append(node)
    def handle_endtag(self,tag):
        assert self.stack.pop()[0] == tag
    def handle_data(self,s):
        if s.strip(): self.stack[-1][2].append(['text',{'value':s},[]])

with http.server.HTTPServer(('127.0.0.1',0),partial(Handler,directory='app')) as server:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        layout=Layout()
        for f,kind in [('index.html','html'),('style.css','css'),('main.mjs','javascript'),('book.mjs','javascript'),('view.mjs','javascript')]:
            with urllib.request.urlopen('http://127.0.0.1:%d/%s' % (server.server_port, '' if f=='index.html' else f),timeout=4) as resp:
                body=resp.read()
                assert resp.status==200 and kind in resp.headers['Content-Type'] and body==pathlib.Path('app',f).read_bytes()
                if f=='index.html': layout.feed(body.decode())
        assert layout.stack==[layout.html]
        print('HTTP vòng lặp và cấu trúc HTML đạt, 5 tài nguyên',flush=True)
        subprocess.run(['node','.local/agent-runs/qc/replay.mjs'],input=json.dumps(layout.html),text=True,check=True)
    finally:
        server.shutdown()

tests=subprocess.run(['node','--test','--test-reporter=tap','app/test/book.test.mjs','app/test/view.test.mjs'],text=True,stdout=subprocess.PIPE)
print(tests.stdout,flush=True)
tests.check_returncode()
assert re.search(r'(?m)^# pass (\d+)$',tests.stdout) and int(re.search(r'(?m)^# pass (\d+)$',tests.stdout)[1])>=15
for key in ('fail','cancelled','skipped','todo'):
    assert re.search('(?m)^# '+key+' 0$',tests.stdout)
