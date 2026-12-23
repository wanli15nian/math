"""第一册第 4 讲，知识点二。用 build_inequalities.py 生成。"""
from pathlib import Path
from parabola import formula as math
from inequality_nav import HEADER_CSS, header
from means_practice import practice, exercise_body

lesson, printed, pdf_page = 4, 31, 29
slug = '03-am-gm.html'
title = '基本不等式'
description = '平方非负、和与积的最值、三种平均数与三元不等式'
slides, questions = [], []
groups = []


def add(name, english, body, notes, style='', kind='知识点'):
    slides.append(dict(id=len(slides)+1, title=name, english=english,
                       body=body, notes=notes, style=style, kind=kind))


def start_group(name):
    if groups:
        add('休息', '', '', '', 'tea', '休息')
    groups.append(dict(name=name, start=len(slides)+1))


def exercises():
    group = groups[-1]
    group['first'] = len(slides)+1
    group['begin'] = len(questions)+1
    for data in practice[len(groups)-1]:
        num = len(questions)+1
        q = dict(data, num=num, id=len(slides)+1, title=f'第 {num:02} 题')
        questions.append(q)
        add(q['title'], '', exercise_body(q), exercise_body(q, teacher=True),
            'practice', '练习')
        slides[-1]['question'] = q
    group['end'] = len(questions)


def eq(expr):
    return f'<div class="eq">{math(expr)}</div>'


def key(expr, note=''):
    return f'<div class="key">{eq(expr)}' + (f'<p>{note}</p>' if note else '') + '</div>'


def mean_statement(expr, condition='(a>0,b>0)', equality='a = b'):
    return f'''<div class="key statement">
      <div>{math(expr)}{math(condition)}</div>
      <p>当且仅当 {equality} 时，等号成立。</p>
    </div>'''


add(title, 'The AM–GM inequality', '', '', 'front', 'A1 数学　/　第 7 章　/　03')

