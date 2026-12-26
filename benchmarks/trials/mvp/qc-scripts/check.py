"""From the worktree root, verify the production suite and independent QC controls."""
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import json, subprocess
from xml.etree import ElementTree

root = Path('.local/agent-runs/qc')
def run(*args, data=None):
    subprocess.run(args, check=True,input=data,text=True)
run('python3','-B','app/tests/verify.py')
run('node', root/'graph.mjs')

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.doc = []
        self.stack = []
        self.refs = set()
    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if 'for' in attrs: self.refs.add(attrs['for'])
        for k in ('href','src'):
            if k not in attrs: continue
            url = attrs[k]
            if url.startswith('#'): self.refs.add(url[1:])
            else: assert '/' not in url and (Path('app')/url).is_file()
        idx = len(self.doc)
        self.doc.append([tag, attrs, self.stack[-1] if self.stack else None,''])
        if tag not in ('meta','link','img','input','br'): self.stack.append(idx)
    def handle_endtag(self,tag):
        idx = self.stack.pop()
        assert tag == self.doc[idx][0]
    def handle_data(self,data):
        if self.stack: self.doc[self.stack[-1]][-1]+=data.strip()
page = Page()
page.feed(Path('app/index.html').read_text())
assert not page.stack
ids = [a['id'] for _,a,_,_ in page.doc if 'id' in a]
assert len(set(ids))==len(ids) and set(ids)>=page.refs
for svg in Path('app').glob('*.svg'):
    for elem in ElementTree.parse(svg).iter():
        for key,value in elem.attrib.items():
            if key.endswith('href'): assert value.startswith('#')
print(f'Parsed {len(ids)} unique IDs, all HTML asset links local and labels resolved',flush=True)
with TemporaryDirectory(dir=root/'runtime') as tmp:
    for group, steps in [('primary',['empty','one','people','before','gap','reconnect','rename','after']),
                         ('refusal',['seed','denied','retry','check']),
                         ('other',['start','reject','verify']),
                         ('invalid',['seed','reject_links','extend','extended']),
                         ('siblings',['seed','siblings','children']),
                         ('fork',['fork','other_branch'])]:
        for step in steps:
            run('node','--disable-warning=ExperimentalWarning','--experimental-webstorage',
                '--localstorage-file='+tmp+'/'+group+'.db',root/'screen.mjs',step,data=json.dumps(page.doc))
