from common import *
import shutil
from functions_data import C as F
from vectors_data import C as V
from geometry_data import C as G
from inequalities_data import C as N
CHAPTERS=[F,V,G,N]
ADVANCED_LESSONS = {
    '10-exponential-logarithmic-equations',
    '06-intersections-and-tangency',
    '06-proving-inequalities',
}
from teaching import apply as apply_teaching
apply_teaching(CHAPTERS)
# Preserve authored markup, but escape mathematical '<' so a<b is never an HTML tag.
ALLOWED_TAG=re.compile(r'''</?(?:p|br|b|strong|em|i|span|div|small|sup|sub|figure|figcaption|svg|title|defs|clipPath|rect|path|text|circle|g|marker|pattern|polygon|line)(?:\s+[A-Za-z_:][-\w:.]*(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s<>]+))?)*\s*/?>''')
def math_html(s):
 return re.sub('<',lambda m:'<' if ALLOWED_TAG.match(s,m.start()) else '&lt;',s)
for ch in CHAPTERS:
 for ps in [l['pages'] for l in ch['lessons']]+[p[3] for p in ch['papers']]:
  for p in ps:
   for field in ['body','art','text','solution','mistake','pre','purpose']:
    if field in p:p[field]=math_html(p[field])
   if 'hints' in p:p['hints']=[math_html(h) for h in p['hints']]
HERE=Path(__file__).resolve().parent
CSS=(HERE/'style.css').read_text();JS=(HERE/'deck.js').read_text()
# Copy the already vendored algebra library for reproducible standalone builds.
lib=HERE/'nerdamer.js'
if not lib.exists():
 s=(OUT/'04-sequences/01-sequences-and-terms.html').read_text()
 lib.write_text(re.search(r'<script>(var nerdamer=.*?)</script>',s,re.S)[1])
ALGEBRA=lib.read_text()
shutil.copyfile(OUT/'04-sequences/THIRD-PARTY-LICENSE.txt',HERE/'THIRD-PARTY-LICENSE.txt')
def wrap(title,body,script='',deck=False):
 return '<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(title)+'</title><style>'+CSS+'</style></head><body'+(' class="deck"' if deck else '')+'>'+body+(('<script>'+script+'</script>') if script else '')+'</body></html>\n'
def jsjson(x):return json.dumps(x,ensure_ascii=False).replace('</','<\\/')
def display_key(k):
 if isinstance(k,dict):s=k.get('value',k.get('accept',[''])[0])
 else:s=k
 return html.escape(str(s).replace('-inf','−∞').replace('inf','+∞').replace('U','∪').replace('sqrt','√').replace('pi','π').replace('log(','ln('))
def keyline(keys):return '；'.join(f'第{i+1}空：<strong>{display_key(k)}</strong>' for i,k in enumerate(keys))
def assign(pages):
 n=0
 for p in pages:
  if p['kind']=='练习':n+=1;p['qnum']=n;p['title']=f'第 {n:02d} 题'
 return n

