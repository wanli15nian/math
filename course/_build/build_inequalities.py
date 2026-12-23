"""Run with Python 3.10+ to rebuild the standalone inequalities lessons and indexes."""
from html import escape
from pathlib import Path
import re

from inequality_basics import GROUPS, PAGES
from inequality_nav import HEADER_CSS, header
import parabola
from inequality_sources import web_link
import solving
import means

HERE = Path(__file__).resolve().parent
COURSE = HERE.parent
OUT = COURSE / '07-inequalities'
BOOK = '../../reference/深国交A1入学数学/A1教材/textbook1.pdf'
SUPPLEMENT = '../../reference/pdf/02-不等式/第1讲　不等关系与不等式.pdf'


class Deck:
    """Build local slide, group and exercise numbers from the textbook groups."""

    def __init__(self, slug, title, english, description, groups, art):
        self.slug, self.title, self.english = slug, title, english
        self.description, self.art = description, art
        self.groups = [GROUPS[i-1] for i in groups]
        self.pages, self.questions = [], []
        self.slides = [dict(kind='封面', title=title, id=1)]
        for original in PAGES:
            group = original['group']
            if group not in groups or (group == groups[0] and original['kind'] == '休息'):
                continue
            p = dict(original, group=groups.index(group)+1)
            self.pages.append(p)
            if 'num' in p:
                self.questions.append(p)
                p['num'] = len(self.questions)
                p['title'] = f'第 {p["num"]:02} 题'
            if p['kind'] != '组':
                self.slides.append(p)
                p['id'] = len(self.slides)

    def toc(self):
        if len(self.groups) == 1:
            items = [(p['id'], p['title']) for p in self.slides[1:] if 'num' not in p]
            items.append((self.questions[0]['id'], '练习'))
        else:
            items = [(next(p['id'] for p in self.slides
                           if p.get('group') == i and p['kind'] != '休息'), name)
                     for i, name in enumerate(self.groups, 1)]
        return ''.join(f'<a href="#p{page}"><small>{n:02}</small>{name}</a>'
                       for n, (page, name) in enumerate(items, 1))


DECKS = [
    solving,
    Deck('03-inequalities.html', '不等式的基本性质', 'Properties of inequalities',
         '不等式的运算、取倒数、乘方与开方、求取值范围', [1], 'number-line'),
    means,
    parabola,
]


def inline(s):
    s = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', escape(s))
    # Stacked fractions in the derivation and in each group of choices.
    for part, num, denom in [('(4ac − b²)/(4a)', '4ac − b²', '4a'),
                             ('b²/(4a)', 'b²', '4a'), ('b/(2a)', 'b', '2a'),
                             ('1/(ab²)', '1', 'ab²'), ('1/(a²b)', '1', 'a²b'),
                             ('b/a', 'b', 'a'), ('a/b', 'a', 'b'),
                             ('3a/2', '3a', '2'), ('a/2', 'a', '2'),
                             ('1/a', '1', 'a'), ('1/b', '1', 'b'),
                             ('1/c', '1', 'c'), ('1/d', '1', 'd'),
                             ('c/a', 'c', 'a'), ('c/b', 'c', 'b')]:
        s = s.replace(part, f'<span class="frac"><span>{num}</span><span>{denom}</span></span>')
    for expr, radicand in [('(a + b)', '<mi>a</mi><mo>+</mo><mi>b</mi>'),
                           ('(ab)', '<mi>a</mi><mi>b</mi>'), ('a', '<mi>a</mi>'), ('b', '<mi>b</mi>')]:
        s = s.replace('√' + expr, f'<math><msqrt>{radicand}</msqrt></math>')
    return s


def lines(text, keys=(), teacher=False):
    html = []
    for line in text.strip().splitlines():
        parts = line[1:].split('|')
        if line.startswith('>'):
            assert all(t.strip() for t in parts), line
        if line.startswith('>'):
            html.append('<div class="box">' + ''.join(f'<p>{inline(t)}</p>' for t in parts) + '</div>')
        elif line.startswith(('=', ':', '!')):
            cls = {'=': 'fields', ':': 'options', '!': 'case'}[line[0]]
            html.append(f'<div class="{cls}">' + ''.join(f'<span>{inline(t)}</span>' for t in parts) + '</div>')
        elif line.startswith('~'):
            html.append(f'<p class="eq">{inline(line[1:])}</p>')
        else:
            html.append(f'<p>{inline(line)}</p>')
    it = iter(enumerate(keys, 1))

    def blank(_):
        n, k = next(it)
        cls = 'range' if k[0] in '[(' or k == 'empty' else 'short'
        if teacher:
            return f'<span class="blank {cls}"></span>'
        return (f'<label class="entry {cls}"><input data-key="{k}" aria-label="第 {n} 空" '
                'autocomplete="off" spellcheck="false"><b aria-live="polite"></b></label>')
    return re.sub(r'\?', blank, ''.join(html))


