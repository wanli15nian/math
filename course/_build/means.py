"""第一册第 4 讲，知识点二。用 build_inequalities.py 生成。"""
from pathlib import Path
from parabola import formula as math

lesson, printed, pdf_page = 4, 31, 29
slug = '04-am-gm.html'
title = '基本不等式'
description = '平方非负、和与积的最值、三种平均数与三元不等式'
slides, questions = [], []


def add(name, english, body, notes, style='', kind='知识点'):
    slides.append(dict(id=len(slides)+1, title=name, english=english,
                       body=body, notes=notes, style=style, kind=kind))


def eq(expr):
    return f'<div class="eq">{math(expr)}</div>'


def key(expr, note=''):
    return f'<div class="key">{eq(expr)}' + (f'<p>{note}</p>' if note else '') + '</div>'


def mean_statement(expr, condition='(a>0,b>0)', equality='a = b'):
    return f'''<div class="key statement">
      <div>{math(expr)}{math(condition)}</div>
      <p>当且仅当 {equality} 时，等号成立。</p>
    </div>'''


add(title, 'The AM–GM inequality', '', '', 'front', 'A1 数学　/　第一册　第 4 讲')

add('平方非负', 'Non-negative squares',
    f'''<div class="key">
      <p>任何实数的平方都大于或等于 0。</p>
      <p>这是不等式的最重要的技巧。</p>
    </div>
    <div class="example">例如　{math('(a-b)²≥0')}</div>''',
    'a、b 是任意实数，a − b 也是实数。只有 a = b 时，这个平方才等于 0。', 'squares')

add('算术平均数大于或等于几何平均数', 'Arithmetic mean–geometric mean inequality',
    f'''{mean_statement('{a+b/2}≥√{ab}')}
    <div class="derivation"><h2>证明</h2>
      {eq('(a-b)²≥0')}
      {eq('⇒(a-b)²+4ab≥4ab')}
      {eq('⇒(a+b)²≥4ab')}
      {eq('⇒a+b≥2√{ab}')}
      {eq('⇒{a+b/2}≥√{ab}')}
    </div>''',
    '从上一页的平方非负出发。两边同时加 4ab，左边就能写成 (a + b)²。'
    'a、b 都为正数，两边开平方，再同时除以 2。第一步取等号的条件是 a = b。', 'basic')


def lab(fixed):
    fixed_sum = fixed == 'sum'
    condition, target, end = (
        ('a+b=10', '积', '和一定，两个正数相等时，积最大。') if fixed_sum else
        ('ab=16', '和', '积一定，两个正数相等时，和最小。'))
    result = 'ab≤({a+b/2})²=25' if fixed_sum else 'a+b≥2√{ab}=8'
    lower, upper = (1, 9) if fixed_sum else (2, 8)
    return f'''<div class="experiment" data-fixed="{fixed}">
      <div class="panel">
        <div class="condition">{math(condition)}</div>
        <label class="adjust"><span>拖动 <i>a</i></span>
          <input type="range" min="{lower}" max="{upper}" step="0.1" value="2" aria-label="改变 a，观察{target}的变化">
        </label>
        <div class="reading"><span>{"ab" if fixed_sum else "a + b"}</span>
          <output aria-live="polite"></output></div>
        <div class="hints"><button type="button" class="reveal" aria-expanded="false">看结论</button>
          <button type="button" class="reset">重置</button></div>
        <div class="conclusion" hidden>{key(result, end)}</div>
      </div>
      <figure><svg viewBox="0 0 452 424" role="img" aria-label="边长为 a 和 b 的可变矩形">
        <defs><pattern id="grid-{fixed}" width="36" height="36" x="64" y="26" patternUnits="userSpaceOnUse">
          <path d="M36 0H0V36" fill="none" stroke="#cfdfd4" stroke-width="1.4"/></pattern></defs>
        <rect x="64" y="26" width="360" height="360" fill="url(#grid-{fixed})" stroke="#cfdfd4"/>
        <rect class="shape" fill="#92d0b7" fill-opacity=".55" stroke="#08745b" stroke-width="2.4"/>
        <g text-anchor="middle"><text class="width"></text><text class="height"></text></g>
      </svg></figure>
    </div>'''


add('和一定，积怎样变化？', 'Fixed sum', lab('sum'),
    '先让学生把矩形调成正方形，再继续往同一方向拖。积先增大再减小。'
    '当 a + b = s 且 a、b 为正数时，ab ≤ s²/4。只有 a = b = s/2 才能达到这个上界。'
    '本页 s = 10，最大值为 25。', 'lab', '动手试一试')