def write_deck(C,slug,title,sub,ids,pages,paper=False):
 n=assign(pages);base='../' if paper else './';home='../../' if paper else '../'
 cover=S('课件' if not paper else '分类练习',title,f'<p class="subtitle">{sub}</p><p class="small">第 {C["n"]} 章 · {html.escape(C["en"])}'+(' · 考纲 '+ '、'.join(ids) if ids else '')+f'</p><div class="callout"><p>共 {n} 道填空题。先独立思考，在纸上保留简要演算。</p><p>每题填写后按回车或“检查本题”。可修改后再次检查，翻页保留本次作答。</p></div><p class="small">用左右方向键或下方按钮翻页，也可从目录跳转。刷新或关闭页面后，本次作答清空。</p><p class="cover-links"><a href="{base}index.html">本章目录</a>　<a href="{home}index.html">课程总入口</a></p>')
 data=dict(slug=slug,title=title,teacher=base+'teacher-guide.html',pages=[cover]+pages)
 body=f'<header><strong>第 {C["n"]} 章 · {title}</strong><nav aria-label="课程导航"><a href="{home}index.html">总入口</a><a href="{base}index.html">本章目录</a><button id="cover">封面</button><a id="teacher-link" href="{base}teacher-guide.html#{slug}" target="_blank" rel="noopener">老师入口 ↗</a></nav></header><main id="page" tabindex="-1" aria-label="当前页面"></main><footer><nav aria-label="翻页"><button id="prev">← 上一页</button><button id="next">下一页 →</button></nav><div class="controls"><select id="jump" aria-label="选择页面"></select><span id="count" aria-live="polite"></span></div></footer><noscript>请启用浏览器的 JavaScript 以使用翻页和逐题检查。老师指导页面可直接阅读。</noscript>'
 path=OUT/C['slug']/('papers' if paper else '')/(slug+'.html')
 path.parent.mkdir(exist_ok=True,parents=True)
 path.write_text(wrap(f'第{C["n"]}章 · {title}',body,ALGEBRA+'\nconst DATA='+jsjson(data)+';\n'+JS,True))
 return data

# Equal coordinate scales for the circle illustration.
circle='''<figure><svg viewBox="0 0 430 320" role="img" aria-label="圆心C为1负1，半径2的圆，两个坐标方向刻度相同"><path d="M35 110H400M150 300V20" stroke="#78958b" fill="none"/><circle cx="200" cy="160" r="100" stroke="#147d73" stroke-width="3" fill="none"/><path d="M200 160L300 160" stroke="#b6582d" stroke-width="2"/><circle cx="200" cy="160" r="4" fill="#147d73"/><g font-size="16"><text x="210" y="186">C(1,−1)</text><text x="235" y="150">r=2</text><text x="134" y="103">O</text><text x="402" y="116">x</text><text x="160" y="25">y</text><text x="194" y="104">1</text><text x="294" y="104">3</text><text x="125" y="164">−1</text><text x="125" y="264">−3</text></g></svg></figure>'''
G['lessons'][4]['pages'][1]['art']=circle
G['lessons'][6]['pages'][0]['art']='''<figure><svg viewBox="0 0 440 300" role="img" aria-label="圆上一点由半径r和从水平正向逆时针旋转的参数t确定"><circle cx="200" cy="155" r="110" stroke="#147d73" fill="none" stroke-width="2"/><path d="M55 155H400M200 280V25" stroke="#b7c5be"/><path d="M200 155L277.78 77.22" stroke="#b6582d" stroke-width="3"/><path d="M238 155A38 38 0 0 0 226.87 128.13" stroke="#b6582d" stroke-width="2" fill="none"/><path d="M277.78 77.22V155" stroke="#b7c5be" stroke-dasharray="5 5"/><g font-size="17"><text x="170" y="179">C(a,b)</text><text x="283" y="71">P(x,y)</text><text x="233" y="141">t</text><text x="229" y="106">r</text><text x="228" y="181">r cos t</text></g></svg><figcaption>从圆心出发，水平位移 r cos t，竖直位移 r sin t。</figcaption></figure>'''

# Read all syllabus rows; preserve numbering and English vocabulary.
syllabus=(ROOT/'course-prompts/scie-a1-math-syllabus.md').read_text()
topics={}
for line in syllabus.splitlines():
 m=re.match(r'\| (\d+\.\d+) \| (.*?) \| (.*?) \| (.*?) \|',line)
 if m:topics[m[1]]=dict(id=m[1],zh=m[2],en=m[3])
