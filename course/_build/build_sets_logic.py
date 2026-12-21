"""Generate self-contained Chapter 1 slides, answer views, plan and catalogs."""
from pathlib import Path
import re
from sets_logic_data import BOOKS, lessons, lines

COURSE = Path(__file__).resolve().parents[1]
OUT = COURSE / '01-sets-and-logic'
OUT.mkdir(exist_ok=True)
CSS = (COURSE.parent / 'courseware/_build/style.css').read_text('utf8') + """
.deck main{padding-block:clamp(16px,3.7vh,40px)}
.page{font-size:clamp(21px,2vw,28px);line-height:1.58;overflow-wrap:anywhere}
.page h1{font-size:clamp(30px,3.25vw,44px);margin-bottom:.55em}
.page .callout p:first-child,.q p:first-child{margin-top:0}
.page .callout p:last-child,.q p:last-child{margin-bottom:0}
.page .callout{border-color:#77b696;padding:13px 20px}
.page .tag{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
[lang=en]{font-weight:400;color:var(--muted);letter-spacing:0}
.page table{background:var(--white);font-size:.77em}
.page td,.page th{padding:.42em .6em}
.page figure,.q figure{max-width:490px;margin:12px auto}
.cover{min-height:100%;display:flex;flex-direction:column;justify-content:center}
.cover [lang=en]{font-size:22px;line-height:1.45;margin-bottom:18px}
.cover h1{margin:4px 0;font-size:clamp(36px,4.4vw,60px)}
.cover .tabs{margin:18px 0}.tabs{display:flex;gap:8px;flex-wrap:wrap}
.tabs button,.tabs a{padding:7px 16px;font-size:17px;border-radius:7px}
.tabs a{background:var(--wash);text-decoration:none}
.tabs button[aria-pressed=true],.marking button{color:white;background:var(--accent)}
.switch{margin:20px 0}.switch .tabs{justify-content:center}
.view{margin-top:12px;text-align:center}.view th,.view td{text-align:center}
.view p{margin:.25em 0;font-size:.95em}
.line{display:inline-block;width:3.35em;border-bottom:1.5px solid currentColor}
details.reveal{margin-top:20px;border-top:1px solid var(--line);padding-top:12px}
details.reveal summary{color:var(--accent);font-size:18px;font-weight:600}
details.reveal .solution{font-size:.87em}
.solution{background:var(--wash);border-radius:8px;padding:12px 18px;margin:12px 0}
.solution p{margin:.25em 0}
.guide .q{overflow-wrap:anywhere}.guide .q h3{margin-top:0}
.guide .q .body{font-size:19px}.guide .q .body p{margin:.45em 0}
.guide .q .callout{margin:10px 0}.guide .view[hidden]{display:block!important}
.guide .tabs{display:none}.guide .view{padding:8px 0;border-bottom:1px solid var(--line)}
.guide .view figure{max-width:345px}.guide .solution{background:none;padding:0}
.guide .solution strong{color:var(--accent)}.guide h2{scroll-margin:18px}
.guide .method{border-left:4px solid #85b996}
.cup{min-height:100%;display:grid;place-items:center}.cup svg{width:124px}
.headerlinks{font-size:15px}.deck header nav{flex:1;justify-content:flex-end}
.deck header strong{white-space:nowrap}
.catalog .card small{font-variant-numeric:tabular-nums}
.catalog .card h2{font-size:24px}.catalog .card p{margin-bottom:0}
.catalog .chapter{border-bottom:1px solid var(--line);padding-bottom:20px}
.catalog .chapter h1{margin-bottom:5px}.source td{min-width:90px}.source td:nth-child(3){min-width:220px}
@media(min-width:701px) and (max-height:820px){
 .deck main{padding-block:17px}.page{font-size:clamp(21px,1.85vw,25px)}
 .page h1{font-size:36px}.page p{margin:.44em 0}.page .callout,.switch{margin:13px 0}
 .page figure{max-width:420px;margin-block:8px}
}
@media(max-width:700px){
 .page{font-size:20px}.page h1{font-size:28px}.page .tag{gap:6px;font-size:14px}
 .deck header strong{white-space:normal}.deck header nav{flex:auto;font-size:13px}
 .page table{font-size:16px}.page td,.page th{padding:6px}.page .callout{padding:10px 14px}
 .tabs button,.tabs a{font-size:15px;padding:7px 10px}.deck footer{gap:6px}
 .deck footer select{max-width:50vw;flex:1;min-width:40px}.controls{flex:0 0 auto;gap:7px}
 .deck footer button{padding:8px 10px}.cover [lang=en]{font-size:19px}
}
"""
CUP = """<section class="cup" aria-label="休息"><svg viewBox="0 0 120 120" fill="none" aria-hidden="true">
<path d="M15 46H91V72Q91 94 69 94H37Q15 94 15 72Z M91 54H99C118 54 115 81 91 81 M8 102H104
M42 36C33 27 49 21 42 12 M62 36C53 26 69 18 62 7" fill="none" stroke="#789487" stroke-width="2.5" stroke-linecap="round"/></svg></section>"""
SCRIPT = r"""
const $=s=>document.querySelector(s);
const answers=new URLSearchParams(location.search).has('teacher');
if(answers){
 document.title+=' · 参考答案';
 $('#slides').remove();
 $('#answers').hidden=false;
 const scroll=()=>document.getElementById(location.hash.slice(1))?.scrollIntoView();
 requestAnimationFrame(scroll);
}else{
 $('#answers').remove();
 const pages=[...document.querySelectorAll('#page>section')], jump=$('#jump');
 function show(n){
  const i=Math.min(pages.length-1,Math.max(0,n));
  pages.forEach((p,j)=>p.hidden=i!==j);
  jump.selectedIndex=i;
  $('#count').textContent=(i+1)+' / '+pages.length;
  $('#prev').disabled=i===0;
  $('#next').disabled=i===pages.length-1;
  $('#teacher-link').href='?teacher=1#'+(pages[i].classList.contains('page')&&i?'p'+(i+1):'answers');
  $('#page').scrollTop=0;
  try{history.replaceState(null,'','#page='+(i+1))}catch{}
 }
 function openPage(){show(Number(location.hash.match(/^#page=(\d+)$/)?.[1]||1)-1)}
 window.addEventListener('hashchange',openPage);
 jump.onchange=()=>{show(jump.selectedIndex);jump.blur()};
 $('#prev').onclick=()=>show(jump.selectedIndex-1);
 $('#next').onclick=()=>show(jump.selectedIndex+1);
 $('#cover').onclick=()=>show(0);
 document.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey||e.target.matches('input,select,textarea'))return;
  if(['ArrowLeft','ArrowRight'].includes(e.key)){
   e.preventDefault();show(jump.selectedIndex+(e.key==='ArrowRight'?1:-1));
  }
 });
 document.querySelectorAll('.switch').forEach(box=>{
  const buttons=[...box.querySelectorAll('button')];
  buttons.forEach((b,i)=>b.onclick=()=>{
   buttons.forEach((el,j)=>el.setAttribute('aria-pressed',String(i===j)));
   box.querySelectorAll('.view').forEach((v,j)=>v.hidden=i!==j);
  });
 });
 document.querySelectorAll('form').forEach(form=>{
  const inputs=[...form.querySelectorAll('input')], status=form.querySelector('[role=status]');
  form.onsubmit=e=>{
   e.preventDefault();
   let correct=0;
   inputs.forEach(el=>{
    const value=el.value.normalize('NFKC').trim();
    const ok=/^[+]?\d+(?:\.0+)?$/.test(value)&&Number(value)===Number(el.dataset.key);
    const mark=!value?'pending':ok?'right':'wrong';
    el.parentNode.dataset.mark=mark;
    el.setAttribute('aria-invalid',String(mark==='wrong'));
    el.nextElementSibling.textContent={right:'✓',wrong:'×',pending:'未填'}[mark];
    if(ok)correct++;
   });
   status.textContent=correct===inputs.length?'回答正确':'请再检查一下。';
  };
  inputs.forEach(el=>el.oninput=()=>{
   el.parentNode.dataset.mark='';el.nextElementSibling.textContent='';
   el.removeAttribute('aria-invalid');status.textContent='';
  });
 });
 openPage();
}
"""


