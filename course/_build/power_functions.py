"""A1 第一册第 7 讲的知识点与教材例题。"""
from base64 import b64encode
from html import escape
from pathlib import Path
import re

from build_inequalities import lines
from function_property_exercises import feedback_reasons, math_markup
from functions_basics import figure, render_slide, render_teacher
from functions_properties import model_math
from inequality_inputs import controls

slug = '03-power-and-hook-functions.html'
title = '幂函数与对勾函数'
description = '从熟悉的幂函数图像出发，学习对勾函数的走势、值域和最值'
styles = ('inequalities.css', 'functions.css', 'function_properties.css', 'power_functions.css')
script = ('inequalities.js', 'cancellation.js', 'function_property_inputs.js',
          'power_functions_inputs.js', 'power_explorer.js', 'power_hook_explorer.js')
slides = [dict(id=1, title=title, kind='封面')]
groups = []
questions = []
FIGURES = Path(__file__).with_name('power_function_figures')
SOURCE_FIGURES = Path(__file__).resolve().parents[2]/'reference/A1教材/images/textbook1'


def source(page, name):
    return dict(lesson=7, printed=page, pdf=page-5, source=name, supplement=False)


def section(name):
    if groups:
        slides.append(dict(id=len(slides)+1, title='休息', kind='休息'))
    groups.append(name)


def expression(text):
    """Keep cube roots in native MathML alongside the shared power and fraction notation."""
    if (text[:1], text[-1:]) in (('[', ')'), ('(', ']')):
        endpoints = model_math(text[1:-1])[6:-7]
        if 'x_0' in text or '√{ab}' in text:
            endpoints = re.sub(r'<mo>([−+])</mo><mo>∞</mo>',
                               r'<mo lspace="0em" rspace="0em">\g<1>∞</mo>', endpoints)
            endpoints = endpoints.replace('<mo>−</mo>', '<mo lspace="0em" rspace="0em">−</mo>')
            endpoints = endpoints.replace('<mo>,</mo>', '<mo lspace="0em" rspace=".15em">,</mo>')
        return f'<math><mo>{text[0]}</mo>{endpoints}<mo>{text[-1]}</mo></math>'
    roots = []

    def reserve(match):
        roots.append(model_math(match[1])[6:-7])
        return chr(0xE500+len(roots)-1)

    html = model_math(re.sub(r'∛\{([^{}]+)\}', reserve, text))
    for i, radicand in enumerate(roots):
        html = html.replace(f'<mo>{chr(0xE500+i)}</mo>',
                            f'<mroot><mrow>{radicand}</mrow><mn>3</mn></mroot>')
    return html


def prose(text):
    return math_markup(text, expression)


def power_examples():
    rows = []
    start = expression('y=')[:-7]
    for example in ('x', 'x^2', 'x^3', 'x^[{1/2}]=√{x}', 'x^[−2]={1/x^2}',
                    'x^[−{1/2}]={1/√{x}}'):
        power, equals, equivalent = example.partition('=')
        if equals:
            # Reserve the same width for each power before the second equals sign.
            term = expression(power)[6:-7]
            end = expression(f'={equivalent}')[6:]
            formula = f'{start}<mpadded width="1.75em">{term}</mpadded>{end}'
        else:
            formula = expression(f'y={power}')
        rows.append(f'<p class="eq">{formula}</p>')
    return '<div class="power-examples"><p>例如：</p>'+''.join(rows)+'</div>'


def rule_examples(pairs):
    return '<div class="power-rules">'+''.join(
        f'<div class="power-rule"><div class="box">{prose(rule)}</div>{prose(worked)}</div>'
        for rule, worked in pairs
    )+'</div>'


def lecture(name, text, reference, *, en='', graphic='', teacher_graphic=None, note='', condition=''):
    title_html = ''
    if condition:
        title_html = name+'：'+math_markup(condition, expression, escape)
        name += '：'+condition.replace('$', '')
    body = prose(text)
    slides.append(dict(id=len(slides)+1, title=name, kind='讲解', group=len(groups),
                       menu=escape(name), title_html=title_html,
                       en=en, body=body+graphic, reference=reference, note=note,
                       teacher_body=body+(graphic if teacher_graphic is None else teacher_graphic)))


def example(target, stem, reasoning, answer, reference, *, key='', options=(), feedback='',
            graphic='', diagram='', radical=False):
    number = len(questions)+1
    keys = (key,) if isinstance(key, str) and key else tuple(key)
    page = dict(id=len(slides)+1, num=number, title=f'第 {number:02} 题', kind='例题',
                group=len(groups), target=target, prompt=stem, keys=keys, diagram=diagram,
                options=options, reasons=(feedback,) if feedback else (), radical=radical,
                proof=prose(reasoning)+graphic, answer=prose(answer), show_answer=True, **reference)
    questions.append(page)
    slides.append(page)