assert len(topics)==89
all_decks=[]
for C in CHAPTERS:
 folder=OUT/C['slug'];folder.mkdir(exist_ok=True)
 cards={'基础': [], '进阶': []};guides=[];plan=[];coverage={}
 for i,L in enumerate(C['lessons'],1):
  data=write_deck(C,L['slug'],L['title'],L['sub'],L['ids'],L['pages']);all_decks.append((C['slug'],L['slug'],False,data))
  for id in L['ids']:coverage[id]=L['slug']
  category = '进阶' if L['slug'] in ADVANCED_LESSONS else '基础'
  cards[category].append(f'<a class="card" href="{L["slug"]}.html"><small>{i:02d} · 考纲 {"、".join(L["ids"])}</small><h2>{L["title"]}</h2><p>{L["sub"]}</p></a>')
  plan.append(f'<tr><td><a href="{L["slug"]}.html">{i:02d} {L["title"]}</a></td><td>{"、".join(L["ids"])}</td><td>{L["sub"]}</td><td>{L["goal"]}</td></tr>')
  guides.append(f'<section id="{L["slug"]}"><h2>{i:02d} · {L["title"]}</h2><p><a href="{L["slug"]}.html">打开学生课件</a></p><p><strong>目标与完成标准：</strong>{L["goal"]}。</p><p><strong>前置知识：</strong>{L["pre"]}。</p><p><strong>教学起点：</strong>先用本课定义页中的具体例子说明对象与符号；请学生给一个符合定义的例子和一个不符合的例子，再进入练习。</p><p><strong>题组安排：</strong>第1—2题检查基本理解；第3—4题独立尝试，再讨论共同关系；后面的结论或方法页讲清适用条件；第5题检查迁移。题量可随学生进度调整。</p><div class="callout"><strong>题组后讨论与追问：</strong>{L["discussion"]}</div><p><strong>课后检查：</strong>遮住公式，请学生用自己的话解释本课结论的条件；改变一个数字或边界后再独立完成，并说明原理由是否仍适用。</p>')
  for p in L['pages']:
   if p['kind']=='练习':guides.append((L['slug'],p))
  guides.append('</section>')
 papers=[]
 for slug,title,sub,qs in C['papers']:
  data=write_deck(C,slug,title,sub,[],qs,True);all_decks.append((C['slug'],slug,True,data))
  papers.append(f'<a class="card" href="papers/{slug}.html"><h2>{title}</h2><p>{len(qs)} 题 · {sub}</p></a>')
  guides.append(f'<section id="{slug}"><h2>{title}</h2><p><a href="papers/{slug}.html">打开学生习题卷</a></p><p>{sub}。按主要困难归类：简单题练基本判断；难题寻找关键关系；复杂题整理条件和多步计算；综合题调用其他章节知识。</p><p>先让学生独立作答，再按“关注条件—推进一步—完整解析”的顺序给提示。每组结束请学生解释哪些条件不可删去；综合题先核对下列逐题前置知识。</p>')
  for p in qs:guides.append((slug,p))
  guides.append('</section>')
 guide_html=[]
 for g in guides:
  if isinstance(g,str):guide_html.append(g);continue
  slug,p=g
  guide_html.append(f'<article class="q" id="{slug}-q{p["qnum"]}"><h3>第 {p["qnum"]:02d} 题</h3><div class="prompt">{p["text"].replace("___", "<span class=blank-print>　</span>")}</div><p class="small"><strong>用途：</strong>{p["purpose"]}。<strong>前置：</strong>{p["pre"]}。</p><details><summary>一级提示 · 关注条件</summary><p>{p["hints"][0]}</p></details><details><summary>二级提示 · 推进一步</summary><p>{p["hints"][1]}</p></details><details><summary>参考答案与关键推理</summary><p class="answer">{keyline(p["keys"])}</p><p>{p["solution"]}</p><p><strong>检查与误区：</strong>{p["mistake"]}</p></details><p class="small"><strong>来源：</strong>{p["source"]}。代码对应的文件见<a href="sources.html#references">资料说明</a>。</p></article>')
 nav=''.join(f'<a href="#{l["slug"]}">{i:02d} {l["title"]}</a>' for i,l in enumerate(C['lessons'],1))+''.join(f'<a href="#{p[0]}">{p[1]}</a>' for p in C['papers'])
 guide=f'<main class="catalog guide"><a class="back" href="index.html">← 本章目录</a><h1>第 {C["n"]} 章 · 老师教学指导</h1><p>先听学生说明自己的思路，再逐级给出当前需要的提示。答题框的自动检查只核对最终结果，不能代替演算与证明。</p><nav class="teacher-nav" aria-label="老师指导目录">{nav}</nav>'+''.join(guide_html)+'</main>'
 (folder/'teacher-guide.html').write_text(wrap(C['title']+' · 老师指导',guide))
 table=''
 for id in sorted(coverage,key=lambda t:int(t.split('.')[1])):
  t=topics[id];table+=f'<tr><td>{id}</td><td>{t["zh"]}<br><small lang="en">{t["en"]}</small></td><td><a href="{coverage[id]}.html">{next(l["title"] for l in C["lessons"] if l["slug"]==coverage[id])}</a></td></tr>'
 groups = ''.join(f'<h2 class="section-title">{name}</h2><nav class="grid" aria-label="{name}">{"".join(items)}</nav>'
                  for name, items in cards.items() if items)
 index=f'<main class="catalog"><a class="back" href="../index.html">← 数学课程总入口</a><header><small>深国交 A1 数学 · 第 {C["n"]} 章</small><h1>{C["title"]}</h1><p class="lead" lang="en">{C["en"]}</p><p>{len(C["lessons"])} 课 · {sum(p["kind"]=="练习" for l in C["lessons"] for p in l["pages"])} 道课堂练习 · 4 份题卷，共 30 题</p></header>{groups}<h2 class="section-title">习题集</h2><nav class="grid practice" aria-label="习题集">'+''.join(papers)+'</nav><h2 class="section-title">老师资料</h2><div class="site-links"><a href="teacher-guide.html">教学指导、答案与分级提示</a><a href="sources.html">课次规划与资料说明</a></div><details style="margin-top:26px"><summary>逐项查看考纲与课程对应</summary><div class="table-scroll"><table><thead><tr><th>编号</th><th>知识点 / English</th><th>课程</th></tr></thead><tbody>'+table+'</tbody></table></div></details><footer>每个课件和练习卷可独立离线打开。方向键或按钮翻页，回车检查本题。老师指导在独立页面打开。</footer></main>'
 (folder/'index.html').write_text(wrap(f'第{C["n"]}章 · {C["title"]}',index))
 C['coverage']=coverage;C['plan_html']=''.join(plan)
 shutil.copyfile(HERE/'THIRD-PARTY-LICENSE.txt',folder/'THIRD-PARTY-LICENSE.txt')

