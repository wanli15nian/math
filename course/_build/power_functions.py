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
script = ('inequalities.js', 'cancellation.js', 'function_property_inputs.js', 'power_functions_inputs.js')
slides = [dict(id=1, title=title, kind='封面')]
groups = []
questions = []
FIGURES = Path(__file__).with_name('power_function_figures')


def source(page, name):
    return dict(lesson=7, printed=page, pdf=page-5, source=name, supplement=False)


def section(name):
    if groups:
        slides.append(dict(id=len(slides)+1, title='休息', kind='休息'))
    groups.append(name)


def expression(text):
    """Keep cube roots in native MathML alongside the shared power and fraction notation."""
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


def lecture(name, text, reference, *, en='', graphic='', note=''):
    slides.append(dict(id=len(slides)+1, title=name, kind='讲解', group=len(groups),
                       en=en, body=prose(text)+graphic, reference=reference, note=note))


def example(target, stem, reasoning, answer, reference, *, key='', options=(), feedback='',
            graphic='', radical=False):
    number = len(questions)+1
    page = dict(id=len(slides)+1, num=number, title=f'第 {number:02} 题', kind='例题',
                group=len(groups), target=target, prompt=stem, keys=(key,) if key else (),
                options=options, reasons=(feedback,) if feedback else (), radical=radical,
                proof=prose(reasoning)+graphic, answer=prose(answer), show_answer=True, **reference)
    questions.append(page)
    slides.append(page)


def plot(label, bounds, curves, *, dots=(), dashed=()):
    """Draw true coordinate plots with the line and point styles of 《函数性质》."""
    left, right, bottom, top = bounds

    def X(x):
        return 34+256*(x-left)/(right-left)

    def Y(y):
        return 159-139*(y-bottom)/(top-bottom)

    x0, y0 = X(0), Y(0)
    drawing = (
        f'<path class="property-axis" d="M29 {y0:g}H299l-6 -3m6 3l-6 3 '
        f'M{x0:g} 165V12l-3 6m3 -6l3 6"/>'
        f'<text x="309" y="{y0+5:g}">x</text><text x="{x0+12:g}" y="16">y</text>'
        f'<text x="{x0-10:g}" y="{y0+14:g}">O</text>'
    )
    for a, b, c, d in dashed:
        drawing += f'<path class="power-dash" d="M{X(a):g} {Y(b):g}L{X(c):g} {Y(d):g}"/>'
    for function, start, end, color in curves:
        inputs = (start+(end-start)*i/260 for i in range(261))
        points = [(X(x), Y(y)) for x in inputs if bottom <= (y := function(x)) <= top]
        path = 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x, y in points)
        drawing += f'<path class="property-curve {color}" d="{path}"/>'
    for x, y, name, dx, dy in dots:
        u, v = X(x), Y(y)
        drawing += (f'<circle class="property-point" cx="{u:g}" cy="{v:g}" r="3.6"/>'
                    f'<text class="power-point-label" x="{u+dx:g}" y="{v+dy:g}">{name}</text>')
    return figure(label, 320, 183, drawing)


def panels(*figures):
    return '<div class="power-plots">'+''.join(figures)+'</div>'


def caption(text, graphic):
    return '<div class="power-plot">'+text+graphic+'</div>'


def hook_plot(b, label, *, annotate=True):
    if b > 0:
        pivot = b**.5
        dots = ((-pivot, -2*pivot, f'(−{pivot:g}, −{2*pivot:g})', -12, -10),
                (pivot, 2*pivot, f'({pivot:g}, {2*pivot:g})', 27, 12))
    else:
        dots = ((-1, 0, '−1', 2, -8), (1, 0, '1', -2, 16))
    return plot(label, (-5.1, 5.1, -7, 7),
                ((lambda x: x+b/x, -5.1, -.08, ''), (lambda x: x+b/x, .08, 5.1, '')),
                dots=dots if annotate else (), dashed=((-5.1, -5.1, 5.1, 5.1),) if b > 0 else ())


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

    fields = math_markup('=?', expression, lambda text: lines(text, keys, teacher))
    body = prose(stem)
    if options:
        picture = ' power-graph-options' if options[0].startswith('<img') else ''
        items = []
        for letter, option in zip('ABCD', options, strict=True):
            opening = '<div>' if teacher else f'<button type="button" value="{letter}" aria-pressed="false">'
            closing = '</div>' if teacher else '</button>'
            items.append(f'{opening}<b>{letter}</b><span>{option}</span>{closing}')
        body += f'<div class="practice-options options{picture}" role="group" aria-label="选项">{"".join(items)}</div>'
        if not teacher:
            body += fields
    else:
        body += fields
    if teacher:
        return body

    note, symbols = ('根号可以用 √ 或 sqrt( ) 输入。', '√') if page['radical'] else ('', '')
    radical = ' data-positive-radical' if page['radical'] else ''
    return (f'<form class="practice-form"{radical}>{body}{controls(keys, note, symbols=symbols)}'
            f'{feedback_reasons(page, expression)}</form>')


