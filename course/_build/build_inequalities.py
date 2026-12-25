"""Run with Python 3.10+ to rebuild the standalone inequalities lessons and indexes."""
from html import escape
from inequality_inputs import controls
from pathlib import Path
import re
from build_index import build_index

from inequality_basics import GROUPS, PAGES
from inequality_nav import HEADER_CSS, header
import parabola
from inequality_sources import web_link
import linear_inequalities
import solving
import means

HERE = Path(__file__).resolve().parent
COURSE = HERE.parent
OUT = COURSE / '07-inequalities'
BOOK = '../../reference/A1教材/textbook1.pdf'
SUPPLEMENT = '../../reference/高考教材/02-不等式/第1讲　不等关系与不等式.pdf'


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
            if group not in groups or (not self.pages and original['kind'] == '休息'):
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
            items = [(p['id'], p['title']) for p in self.slides[1:] if 'num' not in p and p['kind'] != '休息']
            items.append((self.questions[0]['id'], '性质练习'))
            items.sort()
        else:
            items = [(next(p['id'] for p in self.slides
                           if p.get('group') == i and p['kind'] != '休息'), name)
                     for i, name in enumerate(self.groups, 1)]
        return ''.join(f'<a href="#p{page}"><small>{n:02}</small>{name}</a>'
                       for n, (page, name) in enumerate(items, 1))


DECKS = [
    solving,
    Deck('02-properties-of-inequalities.html', '不等式的基本性质', 'Properties of inequalities',
         '不等式的运算、取倒数、乘方与开方、求取值范围', [1], 'number-line'),
    means,
    parabola,
    linear_inequalities.deck,
]