# Local reference catalog, with direct source and converted links.
refs={}
for code,folder,prefix in [('3','03-函数概念与基本初等函数',7),('6','06-平面向量、复数',3),('9','09-平面解析几何',4),('2','02-不等式',3),('8','08-立体几何与空间向量',5)]:
 for n in range(1,prefix+1):
  if code=='8' and n!=5:continue
  p=next(p for p in (ROOT/'reference/高考教材'/folder).glob(f'第{n}讲*.pdf') if '课件' not in p.name and '高效' not in p.name)
  refs[f'{code}-{n}']=p
for C in CHAPTERS:
 codes={'2':[f'3-{i}' for i in range(1,8)],'5':['6-1','6-2','6-3','8-5'],'6':['9-1','9-2','9-3','9-4'],'7':['2-1','2-2','2-3']}[str(C['n'])]
 rows=[]
 for code in codes:
  p=refs[code];base=p.parent
  related=sorted(base.glob(p.name[:3]+'*.pdf'))
  links=' · '.join(f'<a href="../../{r.relative_to(ROOT).as_posix()}">{"配套练习" if "高效" in r.name else "课件转换版" if "课件" in r.name else "讲义转换版"}</a>' for r in related)
  orig=Path(str(p).replace('/pdf/','/source/')).with_suffix('.doc')
  if orig.exists():links+=f' · <a href="../../{orig.relative_to(ROOT).as_posix()}">原始 DOC</a>'
  ppt=orig.with_suffix('.ppt')
  if ppt.exists():links+=f' · <a href="../../{ppt.relative_to(ROOT).as_posix()}">原始 PPT</a>'
  rows.append(f'<tr><td>{code}</td><td>{p.stem}</td><td>{links}</td></tr>')
 additions={2:'映射、复合函数的独立定义与输入限制、一般反函数及定义域交换，按考纲补充。原讲义的周期性综合、导数解法未纳入考试主线。',5:'位置向量与平移向量、内外分的统一参数表示按考纲补充；配套空间资料中的平面法向量、线面角与面面证明不列为本章要求。',6:'圆的参数方程、二元一次不等式区域、线性规划按考纲补充。保留直线与 y=x² 相切的简单重根例子，不引入圆锥曲线的系统知识。',7:'一次不等式组、二元一次不等式组与含绝对值不等式补充完整概念与练习；不等式证明以平方非负、作差和均值不等式为主。'}[C['n']]
 inventory=[]
 for base in sorted({refs[c].parent for c in codes}):
  for p in sorted(base.glob('*.pdf')):
   if base.name.startswith('08-') and not p.name.startswith(('第5讲','第6讲')):continue
   inventory.append(f'<li><a href="../../{p.relative_to(ROOT).as_posix()}">{base.name} / {p.name}</a></li>')
 sources=f'<main class="catalog guide"><a class="back" href="index.html">← 本章目录</a><h1>课次规划与资料说明</h1><p>依据 <a href="../../course-prompts/math-course-prompt.md">数学课程提示词</a> 与 <a href="../../course-prompts/scie-a1-math-syllabus.md">按章节整理的 A1 考纲</a>。考试范围的版本为2025年1月修订；不把资料中的国内高考拓展自动当作深国交考试要求。</p><h2>课次与完成标准</h2><div class="table-scroll"><table><thead><tr><th>课次</th><th>考纲</th><th>核心内容</th><th>完成标准</th></tr></thead><tbody>{C["plan_html"]}</tbody></table></div><h2 id="references">资料代码与文件</h2><p>老师指导中的“3-1”等代码采用参考教材的章—讲编号，不是本课程章号；页码均指链接 PDF 的文件页码。讲义后的基础、综合题组与同讲《高效演练分层突破》有重复，选题按实际数学条件去重。</p><div class="table-scroll"><table><thead><tr><th>代码</th><th>讲义</th><th>原件与转换版</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div><h2>搜集与核对记录</h2><p>递归清点 tmp/source 与 reference/高考教材，并对全部205份 PDF 提取正文用于跨章节定位；当前 reference 下没有实际存在的压缩包。对本章采用的讲义内容与题目核对数学条件，部分公式回看 PDF 图像。</p><p>阅读限制：自动提取的正文有分式、根号、上下标错位；并非全部原始 DOC/PPT 与图像型课件都完成逐页视觉核验，不能把目录中的所有文件记为已通读。未确认的原题没有凭空恢复；新增题单独标注。</p><p>{additions}</p><p>题目标注“改编”时说明出处与主要变动；保留数学条件后将选择题转为填空题。未直接采用原题的引入题、变式和考纲补充题标为“新增”。多选题不作为选择题保留。</p><details><summary>已定位的相关目录文件清单（不等于逐页阅读记录）</summary><ul>{"".join(inventory)}</ul></details><h2>使用与检查</h2><p>课件和练习卷将样式、题目与判题程序全部内嵌，打开单个 HTML 即可离线使用。老师指导与学生页分开。表达式按精确代数关系核对，区间核对端点及开闭；无法识别的输入会提示改写格式或由老师复核，不以数值抽样判断恒等。</p><p>自动批改不代替证明、图像与演算。最终验证项目与运行方式见本目录 README；生成源文件在 <a href="../_build/README.md">构建说明</a>。</p><p>代数核对使用已有课件随附的 Nerdamer，<a href="THIRD-PARTY-LICENSE.txt">许可证</a>。</p></main>'
 (OUT/C['slug']/'sources.html').write_text(wrap(C['title']+' · 资料说明',sources))