def save(name, title, content, js=''):
    html = ('<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title} · 集合与简易逻辑</title><style>{CSS}</style></head><body>'
            f'{content}'+(f'<script>{js}</script>' if js else '')+'</body></html>\n')
    (OUT/name).write_text(html, encoding='utf8')


def source(p):
    code, ref = p['src'].split(' ',1)
    key, pages = code[0], code[1:]
    pg = int(pages.split('-')[0])
    lecture = (1 if pg<10 else 2) if key=='A' else (1 if key in 'BC' else 2)
    file = BOOKS[key]
    url = f'../../reference/{file}#page={pg+(key=="A" and pg<=8)}'
    return url, f'{file.split("/")[-1]} · 第{lecture}讲 · 第{pages}页 · {ref}'


def cite(p):
    url, label = source(p)
    return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'


def solution(p):
    return ('<div class="solution"><strong>答案</strong>'+lines(p['answer'])+
            '<strong>解析</strong>'+lines(p['why'])+'</div>')


def question(p):
    if not p.get('keys'):
        return p['body']
    body = p['body']
    for j,key in enumerate(p['keys'],1):
        entry = (f'<label class="entry"><input type="text" inputmode="numeric" data-key="{key}" '
                 f'aria-label="{p["title"]}第 {j} 空" autocomplete="off" maxlength="12"><b></b></label>')
        body = body.replace('@',entry,1)
    return f'<form>{body}<div class="marking"><button>检查本题</button><span role="status"></span></div></form>'


