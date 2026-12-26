"""按考纲顺序生成离线课程目录，只开放本章目录中已发布的课件。"""
from html import escape
from pathlib import Path
import re

COURSE = Path(__file__).resolve().parents[1]
SYLLABUS = COURSE.parent / 'course-prompts/scie-a1-math-syllabus.md'
EXPONENT_LESSONS = (('2.9', '指数运算', '02-functions/04-exponent-operations.html'),
                    ('2.10', '指数函数', '02-functions/05-exponential-functions.html'))


def published_chapter(number):
    index = next(COURSE.glob(f'{number:02}-*/index.html'), None)
    if not index:
        return None

    html = index.read_text(encoding='utf-8')
    sections, titles = [], []
    questions = 0
    for section in html.split('<h2 class="section-title">')[1:]:
        name, _, body = section.partition('</h2>')
        cards = re.findall(r'<a class="card" href="(\d\d-[^"]+\.html)">\s*'
                           r'<small>(.*?)</small>\s*<h2>(.*?)</h2>', body, re.S)
        for href, info, title in cards:
            if not (index.parent / href).is_file():
                continue
            if name not in sections:
                sections.append(name)
            titles.append(title)
            # 数列第 04 课只列思考题，沿用本章的统计口径。
            if match := re.search(r'(\d+)\s*(?:道思考)?题', info):
                questions += int(match[1])

    if not titles:
        return None
    summary = '、'.join(titles if len(sections) == 1 else sections)
    return index.relative_to(COURSE).as_posix(), summary, len(titles), questions


def point_list(section, number, count):
    rows = re.findall(r'^\| (\d+\.\d+) \| (.*?) \| (.*?) \| .*?\|$', section, re.M)
    if [row[0] for row in rows] != [f'{number}.{i}' for i in range(1, int(count) + 1)]:
        raise ValueError(f'第 {number} 章知识点编号或数量与考纲不符')
    items = []
    for code, zh, en in rows:
        # 知识点表中的指数已用 <sup> 标记。
        items.append(f'    <li><span class="code">{code}</span><span>{zh}</span>'
                     f'<span lang="en">{en}</span></li>')
    return '<ol class="points" aria-label="考纲知识点">\n' + '\n'.join(items) + '\n  </ol>'


def formula(match):
    """用离线 HTML 排版考纲原文里的行内公式。"""
    expr = match[1]
    symbols = {'sin': ' sin', 'cos': ' cos', 'tan': ' tan', 'omega': 'ω',
               'varphi': 'φ', 'theta': 'θ', 'pm': '±', 'alpha': 'α'}
    expr = re.sub(r'\\([a-z]+)', lambda m: symbols[m[1]], expr).strip()
    expr = expr.replace('ω x', 'ωx').replace('sinθ', 'sin θ').replace('cosθ', 'cos θ')
    expr = re.sub(r'\s*([=+])\s*', r' \1 ', expr)
    expr = re.sub(r'\^(\w)', r'<sup>\1</sup>', expr)
    expr = re.sub(r'_(\d)', r'<sub>\1</sub>', expr)
    return f'<span class="formula">{expr}</span>'


def original_text(section):
    raw = section.split('<summary>考纲原文</summary>')[1].split('</details>')[0]
    paragraphs = []
    for block in re.split(r'\n\s*\n', raw.strip()):
        text = re.sub(r'\$([^$]+)\$', formula, escape(block))
        if block.startswith('- '):
            items = ''.join(f'<li>{line[2:]}</li>' for line in text.splitlines())
            paragraphs.append(f'<ul lang="en">{items}</ul>')
        elif paragraphs:
            paragraphs.append(f'<p lang="en">{text}</p>')
        else:
            paragraphs.append(f'<p>{text}</p>')
    return '<div class="original">\n    ' + '\n    '.join(paragraphs) + '\n  </div>'


