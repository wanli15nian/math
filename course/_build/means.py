"""第一册第 4 讲，知识点二。用 build_inequalities.py 生成。"""
from html import escape
from pathlib import Path
from parabola import formula as math
from inequality_nav import HEADER_CSS, header
from inequality_sources import web_link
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


def start_group(name, separator='tea'):
    if groups:
        label = '空白分隔页' if separator == 'blank' else '休息'
        add(label, '', '', '', separator, '休息')
    groups.append(dict(name=name, start=len(slides)+1))


def exercises(items):
    group = groups[-1]
    if 'first' not in group:
        group['first'] = len(slides)+1
        group['begin'] = len(questions)+1
    for data in items:
        num = len(questions)+1
        q = dict(data, num=num, id=len(slides)+1, title=f'第 {num:02} 题'+data['notice'],
                 worked=num == group['begin'] or data['worked'])
        questions.append(q)
        kind = '口算' if q.get('parts') else ('例题' if q['worked'] else '练习')
        add(q['title'], '', exercise_body(q), exercise_body(q, teacher=True), 'practice', kind)
        slides[-1]['question'] = q
    group['end'] = len(questions)


def eq(expr, *, condition=''):
    return f'<div class="eq">{math(expr, condition=condition)}</div>'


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

add('算术平均数 ≥ 几何平均数', 'Arithmetic mean–geometric mean inequality',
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


def formula_page(topic, original, variants):
    def box(expr, condition='', note=''):
        qualifier = f'<span>{math(condition)}</span>' if condition else ''
        explanation = f'<p>{note}</p>' if note else ''
        return f'<div class="key form-row">{expr}{qualifier}{explanation}</div>'

    head = box(math(original), '(a>0,b>0)', '当且仅当 a = b 时，等号成立。')
    formulas = ''.join(box(expr, condition) for expr, condition, _ in variants)
    proof = ''.join(box(expr, condition, reason) for expr, condition, reason in variants)
    emphasis = '<p class="formula-takeaway"><strong>这些公式的数学本质是一样的，</strong>只是数学语言的表达方式不同。</p>'
    body = (head + f'<div class="variants">{formulas}</div>' + emphasis
            + f'<details class="formula-proof"><summary>推导过程</summary>{proof}</details>')
    add('公式变形', '', body, head + emphasis + '<h3>推导过程</h3>' + proof, 'mean-forms')
    slides[-1]['menu_title'] = '公式变形 · ' + topic


formula_page('算术平均数与几何平均数', '{a+b/2}≥√{ab}', [
    (math('a+b≥2√{ab}'), '', '原式两边乘 2。'),
    (math('a²+b²≥2ab'), '',
     '把上一式中的两个数换成 a² 和 b²，得到 ' + math('a²+b²≥2√{a²b²}=2ab') + '。'),
    (math('ab<({a+b/2})²'), '(a≠b)', '此时原式的等号不成立。两边平方，再交换左右两边。'),
])

exercises(practice[0])
start_group('算术平均数 ≥ 几何平均数（多项）')
arithmetic_mean = '''<mfrac><mrow><msub><mi>a</mi><mn>1</mn></msub><mo>+</mo><msub><mi>a</mi><mn>2</mn></msub>
        <mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>a</mi><mi>n</mi></msub></mrow><mi>n</mi></mfrac>'''
factor_product = '''<mrow><msub><mi>a</mi><mn>1</mn></msub><msub><mi>a</mi><mn>2</mn></msub>
      <mo>⋯</mo><msub><mi>a</mi><mi>n</mi></msub></mrow>'''
geometric_mean = f'<mroot>{factor_product}<mi>n</mi></mroot>'
multi_am_gm = f'<math>{arithmetic_mean}<mo>≥</mo>{geometric_mean}</math>'
add('算术平均数 ≥ 几何平均数（多项）', 'AM–GM for positive numbers',
    f'''<p>设 a₁、a₂、…、aₙ 为 n 个正数。</p>
    <div class="key"><div class="eq">{multi_am_gm}</div>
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

exercises(practice[3][:5])

mean_symbol = '<mover accent="true"><mi>a</mi><mo>¯</mo></mover>'
mean_power = f'<msup>{mean_symbol}<mi>n</mi></msup>'
add('和一定，各数相等时积最大', '',
    f'''<p>设 a₁、a₂、…、aₙ 为 n 个正数。</p>
    <div class="key">
      <div class="eq"><math>{mean_symbol}<mo>=</mo>{arithmetic_mean}</math></div>
      <div class="eq"><math>{factor_product}<mo>&lt;</mo>{mean_power}</math>
        <span>（a₁、a₂、…、aₙ 不全相等）</span></div>
    </div>
    <div class="derivation">
      <h2>证明</h2>
      <p>这个公式不用另证。把多项均值不等式换个写法就能看出来。</p>
      <div class="eq"><math>{geometric_mean}<mo>≤</mo>{mean_symbol}</math></div>
      <p>两边同时取 n 次方，去掉根号。</p>
      <div class="eq"><math>{factor_product}<mo>≤</mo>{mean_power}</math></div>
      <p>只有各数全相等时，等号才成立。</p>
    </div>''',
    '先看方框，请孩子用自己的话说说，原来的积和把每个数都换成平均数以后的积，哪个大。'
    '再看下面两行，观察去掉左边的根号时，右边发生了什么变化。'
    '如果孩子把两式当成两个独立的公式，先让他指认两式中相同的乘积和平均数，再从下往上读一遍。'
    '能看出它们说的是同一件事，并能解释为什么不全相等时用小于号，就可以继续。', 'product-bound')

exercises(practice[3][5:])
start_group('平方平均数与算术平均数')
am, gm, rms = '{a+b/2}', '√{ab}', '√{a²+b²/2}'

averages = [
    ('平方平均数', 'Root mean square', rms,
     '也叫均方根。统计学中的方差也用到了“先平方，再平均”的思路。<br>'
     '均方根会放大较大数的影响。两数之和不变时，两个数离得越远，均方根就越大，相等时最小。'),
    ('算术平均数', 'Arithmetic mean', am, '两段时间相同，求平均速度。'),
    ('几何平均数', 'Geometric mean', gm, '连续两次增长，求每次的平均增长倍数。'),
]
add('三种平均数', 'Three means',
    '<p>a、b 都是正数。</p><div class="means">' +
    ''.join(f'<div><h2>{label}<small lang="en">{en}</small></h2>{math(expr)}<p>{scene}</p></div>'
            for label,en,expr,scene in averages) + '</div>' +
    key(rms+'≥'+am+'≥'+gm, '（当且仅当 a = b 时，等号成立）'),
    '均方根对原数求平方，方差对各数与平均数的差求平方。均方根的平方等于算术平均数的平方加上总体方差。<br>等时间行驶相同的总路程，需要 2m = a + b。保持两期总增长倍数，需要 m² = ab。'
    '这里的增长倍数是新值与原值的比。算术平均数与几何平均数的关系已在第一节得到。'
    '下一页证明平方平均数与算术平均数的关系。三个平均数在 a = b 时相等。', 'uses')

add('平方平均数与算术平均数', '',
    f'''{mean_statement(am+'≤'+rms)}
    <div class="derivation"><h2>证明</h2>
      <p>两边都是正数，可以用平方比较。</p>
      {eq('{a²+b²/2}-({a+b/2})²={(a-b)²/4}≥0')}
    </div>''',
    '先比较平方平均数的平方与算术平均数的平方。通分后两者的差是 (a − b)²/4。'
    '两种平均数都为正，所以比较平方就能比较原数。差为 0 当且仅当 a = b。', 'compare')

formula_page('平方平均数与算术平均数', rms+'≥'+am, [
    (math('a²+b²≥2('+am+')²'), '', '原式两边平方，再乘 2。'),
    (math('a²+b²≥{(a+b)²/2}'), '', '右边的分母平方后是 4，与 2 约分。'),
    (math('(a+b)²≤2(a²+b²)'), '', '上式两边乘 2，再交换左右两边。'),
])

exercises(practice[1])
start_group('两个实数的平方和', separator='blank')
add('两个实数的平方和', '',
    f'''{mean_statement('a²+b²≥2ab', '(a,b∈ℝ)')}
    <div class="derivation"><h2>证明</h2>
      {eq('a²+b²-2ab=(a-b)²≥0')}
    </div>''',
    '这条平方和不等式由作差得到，不限制两个数的正负。两个负数相等时也会取等。'
    '平方平均数本身总是非负。对任意实数，前一小节的作差式推出平方平均数不小于算术平均数的绝对值。'
    '因此相等的负数虽然在平方和不等式中取等，其算术平均数仍小于平方平均数。', 'compare')

exercises(practice[2])
start_group('三个数的平方和')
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

exercises(practice[4])

def render(p):
    body = p['body']
    title = p['title']
    if notice := p.get('question', {}).get('notice'):
        title = title.removesuffix(notice) + f'<span class="notice">{notice}</span>'
    if p['style'] == 'blank':
        return f'<section id="p{p["id"]}" class="blank" aria-label="空白分隔页" hidden></section>'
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
      <div class="type">{p['kind']}</div><h1>{title}<small lang="en">{p['english']}</small></h1>
      {body}</div></section>'''


def note(p, book):
    if p['kind'] == '休息':
        return ''
    source = ''
    q = p.get('question')
    if q and 'web' in q:
        source = web_link(q)
    elif q and 'local_source' in q:
        source = f'<small>{q["local_source"]}</small>'
    elif q:
        if 'document' in q:
            label, book = map(escape, q['document'])
            label += f' · PDF 第 {q["pdf"]} 页'
        elif q['supplement']:
            book = f'../../reference/高考教材/02-不等式/{q["reference"]}.pdf'
            label = f'{q["reference"]} · PDF 第 {q["pdf"]} 页'
        else:
            label = f'第一册 · 第 {q["lesson"]} 讲 · 第 {q["printed"]} 页'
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
    js += '\n' + (here/'teacher_shortcut.js').read_text('utf8')
    def option(p):
        label = p.get('menu_title', p['title'])
        q = p.get('question')
        if q and q.get('parts'):
            label += ' · 口算'
        elif q and ('local_source' in q or 'web' in q):
            label += f' · {q["source"]}'
        elif q and 'document' in q:
            label += f' · {escape(q["document"][0])} {q["source"]}'
        elif q:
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