def plot(label, bounds, curves, *, dots=(), dashed=(), guides=(), axis_labels=(), math_labels=()):
    """Draw true coordinate plots with the line and point styles of 《函数性质》."""
    left, right, bottom, top = bounds

    def X(x):
        return 34+256*(x-left)/(right-left)

    def Y(y):
        return 159-139*(y-bottom)/(top-bottom)

    x0, y0 = X(0), Y(0)
    vertical_axis = f'M{x0:g} 165V12'
    if (0, bottom, 0, top) in dashed:
        vertical_axis = f'M{x0:g} 20V12'
    drawing = (
        f'<path class="property-axis" d="M29 {y0:g}H299l-6 -3m6 3l-6 3 '
        f'{vertical_axis}l-3 6m3 -6l3 6"/>'
        f'<text x="309" y="{y0+5:g}">x</text><text x="{x0+12:g}" y="16">y</text>'
        f'<text x="{x0-10:g}" y="{y0+14:g}">O</text>'
    )
    for a, b, c, d in dashed:
        drawing += f'<path class="power-dash" d="M{X(a):g} {Y(b):g}L{X(c):g} {Y(d):g}"/>'
    for a, b, c, d in guides:
        drawing += f'<path class="power-guide" d="M{X(a):g} {Y(b):g}L{X(c):g} {Y(d):g}"/>'
    for function, start, end, color in curves:
        inputs = (start+(end-start)*i/260 for i in range(261))
        points = [(X(x), Y(y)) for x in inputs if bottom <= (y := function(x)) <= top]
        path = 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x, y in points)
        drawing += f'<path class="property-curve {color}" d="{path}"/>'
    for x, y, name, dx, dy in dots:
        u, v = X(x), Y(y)
        drawing += f'<circle class="property-point" cx="{u:g}" cy="{v:g}" r="3.6"/>'
        if name:
            drawing += f'<text class="power-point-label" x="{u+dx:g}" y="{v+dy:g}">{name}</text>'
    for x, y, name, dx, dy, anchor in axis_labels:
        drawing += (f'<text class="power-point-label" x="{X(x)+dx:g}" y="{Y(y)+dy:g}" '
                    f'text-anchor="{anchor}">{name}</text>')
    for x, y, formula, dx, align in math_labels:
        drawing += (f'<foreignObject x="{X(x)+dx:g}" y="{Y(y)-11:g}" width="66" height="22">'
                    f'<div xmlns="http://www.w3.org/1999/xhtml" class="power-hook-axis-formula {align}">'
                    f'{expression(formula)}</div></foreignObject>')
    return figure(label, 320, 183, drawing)


EXPONENTS = (
    (10, 1), (5, 1), (4, 1), (3, 1), (2, 1), (1, 1),
    (1, 2), (1, 3), (1, 4), (1, 5), (1, 10), (0, 1),
    (-1, 10), (-1, 5), (-1, 4), (-1, 3), (-1, 2),
    (-1, 1), (-2, 1), (-3, 1), (-4, 1), (-5, 1), (-10, 1),
)


def exponent_facts(sign, integers):
    odd = '$ℝ$ 上递增' if sign > 0 else '$(−∞,0)$ 上递减'

    if integers:
        scope = ''
        variable = 'a'
        even = '$(−∞,0]$ 上递减' if sign > 0 else '$(−∞,0)$ 上递增'
        even_parity = '偶函数'
    else:
        minus = '−' if sign < 0 else ''
        exponent = expression(f'a={minus}{{1/n}}')
        scope = f'<p class="power-facts-scope">{exponent}，{expression("n")} 为大于 1 的整数。</p>'
        variable = 'n'
        even = '在区间 $[0,+∞)$ 上是增函数。' if sign > 0 else '在区间 $(0,+∞)$ 上是减函数。'
        even_parity = (
            f'图像在 {expression("y")} 轴左侧没有点，<wbr>'
            '<span class="power-whole-phrase">既不是奇函数，</span><wbr>'
            '<span class="power-whole-phrase">也不是偶函数。</span>'
        )

    variable = expression(variable)
    return (
        f'<div class="power-observation power-facts">{scope}'
        '<table class="power-facts-table"><thead><tr><th scope="col">性质</th>'
        f'<th scope="col">{variable} 为奇数</th><th scope="col">{variable} 为偶数</th></tr></thead>'
        '<tbody><tr><th scope="row">单调性</th>'
        f'<td>{math_markup(odd, expression, escape)}</td><td>{math_markup(even, expression, escape)}</td></tr>'
        f'<tr><th scope="row">奇偶性</th><td>奇函数</td><td>{even_parity}</td></tr>'
        '</tbody></table></div>'
    )