def graph(name):
    if name == 'number-line':
        return """<figure><svg viewBox="0 0 460 320" role="img" aria-label="数轴上 3 在 2 的右边，三分之一在二分之一的左边">
        <g fill="none" stroke="#59766e" stroke-width="2">
        <path d="M22 62H440l-10 -6m10 6 -10 6 M22 256H440l-10 -6m10 6 -10 6"/>
        <path d="M144 62L316 256" stroke="#087967" stroke-dasharray="6 6"/>
        <path d="M316 62L144 256" stroke="#bc4c24" stroke-dasharray="6 6"/></g>
        <g text-anchor="middle" font-family="Cambria,serif" font-size="32">
        <g fill="#087967"><circle cx="144" cy="62" r="8"/><text x="144" y="40">2</text>
        <circle cx="316" cy="256" r="8"/><text x="316" y="302">1/2</text></g>
        <g fill="#bc4c24"><circle cx="316" cy="62" r="8"/><text x="316" y="40">3</text>
        <circle cx="144" cy="256" r="8"/><text x="144" y="302">1/3</text></g></g>
        </svg></figure>"""
    return ''


def link(p):
    if 'web' in p:
        return web_link(p)
    if 'local_source' in p:
        return f'<span class="local-source">{escape(p["local_source"])}</span>'
    if 'document' in p:
        label, book = map(escape, p['document'])
        label += f' · PDF 第 {p["pdf"]} 页'
    elif 'reference' in p:
        name = p['reference']
        if name.startswith('https://'):
            book, label = escape(name), f'国中一年级数学 1 · 第 {p["printed"]} 页'
        else:
            book, label = f'../../reference/pdf/02-不等式/{name}.pdf', f'{name} · PDF 第 {p["pdf"]} 页'
    elif p['supplement']:
        book, label = SUPPLEMENT, f'不等关系与不等式 · PDF 第 {p["pdf"]} 页'
    else:
        book, label = BOOK, f'第一册 · 第 {p.get("lesson",3)} 讲 · 第 {p.get("printed",p["pdf"]+1)} 页'
    return f'<a href="{book}#page={p["pdf"]}" target="_blank" rel="noopener">{label} · {p["source"]} ↗</a>'


def solution(p):
    return f'<div class="box answer">{lines(p["answer"])}</div><h4>解析</h4>{lines(p["proof"])}'