# Automatically map existing lesson cards to their syllabus IDs.
maptopic={};chapter_dirs={}
for p in sorted(OUT.glob('[0-9][0-9]-*/index.html')):
 n=int(p.parent.name[:2]);chapter_dirs[n]=p.parent.name
 if n in [2,5,6,7]:continue
 for href,content in re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>',p.read_text()):
  if 'papers/' in href or not re.search(r'(?:^|/)\d\d-',href):continue
  plain=re.sub('<[^>]*>',' ',content)
  for a,b in re.findall(r'(\d+\.\d+)\s*[–—-]\s*(\d+\.\d+)',plain):
   prefix=a.split('.')[0]
   for k in range(int(a.split('.')[1]),int(b.split('.')[1])+1):maptopic.setdefault(f'{prefix}.{k}',p.parent.name+'/'+href.removeprefix('./'))
  for id in re.findall(r'\b\d+\.\d+\b',plain):maptopic.setdefault(id,p.parent.name+'/'+href.removeprefix('./'))
for C in CHAPTERS:
 for id,slug in C['coverage'].items():maptopic[id]=C['slug']+'/'+slug+'.html'
assert all(id in maptopic for id in topics if not id.startswith('10.'))
names={int(m[0]):(m[1],m[2]) for m in re.findall(r'^\| (\d+) \| ([^|]+) \| ([^|]+) \| \d+ \|',syllabus,re.M)}
briefs={1:'集合与元素、子集、韦恩图和集合运算；逻辑联结词，充分与必要条件。',2:'函数与映射、复合、奇偶、单调与最值；图像、幂、指数、对数、反函数及相关方程与不等式。',3:'弧度与三角比；恒等式、图像、方程；三角形面积、正弦与余弦定理。',4:'数列、通项与递推；等差、等比及前n项和；实际应用与其他有限求和。',5:'二维和三维向量；坐标、位置与平移；加减数乘、模、数量积、夹角、平行垂直和定比分点。',6:'直线方程、交点与距离；圆的三种方程；相切与重根；平面区域、简单线性规划。',7:'不等式性质；一次与二次不等式、不等式组、绝对值；均值不等式及证明。',8:'分类与分步计数；排列组合及应用；二项式定理、通项与系数性质。',9:'等可能结果的概率；互斥与对立事件；独立事件和乘法公式。',10:'空间图形的表面积与体积；空间点的向量表示；两条直线的夹角。'}
hubcards=[]
for n,(name,en) in names.items():
 ts=[t for id,t in topics.items() if id.startswith(str(n)+'.')]
 ready=n in chapter_dirs
 link=f'<a href="{chapter_dirs[n]}/index.html">进入第 {n:02d} 章课程 →</a>' if ready else '<span class="status pending">待制作 · 尚无章节课程</span>'
 li=[]
 for t in ts:
  label=f'{t["id"]} {t["zh"]}'
  li.append('<li>'+ (f'<a href="{maptopic[t["id"]]}">{label}</a>' if t['id'] in maptopic else label)+f'<br><span class="small" lang="en">{t["en"]}</span></li>')
 search=html.escape(' '.join([str(n),name,en,briefs[n]]+[t['id']+' '+t['zh']+' '+t['en'] for t in ts]),quote=True)
 hubcards.append(f'<article class="card chapter-card" id="chapter-{n:02d}" data-search="{search}"><small>CHAPTER {n:02d} · {len(ts)} 个知识点</small><h2>{name}</h2><p class="small" lang="en">{en}</p><p>{briefs[n]}</p><p>{link}</p><details><summary>考纲知识点与对应课程</summary><ul class="topic-list">{"".join(li)}</ul></details></article>')