def exponent_explorer(default, *, sign=0, integers=False, first_quadrant=False):
    if sign == 0:
        choices = EXPONENTS
    elif integers:
        values = range(10, 0, -1) if sign > 0 else range(-1, -11, -1)
        choices = [(n, 1) for n in values]
    else:
        denominators = range(2, 12) if sign > 0 else range(11, 1, -1)
        choices = [(sign, d) for d in denominators]
    buttons = []
    for n, d in choices:
        label = str(n).replace('-', '−')
        value = label if d == 1 else f'{label}/{d}'
        minus = '−' if n < 0 else ''
        markup = label if d == 1 else f'{minus}{{{abs(n)}/{d}}}'
        pressed = 'true' if (n, d) == default else 'false'
        buttons.append(
            f'<button type="button" data-n="{n}" data-d="{d}" aria-label="{value}" '
            f'aria-pressed="{pressed}">{expression(markup)}</button>'
        )
    if sign == 0:
        choices_style = 'power-choices-overview'
        explorer_style = ''
        observation = ''
        if first_quadrant:
            observation = (
                '<div class="box power-observation power-quadrant-facts"><ol>'
                f'<li>幂函数的图像都经过点 {expression("(1,1)")}。'
                f'在这一点，{expression("|a|")} 越大，图像越陡。</li>'
                f'<li>{expression("a>0")} 时，在 {expression("[0,+∞)")} 上是增函数，图像经过原点。</li>'
                f'<li>{expression("a<0")} 时，在 {expression("(0,+∞)")} 上是减函数，'
                f'图像不经过原点<span class="power-whole-phrase">（{expression("x=0")} 时无定义）。</span></li>'
                '</ol></div>'
            )
    else:
        observation = exponent_facts(sign, integers)
        choices_style = 'power-choices-comparison'
        explorer_style = ' power-explorer-comparison'
    quadrant = ' data-first-quadrant' if first_quadrant else ''
    return (
        f'<div class="power-explorer{explorer_style}">'
        f'<svg class="power-coordinate" viewBox="0 0 356 356" role="img" aria-label="幂函数图像"{quadrant}></svg>'
        '<p class="power-current"><math><mi>y</mi><mo>=</mo><msup><mi>x</mi>'
        '<mrow data-exponent></mrow></msup></math></p>'
        '<div class="power-controls"><input type="range" min="0" '
        f'max="{len(choices)-1}" step="1" value="{choices.index(default)}" aria-label="指数 a">'
        f'<div class="power-choices {choices_style}" role="group" aria-label="选择指数 a">'
        + ''.join(buttons) + '</div></div>'
        + observation + '</div>'
    )


def hook_plot(b, label, *, a=1, annotate=True):
    def evaluate(x):
        return a*x+b/x

    def number(value):
        return f'{value:g}'.replace('-', '−')

    curves = ((evaluate, -5.1, -.08, ''), (evaluate, .08, 5.1, ''))
    dots = ((-1, 0, '−1', 2, -8), (1, 0, '1', -2, 16)) if b == -1 and a == 1 else ()
    dashed = ()
    if a*b > 0:
        x0 = (b/a)**.5
        y0 = evaluate(x0)
        dots = ((-x0, -y0, f'({number(-x0)}, {number(-y0)})', -57, 27 if y0 < 0 else -8),
                (x0, y0, f'({number(x0)}, {number(y0)})', 9, -12 if y0 < 0 else 17))
        if not annotate:
            dashed = ((-5.1, -5.1*a, 5.1, 5.1*a),)
    return plot(label, (-5.1, 5.1, -7, 7), curves,
                dots=dots if annotate else (), dashed=dashed)


def hook_panel(graphic, text):
    caption = prose('~$y=x+{4/x}$')
    return f'<div class="power-hook-row"><div>{caption}{graphic}</div><div>{prose(text)}</div></div>'


def positive_hook_panel(content, *, mark_points=False, intervals=False, range_limits=False, asymptotes=False):
    # Normalize x by √(b/a) and y by √(ab). The positive scales preserve both branches.
    def shape(t):
        return t+1/t

    label = 'a、b 都为正时，y=ax+b/x 的图像在第一、第三象限。'
    dots = ()
    if mark_points:
        label += 'P 是右支最低点，Q 是左支最高点。'
        dots = ((-1, -2, 'Q', -17, -8), (1, 2, 'P', 9, 17))
    curves = ((shape, -2.55, -.04, ''), (shape, .04, 2.55, ''))
    guides = ()
    axis_labels = ()
    math_labels = ()
    dashed = ()
    extra_class = ''
    if intervals:
        label += '绿色段递增，棕色段递减。两个勾点向坐标轴投影，标出 x₀、−x₀ 和 y₀、−y₀。'
        curves = ((shape, -2.55, -1, ''), (shape, -1, -.04, 'power-decreasing'),
                  (shape, .04, 1, 'power-decreasing'), (shape, 1, 2.55, ''))
        dots = ((-1, -2, '', 0, 0), (1, 2, '', 0, 0))
        guides = ((-1, -2, -1, 0), (-1, -2, 0, -2), (1, 2, 1, 0), (1, 2, 0, 2))
        axis_labels = ((-1, 0, '−x₀', 0, -6, 'middle'), (1, 0, 'x₀', 0, 17, 'middle'),
                       (0, -2, '−y₀', 7, 4, 'start'), (0, 2, 'y₀', -7, 4, 'end'))
    if range_limits:
        extra_class = ' power-hook-range'
        label += '水平虚线标出右支最低值 2√(ab) 和左支最高值 −2√(ab)。'
        dots = ((-1, -2, '', 0, 0), (1, 2, '', 0, 0))
        guides = ((-1, -2, 0, -2), (1, 2, 0, 2))
        math_labels = ((0, 2, '2√{ab}', -73, 'align-end'), (0, -2, '−2√{ab}', 7, ''))
    if asymptotes:
        extra_class = ' power-hook-asymptotes'
        label += '两条虚线是 y 轴 x=0 和直线 y=ax。'
        dashed = ((0, -3.5, 0, 3.5), (-2.55, -2.55, 2.55, 2.55))
        math_labels = ((0, 2.3, 'x=0', -75, 'align-end'), (1.7, 1.05, 'y=ax', 0, ''))
    graphic = plot(label, (-2.55, 2.55, -3.5, 3.5), curves, dots=dots, dashed=dashed, guides=guides,
                   axis_labels=axis_labels, math_labels=math_labels)
    caption = prose('~$y=ax+{b/x}$（$a>0$，$b>0$）')
    return (f'<div class="power-hook-row power-hook-general{extra_class}">'
            f'<div class="power-hook-copy">{content}</div>'
            f'<div class="power-hook-diagram">{caption}{graphic}</div></div>')


