"""Chạy từ gốc worktree. Kho thử chỉ tồn tại trong thư mục riêng của lần chạy."""
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import re
import subprocess
import urllib.request

folder=Path(__file__).resolve().parent
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

with ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory='app')) as server:
    thread=Thread(target=server.serve_forever,daemon=True)
    thread.start()
    try:
        for file in ['', 'app.mjs','registry.mjs','style.css','leaf.svg','tree.svg']:
            with urllib.request.urlopen(f'http://127.0.0.1:{server.server_port}/{file}',timeout=5) as response:
                assert response.status==200
                assert response.read()==(Path('app')/(file or 'index.html')).read_bytes()
                if file.endswith('.mjs'):assert 'javascript' in response.headers.get_content_type()
        print('QC HTTP cục bộ đã kiểm trang và năm tài nguyên.', flush=True)
    finally:
        server.shutdown()
        thread.join()
result=subprocess.run(['node','--test','--test-reporter=tap','app/tests/registry.test.mjs','app/tests/ui.test.mjs'],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
print(result.stdout,flush=True)
result.check_returncode()
for metric,n in [('tests',11),('pass',11),('fail',0),('skipped',0),('cancelled',0),('todo',0)]:
    if not re.search(f'^# {metric} {n}$',result.stdout,re.MULTILINE):
        raise RuntimeError('Kết quả kiểm tra không đúng yêu cầu '+metric)
with TemporaryDirectory(dir=folder) as tmp:
    for group in ['trial','before','inspect-before','after','inspect-after']:
        subprocess.run(['node','--experimental-webstorage',f'--localstorage-file={tmp}/run.sqlite',str(folder/'checks.mjs'),group],check=True,timeout=30)
print('QC PASS. DOM mô phỏng, Web Storage của Node. Chưa kiểm bằng trình duyệt.')