hub=f'<main class="catalog"><header><small>深国交 A1 · 数学课程</small><h1>考试大纲与课程导航</h1><p class="lead">按章节查课程，也可搜索知识点、考纲编号或英文术语。</p><div class="callout"><strong>70 分钟 · 100 分 · 闭卷笔试 · 英文填空题 · 不使用计算器</strong><br>答题卡只填最终答案；试卷上保留简要演算。考纲依据：2025年1月修订的 A1 考生手册。</div><p class="small">完整大纲共10章、89个知识点；当前第1—9章有课程，第10章待制作。这里的“精炼大纲”是课程查找摘要，详细范围以原文为准。</p><div class="site-links"><a href="../course-prompts/scie-a1-math-syllabus.md">完整分章大纲</a><a href="../exam/深国交2025秋季招生考试-A1考生手册.pdf">考生手册原文 PDF</a><a href="../checklist/深国交A1数学考纲-知识点核对表.html">知识点核对表</a></div></header><label for="search"><strong>查找课程</strong></label><input id="search" class="search" type="search" placeholder="例如：对数、定比分点、6.11、inverse" autocomplete="off"><p id="search-status" class="small" role="status">显示全部 10 章</p><div id="chapters" class="grid">'+''.join(hubcards)+'</div><p class="empty" id="empty" hidden>未找到对应内容，请换一个知识点或章节名。</p><footer>课堂课件先讲概念与结论，再独立练习；各章习题集提供简单、难、复杂、综合四种题卷。课件可直接离线打开。第6章作图约定：严格不等式画虚线，给不要的区域涂阴影。</footer></main>'
hubjs="""const search=document.querySelector('#search'),cards=[...document.querySelectorAll('.chapter-card')];function filter(){const term=search.value.trim().toLowerCase();let n=0;cards.forEach(c=>{const yes=c.dataset.search.toLowerCase().includes(term);c.hidden=!yes;if(yes)n++;if(term&&yes)c.querySelector('details').open=true;else if(!term)c.querySelector('details').open=false});document.querySelector('#search-status').textContent=term?`找到 ${n} 个相关章节`:'显示全部 10 章';document.querySelector('#empty').hidden=n>0;}search.addEventListener('input',filter);"""
(OUT/'index.html').write_text(wrap('深国交 A1 数学 · 考试大纲与课程导航',hub,hubjs))
# Add a visible return link to existing chapter indexes, without touching their lessons.
for n,folder in chapter_dirs.items():
 if n in [2,5,6,7]:continue
 p=OUT/folder/'index.html';s=p.read_text()
 if 'data-course-hub' not in s:s=re.sub(r'(<main\b[^>]*>)',r'\1<a data-course-hub href="../index.html" style="display:inline-block;padding:6px 0;margin-bottom:16px;border:0;background:none;font-size:15px">← 数学课程总入口</a>',s,count=1);p.write_text(s)