def hook_explorer(text):
    caption = expression('y=ax+{b/x}')
    condition = expression('a>0,b>0').replace('<mo>&gt;</mo>', '<mo data-hook-inequality>&gt;</mo>')
    diagram = figure('对勾函数的图像', 400, 290, '')
    sliders = ''.join(
        f'<label class="power-hook-slider"><span>{expression(name+"=")}'
        f'<span data-hook-value>{value}</span></span>'
        f'<input type="range" aria-label="系数 {name}" min="1" max="3" step="0.25" value="{value}"></label>'
        for name, value in (('a', 1), ('b', 2))
    )
    return ('<div class="power-hook-row power-hook-general power-hook-explorer">'
            f'<div class="power-hook-copy">{prose(text)}</div>'
            f'<div class="power-hook-diagram"><p class="eq">{caption}（{condition}）</p>{diagram}</div>'
            '<div class="power-hook-controls">'
            '<div class="power-hook-signs" role="group" aria-label="系数符号">'
            '<button type="button" data-hook-sign="1" aria-pressed="true">同正</button>'
            '<button type="button" data-hook-sign="-1" aria-pressed="false">同负</button></div>'
            f'{sliders}</div></div>')


def source_figure(filename, label):
    picture = b64encode((SOURCE_FIGURES/filename).read_bytes()).decode('ascii')
    return (f'<figure class="power-source-figure"><img src="data:image/jpeg;base64,{picture}" '
            f'alt="{escape(label)}"></figure>')


def text_options(*options):
    return tuple(math_markup(option, expression, escape) for option in options)


def original_options():
    labels = (
        '只在 y 轴右侧，向右递减的曲线',
        '从原点出发，向右递增的曲线',
        '两支曲线在原点相接，关于 y 轴对称',
        '两支曲线分居 y 轴两侧，关于 y 轴对称',
    )
    return tuple(
        f'<img src="data:image/png;base64,{b64encode((FIGURES/f"example1-{letter}.png").read_bytes()).decode()}" '
        f'alt="{label}">'
        for letter, label in zip('abcd', labels, strict=True)
    )


def task(page, teacher=False):
    keys = page['keys']
    options = page['options']
    stem = page['prompt']
    if not keys:
        instruction = '' if teacher else '<p class="note">请在纸上画图、写出各项，再展开核对。</p>'
        return '<div class="practice-paper">'+prose(stem)+instruction+'</div>'

    render_fields = lambda text: lines(text, keys, teacher)
    inline_fields = '?' in stem
    fields = '' if inline_fields else math_markup('=?', expression, render_fields)
    body = math_markup(stem, expression, render_fields) if inline_fields else prose(stem)
    if options:
        picture = ' power-graph-options' if options[0].startswith('<img') else ''
        items = []
        for letter, option in zip('ABCD', options, strict=True):
            opening = '<div>' if teacher else f'<button type="button" value="{letter}" aria-pressed="false">'
            closing = '</div>' if teacher else '</button>'
            items.append(f'{opening}<b>{letter}</b><span>{option}</span>{closing}')
        choices = f'<div class="practice-options options{picture}" role="group" aria-label="选项">{"".join(items)}</div>'
        if page['diagram']:
            choices = f'<div class="power-source-layout">{page["diagram"]}{choices}</div>'
        body += choices
        if not teacher:
            body += fields
    else:
        body += fields
    if teacher:
        return body

    note, symbols = ('根号可以用 √ 或 sqrt( ) 输入。', '√') if page['radical'] else ('', '')
    radical = ' data-positive-radical' if page['radical'] else ''
    choice_style = ' power-multiple-choice' if options else ''
    return (f'<form class="practice-form{choice_style}"{radical}>{body}{controls(keys, note, symbols=symbols)}'
            f'{feedback_reasons(page, expression)}</form>')


def render(page):
    if page.get('title_html'):
        page = dict(page, title=page['title_html'])
    cover = page['kind'] == '封面'
    markup = render_slide(page, slides=slides, groups=groups, slug=slug, title=title,
                          category='基础', artwork=hook_plot(4, '对勾函数的两支曲线', annotate=False)
                          if cover else '', render_task=task)
    if cover:
        return markup
    heading, end, body = markup.partition('</h1>')
    if 'power-facts-table' in body:
        body = re.sub(r'<mo>([−+])</mo><mo>∞</mo>', r'<mo lspace="0em" rspace="0em">\g<1>∞</mo>', body)
    return f'{heading}{end}<div class="power-page-body">{body.removesuffix("</section>")}</div></section>'


def lecture_sources(source_link):
    return [(page, source_link(page['reference'])) for page in slides if page['kind'] == '讲解']


def teacher(book, source_link):
    answers = render_teacher(groups=groups, question_pages=[dict(page, target='') for page in questions], slug=slug, title=title,
                             source_link=source_link, render_task=task)
    answers = answers.replace('</nav>', '<a href="#lecture-notes">知识点</a></nav>', 1)
    notes = ''.join(
        f'<article id="n{page["id"]}"><small>课件第 {page["id"]} 页</small>'
        f'<h3>{page["title_html"] or escape(page["title"])}</h3>'
        f'{page["teacher_body"].replace("<details>", "<details open>")}'
        f'{prose(page["note"]) if page["note"] else ""}'
        f'<div class="ref">{reference}<a href="{slug}#p{page["id"]}">返回本页</a></div></article>'
        for page, reference in lecture_sources(source_link)
    )
    return answers.removesuffix('</article>')+'<h2 id="lecture-notes">知识点</h2>'+notes+'</article>'