def build_index():
    syllabus = SYLLABUS.read_text(encoding='utf-8')
    table = syllabus.split('## 章节一览')[1].split('## ')[0]
    cards = []
    available = points = 0
    for line in table.splitlines():
        if not re.match(r'^\|\s*\d+\s*\|', line):
            continue
        number, title, english, count = map(str.strip, line.strip('| ').split('|'))
        section = syllabus.split(f'## {number}. {title}\n')[1].split('\n## ')[0]
        points += int(count)
        chapter = published_chapter(int(number))
        shortcuts = ''
        if chapter:
            available += 1
            href, summary, lessons, questions = chapter
            start, end = f'<a class="card" href="{href}">', '</a>'
            status = f'{lessons} 个课件 · {questions} 题 <b>进入本章 →</b>'
            if number == '2':
                links = [(code, name, path) for code, name, path in EXPONENT_LESSONS if (COURSE / path).is_file()]
                if links:
                    linked = {name for _, name, _ in links}
                    summary = '、'.join(name for name in summary.split('、') if name not in linked)
                    items = ''.join(f'<a href="{path}"><span class="code">{code}</span>{name}</a>'
                                    for code, name, path in links)
                    shortcuts = f'\n  <nav class="lesson-links" aria-label="指数课件直达">{items}</nav>'
        else:
            start, end = '<div class="card pending" aria-disabled="true">', '</div>'
            status, summary = '暂无课件', ''
        description = f'<p>{summary}</p>' if summary else ''
        cards.append(f'''<section aria-labelledby="ch{number}">
  {start}
    <small>第 {number} 章 · {count} 个知识点<span>{status}</span></small>
    <h2 id="ch{number}">{escape(title)} <span lang="en">{escape(english)}</span></h2>
    {description}{end}{shortcuts}
  {point_list(section, number, count)}
  {original_text(section)}
</section>''')

    syllabus_count = len(cards)
    extra = ''
    techniques = published_chapter(11)
    if techniques:
        available += 1
        href, summary, lessons, questions = techniques
        extra = ' · <a href="#ch11">第 11 章 数学技巧</a>'
        cancellation = ''
        if (COURSE/'11-math-techniques/02-cancellation.html').is_file():
            cancellation = '<li><span class="code">11.2</span><a href="11-math-techniques/02-cancellation.html">相消</a><span lang="en">Cancellation</span></li>'
        thinking = ''
        if (COURSE/'11-math-techniques/03-how-mathematicians-think.html').is_file():
            thinking = '<li><span class="code">11.3</span><a href="11-math-techniques/03-how-mathematicians-think.html">数学家是如何思考问题的</a><span lang="en">How Mathematicians Think</span></li>'
        cards.append(f'''<section aria-labelledby="ch11">
  <a class="card" href="{href}">
    <small>第 11 章 · 补充专题<span>{lessons} 个课件 · {questions} 题 <b>进入本章 →</b></span></small>
    <h2 id="ch11">数学技巧 <span lang="en">Mathematical techniques</span></h2>
    <p>{summary}</p></a>
  <ol class="points" aria-label="数学技巧">
    <li><span class="code">11.1</span><a href="11-math-techniques/01-substitution.html">换元法</a><span lang="en">Substitution</span></li>
    {cancellation}
      {thinking}
  </ol>
  <div class="original"><p>本章归纳跨章节的解题方法。换元法把重复出现的式子看成整体，相消让长算式中相反的项互相抵消。</p></div>
</section>''')

    training = published_chapter(12)
    if not training:
        extra += ' · <a href="#ch12">第 12 章 基础训练</a>'
        cards.append("""<section aria-labelledby="ch12">
  <div class="card pending" aria-disabled="true">
    <small>第 12 章 · 补充专题<span>暂无课件</span></small>
    <h2 id="ch12">基础训练 <span lang="en">Foundations</span></h2>
  </div>
</section>""")
    else:
        available += 1
        href, summary, lessons, questions = training
        extra += ' · <a href="#ch12">第 12 章 基础训练</a>'
        training_dir = (COURSE / href).parent
        entries = re.findall(r'<a class="card" href="(\d\d-[^"]+\.html)">\s*'
                             r'<small>.*?</small>\s*<h2>(.*?)</h2>', (COURSE / href).read_text('utf-8'), re.S)
        links = ''.join(f'<li><span class="code">12.{int(slug[:2])}</span>'
                        f'<a href="{training_dir.name}/{slug}">{title}</a></li>'
                        for slug, title in entries if (training_dir / slug).is_file())
        cards.append(f'''<section aria-labelledby="ch12">
  <a class="card" href="{href}">
    <small>第 12 章 · 补充专题<span>{lessons} 个课件 · {questions} 题 <b>进入本章 →</b></span></small>
    <h2 id="ch12">基础训练 <span lang="en">Foundations</span></h2>
    <p>{summary}</p></a>
  <ol class="points" aria-label="基础训练">{links}</ol>
  <div class="original"><p>基础阶段每天练一点。从整数中发现规律，自己用字母表达，再把常用运算练熟。</p></div>
</section>''')

    css = Path(__file__).with_name('chapter_catalog.css').read_text(encoding='utf-8')
    css += Path(__file__).with_name('course_index.css').read_text(encoding='utf-8')
    content = '\n'.join(cards)
    html = f'''<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>深国交 A1 数学 · 课程目录</title>
<style>
{css}
</style></head>
<body><main class="catalog">
<header class="chapter">
  <div><small>深国交 A1 · 数学课程</small><h1>课程目录</h1>
    <div class="small">课程共 {len(cards)} 章 · {available} 章已有课件{extra}</div>
    <div class="small">考纲共 {syllabus_count} 章 · {points} 个知识点</div>
  </div>
  <div class="views" role="radiogroup" aria-label="章节说明">
    <label><input type="radio" name="view" id="points" autocomplete="off">知识点对照</label>
    <label><input type="radio" name="view" id="original" autocomplete="off">考纲原文</label>
    <label><input type="radio" name="view" id="compact" autocomplete="off" checked>仅看目录</label>
  </div>
</header>
<div class="chapters">
{content}
</div>
<footer>考纲来源　《深国交 2025 秋季招生考试 A1 考生手册》（2025 年 1 月修订）</footer>
</main>
<script>
(() => {{
  const views = [...document.querySelectorAll('.views input[name="view"]')];
  const defaultView = document.getElementById('compact');
  function showView() {{
    const requested = new URLSearchParams(location.search).get('view');
    const selected = views.find(view => view.id === requested) ?? defaultView;
    selected.checked = true;
  }}

  showView();
  window.addEventListener('pageshow', showView);
  window.addEventListener('popstate', showView);
  if (location.protocol === 'file:') return;

  views.forEach(view => view.addEventListener('change', () => {{
    const url = new URL(location.href);
    if (view === defaultView) url.searchParams.delete('view');
    else url.searchParams.set('view', view.id);
    history.replaceState(history.state, '', url);
  }}));
}})();
</script>
</body></html>
'''
    (COURSE / 'index.html').write_text(html, encoding='utf-8')


if __name__ == '__main__':
    build_index()