add('积一定，和怎样变化？', 'Fixed product', lab('product'),
    '矩形面积不变，观察两边的和。把 a 调到 4 后继续拖，和开始增大。'
    '当 ab = p 且 a、b 为正数时，a + b ≥ 2√p。只有 a = b = √p 时取到下界。'
    '本页 p = 16，最小值为 8。若另有限制，要检查两个数能否相等。', 'lab', '动手试一试')

am, gm, rms = '{a+b/2}', '√{ab}', '√{a²+b²/2}'
add('平方平均数与算术平均数', 'Root mean square and arithmetic mean',
    f'''{mean_statement(am+'≤'+rms)}
    <div class="derivation"><h2>证明</h2>
      {eq(am+'≤'+rms)}
      {eq('⇔(a+b)²≤2(a²+b²)')}
      {eq('⇔a²+2ab+b²≤2a²+2b²')}
      {eq('⇔a²-2ab+b²≥0')}
      {eq('⇔(a-b)²≥0')}
    </div>''',
    '从要证的不等式倒推。两边都为正，所以平方前后等价。平方后两边同乘 4，展开、移项，最后凑成完全平方。'
    '每一步都能反过来，因此最后一行成立，原不等式也成立。只有 a = b 时取等号。', 'compare')

averages = [
    ('算术平均数', 'Arithmetic mean', am, '两段时间相同，求平均速度。'),
    ('几何平均数', 'Geometric mean', gm, '连续两次增长，求每次的平均增长倍数。'),
    ('平方平均数', 'Root mean square', rms, '两个正方形的面积取平均，求对应的边长。'),
]
add('三种平均数', 'Three means',
    '<p>a、b 都是正数。</p><div class="means">' +
    ''.join(f'<div><h2>{label}<small lang="en">{en}</small></h2>{math(expr)}<p>{scene}</p></div>'
            for label,en,expr,scene in averages) + '</div>' +
    key(gm+'≤'+am+'≤'+rms, '当且仅当 a = b 时，等号成立。'),
    '把两个数都换成同一个数 m。等时间行驶相同的总路程，需要 2m = a + b。'
    '保持两期总增长倍数，需要 m² = ab。保持两个正方形总面积，需要 2m² = a² + b²。'
    '这里的增长倍数是新值与原值的比。将第 3 页和第 6 页的结论连起来，三个平均数在 a = b 时相等。', 'uses')

add('三个数的平方和', 'Sums of squares',
    f'''{mean_statement('a²+b²+c²≥ab+bc+ca', '(a,b,c∈ℝ)', 'a = b = c')}
    <div class="derivation"><h2>证明</h2>
      {eq('(a-b)²+(b-c)²+(c-a)²≥0')}
      {eq('⇒2(a²+b²+c²)-2(ab+bc+ca)≥0')}
      {eq('⇒a²+b²+c²≥ab+bc+ca')}
    </div>''',
    '每个字母的平方出现两次。三个平方同时为零，要求三个数都相等。'
    '把右边移到左边并乘 2，还可以写成下面的恒等式。' +
    eq('3(a²+b²+c²)-(a+b+c)²') +
    eq('=(a-b)²+(b-c)²+(c-a)²') +
    '左边除以 9，就是平方平均数的平方减去算术平均数的平方。2019 年第 7 题考了这一等价关系。'
    '现有真题样本中未见直接给出两数平方平均数公式要求比较的题。', 'three')