section('幂函数')
lecture('幂函数', '>形如 $y=x^a$（$a$ 是常数）的函数，叫作**幂函数**。',
        source(57, '知识点一 · 幂函数的定义'), en='Power function', graphic=power_examples())

lecture('分数指数', '',
        dict(lesson=8, printed=67, pdf=61, supplement=False,
             source='知识点一 · 分数指数幂的运算法则'),
        en='Fractional exponents',
        graphic=rule_examples((
            ('先约成最简分数，分母取正。', '$8^[−{4/6}]=8^[−{2/3}]$'),
            ('分母是几，就开几次方根。', '$∛{8}=2$'),
            ('分子的绝对值表示乘方的次数。', '$2^2=4$'),
            ('指数为负时，最后取倒数。', '$8^[−{2/3}]={1/4}$'),
        )) + '<div class="power-exponent-combined">' + prose('合起来算')
        + '<div class="power-exponent-equation">' + expression('8^[−{4/6}]')
        + '<div class="power-exponent-steps">'
        + expression('=8^[−{2/3}]={1/(∛{8})^2}')
        + '</div></div></div>')

lecture('定义域', '',
        dict(lesson=8, printed=66, pdf=60, supplement=False,
             source='知识点一 · 整数指数幂与根式；分数指数规则续见第 67 页'),
        en='Domain',
        graphic=rule_examples((
            ('指数为 0 时，底数不能为 0。', '$x^0=1$，$x≠0$'),
            ('偶次根号下的数不能为负。', '$x^[{1/2}]=√{x}$，$x≥0$'),
            ('指数为负时，底数不能为 0。',
             '$x^[−2]={1/x^2}$，$x≠0$\n$x^[−{1/2}]={1/√{x}}$，$x>0$（要同时满足上述两条）'),
        )),
        note='教材第 8 讲第 67 页在底数为正的条件下给出分数指数幂的运算法则。'
             '本页按实数根式判断幂函数的定义域。最简分母为奇数时，负数也能开奇次方根。')

lecture('幂函数的图像', '',
        source(57, '知识点一 · 幂函数图像及共同点'),
        graphic=exponent_explorer((2, 1)),
        note='用 23 档指数比较四象限下的图像，坐标和刻度保持一致。')

lecture('幂函数的图像', '',
        source(57, '知识点一 · 幂函数的共同点及同一底数的幂大小比较'),
        graphic=exponent_explorer((2, 1), first_quadrant=True), condition='$x≥0$')

lecture('幂函数', '',
        source(57, '知识点一 · 正整数指数的图像与奇偶性'),
        graphic=exponent_explorer((2, 1), sign=1, integers=True), condition='$a$ 为正整数',
        note='切换 $x^2$ 与 $x^3$，对照左侧的升降和对称方式。')

lecture('幂函数', '',
        source(57, '知识点一 · 负整数指数的图像与奇偶性'),
        graphic=exponent_explorer((-1, 1), sign=-1, integers=True), condition='$a$ 为负整数',
        note='切换 $x^[−1]$ 与 $x^[−2]$，对照两个图像的左侧走势。'
             '区间内单调性要逐支判断，负奇数幂在整个定义域上并不递减。')

lecture('幂函数', '',
        source(57, '知识点一 · 正指数的图像；单位分数结合第 8 讲根式'),
        graphic=exponent_explorer((1, 2), sign=1), condition='$a$ 为正分数',
        note='本页只演示单位分数。分母为奇数时可以对负数开根，分母为偶数时只能对非负数开根。'
             '一般最简分数的奇偶性见第 03 题解析。')

lecture('幂函数', '',
        source(57, '知识点一 · 负指数的图像；单位分数结合第 8 讲根式'),
        graphic=exponent_explorer((-1, 2), sign=-1), condition='$a$ 为负分数',
        note='先开方，再取倒数。对照 $x^[−{1/3}]$ 和 $x^[−{1/4}]$ 的左侧是否有图像。')

example('从负分数指数辨认图像',
        '函数 $f(x)=x^[{−1/2}]$ 的大致图象是（　　）',
        '''分数指数 ${1/2}$ 表示开平方，负号表示还要取倒数。
~$x^[{−1/2}]={1/√{x}}$
所以 $x$ 必须大于 0，图像只在 $y$ 轴右侧，并且函数值为正。
从左往右，$√{x}$ 越来越大，它的倒数越来越小。所以应当选右侧向下走的图。''',
        '选 A。', source(58, '例题 1（2）'), key='A', options=original_options(),
        feedback='负分数指数可写成 $f(x)={1/√{x}}$。图像只在 $x>0$ 的一侧，且分母越大，函数值越小，因此选 A。')