# Build metadata supports validation without parsing the algebra library.
manifest=[dict(chapter=c,slug=s,paper=p,data=d) for c,s,p,d in all_decks]
(HERE/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
for C in CHAPTERS:
 count=sum(p['kind']=='练习' for l in C['lessons'] for p in l['pages'])
 (OUT/C['slug']/'README.md').write_text(f'''# 第{C['n']}章：{C['title']}

从 [章节目录](index.html) 或 [课程总入口](../index.html) 打开。

包含 {len(C['lessons'])} 课、{count} 道课堂练习；简单10题、难8题、复杂6题、综合6题。考纲编号：{'、'.join(C['coverage'])}。

每个课件和习题卷独立离线运行；方向键、按钮或页面目录翻页；回车检查整题，修改后可重查。翻页保留当前作答，刷新后清空。答案与提示在独立的 [老师指导](teacher-guide.html)，另附 [课次规划与资料说明](sources.html)。

表达式填写精确值，例如 `sqrt(2)/2`、`ln(3)/ln(2)`；区间可写 `[0,1)U(2,inf)`。空白、错误和无法识别分别提示；无法识别不会自动判为数学错误。

生成与验证方式见 [构建说明](../_build/README.md)。资料阅读限制已在资料说明中逐项说明，不把未核验的原件记作已读。
''')
print('Generated',len(CHAPTERS),'chapters,',sum(len(c['lessons']) for c in CHAPTERS),'lessons,',len(all_decks),'decks,',sum(len([p for p in x[3]['pages'] if p['kind']=='练习']) for x in all_decks),'questions')