start_group('基本不等式')
add('平方非负', 'Non-negative squares',
    f'''<div class="key">
      <p>任何实数的平方都大于或等于 0。</p>
      <p>当且仅当这个实数等于 0 时，它的平方才等于 0。</p>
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
    '从平方非负出发。两边同时加 4ab，左边就能写成 (a + b)²。'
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


add('和一定，积什么时候最大？', 'Fixed sum', lab('sum'),
    '先让学生把矩形调成正方形，再继续往同一方向拖。积先增大再减小。'
    '当 a + b = s 且 a、b 为正数时，ab ≤ s²/4。只有 a = b = s/2 才能达到这个上界。'
    '本页 s = 10，最大值为 25。', 'lab', '动手试一试')
add('积一定，和什么时候最小？', 'Fixed product', lab('product'),
    '矩形面积不变，观察两边的和。把 a 调到 4 后继续拖，和开始增大。'
    '当 ab = p 且 a、b 为正数时，a + b ≥ 2√p。只有 a = b = √p 时取到下界。'
    '本页 p = 16，最小值为 8。若另有限制，要检查两个数能否相等。', 'lab', '动手试一试')

exercises()
start_group('三种平均数')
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
    key(gm+'≤'+am+'≤'+rms, '（当且仅当 a = b 时，等号成立）'),
    '把两个数都换成同一个数 m。等时间行驶相同的总路程，需要 2m = a + b。'
    '保持两期总增长倍数，需要 m² = ab。保持两个正方形总面积，需要 2m² = a² + b²。'
    '这里的增长倍数是新值与原值的比。将前面两条均值不等式连起来，三个平均数在 a = b 时相等。', 'uses')

exercises()
start_group('基本不等式的推广')
add('算术平均数 ≥ 几何平均数', 'AM–GM for positive numbers',
    f'''<p>设 a₁、a₂、…、aₙ 为 n 个正数。</p>
    <div class="key"><div class="eq"><math>
      <mfrac><mrow><msub><mi>a</mi><mn>1</mn></msub><mo>+</mo><msub><mi>a</mi><mn>2</mn></msub>
        <mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>a</mi><mi>n</mi></msub></mrow><mi>n</mi></mfrac>
      <mo>≥</mo><mroot><mrow><msub><mi>a</mi><mn>1</mn></msub><msub><mi>a</mi><mn>2</mn></msub>
      <mo>⋯</mo><msub><mi>a</mi><mi>n</mi></msub></mrow><mi>n</mi></mroot></math></div>
    <p>当且仅当各数相等时，等号成立。</p></div>
    <div class="derivation">
      <h2>证明</h2>
      <div>设这 n 个数的算术平均数为 <i>m</i>。<br>
        只要它们不全相等，就有数低于平均数，也有数高于平均数。</div>
      <h2>和不变</h2>
      <div>选出 {math('a<m<b')}，从 <i>b</i> 中拿出 {math('m-a')} 补给 <i>a</i>。<br>
        <i>a</i> 变成了 <i>m</i>，<i>b</i> 变成了 {math('b-(m-a)=a+b-m')}。</div>
      <h2>积增大</h2>
      <div>用这两个数的新乘积减去原乘积，得到
        {eq('m(a+b-m)-ab=(m-a)(b-m)>0')}
        其余因数都是正数，总积也随之增大。</div>
      <h2>重复这一步</h2>
      <div>每次至少多一个数等于 <i>m</i>，最后所有数都等于 <i>m</i>。<br>
        所以 <math><msub><mi>a</mi><mn>1</mn></msub><msub><mi>a</mi><mn>2</mn></msub>
        <mo>⋯</mo><msub><mi>a</mi><mi>n</mi></msub><mo>≤</mo><msup><mi>m</mi><mi>n</mi></msup></math>，两边开 n 次方就得到原不等式。</div>
    </div>''',
    'n 个正数的算术平均数是它们的和除以 n，几何平均数是它们的积开 n 次方。'
    '证明沿用“和一定，积最大”的想法。例如 2、4、9 的平均数是 5。先把 2、9 换成 5、6，再把 4、6 换成 5、5。'
    '每一步的和都是 15，积从 72 增到 120，再增到 125。'
    '<br>设平均数为 m。各数与 m 的差加起来是 0，所以只要有一个数低于 m，就一定有另一个数高于 m，反过来也一样。'
    '<br>选 a &lt; m &lt; b。从 b 中拿出 m − a 补给 a，两数的和不变，平均数仍为 m。剩下的 b − (m − a) = a + (b − m) 仍是正数。'
    '<br>因为 m − a 和 b − m 都是正数，新乘积比原乘积多了 (m − a)(b − m)。其他因数都是正数，所以总积也增大。'
    '<br>已经等于 m 的数不再动，每次至少多一个数等于 m。最多调整 n − 1 次，所有数就都等于 m，此时总积是 mⁿ。'
    '<br>原来的积不超过 mⁿ。两边开 n 次方，得到几何平均数不超过 m。只有一开始所有数都相等时，才取等号。', 'extend')

add('三个数的平方和', 'Sums of squares',
    f'''<p>a、b、c 为任意实数。</p>
    {key('a²+b²+c²≥ab+bc+ca', '当且仅当 a = b = c 时，等号成立。')}
    <div class="derivation"><h2>证明</h2>
      {eq('(a-b)²+(b-c)²+(c-a)²≥0')}
      {eq('⇒2(a²+b²+c²)-2(ab+bc+ca)≥0')}
      {eq('⇒a²+b²+c²≥ab+bc+ca')}
    </div>''',
    '每个字母的平方出现两次。三个平方同时为零，要求三个数都相等。'
    '把右边移到左边并乘 2，再展开 (a + b + c)²，可得下面的恒等式。' +
    eq('3(a²+b²+c²)-(a+b+c)²') +
    eq('=(a-b)²+(b-c)²+(c-a)²') +
    '左边除以 9，就是平方平均数的平方减去算术平均数的平方。2019 年第 7 题考了这一等价关系。'
    '现有真题样本中未见直接给出两数平方平均数公式要求比较的题。', 'three')

xs = [f'<msub><mi>x</mi><mn>{i}</mn></msub>' for i in (1,2,3)]
cubes = [f'<msup><mi>{v}</mi><mn>3</mn></msup>' for v in 'abc']
cube_sum = '<mo>+</mo>'.join(cubes)
abc = '<mi>a</mi><mi>b</mi><mi>c</mi>'
cube_bound = f'<math>{cube_sum}<mo>≥</mo><mn>3</mn>{abc}</math>'
add('三个正数的立方和', 'Sums of cubes',
    f'''<p>a、b、c 都是正数。</p>
    <div class="key"><div class="eq">{cube_bound}</div>
      <p>当且仅当 a = b = c 时，等号成立。</p></div>
    <div class="derivation"><h2>证明</h2>
      <p>对三个正数 x₁、x₂、x₃，基本不等式为</p>
      <div class="eq"><math>
        <mfrac><mrow>{'<mo>+</mo>'.join(xs)}</mrow><mn>3</mn></mfrac>
        <mo>≥</mo><mroot><mrow>{''.join(xs)}</mrow><mn>3</mn></mroot></math></div>
      <p>代入 <math>{'<mo>,</mo>'.join(x+'<mo>=</mo>'+v for x,v in zip(xs,cubes))}</math>，得</p>
      <div class="eq"><math>
        <mfrac><mrow>{cube_sum}</mrow><mn>3</mn></mfrac>
        <mo>≥</mo><mroot><mrow>{''.join(cubes)}</mrow><mn>3</mn></mroot>
        <mo>=</mo>{abc}</math></div>
      <p>两边同乘 3，得 {cube_bound}。</p>
    </div>''',
    '在基本不等式中取 n = 3，令 x₁ = a³，x₂ = b³，x₃ = c³。它们的积是 (abc)³，开立方后得到 abc。'
    '两边同乘 3，就得到立方和不等式。取等条件 a³ = b³ = c³ 等价于 a = b = c。', 'three cubes')


exercises()


def render(p):
    body = p['body']
    if p['style'] == 'tea':
        return f'''<section id="p{p['id']}" class="tea" hidden>
        <svg viewBox="0 0 122 120" width="112" role="img" aria-label="休息">
        <g fill="none" stroke="#719586" stroke-width="3" stroke-linecap="round">
        <path d="M18 48H94V66Q94 94 66 94H46Q18 94 18 66Z M94 55C121 48 121 82 92 79 M10 102H107"/>
        <path d="M41 37C51 27 30 23 42 12 M57 37C68 24 45 20 58 5 M73 37C83 27 62 23 74 12"/></g></svg></section>'''
    if p['id'] == 1:
        body = '<nav>'+''.join(
            f'<a href="#p{g["start"]}"><small>{i:02}</small>{g["name"]}</a>'
            f'<a href="#p{g["first"]}">练习　{g["begin"]:02}–{g["end"]:02}</a>'
            for i,g in enumerate(groups,1))+'</nav>'
    return f'''<section id="p{p['id']}" class="{p['style']}" hidden><div>
      <div class="type">{p['kind']}</div><h1>{p['title']}<small lang="en">{p['english']}</small></h1>
      {body}</div></section>'''


def note(p, book):
    if p['style'] == 'tea':
        return ''
    source = ''
    if q := p.get('question'):
        if q['supplement']:
            book = f'../../reference/pdf/02-不等式/{q["reference"]}.pdf'
            label = f'{q["reference"]} · PDF 第 {q["pdf"]} 页'
        else:
            label = f'第一册 · 第 4 讲 · 第 {q["printed"]} 页'
        source = (f'<a href="{book}#page={q["pdf"]}" target="_blank" rel="noopener">'
                  f'{label} · {q["source"]} ↗</a>')
    return f'''<div class="solution" id="n{p['id']}">
        <h2>第 {p['id']} 页　{p['title']}</h2><div>{p['notes']}</div>
        {source}<a href="{slug}#p{p['id']}">返回这一页</a></div>'''


def write(dest, book):
    here = Path(__file__).parent
    css = '\n'.join((here / f).read_text('utf-8-sig') for f in ['parabola.css', 'means.css'])
    js = (here / 'means.js').read_text('utf-8')
    css += (here/'inequality_inputs.css').read_text('utf8')
    js += '\n' + (here/'inequality_inputs.js').read_text('utf8')
    def option(p):
        label = p['title']
        if q := p.get('question'):
            ref = f'配套第 {q["pdf"]} 页' if q['supplement'] else f'教材第 {q["printed"]} 页'
            label += f' · {ref} {q["source"]}'
        return f'<option value="{p["id"]}">{p["id"]:02}　{label}</option>'
    options = ''.join(map(option, slides))
    notes = '<nav>'+''.join(f'<a href="#n{g["start"]}">{g["name"]}</a>' for g in groups)+'</nav>'
    notes += ''.join(note(p, book) for p in slides[1:])
    html = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · A1 数学</title><style>{css}{HEADER_CSS}</style></head><body>
<div id="deck">
{header(slug[:2], title)}
<main>{''.join(map(render,slides))}</main>
<footer><select aria-label="跳转到页面">{options}</select>
<span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer>
<div id="progress"></div></div>
<article hidden id="teacher"><a href="{slug}">← 学生课件</a><h1>{title} · 讲解与答案</h1>
<a href="{book}#page={pdf_page}" target="_blank" rel="noopener">第一册 · 第 4 讲 · 第 {printed} 页 · 知识点二 ↗</a>
{notes}</article><script>{js}</script></body></html>'''
    (dest/slug).write_text(html, encoding='utf-8')
    print(title, len(slides), 'pages,', len(questions), 'questions')