example('用具体的幂函数检验说法',
        '下列说法中，正确的是（　　）',
        '''A. $y={1/x}$ 是幂函数。它过 $(1,1)$，但 $x=0$ 时无定义。
B. $y=x^0$ 的图像在 $(0,1)$ 处有一个空点。
C. $y={1/x}$ 关于原点对称，但在正半轴上递减。
D. 负指数对应正指数的倒数。在正半轴上，正指数幂随 $x$ 增大而变大，它的倒数随 $x$ 增大而变小。''',
        '选 D。', source(58, '变式 1（1）'), key='D',
        options=text_options(
            '幂函数的图象都经过点 $(1,1)$ 和点 $(0,0)$',
            '当 $α=0$ 时，函数 $y=x^α$ 的图象是一条直线',
            '若幂函数 $y=x^α$ 的图象关于原点对称，则 $y=x^α$ 在定义域内 $y$ 随 $x$ 的增大而增大',
            '幂函数 $y=x^α$，当 $α<0$ 时，在第一象限内函数值随 $x$ 值的增大而减小',
        ),
        feedback='选 D。负指数幂在正半轴上是正指数幂的倒数。$y={1/x}$ 不经过原点，而且是奇函数却在正半轴上递减。$y=x^0$ 在 $(0,1)$ 处有空点。')

example('在同一张图上比较指数并判断奇偶性',
        '如图所示是函数 $y=x^[{m/n}]$（$m$、$n$∈N* 且互质）的图象，则（　　）',
        '''左支也有图像，所以 $n$ 是奇数。图像关于 $y$ 轴对称，所以 $m$ 是偶数。
一般地，最简分数的分母为奇数时，把 $x$ 换成 $−x$，分子为奇数则函数值变号，为偶数则保持原值。分母为偶数时，负数不能代入，函数既非奇函数也非偶函数。
当 $x>0$ 时，任意实数指数的幂都有定义，可以在右边比较。
沿着 $x$ 轴取同一个输入。$0<x<1$ 时，曲线比 $y=x$ 高。$x>1$ 时，曲线比 $y=x$ 低。因此 ${m/n}<1$。
再看正半轴的形状。$0<a<1$ 时曲线越往右越平，$a=1$ 时沿直线 $y=x$ 上升，$a>1$ 时曲线越往右上升越快。
一般地，比较同一底数的两个幂，可以看它们的比。若 $a>b$，则 ${x^a/x^b}=x^[a−b]$，而 $a−b>0$。因此在 $0<x<1$ 时这个比小于 1，指数大的图像更低。在 $x>1$ 时这个比大于 1，指数大的图像更高。''',
        '选 C。', source(59, '变式 1（3）'), key='C',
        options=text_options(
            '$m$、$n$ 是奇数且 ${m/n}<1$',
            '$m$ 是偶数，$n$ 是奇数，且 ${m/n}>1$',
            '$m$ 是偶数，$n$ 是奇数，且 ${m/n}<1$',
            '$m$、$n$ 是偶数，且 ${m/n}>1$',
        ),
        diagram=source_figure('4424f7cf6d7a16f8bfc23cd1f57f45b661ee680f9f5c9299b20397bb1e8fd90a.jpg',
                              '教材原图。曲线关于 y 轴对称，在 0 和 1 之间高于直线 y=x，在 1 右边低于直线。'),
        feedback='选 C。曲线左右对称，说明分母为奇数、分子为偶数。曲线在直线 $y=x$ 的上方和下方分别对应 $0<x<1$ 和 $x>1$，因此 ${m/n}<1$。')

example('由图上一点判断奇偶性与单调性',
        '幂函数 $y=f(x)$ 的图象经过点 $(3,∛{3})$，则 $f(x)$ 是（　　）',
        '''图像过这个点，意味着把 $x=3$ 代入，得到的函数值是 $∛{3}$。
~$3^a=∛{3}=3^[{1/3}]$
底数固定为大于 1 的数 3，指数越大，幂越大。因此两个幂相等时，$a={1/3}$。
所以 $f(x)=∛{x}$。任意实数都能开立方，且 $∛{−x}=−∛{x}$，所以它是奇函数。
因为 ${1/3}>0$，它在 $(0,+∞)$ 上是增函数。''',
        '选 C。', source(60, '例题 2（1）'), key='C',
        options=tuple(math_markup(option, expression, escape) for option in (
            '偶函数，且在 $(0,+∞)$ 上是增函数',
            '偶函数，且在 $(0,+∞)$ 上是减函数',
            '奇函数，且在 $(0,+∞)$ 上是增函数',
            '非奇非偶函数，且在 $(0,+∞)$ 上是减函数',
        )),
        feedback='由图上这个点得到 $f(x)=∛{x}$。立方根能用于任意实数，换成 $−x$ 时函数值变号，所以它是奇函数。指数 ${1/3}>0$，所以在正半轴上递增，选 C。')

example('先用幂函数的定义确定系数',
        '幂函数 $y=(m^2−3m+3)x^[m²−m−1]$ 的图像不过原点，则 $m$ 的取值是?。',
        '''幂函数 $y=x^a$ 的系数是 1。因此 $m^2−3m+3=1$，解得 $m=1$ 或 $m=2$。
$m=1$ 时，指数为 $−1$，$x=0$ 无定义。
$m=2$ 时，指数为 $1$，图像过原点。所以只有 $m=1$ 符合题意。''',
        '$m=1$。', source(60, '变式 2（1）'), key='1')