def make_deck(d):
    title, slug = d['title'], d['slug']
    groups = d['groups']
    training = bool(groups[0]['method'])
    part = '分类题型' if training else '基础过关'
    numbered = list(enumerate(d['pages'],2))
    starts = [next(i for i,p in numbered if p['group']==j and p['kind']!='休息') for j in range(1,len(groups)+1)]
    links = ''.join(f'<a href="#page={i}">{g["title"]}</a>' for i,g in zip(starts,groups))
    nav = ''.join(f'<a href="#g{j}">{g["title"]}</a>' for j,g in enumerate(groups,1))
    pages = [f"""<section class="page cover"><div class="tag">第 1 章　/　{part}　{slug[:2]}</div>
    <h1>{title}</h1><div lang="en">{d['en']}</div><p>{d['goal']}</p><div class="tabs">{links}</div></section>"""]
    options = ['<option>1 · 封面</option>']
    guide = [f'<main hidden class="catalog guide" id="answers"><a class="back" href="{slug}.html">← 学生课件</a>'
             f'<h1>{title} · 参考答案</h1><nav class="teacher-nav">{nav}</nav>']
    for i,p in numbered:
        kind, heading = p['kind'], p['title']
        options.append(f'<option>{i} · {kind}'+('' if kind=='休息' else f' · {heading}')+'</option>')
        if kind=='休息':
            pages.append(CUP)
            continue
        j = p['group']
        g = groups[j-1]
        if i in starts:
            guide.append(f'<h2 id="g{j}">{j}　{g["title"]}</h2>')
            if g['method']:
                name,*parts = g['method']
                guide.append(f'<article class="q method"><h3>{name}</h3>'+''.join(
                    f'<strong>{h}</strong>{lines(t)}' for h,t in zip(['适用条件与原理','例子','逐题用法','易错处'],parts))+'</article>')
        tag = kind+(f'　·　{g["title"]}' if not training else '')
        if p.get('en'):
            tag += f'<span lang="en">{p["en"]}</span>'
        extra = ''
        if 'answer' in p:
            if kind=='练习' and not p['keys']:
                extra = '<div class="work-note">请在纸上作答，再展开核对。</div>'
            extra += '<details class="reveal"><summary>查看答案</summary>'+solution(p)+'</details>'
        pages.append(f'<section class="page" hidden><div class="tag">{tag}</div><h1>{heading}</h1>{question(p)}{extra}</section>')
        prompt = p['body'].replace('@','<span class="line"></span>')
        notes = solution(p) if 'answer' in p else ''
        if 'src' in p:
            notes += f'<div class="small">原题　{cite(p)}</div>'
        guide.append(f'<article class="q" id="p{i}"><h3>第 {i} 页　·　{kind}　{heading}</h3>'
                     f'<div class="body">{prompt}</div>{notes}</article>')
    body = f"""<div class="deck" id="slides"><header><strong>01　/　{slug[:2]}　{title}</strong>
    <nav><a href="index.html">本章目录</a><button type="button" id="cover">封面</button>
    <a target="_blank" rel="noopener" id="teacher-link" href="?teacher=1">老师入口 ↗</a></nav></header>
    <main id="page">{''.join(pages)}</main>
    <footer><select id="jump" aria-label="跳转到指定页">{''.join(options)}</select>
    <div class="controls"><button id="prev">上一页</button><span id="count" aria-live="polite"></span>
    <button id="next">下一页</button></div></footer></div>{''.join(guide)}</main>"""
    save(slug+'.html',title,body,SCRIPT)


def count(deck,kind='练习'):
    return sum(p['kind']==kind for p in deck['pages'])