def prompt(p, teacher=False):
    body = lines(p['prompt'], p['keys'], teacher)
    if not p['choices']:
        return body
    headings, *options = p['choices']
    head = ''.join(f'<th scope="col">{inline(h)}</th>' for h in headings)
    rows = []
    for letter, option in zip('ABCD', options, strict=True):
        name = letter if teacher else f'<button type="button" value="{letter}" aria-pressed="false">{letter}</button>'
        cells = ''.join(f'<td>{inline(v)}</td>' for v in option)
        rows.append(f'<tr><th scope="row">{name}</th>{cells}</tr>')
    return (body + '<table class="choice-table"><thead><tr><th scope="col">选项</th>' +
            head + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table>')


def slide(deck, p):
    i, kind = p['id'], p['kind']
    attr = f'id="p{i}" data-num="{p.get("num","")}" hidden'
    if kind == '休息':
        return f"""<section {attr} class="tea"><svg viewBox="0 0 122 120" width="112" role="img" aria-label="休息">
        <g fill="none" stroke="#719586" stroke-width="3" stroke-linecap="round">
        <path d="M18 48H94V66Q94 94 66 94H46Q18 94 18 66Z M94 55C121 48 121 82 92 79 M10 102H107"/>
        <path d="M41 37C51 27 30 23 42 12 M57 37C68 24 45 20 58 5 M73 37C83 27 62 23 74 12"/></g></svg></section>"""
    if hasattr(deck, 'render'):
        return deck.render(p)
    if kind == '封面':
        return f"""<section {attr} class="cover split"><div>
        <div class="tag">A1 数学　/　第一册　第 3 讲</div><h1>{deck.title}</h1>
        <p lang="en">{deck.english}</p><nav>{deck.toc()}</nav></div>{graph(deck.art)}</section>"""
    group = p['group']
    if 'num' in p:
        tag = kind
        body = prompt(p)
        if p['keys']:
            helptext = '数字可填整数、分数或小数。'
            if any(k[0] in '[(' for k in p['keys']):
                helptext = '范围用区间表示，如 (1,3]。分数用 /。'
                if any('-inf' in k for k in p['keys']):
                    helptext += '负无穷可写 -inf。'
                if any(',inf' in k for k in p['keys']):
                    helptext += '正无穷可写 inf。'
                if 'empty' in p['keys'] or 'a ∈ ?' in p['prompt']:
                    helptext += '空集可填 ∅ 或“无解”。'
            if p['choices']:
                helptext = '点击选项或填入字母。'
            elif '? 个' in p['prompt']:
                helptext = '填入个数。'
            elif len(p['keys']) == 1 and p['keys'][0] in 'ABCD':
                helptext = '选择题填字母。'
            elif any(k in 'ABCD' for k in p['keys']):
                helptext += '选择题填字母。'
            body = f"""<form>{body}<div class="check"><button>检查</button>
                <span role="status">按回车也能检查</span></div><small>{helptext}</small></form>"""
        else:
            body += ('<p class="note">请在纸上写出分类过程。</p><details><summary>查看答案</summary>'
                     f'<div class="work">{solution(p)}</div></details>')
    else:
        tag = kind if p['layout'] == 'laws' else f'{kind}　/　{deck.groups[group-1]}'
        body = (f'<div class="{p["layout"]}">{p["body"]}</div>'
                if p['layout'] else lines(p['body']))
        if p['diagram']:
            body = '<div class="split"><div>' + body + '</div>' + graph(p['diagram']) + '</div>'
    return f"""<section {attr}><div class="tag">{tag}</div>
    <h1>{p['title']} <span lang="en">{p.get('en','')}</span></h1>{body}</section>"""


def teacher(deck):
    nav = ''.join(f'<a href="#g{i}">{i}　{g}</a>' for i, g in enumerate(deck.groups, 1))
    out = [f'<article id="teacher" hidden><a href="{deck.slug}">← 学生课件</a>'
           f'<h1>{deck.title} · 参考答案</h1><nav>{nav}</nav>']
    for p in deck.pages:
        if p['kind'] == '组':
            title, why, use, trap = p['guide']
            out.append(f"""<h2 id="g{p['group']}">{p['group']}　{p['title']}</h2>
            <div class="box"><h3>{title}</h3>{lines(why)}<h4>逐题安排</h4>{lines(use)}
            <h4>易错处</h4>{lines(trap)}</div>""")
        elif 'num' in p:
            out.append(f"""<article id="q{p['num']}"><small>练习　/　课件第 {p['id']} 页</small>
            <h3>{p['title']}</h3>{prompt(p, teacher=True)}
            <h4>答案</h4>{solution(p)}<div class="ref">{link(p)}<a href="#teacher">回到目录 ↑</a></div></article>""")
    return ''.join(out) + '</article>'


def write(name, title, content, script='', styles=('inequalities.css',), *, out=None):
    css = '\n'.join((HERE / style).read_text('utf-8-sig') for style in styles)
    if script:
        css += HEADER_CSS
        files = (script,) if isinstance(script, str) else script
        script = '\n'.join((HERE / file).read_text('utf-8') for file in files)
        script = '<script>' + script + '</script>'
    ((out or OUT) / name).write_text(f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · A1 数学</title><style>{css}</style></head><body>{content}{script}</body></html>
""", encoding='utf-8')


def build_deck(deck):
    options = ''.join(f'<option value="{p["id"]}">{p["id"]:02}　{p.get("menu",p["title"])}</option>' for p in deck.slides)
    notes = deck.teacher(BOOK, link) if hasattr(deck, 'teacher') else teacher(deck)
    label = getattr(deck, 'label', f"第 {getattr(deck,'lesson',3)} 讲")
    write(deck.slug, deck.title, f"""<div id="deck">
    {header(label, deck.title)}
    <main>{''.join(slide(deck, p) for p in deck.slides)}</main>
    <footer><select aria-label="跳转到页面">{options}</select>
    <span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer>
    <div class="progress"></div></div>{notes}""", getattr(deck, 'script', 'inequalities.js'),
          getattr(deck, 'styles', ('inequalities.css',)))

    print(deck.title, len(deck.slides), 'pages,', len(deck.questions), 'questions')
    print([(p['id'], p['title']) for p in deck.slides])


def build_catalog():
    decks = [d for d in DECKS if (OUT / d.slug).is_file()]
    cards = []
    for deck in decks:
        number = getattr(deck, 'label', deck.slug[:2])
        parts = [d for d in decks if getattr(d, 'label', d.slug[:2]) == number]
        if len(parts) == 2:
            number += ' ' + ('上' if deck is parts[0] else '下')
        amount = f'{len(deck.questions)} 题' if deck.questions else '知识点'
        cards.append(f'<a class="card" href="{deck.slug}"><small>{number}　·　{amount}　·　{len(deck.slides)} 页</small>'
                     f'<h2>{escape(deck.title)}</h2><p>{escape(deck.description.rstrip("。"))}。</p></a>')
    total = sum(len(d.questions) for d in decks)
    write('index.html', '第 7 章 · 不等式', f"""<main class="catalog"><a class="back" href="../index.html">← 课程目录</a>
    <header class="chapter"><small>第 7 章　/　Inequalities</small>
    <h1>不等式</h1><p class="lead">比较大小，找出取值范围，判断什么时候能取到最值。</p>
    <div class="small">{len(decks)} 份课件　·　{total} 道练习</div></header>
    <h2 class="section-title">基础过关</h2><nav class="grid">{''.join(cards)}</nav>
    <h2 class="section-title">老师资料</h2><nav class="site-links"><a href="课件规划.md">课件规划</a>
    <a href="sources.html">题源索引</a></nav><footer>用左右方向键翻页，或从页码菜单跳转。每课的老师入口可打开当前页的讲解与答案。</footer></main>""",
          styles=('chapter_catalog.css',))


def build():
    OUT.mkdir(exist_ok=True)
    sections = []
    for deck in DECKS:
        if deck in (parabola, means):
            deck.write(OUT, BOOK)
        else:
            build_deck(deck)
        lesson = getattr(deck, 'lesson', 3)
        if not deck.questions:
            sections.append(f'<h2>{deck.title}</h2><p><a href="{deck.slug}#p2">知识点讲解</a> · '
                            f'<a href="{BOOK}#page={deck.pdf_page}">第一册 · 第 {lesson} 讲 · 第 {deck.printed} 页 ↗</a></p>')
            continue
        rows = ''.join(f"""<div class="row"><a href="{deck.slug}#p{p['id']}">{p['title']}</a>
            <span>{p['target']} · {p['level']}题</span>{link(p)}</div>""" for p in deck.questions)
        intro = ''
        if hasattr(deck, 'pdf_page'):
            intro = (f'<p><a href="{deck.slug}#p2">知识点讲解</a> · '
                     f'<a href="{BOOK}#page={deck.pdf_page}">第一册 · 第 {lesson} 讲 · 第 {deck.printed} 页 ↗</a></p>')
        for p in deck.slides:
            if p.get('example') and p.get('kind') == '例题':
                intro += (f'<p><a href="{deck.slug}#p{p["id"]}">课堂例题 · {escape(p["example"])}</a>'
                          ' · 指定例题，未计入练习题数</p>')
        sections.append(f'<h2>{deck.title}</h2>{intro}{rows}')
    n = sum(len(d.questions) for d in DECKS)
    build_catalog()
    write('sources.html', '不等式题源索引', f"""<article class="catalog"><a href="index.html">← 不等式</a>
    <h1>不等式 · 题源索引</h1><p>共 {n} 题。主教材按印刷页码，配套讲义按 PDF 页码。</p>
    <p>点击题号打开课件，点击出处打开原题。网页题源需联网。<br>OpenStax《Intermediate Algebra》经 LibreTexts 发布（<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>），题干译为中文，按课堂要求调整作答形式，解析独立编写。</p>{''.join(sections)}</article>""")
    index = COURSE / 'index.html'
    html = index.read_text('utf-8')
    card = ('<a class="card" href="07-inequalities/index.html"><small>第 7 章 · Inequalities</small>'
            f'<h2>不等式</h2><p>{"、".join(d.title for d in DECKS)} · {len(DECKS)} 个课件 · {n} 题</p></a>')
    other = re.sub(r'<a class="card" href="07-inequalities/index.html">.*?</a>', '', html, flags=re.S)
    anchor = '<a class="card" href="08-permutations-combinations-binomial/'
    assert anchor in other
    updated = other.replace(anchor, card + anchor, 1)
    if updated != html:
        index.write_text(updated, encoding='utf-8')


if __name__ == '__main__':
    build()