section('对勾函数')
hook_definition = '>形如 $y=ax+{b/x}$（$a,b$ 是常数，且 $ab>0$）的函数，叫作**对勾函数**。|定义域为全体非零实数。'
lecture('对勾函数', '',
        source(62, '知识点二 · 对勾函数的定义和图像'), en='Hook-shaped function',
        graphic=hook_explorer(hook_definition),
        teacher_graphic=positive_hook_panel(prose(hook_definition)),
        note='学生页可先固定一个系数，只拖动另一个系数。切换同正、同负时，两个系数的绝对值保持不变。')

lecture('对勾函数的勾点', '',
        source(62, '知识点二 · 勾点坐标；基本不等式见第一册第 4 讲'),
        graphic=positive_hook_panel(
            prose('''$y=ax+{b/x}$（$a>0$，$b>0$，$x≠0$）。
>右支最低点为 $P(√{b/a},2√{ab})$。|左支最高点为 $Q(−√{b/a},−2√{ab})$。'''), mark_points=True)
        + '<details><summary>右支最低点的坐标怎样得到？</summary>'
        + prose('''在 $x>0$ 时，$ax$ 和 ${b/x}$ 都为正，乘积是 $ab$。基本不等式给出 $ax+{b/x}≥2√{ab}$。
当且仅当 $ax={b/x}$ 时取等。由 $x^2={b/a}$ 且 $x>0$，得 $x=√{b/a}$，此时右支取到最低值 $2√{ab}$。
把右支绕原点转半圈，可得左支最高点。''')
        + '</details>')

lecture('对勾函数的单调区间', '',
        source(62, '知识点二 · 单调性'),
        graphic=positive_hook_panel(
            prose('''$y=ax+{b/x}$（$a>0$，$b>0$，$x≠0$）。
$x_0=√{b/a}$，$y_0=2√{ab}$。
>在区间 $(−∞,−x_0]$ 上是增函数。|在区间 $[−x_0,0)$ 上是减函数。|在区间 $(0,x_0]$ 上是减函数。|在区间 $[x_0,+∞)$ 上是增函数。'''),
            intervals=True)
        + '<details><summary>为什么在勾点两边升降？</summary>'
        + prose('''取右支上两个输入 $0<x_1<x_2$，比较函数值。
~$f(x_2)−f(x_1)$
~$=(x_2−x_1)(a−{b/(x_1x_2)})$
两点都在勾点左侧（$x_2≤x_0$）时，$x_1x_2<x_0²={b/a}$，第二个括号为负。两点都在右侧（$x_1≥x_0$）时，乘积大于 $x_0²$，第二个括号为正。左支按原点对称得到。''')
        + '</details>',
        note='印刷第 62 页把纵坐标 $±2√{ab}$ 写进了单调区间。区间端点应为横坐标 $±√{b/a}$。')

lecture('对勾函数的奇偶性和值域', '',
        source(62, '知识点二 · 奇偶性和值域'),
        graphic=positive_hook_panel(
            prose('$y=f(x)=ax+{b/x}$（$x≠0$）。')
            + (f'<p class="power-hook-identity">因为：{expression("f(−x)=−ax+{b/(−x)}")}'
               f'<wbr>{expression("=−(ax+{b/x})=−f(x)")}</p>')
            + prose('所以：$f(x)$ 是奇函数，两支关于原点对称。')
            + '<h2 class="power-range-heading">值域</h2>'
            + prose('''>右支从 $2√{ab}$ 向上取值，|值域是 $[2√{ab},+∞)$。|左支从 $−2√{ab}$ 向下取值，|值域是 $(−∞,−2√{ab}]$。|$f(x)$ 的值域是 $(−∞,−2√{ab}]$ $∪$ $[2√{ab},+∞)$。'''),
            range_limits=True),
        note='印刷第 62 页的值域漏了可取的两个端点。数学上，右支从最低点向右连续上升且无上界，左支由奇性得到。')

lecture('对勾函数的渐近线', '',
        source(62, '知识点二 · 渐近线'),
        graphic=positive_hook_panel(
            prose('''看图中的两条虚线：
$x$ 越靠近 $0$，$ax$ 项越接近 $0$，曲线贴近 $y$ 轴。
$x$ 越远离 $0$，${b/x}$ 项越接近 $0$，曲线贴近直线 $y=ax$。'''), asymptotes=True),
        note='当 $x$ 趋近 $0$ 时，$ax$ 趋近 $0$，而 $|{b/x}|$ 越来越大。'
             '从正半轴趋近 $0$，右支向上贴近 $y$ 轴；从负半轴趋近 $0$，左支向下贴近 $y$ 轴。')

lecture('两种同号系数的图像', '',
        source(62, '知识点二 · 两种同号系数'),
        graphic='<div class="power-hook-compare"><div>'
        + prose('~$y=x+{4/x}$')
        + hook_plot(4, '系数都为正，曲线在第一和第三象限。')
        + '</div><div>' + prose('~$y=−x−{4/x}$')
        + hook_plot(-4, '系数都为负，曲线在第二和第四象限。', a=-1)
        + '</div><div class="box power-hook-cases">'
        + '<div>' + prose('两个系数都为正\n第一、第三象限') + '</div>'
        + '<div>' + prose('两个系数都为负\n第二、第四象限') + '</div>'
        + '</div></div>'
        + '<details><summary>系数同为负时，性质怎样变？</summary>'
        + prose('''右支最高点为 $(√{b/a},−2√{ab})$。
左支最低点为 $(−√{b/a},2√{ab})$。
与系数绝对值相同的同正情形相比，升降方向互换。
单调区间的分界横坐标和整体值域都不变。''')
        + '</details>',
        note='印刷第 62 页把第二、第四象限的条件也写作 $a,b>0$，应为 $a,b<0$。')