def render(page):
    return render_slide(page, slides=slides, groups=groups, slug=slug, title=title,
                        category='基础', artwork=hook_plot(4, '对勾函数的两支曲线', annotate=False)
                        if page['kind'] == '封面' else '', render_task=task)


def lecture_sources(source_link):
    return [(page, source_link(page['reference'])) for page in slides if page['kind'] == '讲解']


def teacher(book, source_link):
    answers = render_teacher(groups=groups, question_pages=[dict(page, target='') for page in questions], slug=slug, title=title,
                             source_link=source_link, render_task=task)
    answers = answers.replace('</nav>', '<a href="#lecture-notes">知识点</a></nav>', 1)
    notes = ''.join(
        f'<article id="n{page["id"]}"><small>课件第 {page["id"]} 页</small>'
        f'<h3>{escape(page["title"])}</h3>{page["body"]}{prose(page["note"]) if page["note"] else ""}'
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

lecture('用平方差去掉根号', '''$x^[{1/2}]=√{x}$，这类根式出现在分母时，可以用平方差化去根号。
$√{5}−2$ 和 $√{5}+2$ 只有中间的符号不同。两式相乘，含根号的交叉项正好抵消。
~$(√{5}−2)(√{5}+2)$ $=5−4=1$
所以分子、分母同乘 $√{5}+2$ 后，分母就变成了 1。
~${1/√{5}−2}={√{5}+2/1}=√{5}+2$
>用平方差可以把两式的乘积写成下面的形式。|$(√{a}−√{b})(√{a}+√{b})$ $=a−b$|这样的一对式子叫作**共轭式**。这里 $a,b≥0$，分母和用来同乘的共轭式都不能为 0。''',
        dict(reference='第1讲　不等关系与不等式（课件）', pdf=17, source='分母有理化'))

positive_graph = plot(
    '第一象限内，平方根、一次和平方曲线都递增，在 (1, 1) 相交',
    (0, 2.3, 0, 3.3), ((lambda x: x**.5, 0, 2.3, ''), (lambda x: x, 0, 2.3, 'power-straight'),
                       (lambda x: x*x, 0, 2.3, 'power-square')),
    dots=((1, 1, '(1, 1)', 25, 19),))
negative_graph = plot(
    '第一象限内，倒数曲线递减，也经过 (1, 1)',
    (0, 2.3, 0, 3.3), ((lambda x: 1/x, .12, 2.3, ''),), dots=((1, 1, '(1, 1)', 22, -10),))
graph_legend = ('<p class="power-legend">'+expression('√{x}')+'<span class="power-label-straight">'
                +expression('x')+'</span><span class="power-label-square">'+expression('x^2')+'</span></p>')
lecture('正半轴上的图像', '''刚才看到，有的幂函数能代入负数，有的只能代入正数或零。先把它们放到 $x>0$ 的共同范围内比较。
>$a>0$ 时，$x^a$ 随 $x$ 增大而增大。|$a<0$ 时，$x^a$ 随 $x$ 增大而减小。|$a=0$ 时，$x^0=1$（这里 $x>0$），图像是一条水平线在正半轴上方的部分。
无论指数是多少，代入 $x=1$ 都得到 $y=1$，所以左右两图中的曲线都经过 $(1,1)$。''',
        source(57, '知识点一 · 幂函数图像和性质'),
        graphic=panels(caption(graph_legend, positive_graph),
                       caption(prose('~$x^[-1]$'), negative_graph))
        +prose('左图里，平方根曲线越往右越平，平方曲线越往右升得越快。'))

lecture('固定 x，比较不同指数', '''上一页是**固定指数**，沿一条图看 $x$ 怎样变化。现在把 $x$ 固定下来，看不同指数对应的图像谁更高。
>取 $x={1/4}$，有 $({1/4})^1>({1/4})^2$。当 $0<x<1$ 时，指数越大，图像越低。|取 $x=4$，有 $4^1<4^2$。当 $x>1$ 时，指数越大，图像越高。
这也是上一页三条递增曲线会在 $(1,1)$ 两边交换上下位置的原因。''',
        source(57, '知识点一 · 幂函数图像与指数大小'))

lecture('负半轴上的图像', '''前两页都在看 $x>0$。如果负数也能代入，就可以沿用上一课的奇偶性来判断左边的图。
先检查定义域是否关于 0 对称。然后把 $x$ 换成 $−x$，比较两个函数值。
>在 $f(x)=x^2$ 中，$(−x)^2=x^2$，所以 $f(−x)=f(x)$。它是偶函数，图像关于 $y$ 轴对称。|在 $f(x)=x^3$ 中，$(−x)^3=−x^3$，所以 $f(−x)=−f(x)$。它是奇函数，图像关于原点对称。
所以对这样的整数次幂，可以用指数的奇偶判断图像的对称方式。像 $y=√{x}$ 这样定义域不关于 0 对称的幂函数，既不是奇函数，也不是偶函数。''',
        source(57, '知识点一 · 幂函数的奇偶性'))

example('从负分数指数辨认图像',
        '函数 $f(x)=x^[{−1/2}]$ 的大致图象是（　　）',
        '''分数指数 ${1/2}$ 表示开平方，负号表示还要取倒数。
~$x^[{−1/2}]={1/√{x}}$
所以 $x$ 必须大于 0，图像只在 $y$ 轴右侧，并且函数值为正。
从左往右，$√{x}$ 越来越大，它的倒数越来越小。所以应当选右侧向下走的图。''',
        '选 A。', source(58, '例题 1（2）'), key='A', options=original_options(),
        feedback='负分数指数可写成 $f(x)={1/√{x}}$。图像只在 $x>0$ 的一侧，且分母越大，函数值越小，因此选 A。')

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

section('对勾函数')
lecture('对勾函数', '''前面分别看过 $y=x$ 和 $y={1/x}$。把同一个 $x$ 对应的两个值加起来，就得到 $y=x+{1/x}$。
在 $x>0$ 时，$x$ 随输入增大，${1/x}$ 却随输入减小。两项的变化方向不同，和的图像就需要一起看。
>更一般地，$y=ax+{b/x}$，其中 $a,b$ 是常数且 $ab>0$，叫作**对勾函数**。|$ax$ 和 ${b/x}$ 分别是一次项和倒数项。$x=0$ 时分母为零，所以定义域是所有非零实数。
先看 $a,b$ 都为正数时的图像，再看系数变号会发生什么。''',
        source(62, '知识点二 · 对勾函数的定义'), en='Hook-shaped function')

lecture('右支的最低点', '''当 $a,b>0$ 且 $x>0$ 时，两项 $ax$、${b/x}$ 都为正。第一项乘上第二项，$x$ 正好约掉，乘积总是 $ab$。
>两个正数的积固定时，两数相等，和最小。因此 $ax+{b/x}≥2√{ab}$。|当 $ax={b/x}$ 时取等，解得 $x=√{b/a}$（这里 $x>0$）。
把最低点的横坐标记作 $x_0=√{b/a}$，下一页用它区分左右两段。右支的最低点就是 $(x_0,2√{ab})$。横坐标说明**在哪儿取到**，纵坐标说明**取到多少**。''',
        source(62, '知识点二 · 勾点坐标；均值不等式见第一册第 4 讲'))

lecture('最低点两边怎样升降', '''知道了最低点的位置，再来看曲线怎样走到那里。像上一课一样，取同一侧的两个输入 $x_1<x_2$，用后一个函数值减去前一个。
这里 $f(x)=ax+{b/x}$，并且 $a,b>0$。一次项相减，得到 $a(x_2−x_1)$。倒数项通分后，分子是 $b(x_1−x_2)$。把它写成 $−b(x_2−x_1)$，两部分就能提出同一个因子。
~$f(x_2)−f(x_1)$
~$=(x_2−x_1)(a−{b/x_1x_2})$
在正半轴上，第一个括号总是正的，第二个括号决定升降。记得 $x_0²={b/a}$。
>当 $0<x_1<x_2≤x_0$，有 $x_1x_2<x_0²$，所以 ${b/x_1x_2}>a$，函数值变小。|当 $x_0≤x_1<x_2$，有 $x_1x_2>x_0²$，所以 ${b/x_1x_2}<a$，函数值变大。
所以右支在 $x_0$ 左边递减，在 $x_0$ 右边递增。''',
        source(62, '知识点二 · 单调性'),
        note='扫描原文把纵坐标 $±2√{ab}$ 写进了单调区间。区间写的是横坐标，分界应为 $±√{b/a}$。')

lecture('从右支得到左支', '''对勾函数的定义域关于 0 对称。把 $x$ 换成 $−x$，$ax$ 和 ${b/x}$ 同时变号，所以 $f(−x)=−f(x)$。把右支绕原点转半圈，就得到左支。
图中画的是 $y=x+{4/x}$。右支在 $(2,4)$ 处由减转增，左支在 $(−2,−4)$ 处由增转减。横坐标 ±2 标出两支各自在哪里改变升降方向，纵坐标 ±4 则是两支能取到的边界值。''',
        source(62, '知识点二 · 奇偶性、值域和渐近线'),
        graphic='<div class="power-hook-row">'
        +hook_plot(4, 'y = x + 4/x。右支在 (2, 4) 最低，左支在 (−2, −4) 最高，虚线为 y = x')
        +prose('''>当 $a,b>0$ 时，左支的函数值满足 $y≤−2√{ab}$，右支满足 $y≥2√{ab}$。两个边界值都能取到。|两支曲线靠近 $x=0$ 时向上或向下延伸。$x$ 离 0 很远时，${b/x}$ 越来越接近 0，曲线也越来越接近直线 $y=ax$。这两条直线叫作**渐近线**。''')
        +'</div>',
        note='印刷第 62 页的值域漏了两个可以取到的端点。右支从最低点向右连续上升并任意高，因此取得从该点纵坐标起的所有值，左支由奇性得到。')

lecture('系数符号与图像位置', '''上一页的右支在第一象限，是因为 $a,b>0$ 时，代入 $x>0$，两项都为正。左支与右支关于原点对称，所以在第三象限。
>如果 $a,b$ 都改成负数，每个输入的函数值都变号。原来的图像便关于 $x$ 轴翻到第二、第四象限。
如果两个系数异号，$ab<0$。例如在 $x−{1/x}$ 中，$x>0$ 时一项为正，另一项为负，不能套用刚才两个正项的最值结论。画这种图时，可以沿用先看一侧、再按奇性补另一侧的办法。''',
        source(62, '知识点二 · 两种同号图像；异号对照见例题 4（2）'),
        note='扫描原文第二、第四象限一项误写成 a、b 均正，正确条件是 a、b 均负。异号式用于对照教材定义的 ab>0 条件。')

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
        '''同样先排除 $x=0$。把 $x$ 换成 $−x$，两项仍同时变号，所以它还是奇函数。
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
lecture('先检查最低点能否取到', '''前面从整支曲线上读出了最低点。题目也可能只允许 $x$ 在某个区间内取值，这时能用的是图像落在这个区间内的那一段。
>对于 $ax+{b/x}$，当 $a,b>0$ 且 $x>0$，有 $ax+{b/x}≥2√{ab}$。|只有区间里含有 $x_0=√{b/a}$，才能取到这个下界，最小值才是 $2√{ab}$。
如果给定的是一个正数闭区间，而且整段都在 $x_0$ 的同一边，就用单调性。函数在这一段递增，取左端；在这一段递减，取右端。''',
        source(64, '题型五 · 对勾函数的应用'))

example('用基本不等式求正半轴上的最小值',
        '若 $x>0$，则 $y=3x+{2/x}$ 的最小值',
        '''题目给了 $x>0$，所以 $3x$ 和 ${2/x}$ 都是正数，乘积是 6。
~$3x+{2/x}≥2√{6}$
当两项相等时取等。解 $3x={2/x}$，得到 $x=√{2/3}$，符合 $x>0$，所以这个下界确实能取到。''',
        '最小值为 $2√{6}$。', source(64, '例题 5（1）'), key='24', radical=True)

lecture('把分母里的式子看成整体', '''上一题的分母就是 $x$，两项一眼能认出来。分母也可能是 $x$ 加上或减去一个数，这时可以先尝试把分母整体记成一个新字母。
换元时，原来对 $x$ 的限制也要换过去。例如，原来 $x>2$，若记 $t=x−2$，那么新的范围是 $t>0$。
>把式子和范围都改写成新变量以后，再找是否有“一项随 $t$ 变化、另一项随 ${1/t}$ 变化”的形式。|若两项都是正数并且乘积固定，就可以用刚才的方法。还要检查取等时的 $t$ 是否在新范围里。''',
        source(64, '题型五 · 分式最值'))

example('改写分式后求最小值',
        '若 $x>1$，则 $y={x^2−x+1/x−1}$ 的最小值',
        '''分母里是 $x−1$。分子前两项 $x^2−x$ 正好可以提出 $x$，写成 $x(x−1)$，这样就能除去分母。
~$y={x(x−1)+1/x−1}=x+{1/x−1}$
记 $t=x−1$，那么 $x=t+1$。原来 $x>1$，所以 $t>0$。
~$y=1+t+{1/t}$
$t$ 与 ${1/t}$ 都为正，积为 1。因此 $t+{1/t}≥2$。当 $t=1$，也就是 $x=2$ 时取等。''',
        '最小值为 $3$。', source(64, '例题 5（2）'), key='3')