def card(d):
    slug = d['slug']
    return (f'<a class="card" href="{slug}.html"><small>{slug[:2]}　·　{count(d)} 题'
            f'　·　{len(d["pages"])+1} 页</small><h2>{d["title"]}</h2><p>{d["goal"]}</p></a>')


def catalogs(total, thinking):
    body = f"""<main class="catalog"><a class="back" href="../index.html">← 课程目录</a>
    <header class="chapter"><small>第 1 章　/　Sets and simple logic</small>
    <h1>集合与简易逻辑</h1><p class="lead">读出符号的意思，也把自己的想法准确地写出来。</p>
    <div class="small">6 份课件　·　{total} 道练习　·　{thinking} 个思考问题</div></header>
    <h2 class="section-title">基础过关</h2><nav class="grid">{''.join(map(card,lessons[:-1]))}</nav>
    <h2 class="section-title">分类题型</h2><nav class="grid">{card(lessons[-1])}</nav>
    <h2 class="section-title">老师资料</h2><nav class="site-links"><a href="课件规划.md">课件规划</a>
    <a href="sources.html">题源索引</a></nav><footer>用左右方向键翻页，或从页码菜单跳转。每课的老师入口可打开当前页的讲解与答案。</footer></main>"""
    save('index.html','第 1 章',body)
    index = COURSE/'index.html'
    html = index.read_text('utf8')
    entry = (f'<a class="card" href="{OUT.name}/index.html"><small>第 1 章 · Sets and simple logic</small>'
             f'<h2>集合与简易逻辑</h2><p>基础过关、分类题型 · {len(lessons)} 个课件 · {total} 题</p></a>')
    updated,n = re.subn(f'<a class="card" href="{OUT.name}/index[.]html">.*?</a>',entry,html,flags=re.S)
    if not n:
        updated = html.replace('<nav class="grid">','<nav class="grid">'+entry,1)
    assert updated.count(entry)==1
    if updated!=html:
        index.write_text(updated,encoding='utf8')