def inline(s):
    s = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', escape(s))
    # Stacked fractions in the derivation and in each group of choices.
    for part, num, denom in [('(a + 2)/(b + 2)', 'a + 2', 'b + 2'),
                             ('2(b − a)/[b(b + 2)]', '2(b − a)', 'b(b + 2)'),
                             ('(4ac − b²)/(4a)', '4ac − b²', '4a'),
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
        return (f'<label class="entry {cls}"><input data-key="{escape(k)}" aria-label="第 {n} 空" '
                'autocomplete="off" spellcheck="false"><b aria-live="polite"></b></label>')
    return re.sub(r'\?', blank, ''.join(html))


def graph(name):
    if name.startswith('<figure'):
        return name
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
            book, label = f'../../reference/高考教材/02-不等式/{name}.pdf', f'{name} · PDF 第 {p["pdf"]} 页'
    elif p['supplement']:
        book, label = SUPPLEMENT, f'不等关系与不等式 · PDF 第 {p["pdf"]} 页'
    else:
        book, label = BOOK, f'第一册 · 第 {p.get("lesson",3)} 讲 · 第 {p.get("printed",p["pdf"]+1)} 页'
    return f'<a href="{book}#page={p["pdf"]}" target="_blank" rel="noopener">{label} · {p["source"]} ↗</a>'


def solution(p):
    result = f'<div class="box answer">{lines(p["answer"])}</div><h4>解析</h4>{lines(p["proof"])}'
    return illustrated(result, p)


def illustrated(content, p):
    if p.get('illustration'):
        return f'<div class="split"><div>{content}</div>{p["illustration"]}</div>'
    return content


def prompt(p, teacher=False):
    body = lines(p['prompt'], p['keys'], teacher)
    if p.get('formula'):
        body = body.replace('{式}', p['formula'])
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
        category = f"{deck.category}　/　" if hasattr(deck, "category") else ""
        return f"""<section {attr} class="cover split"><div>
        <div class="tag">A1 数学　/　第 {getattr(deck, 'chapter', 7)} 章　/　{category}{deck.slug[:2]}</div><h1>{getattr(deck, 'cover_title', deck.title)}</h1>
        <p lang="en">{deck.english}</p><nav>{deck.toc()}</nav></div>{graph(deck.art)}</section>"""
    group = p['group']
    if 'num' in p:
        tag = kind
        body = prompt(p)
        if p['keys']:
            hint = '点击选项或填入字母。' if p['choices'] else (
                '选择题填字母。' if p['keys'][0] in 'ABCD' else '')
            buttons = controls(p['keys'], p.get('hint', hint), symbols=p.get('symbols', ''))
            body = f'<form>{body}{buttons}</form>'
            if p.get('worked'):
                body += (f'<details><summary>查看答案</summary><div class="work">{lines(p["proof"])}'
                         f'<div class="box">{lines(p["answer"])}</div></div></details>')
        else:
            body += (f'<p class="note">{p.get("note", "请在纸上写出分类过程。")}</p><details><summary>查看答案</summary>'
                     f'<div class="work">{solution(p)}</div></details>')
    else:
        tag = kind if p['layout'] == 'laws' else f'{kind}　/　{deck.groups[group-1]}'
        body = (f'<div class="{p["layout"]}">{p["body"]}</div>'
                if p['layout'] else lines(p['body']))
        body = illustrated(body, p)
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
        elif 'num' not in p and p['kind'] != '休息':
            out.append(f'<h3 id="n{p["id"]}">第 {p["id"]} 页　{p["title"]}</h3>'+illustrated(f'<div class="{p["layout"]}">{p["body"]}</div>' if p['layout'] else lines(p['body']),p))
        elif 'num' in p:
            out.append(f"""<article id="q{p['num']}"><small>练习　/　课件第 {p['id']} 页</small>
            <h3>{p['title']}</h3>{prompt(p, teacher=True)}
            <h4>答案</h4>{solution(p)}<div class="ref">{link(p)}<a href="#teacher">回到目录 ↑</a></div></article>""")
    return ''.join(out) + '</article>'


def write(name, title, content, script='', styles=('inequalities.css',), *, out=None):
    css = '\n'.join((HERE / style).read_text('utf-8-sig') for style in styles)
    if script:
        css += HEADER_CSS + (HERE/'inequality_inputs.css').read_text('utf8')
        files = (script,) if isinstance(script, str) else script
        script = '\n'.join((HERE / file).read_text('utf-8') for file in (*files, 'inequality_inputs.js', 'teacher_shortcut.js'))
        script = '<script>' + script + '</script>'
    ((out or OUT) / name).write_text(f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · A1 数学</title><style>{css}</style></head><body>{content}{script}</body></html>
""", encoding='utf-8')


def build_deck(deck, out=OUT):
    options = ''.join(f'<option value="{p["id"]}">{p["id"]:02}　{p.get("menu",p["title"])}</option>' for p in deck.slides)
    notes = deck.teacher(BOOK, link) if hasattr(deck, 'teacher') else teacher(deck)
    label = deck.slug[:2]
    write(deck.slug, deck.title, f"""<div id="deck">
    {header(label, deck.title)}
    <main>{''.join(slide(deck, p) for p in deck.slides)}</main>
    <footer><select aria-label="跳转到页面">{options}</select>
    <span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer>
    <div class="progress"></div></div>{notes}""", getattr(deck, 'script', 'inequalities.js'),
          getattr(deck, 'styles', ('inequalities.css',)), out=out)

    print(deck.title, len(deck.slides), 'pages,', len(deck.questions), 'questions')
    print([(p['id'], p['title']) for p in deck.slides])


def build_catalog(decks=DECKS, out=OUT, chapter=7, name='不等式', english='Inequalities',
                  lead='比较大小，找出取值范围，判断什么时候能取到最值。'):
    decks = [d for d in decks if (out / d.slug).is_file()]
    category_names = {'基础过关': '基础', '分类题型': '进阶', '习题集': '习题集'}
    cards = {name: [] for name in category_names.values()}
    shortcuts = []
    for deck in decks:
        number = deck.slug[:2]
        amount = f'{len(deck.questions)} 题' if deck.questions else '知识点'
        if deck.questions and all(q.get('kind') == '例题' for q in deck.questions):
            amount = '例题 ' + amount
        section = cards[category_names[getattr(deck, 'category', '基础过关')]]
        card = (f'<a class="card" href="{deck.slug}"><small>{number}　·　{amount}　·　{len(deck.slides)} 页</small>'
                f'<h2>{escape(deck.title)}</h2><p>{escape(deck.description.rstrip("。"))}。</p></a>')
        if subsections := getattr(deck, 'catalog_sections', ()):
            links = ''.join(f'<a href="{deck.slug}#p{group["start"]}">{escape(group["name"])}</a>'
                            for group in subsections)
            title = escape(deck.title)
            shortcuts.append(f'<h2 class="section-title">{title}小节</h2>'
                             f'<nav class="site-links" aria-label="{title}小节">{links}</nav>')
        section.append(card)
    total = sum(len(d.questions) for d in decks)
    examples = sum(q.get('kind') == '例题' for d in decks for q in d.questions)
    counts = f'{examples} 道例题　·　{total-examples} 道练习' if examples else f'{total} 道练习'
    if total and all(q.get('kind') == '题目' for d in decks for q in d.questions):
        counts = f'{total} 题'
    catalog = '\n    '.join(f'<h2 class="section-title">{name}</h2><nav class="grid">{"".join(items)}</nav>'
                            for name, items in cards.items() if items)
    if shortcuts:
        catalog += '\n    ' + '\n    '.join(shortcuts)
    write('index.html', f'第 {chapter} 章 · {name}', f"""<main class="catalog"><a class="back" href="../index.html">← 课程目录</a>
    <header class="chapter"><small>第 {chapter} 章　/　{english}</small>
    <h1>{name}</h1><p class="lead">{lead}</p>
    <div class="small">{len(decks)} 份课件　·　{counts}</div></header>
    {catalog}
    <h2 class="section-title">老师资料</h2><nav class="site-links"><a href="课件规划.md">课件规划</a>
    <a href="sources.html">题源索引</a></nav><footer>用左右方向键翻页，或从页码菜单跳转。</footer></main>""",
          styles=('chapter_catalog.css',), out=out)


def source_rows(deck):
    pages = getattr(deck, 'question_pages', deck.questions)
    return ''.join(f"""<div class="row"><a href="{deck.slug}#p{p['id']}">{p['title']}</a>
            <span>{p['target']} · {p['level']}题</span>{link(p)}</div>""" for p in pages)


def build(only=None):
    OUT.mkdir(exist_ok=True)
    sections = []
    for number, deck in enumerate(DECKS, 1):
        assert deck.slug.startswith(f'{number:02}-'), deck.slug
        if only is None or number in only:
            if deck in (parabola, means):
                deck.write(OUT, BOOK)
            else:
                build_deck(deck)
        lesson = getattr(deck, 'lesson', 3)
        if not deck.questions:
            sections.append(f'<h2>{deck.slug[:2]}　{deck.title}</h2><p><a href="{deck.slug}#p2">知识点讲解</a> · '
                            f'<a href="{BOOK}#page={deck.pdf_page}">第一册 · 第 {lesson} 讲 · 第 {deck.printed} 页 ↗</a></p>')
            continue
        rows = source_rows(deck)
        intro = ''
        if hasattr(deck, 'pdf_page'):
            intro = (f'<p><a href="{deck.slug}#p2">知识点讲解</a> · '
                     f'<a href="{BOOK}#page={deck.pdf_page}">第一册 · 第 {lesson} 讲 · 第 {deck.printed} 页 ↗</a></p>')
        for p in deck.slides:
            if p.get('example') and p.get('kind') == '例题':
                intro += (f'<p><a href="{deck.slug}#p{p["id"]}">课堂例题 · {escape(p["example"])}</a>'
                          ' · 指定例题，未计入练习题数</p>')
        sections.append(f'<h2>{deck.slug[:2]}　{deck.title}</h2>{intro}{rows}')
    n = sum(len(d.questions) for d in DECKS)
    build_catalog()
    write('sources.html', '不等式题源索引', f"""<article class="catalog"><a href="index.html">← 不等式</a>
    <h1>不等式 · 题源索引</h1><p>共 {n} 题。主教材按印刷页码，配套讲义按 PDF 页码。</p>
    <p>点击题号打开课件，点击出处打开原题。网页题源需联网。<br>OpenStax《Intermediate Algebra》和《College Algebra》经 LibreTexts 发布（<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>），题干译为中文，按课堂要求调整作答形式，解析独立编写。<br>05 第 04 题选自 Cosumnes River College《Math 372》。
    01 第 18 题、04 第 11 题选自 Tradler 与 Carley《Precalculus》§12.3（<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>），中文题干沿用该许可。<br>05 第 06 题选自 Lydia de Wolf《Preparation for College Mathematics》§6.1E（Siena College，<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>），中文题干沿用该许可。</p>{''.join(sections)}</article>""")
    build_index()


if __name__ == '__main__':
    build()