example('画出同号式的图像并写出性质',
        '画出 $y=x+{1/x}$ 的图像，并指出它的定义域、值域、奇偶性、单调区间',
        '''先看分母，$x=0$ 必须排除。把 $x$ 换成 $−x$，两项都变号，所以只要先画右支。
题中的系数是 $a=b=1$。在 $x>0$ 时，$x$ 和 ${1/x}$ 在 $x=1$ 时相等，和取到最小值 2。
右支先减后增。将右支绕原点转半圈，左支的最高点在 $(−1,−2)$。两支的升降区间分别写，跨过 0 的部分不连在一起。''',
        '''定义域： (−∞, 0) ∪ (0, +∞)。
值域： (−∞, −2] ∪ [2, +∞)。
奇偶性：奇函数。
单调递增区间： (−∞, −1] 和 [1, +∞)。
单调递减区间： [−1, 0) 和 (0, 1]。''',
        source(63, '例题 4（1）'),
        graphic=hook_plot(1, 'y = x + 1/x，第一和第三象限各一支，勾点为 (1, 2) 和 (−1, −2)'))

example('画出异号式的图像并写出性质',
        '画出 $y=x−{1/x}$ 的图像，并指出它的定义域、值域、奇偶性、单调区间',
        '''这里的系数异号，$ab<0$，不满足对勾函数的定义。同样先排除 $x=0$。把 $x$ 换成 $−x$，两项仍同时变号，所以它还是奇函数。
对右支，随着 $x$ 增大，$x$ 本身越来越大，${1/x}$ 越来越小，减去它以后，和就越来越大。
$x$ 很接近 0 时，${1/x}$ 可以任意大，右支往下延伸。$x$ 很大时，${1/x}$ 接近 0，右支往上延伸。连续的右支经过所有高度，左支绕原点得到，也一直递增。''',
        '''定义域： (−∞, 0) ∪ (0, +∞)。
值域：全体实数。
奇偶性：奇函数。
单调递增区间： (−∞, 0) 和 (0, +∞)。
没有单调递减区间。''',
        source(63, '例题 4（2）'),
        graphic=hook_plot(-1, 'y = x − 1/x，两侧各自递增，分别在 −1 与 1 处穿过 x 轴'))

section('对勾函数的应用')
example('用基本不等式求正半轴上的最小值',
        '若 $x>0$，则 $y=3x+{2/x}$ 的最小值',
        '''题目给了 $x>0$，所以 $3x$ 和 ${2/x}$ 都是正数，乘积是 6。
~$3x+{2/x}≥2√{6}$
当两项相等时取等。解 $3x={2/x}$，得到 $x=√{2/3}$，符合 $x>0$，所以这个下界确实能取到。''',
        '最小值为 $2√{6}$。', source(64, '例题 5（1）'), key='24', radical=True)

example('把勾点和题目允许的区间对照',
        '''函数 $y=x+{9/x}(2≤x≤7)$ 的最小值为?，
函数 $y=x−{9/x}(2≤x≤7)$ 的最小值为?，''',
        '''第一式的两项都是正数，且积为 9。两项相等时 $x=3$，此时 $y=6$。$3$ 在 $[2,7]$ 内，所以最小值取得到。
若题给的闭区间没有盖住勾点，就只看允许的那段。递增时取左端，递减时取右端。
第二式中，$x$ 增大时，$x$ 变大，$−{9/x}$ 也变大。整段都在递增，所以最小值在左端 $x=2$，等于 $2−{9/2}=−{5/2}$。''',
        '最小值依次为 $6$ 和 $−{5/2}$。', source(64, '变式 5（1）'), key=('6', '-5/2'),
        graphic='<div class="power-hook-compare"><div>' + prose('~$y=x+{9/x}$')
        + plot('只画 2 到 7，最低点在区间内的 (3,6)。', (-1.5, 8.5, -3, 9),
               ((lambda x: x+9/x, 2, 7, ''),), dots=((3, 6, '(3, 6)', 4, 17),))
        + '</div><div>' + prose('~$y=x−{9/x}$')
        + plot('只画 2 到 7，曲线递增，最小值在左端 x=2。', (-1.5, 8.5, -3, 9),
               ((lambda x: x-9/x, 2, 7, ''),), dots=((2, -2.5, 'x=2', 8, -3),))
        + '</div></div>')

example('改写分式后求最小值',
        '若 $x>1$，则 $y={x^2−x+1/x−1}$ 的最小值',
        '''分母是 $x−1$。分子前两项 $x^2−x$ 可以写成 $x(x−1)$，就能拆出一个 $x$。
~$y={x(x−1)+1/x−1}=x+{1/x−1}$
记 $t=x−1$，那么 $x=t+1$。原来 $x>1$，所以 $t>0$。
~$y=1+t+{1/t}$
$t$ 与 ${1/t}$ 都为正，积为 1。因此 $t+{1/t}≥2$。当 $t=1$，也就是 $x=2$ 时取等。''',
        '最小值为 $3$。', source(64, '例题 5（2）'), key='3')