def planning(total,thinking):
    basic = total-count(lessons[-1])
    plan = [f"""# 第 1 章　集合与简易逻辑

## 1. 全章安排

用户已确认以 A1 教材前两讲为基础，重在数学语言的读写。01—06 已制作，具体选题待教学审核。旧版保留在 courseware，新版沿用骰子和名单的例子，先区分属于与包含，再从集合过渡到推理。

本章按实际选题定稿，计划与交付一致。基础过关 5 课 {basic} 题，分类题型 1 课 {total-basic} 题，综合题 0 课 0 题。共 {total} 题，另有 {thinking} 个课堂思考问题。按独立题干计数，同一题的多空和连续设问合计一次。先让学生口述，再写符号，最后从符号读回原话。未注明时，数值变量按实数讨论，ℕ 包含 0。

|编号与课名|核心问题|练习|思考|
|---|---|---:|---:|"""]
    for d in lessons:
        plan.append(f'|[{d["slug"][:2]} {d["title"]}]({d["slug"]}.html)|{d["goal"]}|{count(d)}|{count(d,"思考")}|')
    plan.append("""
先分清对象和集合，才好比较两个集合。先用名单理解同时满足、至少满足一项和取反，再把它们移到命题上。最后用集合包含解释能否推出，回到自然语言。

## 2. 考纲与真题

对照 2018—2026 年分类合集学生版和历年合集教师版，未见直接以整套集合运算或充要条件分类为核心的题。2026.05.31 Q6 借集合限定计数范围，2021.05.30 Q5 要辨认一真一假，2023.03.19 Q16 要逐句检验真假。仅用于分析语言需求，均留作测试。以下是教学对应，不能据此断定以后不考。

|考纲|要做出的判断|课次与训练|
|---|---|---|
|1.1 集合的含义与表示|清单和条件是否选出相同对象|01 数集与表示，06 第一组|
|1.2 元素关系|对象是否在给定范围且满足条件|01 集合与归属，02 属于和包含|
|1.3 集合语言与韦恩图|能否从名单落点，再看区域写条件|03 交并与分区，06 第一组|
|1.4 子集、全集、空集|每个元素是否都在另一集合，补集的讨论范围是什么|02、03，06 第二组|
|1.5 集合运算|共同、至少一边、范围内其余，端点能否取到|03，06 第一、二组|
|1.6 逻辑联结词|分辨不都与都不，至少一个与恰好一个|04 命题与联结词、含量词的否定|
|1.7 充分和必要|两个方向各能否推出，能否举出合格的反例|05，06 第三组|

量词、逆否命题、子集计数和区间记号用于读懂教材，属于教学补充。未另设参数分类、命题变形技巧或竞赛推理专题。

## 3. 基础过关
""")
    for d in lessons[:-1]:
        plan += [f'### {d["slug"][:2]}　{d["title"]}', '', '先修要求　'+d['prior'], '',
                 '|组别|引入和目标|简单题|难题|思考|','|---|---|---:|---:|---:|']
        for j,g in enumerate(d['groups'],1):
            items = [p for p in d['pages'] if p['group']==j]
            plan.append(f'|{j} {g["title"]}|{g["intro"]}|{sum("src" in p for p in items)}|0|{sum(p["kind"]=="思考" for p in items)}|')
        plan.append('')
    plan.append('## 4. 分类题型\n')
    for j,g in enumerate(lessons[-1]['groups'],1):
        items = [p for p in lessons[-1]['pages'] if p['group']==j and 'src' in p]
        plan.extend([f'### 06-{j}　{g["title"]}（{len(items)} 题）','',g['intro']+g['method'][2]+' '+g['method'][3],''])
    plan.append("""第 3 题需要主动发现未给出的交集，列为难题。其余均为简单题，复杂题 0 道。各组的原理、例子及逐题讲法放在老师入口。

## 5. 习题集（综合题）

本章用于打好读写基础，不设跨章综合题或待确认候选。所选题均可用本章知识与初中代数完成。涉及 sin 的题只需否定不等号。

## 6. 题源与查重

主教材为 [textbook1.md](../../reference/深国交A1入学数学/A1教材/textbook1.md) 第 1、2 讲。页码按纸面编号，第 1 讲 PDF 页序比书页大 1，第 8 页后书页跳到第 10 页，第 2 讲页序与书页相同。配套材料按 PDF 页计，讲义与高效演练重复的题仅取一次。原题链接指向仓库中的本地文件，离线看题和答案只需要课件本身。

- 逐题对照原题和可用解析，主教材未附解析的题独立推算。知识点填空按原栏目列入练习。单选题保留独立题干，用填空或直接作答。独立出处和独立设问的条目按原编号定位。补齐原图转换时缺失的真子集符号，统一用 ⊊。
- 对照分类合集、教师版及 2018、2020、2023 模考可检索的题干。未发现条件与设问同时一致的测试题。模考图像及未能抽取的公式不能据此排除相似。
- 第 1 讲变式 1 第 2 题与配套基础题组练 4 重合，取主教材。例 4 的 M、P 与所问 M、N 不一致，舍去。第 2 讲例 1（1）含残缺语句，未用。配套第 2 讲基础题组练 2 的参考答案忽略可取 C = A，未选。
- 单纯的文字与列举法互译、四格真值判断、双向都不能推出等原题不足，安排为例子、图示和引导观察，不另编计分题。第 1 讲知识点一第 7 项未附唯一答案，列举四种常见表示，区间另作记法。

|课题号|教材、讲次、页码与原题|用途|
|---|---|---|""")
    rows = []
    seen = set()
    for d in lessons:
        for i,p in enumerate(d['pages'],2):
            if 'src' not in p:
                continue
            assert p['src'] not in seen
            seen.add(p['src'])
            url,label = source(p)
            assert (OUT/url.split('#')[0]).is_file()
            num = f'{d["slug"][:2]}-{p["n"]:02}'
            use = p['use'] or '主教材'
            plan.append(f'|{num}|[{label}]({url})|{use}|')
            rows.append(f'<tr><td><a href="{d["slug"]}.html#page={i}">{num}</a></td>'
                        f'<td>{d["groups"][p["group"]-1]["title"]}</td><td>{cite(p)}</td><td>{use}</td></tr>')
    assert len(seen)==total
    (OUT/'课件规划.md').write_text('\n'.join(plan)+'\n',encoding='utf8')
    save('sources.html','题源索引',f"""<main class="catalog"><a class="back" href="index.html">← 本章目录</a>
    <h1>题源索引</h1><p>共 {total} 题。点击题号回到课件，点击文件名查看原题。主教材标注书页，配套材料标注 PDF 页。</p>
    <div class="table-scroll"><table class="source"><thead><tr><th>题号</th><th>主题</th><th>原题位置</th><th>用途</th></tr></thead>
    <tbody>{''.join(rows)}</tbody></table></div></main>""")


if __name__=='__main__':
    total = sum(map(count, lessons))
    thinking = sum(count(d,'思考') for d in lessons)
    for deck in lessons:
        make_deck(deck)
    planning(total,thinking)
    catalogs(total,thinking)
    print(len(lessons),total,thinking)