add('从三个正数到 n 个正数', 'AM–GM for positive numbers',
    f'''<div class="key general">
    <div><math><mfrac><mrow><mi>a</mi><mo>+</mo><mi>b</mi><mo>+</mo><mi>c</mi></mrow><mn>3</mn></mfrac>
      <mo>≥</mo><mroot><mrow><mi>a</mi><mi>b</mi><mi>c</mi></mrow><mn>3</mn></mroot></math><small>（三个正数）</small></div>
    <div><math>
      <mfrac><mrow><msub><mi>a</mi><mn>1</mn></msub><mo>+</mo><msub><mi>a</mi><mn>2</mn></msub>
        <mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>a</mi><mi>n</mi></msub></mrow><mi>n</mi></mfrac>
      <mo>≥</mo><mroot><mrow><msub><mi>a</mi><mn>1</mn></msub><msub><mi>a</mi><mn>2</mn></msub>
      <mo>⋯</mo><msub><mi>a</mi><mi>n</mi></msub></mrow><mi>n</mi></mroot></math><small>（n 个正数）</small></div>
    <p>当且仅当各数相等时，等号成立。</p></div>
    <p class="pattern">无论有几个正数，算术平均数都大于或等于几何平均数。</p>
    <div class="derivation"><h2>证明</h2>
      <p>设算术平均数为 <i>m</i>。若各数不全相等，选出 {math('a<m<b')}。</p>
      <p>把 {math('a,b')} 换成 {math('m,a+b-m')}，和不变，积增大。</p>
      {eq('m(a+b-m)-ab=(m-a)(b-m)>0')}
      <p>重复这一步，直到各数都等于 <i>m</i>，所以
      <math><msub><mi>a</mi><mn>1</mn></msub><msub><mi>a</mi><mn>2</mn></msub>
        <mo>⋯</mo><msub><mi>a</mi><mi>n</mi></msub><mo>≤</mo><msup><mi>m</mi><mi>n</mi></msup></math>。</p>
    </div>
    <div class="cubes">把 a³、b³、c³ 代入三数公式，得
      <math><msup><mi>a</mi><mn>3</mn></msup><mo>+</mo><msup><mi>b</mi><mn>3</mn></msup>
      <mo>+</mo><msup><mi>c</mi><mn>3</mn></msup><mo>≥</mo><mn>3</mn><mi>a</mi><mi>b</mi><mi>c</mi></math>
    </div>''',
    '三个正数的算术平均数是三数之和除以 3，几何平均数是三数之积开立方。把 3 换成 n，比较的仍然是这两种平均数。'
    '证明沿用“和一定，积最大”的想法。例如 2、4、9 的平均数是 5。先把 2、9 换成 5、6，再把 4、6 换成 5、5。'
    '每一步的和都是 15，积从 72 增到 120，再增到 125。'
    '一般地，只要还没全相等，总有一个数低于平均数，另一个数高于平均数。替换后 a + b − m > a > 0，其他数都为正，所以总积增大。每次至少多一个数等于 m，有限步后所有数都等于 m。'
    '对最后的不等式两边开 n 次方，就得到几何平均数不超过算术平均数。'
    '三数公式中代入三个立方，右边的立方根化成 abc，两边同乘 3 即得立方和不等式。', 'extend')


def render(p):
    body = p['body']
    if p['id'] == 1:
        links = [(2,'平方非负'), (3,'算术平均与几何平均'), (4,'和与积'),
                 (6,'平方平均与算术平均'), (7,'三种平均数'),
                 (8,'三个数的平方和'), (9,'n 个正数')]
        body = '<nav>'+''.join(f'<a href="#p{n}"><small>{i:02}</small>{s}</a>'
                               for i,(n,s) in enumerate(links,1))+'</nav>'
    return f'''<section id="p{p['id']}" class="{p['style']}" hidden><div>
      <div class="type">{p['kind']}</div><h1>{p['title']}<small lang="en">{p['english']}</small></h1>
      {body}</div></section>'''


def write(dest, book):
    here = Path(__file__).parent
    css = '\n'.join((here / f).read_text('utf-8-sig') for f in ['parabola.css', 'means.css'])
    js = (here / 'means.js').read_text('utf-8')
    options = ''.join(f'<option value="{p["id"]}">{p["id"]:02}　{p["title"]}</option>' for p in slides)
    notes = ''.join(f'''<div class="solution" id="n{p['id']}">
        <h2>第 {p['id']} 页　{p['title']}</h2><div>{p['notes']}</div>
        <a href="{slug}#p{p['id']}">返回这一页</a></div>''' for p in slides[1:])
    html = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · A1 数学</title><style>{css}</style></head><body>
<div id="deck">
<header><a href="index.html">← 不等式</a><strong>第 4 讲　{title}</strong>
<a id="guide" href="?teacher" target="_blank" rel="noopener">老师入口 ↗</a></header>
<main>{''.join(map(render,slides))}</main>
<footer><a href="#p1">封面</a><select aria-label="跳转到页面">{options}</select>
<span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer>
<div id="progress"></div></div>
<article hidden id="teacher"><a href="{slug}">← 学生课件</a><h1>{title} · 讲解提示</h1>
<a href="{book}#page={pdf_page}" target="_blank" rel="noopener">第一册 · 第 4 讲 · 第 {printed} 页 · 知识点二 ↗</a>
{notes}</article><script>{js}</script></body></html>'''
    (dest/slug).write_text(html, encoding='utf-8')
    print(title, len(slides), 'pages, no exercises')
