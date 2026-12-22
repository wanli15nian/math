"""Generate self-contained Chapter 1 slides, answer views, plan and catalogs."""
from pathlib import Path
import re
from html import escape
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
.callout strong+[lang=en]{font-size:.77em;margin-left:.45em}
.page p,.guide .q p{line-height:1.5;margin:.35em 0}
.page .callout p+p,.guide .callout p+p{margin-top:.35em}
.paired{display:grid;grid-template-columns:5.1em minmax(0,1fr);align-items:baseline}
.paired span:first-child{white-space:nowrap}
.page .callout:has(p:nth-of-type(5)) p{margin-block:.14em}
.page:has(>p:nth-of-type(7))>p{margin:.22em 0;line-height:1.4}
.page:has(>p:nth-of-type(9))>p{font-size:.9em}
.page .tag{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
[lang=en]{font-weight:400;color:var(--muted);letter-spacing:0}
.page table{background:var(--white);font-size:.79em;line-height:1.38}
.page td,.page th{padding:.26em .6em}
.page:has(table) .callout p{margin-block:.16em}
.page figure,.q figure{max-width:490px;margin:12px auto}
.cover{min-height:100%;display:flex;flex-direction:column;justify-content:center}
.cover [lang=en]{font-size:22px;line-height:1.45;margin-bottom:18px}
.cover h1{margin:4px 0;font-size:clamp(36px,4.4vw,60px)}
.cover .tabs{margin:18px 0}.tabs{display:flex;gap:8px;flex-wrap:wrap}
.tabs a{padding:7px 16px;font-size:17px;border-radius:7px}
.tabs a{background:var(--wash);text-decoration:none}
.marking button{color:white;background:var(--accent)}
.marking button:hover:not(:disabled){background:#10594e}
.line{display:inline-block;width:3.35em;border-bottom:1.5px solid currentColor}
details.reveal{margin-top:20px;border-top:1px solid var(--line);padding-top:12px}
details.reveal summary{color:var(--accent);font-size:18px;font-weight:600}
details.reveal .solution{font-size:.87em}
.solution{background:var(--wash);border-radius:8px;padding:12px 18px;margin:12px 0}
.solution p,.guide .q .solution p{margin:.22em 0}
.solution p+strong,.method p+strong{display:block;margin-top:.8em}
.guide .q{overflow-wrap:anywhere}.guide .q h3{margin-top:0}
.guide .q .body{font-size:19px}.guide .q .body p{margin:.45em 0}
.guide .q .callout{margin:10px 0}
.guide .solution{background:none;padding:0}
.guide .solution strong{color:var(--accent)}.guide h2{scroll-margin:18px}
.guide .method{border-left:4px solid #85b996}
.cup{min-height:100%;display:grid;place-items:center}.cup svg{width:124px}
.headerlinks{font-size:15px}.deck header nav{flex:1;justify-content:flex-end}
.deck header strong{white-space:nowrap}
.catalog .card small{font-variant-numeric:tabular-nums}
.catalog .card h2{font-size:24px}.catalog .card p{margin-bottom:0}
.catalog .chapter{border-bottom:1px solid var(--line);padding-bottom:20px}
.catalog .chapter h1{margin-bottom:5px}.source td{min-width:90px}.source td:nth-child(3){min-width:220px}
@media(min-width:701px) and (max-height:880px){
 .deck main{padding-block:14px}.page{font-size:clamp(21px,1.85vw,25px)}
 .page h1{font-size:36px;margin-bottom:.4em}.page p{margin:.3em 0}.page .callout{margin:12px 0}
 .page td,.page th{padding-block:.18em}
 .page:has(>figure) p{margin-block:.22em}
 .page:has(>p:nth-of-type(7)) .work-note{padding-top:6px}
 .page:has(>p:nth-of-type(7)) details.reveal{margin-top:8px;padding-top:7px}
 .page figure{max-width:420px;margin-block:8px}
}
@media(max-width:700px){
 .paired{grid-template-columns:4.5em minmax(0,1fr)}
 .page{font-size:20px}.page h1{font-size:28px}.page .tag{gap:6px;font-size:14px}
 .deck header strong{white-space:normal}.deck header nav{flex:auto;font-size:13px}
 .page table{font-size:16px}.page td,.page th{padding:6px}.page .callout{padding:10px 14px}
 .tabs a{font-size:15px;padding:7px 10px}.deck footer{gap:6px}
 .deck footer select{max-width:50vw;flex:1;min-width:40px}.controls{flex:0 0 auto;gap:7px}
 .deck footer button{padding:8px 10px}.cover [lang=en]{font-size:19px}
}
"""
CSS += """
.entry input.short{width:3.1em}
.entry input.word{width:6.3em}
.entry input.condition{width:10.5em}
.entry input.medium{width:10em}
.entry input.wide{width:14em}
.page p:has(input[data-group]){display:flex;flex-wrap:wrap;gap:6px}
.implication strong{display:inline-block;min-width:4em}
.entry{position:relative;gap:0}
.entry b{position:absolute;right:5px;pointer-events:none;font-size:14px}
.entry[data-mark="pending"] b{inset-inline:0;text-align:center;color:var(--muted)}
.entry:is([data-mark="right"],[data-mark="wrong"]) input{padding-right:20px}
.entry[data-mark="wrong"] b{color:#9b351d}
.entry[data-mark="right"] b{color:#166f61}
form .note{margin:10px 0;line-height:1.5}
.palette{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:12px 0}
.palette button{font-size:18px;line-height:1.25;min-width:37px;padding:5px 9px}
.palette button:hover{background:#e1efe7}
form .marking{margin-top:14px}
form.dense,form.extended{font-size:min(1em,max(18px,2.75vh))}
.page form:is(.dense,.extended) p{margin:.24em 0;line-height:1.42}
form:is(.dense,.extended) .entry{margin-block:.05em}
form:is(.dense,.extended) input{padding-block:3px}
.parts,.venn-inputs{display:grid;grid-template-columns:1fr 1fr;gap:4%;align-items:start}
.parts>div,.venn-inputs>div{min-width:0}
.parts>div+div{border-left:1px solid var(--line);padding-left:1em}
.parts .entry input.wide{width:11.5em}
.extended .parts>div:first-child p:has(input){display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap}
form.extended{font-size:clamp(17px,1.48vw,21px)}
.page .venn-inputs figure{width:100%;margin:auto}
.page:has(form.extended) details.reveal{margin-top:12px;padding-top:8px}
@media(max-width:950px){.parts,.venn-inputs{display:block}
 .parts>div+div{border:0;padding:0;margin-top:1em}
 .page .venn-inputs figure{margin:10px auto}}
@media(max-width:700px){
 .deck{grid-template-columns:minmax(0,1fr)}
 .deck footer select{width:0;min-width:0;max-width:none}
 .deck footer button{padding:7px}
 .deck .controls{gap:4px;font-size:14px}
 .page form p.implication{margin:.6em 0}
 .implication span{display:block}
 .implication input.wide{max-width:calc(100vw - 135px)}
 form .entry input{max-width:60vw}
 .entry input.wide{width:12em}
 .entry input.condition{width:9.5em}
 .palette button{min-width:32px;padding-inline:6px;font-size:17px}
 .palette{gap:4px}
 .page form p{line-height:1.6}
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
""" + Path(__file__).with_name('sets_logic_check.js').read_text('utf8') + r"""
 openPage();
}
"""


def save(name, title, content, js='', *, extra_css=''):
    html = ('<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title} · 集合与简易逻辑</title><style>{CSS}{extra_css}</style></head><body>'
            f'{content}'+(f'<script>{js}</script>' if js else '')+'</body></html>\n')
    (OUT/name).write_text(html, encoding='utf8')


def source(p):
    code, ref = p['src'].split(' ',1)
    if code == '指定':
        return '课件规划.md#6-题源与查重', f'课堂指定命题 · {ref}'
    if code == '旧版':
        return '../../courseware/01-sets-and-logic/01-sets-and-elements.html', f'原课件《集合与元素》· {ref}'
    if code == '旧版02':
        return '../../courseware/01-sets-and-logic/02-subsets.html', f'原课件《集合之间的关系》· {ref}'
    key, pages = code[0], code[1:]
    pg = int(pages.split('-')[0])
    lecture = (1 if pg<10 else 2) if key=='A' else (1 if key in 'BCF' else 2)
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
    kinds, answers, tools, notes = set(), set(), [], []
    for j, item in enumerate(p['keys'], 1):
        if ':' in item:
            kind, key = item.split(':', 1)
        else:
            key = item
            kind = '数值' if key.isdigit() else '数集' if key[0] in 'NZQR' else '文字'
        if kind == '区域':
            # Match the postfix complement token used by clean() in the region parser.
            key = key.replace('ᶜ', "'")
        kinds.add(kind)
        answers.add(key)
        mode = 'numeric' if kind == '数值' else 'text'
        group = f' data-group="{kind}"' if kind == '表示' else ''
        label = f'{p["title"]}第 {j} 空'
        size = {'区间':'medium', '范围':'wide', '集合':'medium', '区域':'medium',
                '逻辑':'wide', '式':'wide', '表示':'word', '反例':'word'}.get(kind,'')
        if (kind == '集合' and len(key)>8) or (kind == '区间' and '∪' in key):
            size='wide'
        if kind=='命题':
            size='short'
        if key in ('充分不必要','必要不充分','充要','既不充分也不必要'):
            size='condition'
        if key in ('∀','∃','≥','≤','>','<','或','且','∈','∉','⊆','⊇','真','假','对','错'):
            size='short'
        entry = (f'<label class="entry"><input class="{size}" type="text" inputmode="{mode}" '
                 f'data-kind="{kind}" data-key="{escape(key)}"{group} aria-label="{label}" '
                 f'autocomplete="off" spellcheck="false" maxlength="96"><b></b></label>')
        body = body.replace('@',entry,1)
    if '数集' in kinds:
        notes.append('可用大写字母输入，上标写在字母后面。')
    if '表示' in kinds:
        notes.append('名称的先后顺序不限，每个名称只填一次。')
    if '集合' in kinds:
        notes.append('花括号内只填元素，多个元素用逗号隔开。')
    if '区间' in kinds:
        notes.append('区间请写出两端的括号。')
    if '序号' in kinds:
        notes.append('用数字填写，多个序号用逗号隔开。')
    if '反例' in kinds:
        notes.append('两个整数用逗号隔开。')
    if '范围' in kinds:
        notes.append('可填含变量的不等式或区间。')
        tools.extend('≤≥或∪∞')
    if answers & {'必要不充分','充分不必要','充要','既不充分也不必要'}:
        notes.append('填“充分不必要”“必要不充分”“充要”或“既不充分也不必要”。')
    if '命题' in kinds:
        tools.extend(['p','q','¬p','¬q'] if '¬p' in answers else ['p','q'])
    if '必要' in answers:
        tools.extend(['充分','必要'])
    if answers == {'是','假'}:
        tools.extend(['是','不是'])
    if '区域' in kinds:
        notes.append('全集为 U，补集用右上角的 ᶜ 表示。')
        tools.extend('ABU∪∩∖ᶜ()')
    if '逻辑' in kinds:
        tools.extend('pq¬∧∨()')
    if '式' in kinds:
        notes.append('用式子填空，平方可输入 ^2。' if '真' in answers else '用式子填空，连接词用“且”或“或”。')
        tools.extend('=≠≥≤<>²' if '真' in answers else '=≠且或')
    if answers & {'∈','∉'}:
        tools.extend('∈∉')
    if '⊇' in answers:
        tools.extend('⊆⊇')
    if '⊆' in answers:
        tools.extend('⊆⊊')
    if '关系' in kinds:
        tools.extend('PQ⊊=')
    if '区间' in kinds and any('∞' in key for key in answers):
        tools.extend('∞')
    if answers & {'∃','∀'}:
        tools.extend('∀∃')
    if '数值' in kinds and answers & {'<','≤','>','≥'}:
        notes.append('第一空填不等号，第二空填数字。')
        tools.extend('<≤>≥')
    elif answers == {'<','≤'}:
        tools.extend('<≤')
    elif answers & {'≤','≥','>'}:
        tools.extend('≤≥<>')
    if '或' in answers:
        tools.extend('且或')
    if '区间' in kinds:
        tools.extend(sym for sym in '∞∪' if any(sym in key for key in answers))
    if answers & {'对','错'}:
        tools.extend('对错')
    if answers & {'真','假'}:
        tools.extend('真假')
    layout = 'awards' if '逻辑' in kinds else 'dense' if len(p['keys'])>=6 or ('区间' in kinds and '集合' in kinds) else ''
    if '集合' in kinds and '区间' in kinds:
        one,two=body.split('<p>（2）',1)
        body=f'<div class="parts"><div>{one}</div><div><p>（2）{two}</div></div>'
    if '区域' in kinds or ('区间' in kinds and '<figure>' in body):
        text,fig=body.split('<figure>',1)
        body=f'<div class="venn-inputs"><div>{text}</div><figure>{fig}</div>'
    if '式' in kinds:
        body=re.sub(r'<p>(逆命题|否命题|逆否命题)　+(若 [^。]*?，)(则 [^。]*?。)</p>',
                    r'<p class="implication"><strong>\1</strong><span>\2</span><span>\3</span></p>',body)
    hint=''.join(f'<div class="note">{line}</div>' for line in notes)
    palette=''
    if tools:
        buttons=''.join(f'<button type="button" data-insert="{escape(sym)}">{escape(sym)}</button>'
                        for sym in dict.fromkeys(tools))
        palette=f'<div class="palette" role="group" aria-label="插入符号">{buttons}</div>'
    check_label = '检查填空' if p.get('paper') else '检查本题'
    return (f'<form class="{layout}">{body}{hint}{palette}<div class="marking">'
            f'<button type="submit">{check_label}</button><span role="status"></span></div></form>')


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
        tag = p.get('tag', kind+(f'　·　{g["title"]}' if not training else ''))
        if p.get('en'):
            tag += f'<span lang="en">{p["en"]}</span>'
        extra = ''
        if 'answer' in p and kind != '思考' and (d['show_answers'] or p.get('paper')):
            if kind=='练习' and not p['keys']:
                extra = '<div class="work-note">请在纸上作答，再展开核对。</div>'
            extra += '<details class="reveal"><summary>查看答案</summary>'+solution(p)+'</details>'
        pages.append(f'<section class="page" hidden><div class="tag">{tag}</div><h1>{heading}</h1>{question(p)}{extra}</section>')
        prompt = p['body'].replace('@','<span class="line"></span>')
        notes = solution(p) if 'answer' in p else ''
        if 'teacher_note' in p:
            notes += '<div class="solution"><strong>讲解补充</strong>'+lines(p['teacher_note'])+'</div>'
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
    # Include specialized answer checks only in the lessons that use them.
    script = re.sub(r'^  // optional:(\S+)\n(.*?)^  // end optional\n',
                    lambda m: m[2] if f'data-kind="{m[1]}"' in body else '', SCRIPT, flags=re.M|re.S)
    save(slug+'.html',title,body,script,extra_css=d.get('css', '')+''.join(p.get('css', '') for _,p in numbered))


def count(deck,kind='练习'):
    return sum(p['kind']==kind for p in deck['pages'])


def card(d):
    slug = d['slug']
    return (f'<a class="card" href="{slug}.html"><small>{slug[:2]}　·　{count(d)} 题'
            f'　·　{len(d["pages"])+1} 页</small><h2>{d["title"]}</h2><p>{d["goal"]}</p></a>')


def catalogs(total):
    body = f"""<main class="catalog"><a class="back" href="../index.html">← 课程目录</a>
    <header class="chapter"><small>第 1 章　/　Sets and simple logic</small>
    <h1>集合与简易逻辑</h1><p class="lead">读出符号的意思，也把自己的想法准确地写出来。</p>
    <div class="small">6 份课件　·　{total} 道练习</div></header>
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


def planning(total):
    basic = total-count(lessons[-1])
    thoughts = sum(count(d, "思考") for d in lessons)
    blanks = sum(len(p.get("keys", [])) for d in lessons for p in d["pages"])
    plan = [f"""# 第 1 章　集合与简易逻辑

## 1. 全章安排

全章按已确认的[原五课](../../courseware/01-sets-and-logic/index.html)内容安排，6 课均已制作。基础过关 5 课 {basic} 题，分类题型 1 课 {total-basic} 题，本章不设跨章综合题。实际共 **{total} 道练习**，另有 **{thoughts} 道思考题**。同一题干的多空或多问合计 1 题。

第 01 课先认识元素，学习用不同方法表示集合。第 02 课比较两个集合，第 03 课用名单、韦恩图和数轴做集合运算。第 04 课把“同时满足”“至少满足一项”和否定写成逻辑表达式。第 05 课分别检验两个推理方向。第 06 课按解法分组，练习从不同问法中识别相同的数学关系。

|编号与课名|各节内容与练习题号|页数|练习|思考|
|---|---|---:|---:|---:|"""]
    for d in lessons:
        sections = []
        for j, g in enumerate(d["groups"], 1):
            group_pages = [(i, p) for i, p in enumerate(d["pages"], 2) if p["group"] == j]
            nums = [p["n"] for _, p in group_pages if "src" in p]
            span = f'{nums[0]}—{nums[-1]}' if len(nums) > 1 else str(nums[0])
            sections.append(f'[{g["title"]}]({d["slug"]}.html#page={group_pages[0][0]})（{span}）')
        plan.append(f'|[{d["slug"][:2]} {d["title"]}]({d["slug"]}.html)|{"<br>".join(sections)}|{len(d["pages"])+1}|{count(d)}|{count(d,"思考")}|')
    plan.append(f"""
点击节名可打开该节首页。[题源索引](sources.html)可按题号查看练习与原题出处。第 03 课的 18 道练习已逐题复核所属小节、答案和解析。

- 全章共 {blanks} 个在线填空，支持逐空判分、修改重试和翻页保留作答。第 02、06 课可逐题展开答案。第 01、03、04 课只显示判分结果。
- 第 05 课每节 6 题。第 5、15、17 题包含纸笔改写，第 18 题包含纸笔证明，这四题可展开答案核对。第 10、16 题按条件检查学生给出的整数反例。各课的老师入口均提供完整答案和解析。
- 未注明时，数值变量按实数讨论，ℕ 包含 0。

## 2. 考纲与真题

对照 2018—2026 年分类合集学生版和历年合集教师版，未见直接以整套集合运算或充要条件分类为核心的题。2026.05.31 Q6 借集合限定计数范围，2021.05.30 Q5 要辨认一真一假，2023.03.19 Q16 要逐句检验真假。仅用于分析语言需求，均留作测试。以下是教学对应，不能据此断定以后不考。

|考纲|要做出的判断|课次与训练|
|---|---|---|
|1.1 集合的含义与表示|条件能否确定成员，重复和顺序是否影响集合|01 集合、常见数集、区间，02 子集与真子集，06 第一组|
|1.2 元素关系|对象是否在给定范围且满足条件|01 集合、常见数集，02 子集与真子集|
|1.3 集合语言与韦恩图|能否把文字写成集合符号，从名单落点，再看区域写条件|02 子集与真子集、全集与空集，03 韦恩图、交集与并集，补集与差集，06 第一组|
|1.4 子集、全集、空集|每个元素是否都在另一集合，补集的讨论范围是什么|02、03，06 第二组|
|1.5 集合运算|共同、至少一边、范围内其余，端点能否取到|03，06 第一、二组|
|1.6 逻辑联结词|读真值表，用“且”“或”“非”表达集合条件，区分“不都”和“都不”|04 第一节第 2—6 题|
|1.7 充分和必要|两个方向各能否推出，能否举出合格的反例|05，06 第三组|

第四课第二、三节用量词读写集合条件、构造反例和否定命题。量词、逆否命题、子集计数和区间记号属于教学补充。未另设参数分类、命题变形技巧或竞赛推理专题。

## 3. 基础过关
""")
    for d in lessons[:-1]:
        plan += [f'### {d["slug"][:2]}　{d["title"]}', '', '先修要求　'+d['prior'], '',
                 '|组别|引入和目标|简单题|难题（题号）|思考|','|---|---|---:|---:|---:|']
        for j,g in enumerate(d['groups'],1):
            items = [p for p in d['pages'] if p['group']==j]
            hard = [p["n"] for p in items if p.get("hard")]
            hard_label = f'{len(hard)}（{"、".join(map(str, hard))}）' if hard else '0'
            plan.append(f'|{j} {g["title"]}|{g["intro"]}|{sum("src" in p for p in items)-len(hard)}|{hard_label}|{sum(p["kind"]=="思考" for p in items)}|')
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
- 第 1 讲变式 1 第 2 题与配套基础题组练 4 重合，取主教材。例 4 的 M、P 与所问 M、N 不一致，舍去。第 2 讲例 1（1）选①和③，省去语意不完整的②和涉及函数单调性的④。配套第 2 讲基础题组练 2 的参考答案忽略可取 C = A，未选。
- 01-01、01-08 分别取第 1 讲变式 1 第 1 题的独立判断①、②。01-02 沿用原课件的五个数，只要求列举集合。01-03 至 01-05 沿用原课件的数值和设问，用描述法练习无序性、属于关系和取值条件。
- 01-06 取教材第 3 页变式 2 第 2 题中的集合 M，把整数条件写成文字，按知识点一第 3 项判断有限集和无限集。01-09 沿用原课件第 4 题，练习从描述法转为列举法。01-11 再用绝对值描述相同的整数范围，练习求出不同的函数值。
- 01-13 保留第 1 讲知识点一第 7 项的区间填空。01-14 至 01-17 沿用同一设问，依次取教材第 6 页、第 8 页的集合以及配套高效演练第 3 页综合题组练第 2 题的选项 B、第 1 题解析中的集合 M。01-18 取同一配套材料第 2 页基础题组练第 5 题解析中的区间，反向补全集合的描述。
- 02-05、02-10 分别取第 1 讲变式 1 第 1 题的独立判断③、④。与 01-01、01-08 同题不同设问。配套讲义思考辨析（1）同样考查竖线左边的对象，不再选用。
- 02-07、02-08 根据课堂指定命题“全集是自己的子集”和“全集是子集的子集”设置。先在 ⊆ 和 ⊊ 中选择，再用具体反例判断“每一个”。
- 02-09 沿用原课件《集合之间的关系》第 2 题的两个集合，按课堂要求改为填“是”或“不是”，判断它们是否为空集。
- 02-12 与 01-14 共用第 1 讲变式 5 第 1 题。第一课只把 B 写成区间，本课保留完整的包含条件求 a 的范围。配套考点二例 1（2）也需考虑空集，不再重复。
- 02-13 与 02-14 最后得到同一集合。前者直接数子集，后者先从描述法筛选正整数，再排除集合本身。配套考点二例 1（1）化简后与 02-15 的条件相同，未选。
- 03-04 与 03-06 分别练习从并集反推缺少的元素、从交集等式反推包含关系。03-07 保留第 1 讲知识点三第 3 项的描述法，留空两个归属符号。本课用 Aᶜ 表示 A 在已知全集中的补集。
- 03-10、03-15 分别取配套讲义第 5—6 页例 2 的两道独立原题，分别练习有限集和区间。03-13 把交集写成描述法。03-16 和 03-04 取自讲义第 6 页例 3 的两道独立原题，分别由交集非空求参数范围、由并集求元素。03-17 保留教材第 6 页例题 5 第 2 题的两问，按一个题干计数。03-18 保留原图中两侧的阴影。01-18 只取其解析中的区间练习不等号，未给出阴影或运算条件。
- 04-01 取教材第 11 页例题 1（1）①，请求句无需改写或判断真假。04-02 用第 12 页真值表的第三行反推真假。04-03 用同页并集和交集的描述法填空。04-04 保留点集交集的计数问题。04-05 为对照“且”“或”的否定，补用配套第 1 讲补集性质中的两个公式，改写为描述法。
- 04-06 和 04-17 分别取第 2 讲第 13 页例题 2（1）、（2），题干和设问独立。
- 04-07 取教材第 17 页课后巩固 4 选项 C，用集合描述法写出 x² = x 的条件，找出不满足 x = 1 的解。04-08 补用配套第 2 讲高效演练第 2 页第 7 题选项 A，找一组整数作反例。两题只取对应判断，提前练习找反例，不要求判断充分条件或必要条件。
- 04-09 取第 10 页的量词用语。04-10 对照子集与真子集，用量词补全条件，和 02-02 的包含符号填空不同。
- 04-11 取变式 1-2 ①，省去含两个变量的②。04-12 保留教材的序号填空。04-13 把“能否确定归属”改写成存在命题和全称命题，按一道题计。04-14 将原题的“若 a ∈ S，必有”写成全称量词。
- 04-15、04-16 去掉选项，分别从文字和符号写出否定。配套第 2 讲补充三种问法，04-18 识别换了变量名称的否定，04-19 从否定还原原命题，04-20 保留原题的参数范围设问，先填出为真的否定命题。
- 05-01、05-13 按主教材第 15、14 页的定义填空。05-04 补用诗句辨认必要条件。05-05 取第 11 页例题 1（1）③，明确“数”按实数理解，与 04-01 的请求句分开训练。05-06 取第 17 页课后巩固 4 的 A，拆成“只要”和“只有”两句话判断，和 04-07 的 C 不同。
- 05-10 取配套第 2 讲基础题组练 7 的 D，保留绝对值比较，要求分别检验两个方向。04-08 只取 A 的平方比较练一个方向。05-12 补用同一讲第 11 题，保留两问，要求判断端点能否取等。
- 05-15、05-17 只练逆命题和逆否命题，省去未单独讲授的否命题。05-16 补用不等式讲义的判断题，明确分母非零，填写逆否命题并用同一组数检验。05-18 保留四个命题的计数，直接列出第三个命题，要求用逆否证明说明理由。
- 直接用容斥原理求并集人数暂缺合适的独立练习。用两组名单讲解，03-04 从并集的元素个数反推有无重叠。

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
            plan.append(f'|[{num}]({d["slug"]}.html#page={i})|[{label}]({url})|{use}|')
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
    for deck in lessons:
        make_deck(deck)
    planning(total)
    catalogs(total)
    print(len(lessons),total)
