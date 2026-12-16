"""Run from repository root. Requires playwright (Chromium) and sympy for math checks."""
from pathlib import Path
import json,re,sys,urllib.parse,html
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'courseware'
M=json.loads((Path(__file__).parent/'manifest.json').read_text())
Path('/tmp/math-course-build').mkdir(exist_ok=True)
class VisibleText(HTMLParser):
 def __init__(self):super().__init__();self.parts=[]
 def handle_data(self,d):self.parts.append(d)
def textof(markup):
 parser=VisibleText();parser.feed(markup);return re.sub(r'\s+','', ''.join(parser.parts))
errors=[];count=dict(decks=0,pages=0,questions=0,blanks=0,links=0)
def fail(s):errors.append(s)
def keyvalue(k):return str(k.get('value',k.get('accept',[''])[0])) if isinstance(k,dict) else str(k)
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,args=['--no-sandbox'])
 ctx=browser.new_context(offline=True,viewport={'width':1366,'height':768})
 page=ctx.new_page();page.on('pageerror',lambda e:fail('JS: '+str(e)))
 page.on('request',lambda req:fail('network '+req.url) if req.url.startswith(('https:','http:')) else None)
 for m in M:
  path=OUT/m['chapter']/('papers' if m['paper'] else '')/(m['slug']+'.html')
  page.goto(path.as_uri());count['decks']+=1
  for i,s in enumerate(m['data']['pages']):
   page.evaluate('(i)=>{index=i;show()}',i);count['pages']+=1
   if s['kind']=='练习':
    count['questions']+=1;count['blanks']+=len(s['keys'])
    visible=page.locator('.question').evaluate("el=>{const c=el.cloneNode(true);c.querySelectorAll('.entry').forEach(e=>e.replaceWith(document.createTextNode('___')));return c.textContent}")
    if re.sub(r'\s+','',visible)!=textof(s['text']):fail(f'truncated prompt {path} p{i+1}: {visible}')
    # All blanks: standard correct input, empty and definitely incorrect values.
    states=page.evaluate('''keys=>keys.map(k=>{const v=typeof k==='object'?(k.value??k.accept[0]):k;return [grade(v,k),grade('',k),grade('999999',k)]})''',s['keys'])
    for j,state in enumerate(states):
     if state!=['right','pending','wrong'] and state!=['right','pending','format']:fail(f'{path.name} p{i+1} blank{j+1}: {state} {s["keys"][j]}')
    for j,k in enumerate(s['keys']):page.locator('input[data-j]').nth(j).fill(keyvalue(k))
    page.locator('input[data-j]').last.press('Enter')
    if page.locator('.entry[data-mark="right"]').count()!=len(s['keys']):fail(f'DOM marking {path}')
    if page.locator('.answer').count() or '参考答案' in page.locator('#content').inner_text():fail(f'answer leak {path}')
    values=page.locator('input[data-j]').evaluate_all('(els)=>els.map(e=>e.value)')
    page.evaluate('move(-1)');page.evaluate('move(1)')
    if page.locator('input[data-j]').evaluate_all('(els)=>els.map(e=>e.value)')!=values:fail(f'state lost {path}')
   if page.evaluate('document.documentElement.scrollWidth>innerWidth+1'):fail(f'desktop horizontal overflow {path} p{i+1}')
  # Every slide at phone width, including long questions and concept diagrams.
  page.set_viewport_size({'width':390,'height':844})
  for i in range(len(m['data']['pages'])):
   page.evaluate('(i)=>{index=i;show()}',i)
   if page.evaluate('document.documentElement.scrollWidth>innerWidth+1 || document.querySelector("#page").scrollWidth>document.querySelector("#page").clientWidth+1'):fail(f'mobile horizontal overflow {path} p{i+1}')
  page.set_viewport_size({'width':1366,'height':768})
 # Equivalent and invalid input checks at the same API used by all standalone pages.
 cases=[('0.5','1/2','right'),('1/sqrt(2)','sqrt(2)/2','right'),('√2/2','sqrt(2)/2','right'),('x²−5x+9',{'type':'expression','value':'x^2-5*x+9'},'right'),('log_2(3)','log(3)/log(2)','right'),('ln(7)/ln(5)','log(7)/log(5)','right'),('log_(1/2)(4)','-2','right'),('(2,inf) U (-inf,-2)',{'type':'interval','value':'(-inf,-2)U(2,inf)'},'right'),('[0,1]',{'type':'interval','value':'[0,1)'},'wrong'),('R',{'type':'interval','value':'(-inf,inf)'},'right'),('[0,1]U[1,2]',{'type':'interval','value':'[0,2]'},'right'),('(-inf,0)U(0,inf)',{'type':'interval','value':'(-inf,inf)'},'wrong'),('window.alert(1)','1','format'),('NaN','1','format')]
 for val,key,want in cases:
  got=page.evaluate('a=>grade(a[0],a[1])',[val,key])
  if got!=want:fail(f'equivalence {val} expected {want} got {got}')
 # Arrow key in an answer field must not turn the page; edits reset feedback.
 page.evaluate('()=>{index=DATA.pages.findIndex(p=>p.kind==="练习");show()}')
 i=page.evaluate('index');inp=page.locator('input[data-j]').first;inp.focus();inp.press('ArrowLeft')
 if page.evaluate('index')!=i:fail('input arrow changed page')
 inp.fill('999999');page.locator('#check').click();inp.fill('')
 if page.locator('.entry[data-mark="wrong"]').count():fail('editing did not clear marking')
 page.locator('#next').focus();page.keyboard.press('ArrowRight')
 if page.evaluate('index')!=i+1:fail('arrow navigation')
 # Hub search + file links and teacher anchor resolution.
 page.goto((OUT/'index.html').as_uri())
 page.locator('#search').fill('6.11')
 if page.locator('.chapter-card:visible').count()!=1:fail('hub syllabus search')
 if not page.locator('#chapter-06').is_visible():fail('hub returned incorrect chapter')
 page.locator('#search').fill('inverse')
 if not page.locator('#chapter-02').is_visible():fail('hub English search')
 page.locator('#search').fill('不存在的课程xyz')
 if not page.locator('#empty').is_visible():fail('hub empty state')
 page.locator('#search').fill('')
 page.screenshot(path='/tmp/math-course-build/hub-desktop.png',full_page=True)
 for file in [OUT/'index.html']+[OUT/c/'index.html' for c in sorted({x['chapter'] for x in M})]+[OUT/c/'teacher-guide.html' for c in sorted({x['chapter'] for x in M})]+[OUT/c/'sources.html' for c in sorted({x['chapter'] for x in M})]:
  page.goto(file.as_uri())
  for width,height in [(1366,768),(390,844)]:
   page.set_viewport_size({'width':width,'height':height})
   if page.evaluate('document.documentElement.scrollWidth>innerWidth+1'):fail(f'static overflow {file}')
 # Check every local link in courseware, including existing chapter files.
 for file in OUT.rglob('*.html'):
  if '_build' in file.parts:continue
  s=re.sub(r'<script\b[^>]*>[\s\S]*?</script>','',file.read_text())
  for href in re.findall(r'href=["\']([^"\']+)',s):
   if href.startswith(('http:','https:','mailto:','javascript:')):continue
   if '${' in href:continue
   parts=urllib.parse.urlsplit(href);target=(file.parent/urllib.parse.unquote(parts.path)).resolve() if parts.path else file
   count['links']+=1
   if not target.exists():fail(f'broken link {file.relative_to(ROOT)} -> {href}')
   elif parts.fragment and target.suffix=='.html' and not parts.fragment.startswith('page='):
    fragment=urllib.parse.unquote(parts.fragment)
    if not re.search(r'id=["\']'+re.escape(fragment)+r'["\']',target.read_text()):fail(f'broken anchor {file} -> {href}')
 # Representative screenshots.
 for rel,num,screen in [('06-analytic-geometry/08-regions-and-linear-programming.html',2,'region'),('02-functions/08-logarithms.html',4,'logarithms'),('05-vectors/papers/03-complex.html',2,'complex'),('07-inequalities/06-proving-inequalities.html',6,'proof')]:
  page.goto((OUT/rel).as_uri());page.evaluate('(i)=>{index=i;show()}',num)
  page.set_viewport_size({'width':1366,'height':768});page.screenshot(path=f'/tmp/math-course-build/{screen}-desktop.png')
  page.set_viewport_size({'width':390,'height':844});page.screenshot(path=f'/tmp/math-course-build/{screen}-mobile.png')
 browser.close()
report=dict(counts=count,errors=errors)
Path('/tmp/math-course-build/browser-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
sys.exit(bool(errors))
