"""主教材第一册第 6 讲：基础知识点与习题。"""
import re

from build_inequalities import lines
from function_property_exercises import EXERCISES, gaokao, local_book, math_markup, parity_solution, render_task
from functions_basics import figure, render_slide, render_teacher, solution_lines
from parabola import formula

slug = '02-function-properties.html'
title = '函数性质'
description = '比较函数值、读图判断奇偶性，从函数满足的条件推出新关系'
styles = ('inequalities.css', 'functions.css', 'function_properties.css')
script = ('inequalities.js', 'cancellation.js', 'function_property_inputs.js')
groups = []
slides = [dict(id=1, title=title, kind='封面')]
questions = []

PARITY_NOTES = ('高考教材《函数的奇偶性及周期性》',
                '../../reference/高考教材/03-函数概念与基本初等函数/第3讲　函数的奇偶性及周期性.pdf')
ADDITIVE = 'f(x + y) = f(x) + f(y)'
MODEL_SOURCE = dict(lesson=6, printed=52, pdf=48, supplement=False)


def add_slide(name, kind, **content):
    page = dict(id=len(slides)+1, title=name, kind=kind, group=len(groups), **content)
    slides.append(page)
    return page


def section(name):
    groups.append(name)


def lecture(name, body):
    return add_slide(name, '讲解', en='', body=body)


def question(target, prompt, reasoning, answer, source, *, keys=(), show_answer=False,
             solution_extra='', reasons=(), **reference):
    number = len(questions)+1
    page = add_slide(f'第 {number:02} 题', '题目', num=number, target=target, source=source,
                     show_answer=show_answer, prompt=prompt, keys=keys, choices=None, formula='',
                     alternative='', proof=solution_lines(reasoning)+solution_extra,
                     answer=solution_lines(answer), reasons=reasons, **reference)
    questions.append(page)


def axes(x, y, origin='O'):
    return (f'<path class="property-axis" d="M12 {y}H224l-6 -3m6 3l-6 3 '
            f'M{x} 138V12l-3 6m3 -6l3 6"/><text x="226" y="{y+15}">x</text>'
            f'<text x="{x+12}" y="16">y</text><text x="{x-11}" y="{y+15}">{origin}</text>')


def monotone_graph(increasing, *, later_first):
    # In SVG coordinates X = 60 + 48x and Y = 84 ∓ 6x².
    # The quadratic Bézier traces the parabola exactly on the displayed range.
    sign = -1 if increasing else 1
    end_y = 84 + sign * 6 * 3.25**2
    input_y = 105 if increasing else 74
    equation = 'y = x²' if increasing else 'y = −x²'
    drawing = (
        '<path class="property-axis" d="M10 84H226 M60 158V12l-4 7m4 -7l4 7"/>'
        f'<path class="property-curve" d="M60 84Q138 84 216 {end_y:g}"/>'
        f'<path class="property-curve" d="M207 {end_y-2*sign:g}L216 {end_y:g}'
        f'L213 {end_y-8*sign:g}"/>'
        f'<text x="140" y="22">{equation}</text>'
        '<text x="72" y="19">y</text><text x="232" y="103">x</text><text x="53" y="105">0</text>'
        '<text x="130" y="154">D = [0, +∞)</text>')
    for index, value in zip(('₁', '₂'), (1.5, 2.5), strict=True):
        x = 60 + 48 * value
        y = 84 + sign * 6 * value**2
        drawing += (f'<path class="grid" d="M60 {y:g}H{x:g}V84"/>'
                    f'<circle class="property-point" cx="{x:g}" cy="{y:g}" r="4"/>'
                    f'<text x="{x:g}" y="{input_y}">x{index}</text>'
                    f'<text x="23" y="{y+5:g}">f(x{index})</text>')
    drawing += ('<path class="property-interval" d="M60 84H226l-7 -4m7 4l-7 4"/>'
                '<circle class="property-interval-start" cx="60" cy="84" r="4"/>')
    direction = '单调递增' if increasing else '单调递减'
    if later_first:
        comparison = '高于' if increasing else '低于'
        values = f'当 x₂ > x₁ 时，f(x₂) {comparison} f(x₁)'
    else:
        comparison = '低于' if increasing else '高于'
        values = f'f(x₁) {comparison} f(x₂)'
    label = f'{equation} 在区间 D = [0, +∞) 上{direction}。横轴含 0 并向右延伸，{values}。'
    return figure(label, 240, 166, drawing)


def monotone_example_graph(highlight=None):
    # X = 94 + 48x and Y = 165 − 17y. The Béziers meet at the exact vertex (142, 131).
    left = 'M22 24.75Q82 131 142 131 M23 32L22 24.75L28.5 29'
    right = 'M142 131Q202 131 262 24.75 M255.5 29L262 24.75L261 32'
    label = '抛物线 y = (x − 1)² + 2。顶点是 (1, 2)，横轴上标出 1。'
    if highlight is None:
        branches = (f'<path class="property-curve monotone-example-falling" d="{left}"/>'
                    f'<path class="property-curve" d="{right}"/>')
        vertex = 'monotone-example-vertex'
        label += '从左往右，棕色的左支下降，绿色的右支上升。'
    else:
        muted, red = (right, left) if highlight == 'left' else (left, right)
        branches = (f'<path class="property-curve monotone-branch-muted" d="{muted}"/>'
                    f'<path class="property-curve monotone-branch-red" d="{red}"/>')
        vertex = 'monotone-example-vertex monotone-vertex-red'
        label += ('红色部分是包含顶点的左支，从左往右下降。' if highlight == 'left'
                  else '红色部分是包含顶点的右支，从左往右上升。')
    drawing = (
        '<path class="property-axis" d="M12 165H275l-6 -3m6 3l-6 3 M94 179V12l-3 6m3 -6l3 6"/>'
        '<path class="grid" d="M94 131H142V165"/>'
        '<path class="property-axis" d="M90 131H98 M142 161V169"/>'
        f'{branches}<circle class="{vertex}" cx="142" cy="131" r="4"/>'
        '<text x="282" y="172">x</text><text x="106" y="21">y</text><text x="84" y="181">0</text>'
        '<text x="82" y="136">2</text><text x="142" y="185">1</text><text x="173" y="148">(1, 2)</text>'
    )
    return figure(label, 290, 192, drawing)


def parity_graph(even):
    # The curves are y = x² and y = x³, both with horizontal coordinates X = 120 + 42x.
    if even:
        drawing = (axes(120, 118)+'<path class="property-curve" d="M52.8 36.08Q120 199.92 187.2 36.08"/>'
                   '<path class="grid" d="M78 118V86H162V118"/>'
                   '<circle class="property-point" cx="78" cy="86" r="4"/>'
                   '<circle class="property-point" cx="162" cy="86" r="4"/>'
                   '<text x="78" y="135">−x</text><text x="162" y="135">x</text>'
                   '<text class="property-value" x="51" y="90">f(x)</text>')
        label = '偶函数图像，横坐标互为相反数的两个点关于 y 轴对称'
    else:
        drawing = (axes(120, 76)+'<path class="property-curve" d="M61.2 130.88C100.4 21.12 139.6 130.88 178.8 21.12"/>'
                   '<path class="grid" d="M78 76V96H120 M162 76V56H120 M78 96L162 56"/>'
                   '<circle class="property-point" cx="78" cy="96" r="4"/>'
                   '<circle class="property-point" cx="162" cy="56" r="4"/>'
                   '<text x="78" y="70">−x</text><text x="162" y="94">x</text>'
                   '<text class="property-value" x="46" y="101">−f(x)</text>'
                   '<text class="property-value" x="191" y="60">f(x)</text>')
        label = '奇函数图像，两个标出的点关于原点对称'
    return figure(label, 240, 146, drawing)


def reciprocal_graph():
    paths = []
    for sign in (-1, 1):
        coords = ((120+28*x, 76+24/x) for x in (sign*(0.43+0.07*i) for i in range(40)))
        paths.append('M'+'L'.join(f'{u:.2f} {v:.2f}' for u, v in coords))
    drawing = axes(120, 76)+''.join(f'<path class="property-curve" d="{path}"/>' for path in paths)
    return figure('y = −2/x 的两支曲线分别单调递增，x = 0 处没有图像', 240, 146, drawing)


def panels(*entries):
    return '<div class="property-panels">'+''.join(
        f'<div>{lines(rule)}{graph}</div>' for rule, graph in entries)+'</div>'


def monotone_definition(*, later_first):
    first, second = ('₂', '₁') if later_first else ('₁', '₂')
    increasing, decreasing = ('&gt;', '&lt;') if later_first else ('&lt;', '&gt;')
    graphs = ''.join(monotone_graph(is_increasing, later_first=later_first) for is_increasing in (True, False))
    return (
        '<div class="property-monotone">'
        +lines('观察一个函数 f(x) 在区间 **D = [0, +∞)** 上的性质。')
        +f'<div class="property-panels monotone-graphs">{graphs}</div>'
        +lines('在区间 D 内任取两个数 x₁、x₂。')
        +'<div class="property-panels monotone-rules">'
        +''.join(f'<div class="box"><p>如果：</p>'
                 f'<p class="monotone-equivalence"><span>x{first} {increasing} x{second}</span> ⇔ '
                 f'<span>f(x{first}) {comparison} f(x{second})</span></p>'
                 f'<p>那么说函数 f(x) 在区间 D 上是<strong>{name}函数</strong>，</p>'
                 f'<p>或者说 f(x) 在区间 D 上<strong>单调递{name}</strong>。</p></div>'
                 for name, comparison in (('增', increasing), ('减', decreasing)))
        +'</div>'
        +lines('函数在定义域内严格递增或严格递减的区间，叫作**单调区间**。')+'</div>')


section('单调性')
monotone_page = lecture('单调性', monotone_definition(later_first=True))
monotone_page.update(teacher_body=monotone_definition(later_first=False),
                     reference=dict(gaokao(2,'函数的单调性与最值',1), source='函数单调性的定义与等价结论'))

def monotone_example_conclusion(student=False):
    increase = '在区间 [1, +∞) 上是<strong>增函数</strong>。'
    decrease = '在区间 (−∞, 1] 上单调递减。'
    if student:
        increase = f'<span>{increase}</span>'
        decrease = f'<span>{decrease}</span>'
    return ('<div class="box"><p>f(x) 在区间 (−∞, 1] 上是<strong>减函数</strong>，'
            f'{increase}</p></div>'
            '<p class="monotone-example-note">另一种表达方式是：f(x) 在区间 [1, +∞) 上单调递增，'
            f'{decrease}</p>')


monotone_example = lecture('单调性例子',
        '<div class="monotone-example monotone-example-comparison">'
        f'<p class="monotone-example-formula">{formula("f(x)=(x−1)²+2，x∈ℝ")}</p>'
        f'<p class="monotone-example-intro">观察函数 {formula("f(x)")} 的图像，<span>从左向右看，</span>'
        f'<span>随着 {formula("x")} 的增大，</span><span>图像在顶点左侧下降，</span><span>在顶点右侧上升。</span></p>'
        '<div class="monotone-example-panels">'
        +''.join(f'<div>{monotone_example_graph(side)}'
                 '<p class="monotone-example-judgment"><span class="monotone-example-setup">'
                 f'<span>在区间 <span class="monotone-example-math">{interval}</span> 内，</span>'
                 '<span>任取两个实数 x₁、x₂，</span></span>'
                 '<span class="monotone-example-result">若 <span class="monotone-example-math">x₂&gt;x₁</span>，'
                 f'则都有 <span class="monotone-example-math">f(x₂){comparison}f(x₁)。</span></span></p></div>'
                 for side, interval, comparison in (('left', '(−∞,1]', '&lt;'), ('right', '[1,+∞)', '&gt;')))
        +'</div>'+monotone_example_conclusion(student=True)+'</div>')
monotone_example.update(teacher_body=(
        '<div class="monotone-example">'
        f'<p class="monotone-example-formula">{formula("f(x)=(x−1)²+2")}<span>定义域是 ℝ。</span></p>'
        '<div class="monotone-example-view">'+monotone_example_graph()+'<div class="monotone-example-reading">'
        '<p>从左向右看，x 增大时，图像在顶点<span class="monotone-example-falling">左侧下降</span>、'
        '<span class="monotone-example-rising">右侧上升</span>。</p>'
        '<h2>增减的判定</h2>'
        '<p>任取两个实数 x₁、x₂，且 x₁ &lt; x₂。</p>'
        '<p>若 <span class="monotone-example-math">x₁ &lt; x₂ ≤ 1</span>，'
        '则 <span class="monotone-example-math">f(x₁) &gt; f(x₂)</span>。</p>'
        '<p>若 <span class="monotone-example-math">1 ≤ x₁ &lt; x₂</span>，'
        '则 <span class="monotone-example-math">f(x₁) &lt; f(x₂)</span>。</p>'
        '</div></div>'
        +monotone_example_conclusion()+'</div>'),
                        reference=dict(local_book(42), source='知识点一 · 单调性定义，本页图例为教学示例'))
question('用顶点式找单调减区间', '函数 y = x² − 2x + 5 的单调减区间为\n=?',
        '''~y = (x − 1)² + 4
在 x ≤ 1 时，x 越大就越接近 1，平方项越小。
到 x = 1 为止，y 一直在减小。越过 1 后，离 1 越远，y 就越大。''',
        '~(−∞, 1]', '变式 1（1）', show_answer=True, keys=('(-inf,1]',), lesson=6, printed=47, pdf=43, supplement=False)
question('分别写定义域两侧的单调增区间', '函数 y = −2/(x) 的单调增区间为 ______。',
        '''(−∞, 0) 和 (0, +∞) 是两个独立的单调区间，f(x) 在各自区间内单调递增。
x = 0 处没有定义，所以不能合成一个递增区间。跨区间也不符合增函数的定义。例如 −1 < 1，但 f(−1) = 2 > f(1) = −2。''',
        '~(−∞, 0)，(0, +∞)', '例题 1（1）', show_answer=True, solution_extra=reciprocal_graph(),
        lesson=6, printed=47, pdf=43, supplement=False)


section('奇偶性')
parity_page = lecture('奇偶性',
        lines('对于函数 f(x)，比较定义域里每个 x 对应的 f(x) 和 f(−x)。')
        +panels(('>**偶函数**|f(−x) = f(x)|图像关于 y 轴对称。', parity_graph(True)),
                ('>**奇函数**|f(−x) = −f(x)|图像关于原点对称。', parity_graph(False)))
        +lines('奇、偶函数的定义域都关于 0 对称，x 能取时，−x 也能取。'))
parity_page.update(teacher_body=parity_page['body'],
                   reference=dict(local_book(45), source='知识点二·奇偶函数的定义与图像'))
question('用奇函数求关于 0 对称处的函数值',
        '''已知 f(x) 为定义在 ℝ 上的奇函数，且当 x > 0 时，
~f(x) = x² + x − 3。
（1）求 f(−2)、f(0)。
=f(−2) = ?|f(0) = ?''',
        '''已知的式子用于 x > 0，所以先算 f(2)。
~f(2) = 4 + 2 − 3 = 3
再用奇函数的关系。
~f(−2) = −f(2) = −3
0 在定义域内。取 x = 0，有
~f(0) = −f(0)，所以 f(0) = 0。''',
        '~f(−2) = −3，f(0) = 0', '变式 4（1）', show_answer=True, keys=('-3', '0'),
        lesson=6, printed=50, pdf=46, supplement=False)
question('奇函数的定义域可以不含 0',
        '''判断正误（正确的打“√”，错误的打“×”）。
偶函数的图象不一定过原点，奇函数的图象一定过原点。
=?''',
        '''偶函数 y = x² + 1 的图像不过原点，前半句成立。
第 02 题中的 f(x) = −2/(x) 的定义域是 x ≠ 0，关于 0 对称。
~f(−x) = −2/(−x) = 2/(x) = −f(x)
它是奇函数，但 x = 0 无定义，图像就不过原点。''',
        '这句话不正确。奇函数的定义域含 0 时，图像才过原点。',
        '思考辨析（2）', show_answer=True, keys=('否',), document=PARITY_NOTES, pdf=2,
        reasons=('偶函数 $f(x)=x²+1$ 的图像不过原点。奇函数 $f(x)={-2/x}$ 在 0 处无定义，图像也不过原点。',))


section('抽象函数')
intro_page = add_slide('数学最神奇的地方，在于抽象', '引言', menu='数学抽象',
                       body=lines('''从具体问题中，抽象出简单的数学概念和基本规律，
基于这些简单的概念和规律，通过推导解决复杂问题。'''))

number_page = lecture('数学抽象：用变量符号来表示数', f'''
    <div class="number-abstraction">
      <p>代数把具体的数抽象成符号，可以从基础性质推导出复杂规律：</p>
      <div class="box">
        <p class="number-box-note">基本规律：</p>
        <div class="number-equation">{formula('x²≥0')}{formula('x∈ℝ')}</div>
      </div>
      <div class="box">
        <p class="number-box-note number-condition">
          {formula('a,b≥0')}<span>从 {formula('(a-b)²≥0')} 出发可以推导出：</span>
        </p>
        <div class="number-equation">{formula('{a+b/2}≥√{ab}')}</div>
        <p class="number-box-note">算术平均数不小于几何平均数。</p>
      </div>
    </div>''')
number_page['menu'] = '用变量表示数'

def model_math(expression):
    """Add subscript and power notation to the shared formula renderer."""
    scripts = {}

    def mark(match):
        base, operator, group, single = match.groups()
        marker = chr(0xE000+len(scripts))
        tag = 'msub' if operator == '_' else 'msup'
        symbol = '<mi mathvariant="normal">log</mi>' if base == 'log' else formula(base)[6:-7]
        scripts[marker] = f'<{tag}>{symbol}<mrow>{formula(group or single)[6:-7]}</mrow></{tag}>'
        return marker

    result = formula(re.sub(r'(log|\([^()]+\)|[a-zA-Z0-9])([_^])(?:\[([^\]]+)\]|([a-zA-Z0-9α]))', mark, expression))
    for marker, markup in scripts.items():
        result = result.replace(f'<mo>{marker}</mo>', markup)
    return result


def model_row(*parts):
    return '<div class="model-row">'+''.join(model_math(part) for part in parts)+'</div>'


function_proof = f'''<div class="function-proof">
      <p>把 x 平分成 n 份，加回去得到 {formula('f(x)=nf({x/n})')}，所以每份对应 {formula('{f(x)/n}')}。</p>
      <p>取 m 份，就得到 {formula('f({m/n}x)={m/n}f(x)')}（m、n 为正整数）。</p>
      <p>由加法性质，{formula('f(0)=0')}，且 {formula('f(x)+f(−x)=0')}，所以零和负的有理数也能作系数。</p>
      <p>最后按加法性质拆开各项，再逐项提出有理数系数。</p>
    </div>'''


def function_lesson(proof):
    return f'''<div class="function-abstraction">
      <p>不但可以抽象的研究数，还可以抽象的研究函数。比如：</p>
      <div class="box">
        <p>如果 f(x) 有如下性质：</p>
        <div class="number-equation">{formula('f(x+y)=f(x)+f(y)')}</div>
        <p class="function-condition">对任意实数 x、y 成立</p>
        <p>那么可以推导出：</p>
        {model_row('f(a_0+a_1x_1+⋯+a_nx_n)', '=f(a_0)+a_1f(x_1)', '+⋯+a_nf(x_n)')}
        <p class="function-condition">{model_math('a_1,…,a_n∈ℚ')}（有理数），{model_math('a_0')} 和各 {model_math('x_i')} 为实数</p>
        {proof}
      </div>
    </div>'''


function_page = lecture('数学抽象：用函数符号f(x)表示函数', function_lesson(
    '<details class="function-derivation"><summary>查看推导</summary>'
    +function_proof+'</details>'))

question('代入求 f(0)',
        f'''定义在 ℝ 上的单调增函数 f(x) 满足：对任意 x，y ∈ ℝ 都有 {ADDITIVE} 成立。
（1）求 f(0) 的值；
=?''',
         '''令 x = y = 0。
~f(0) = f(0) + f(0)
两边同时减去 f(0)。''',
         '~f(0) = 0', '巩固练习 6（1）', keys=('0',), show_answer=True,
         web=('湛江贵哥讲数学《高一函数专题 抽象函数》',
              'https://www.cnblogs.com/zhgmaths/p/16005241.html'))

question('把相反数的函数值合在一起',
         '''函数 f(x) 对任意实数 x，y 满足 f(x) + f(y) = f(x + y)，则
=f(−1) + f(0) + f(1) = ?''',
         '''取 x = −1，y = 1，得 f(−1) + f(1) = f(0)。
取 x = y = 0，得 f(0) + f(0) = f(0)，所以 f(0) = 0。
~f(−1) + f(0) + f(1) = 2f(0) = 0''',
         '~0', '填空题第 17 题', keys=('0',),
         web=('学而思网校《高一（上）期中测试》',
              'https://www.scribd.com/document/1035572204/学而思网校高中数学-高一-上-期中测试'))

question('从已知函数值选取相等的因数',
         '''f(x) 的定义域为 (0, +∞)，对任意正实数 x，y 都有 f(xy) = f(x) + f(y) 且 f(4) = 2，
=则 f(√2) = ?''',
         '''取 x = y = 2。
~f(4) = 2f(2) = 2，所以 f(2) = 1。
再取 x = y = √2。
~f(2) = 2f(√2) = 1''',
         '~f(√2) = 1/2', '例题 6★★（1）', keys=('1/2',),
         lesson=6, printed=53, pdf=49, supplement=False)

question('先保证输入有定义，再用单调性比较',
         '''已知函数 f(x) 的定义域是 (0, +∞)，且满足 f(xy) = f(x) + f(y)，f(2) = 1，如果对于 0 < x < y，都有 f(x) < f(y)，
则不等式 f(x − 1) + f(x + 1) < 2 的解集为 ______（表示成集合）。''',
         '''两个输入都必须为正，所以 x > 1。
由 f(4) = f(2·2) = 2f(2) = 2，可把右边写成 f(4)。
~f(x − 1) + f(x + 1) = f(x² − 1)
f(x) 在 (0, +∞) 上单调递增，因此原不等式等价于 x² − 1 < 4。
结合 x > 1，得 1 < x < √5。''',
         '~{x | 1 < x < √5}', '例题 6★★（2）',
         lesson=6, printed=53, pdf=49, supplement=False)


def add_review_exercises():
    by_review = {number: dict(page) for number, page in EXERCISES.items()}
    by_review[21], by_review[27] = questions[5:7]
    for number in (21, 27):
        by_review[number]['review'] = number
    for number in (3, 15, 20):
        by_review[number]['show_answer'] = True

    def practice(group, *numbers):
        pages = [by_review[number] for number in numbers]
        for page in pages:
            page['group'] = group
            if 'check' in page:
                for key in ('answer', 'proof'):
                    page[key] = math_markup(page[key], exercise_math)
        return pages

    # The previous lesson's topic boundaries and all five worked examples stay intact.
    slides[:] = [
        *slides[:5], *practice(1, 6, 7, 8),
        *practice(1, 1, 2, 3, 4, 5, 9, 10, 30, 31, 32, 33, 34, 35, 40),
        *slides[5:8], *practice(2, 11, 12, 13, 14, 15),
        *practice(2, 16, 17, 18, 19, 20, 36, 37, 38, 39, 41),
        *slides[8:12], *practice(3, 21, 23, 22, 25, 26, 27), *slides[14:],
        *practice(3, 42, 46, 43, 44, 45),
    ]
    questions.clear()
    for number, page in enumerate(slides, 1):
        page['id'] = number
        if page['kind'] == '题目':
            question_number = len(questions)+1
            page.update(num=question_number, title=f'第 {question_number:02} 题')
            questions.append(page)
    by_review[16]['proof'] += parity_solution()


def exercise_math(expression):
    # A right round delimiter in a half-open interval has no matching left parenthesis.
    expression = re.sub(r'\[[^\[\]()]*,[^\[\]()]*\)', lambda m: m[0][:-1]+'\ue200', expression)
    return model_math(expression).replace('\ue200', ')')


def task_body(p, teacher=False):
    return render_task(p, exercise_math, teacher)


add_review_exercises()


def render(p):
    if p is intro_page:
        lead, subject = p['title'].split('，', 1)
        return (f'<section id="p{p["id"]}" class="abstraction-intro" hidden>'
                f'<h1><span>{lead}，</span><span>{subject}</span></h1>'
                f'{p["body"]}</section>')
    if p is number_page or p is function_page:
        prefix, subject = p['title'].split('：', 1)
        p = dict(p, title=f'<span class="abstraction-heading">{prefix}：</span>'
                         f'<span class="abstraction-heading">{subject}</span>')
    artwork = parity_graph(True) if p['kind']=='封面' else ''
    return render_slide(p, slides=slides, groups=groups, slug=slug, title=title,
                        category='基础', artwork=artwork, render_task=task_body)


def lecture_sources(source_link):
    return (
        *((page, source_link(page['reference'])) for page in slides if 'teacher_body' in page),
        (number_page, '<a href="../07-inequalities/03-am-gm.html#p3">《基本不等式》· 平方非负与均值不等式</a>'),
        (function_page, source_link(dict(MODEL_SOURCE, source='知识点三 · 模型①的加法性质'))),
    )


def teacher(book, source_link):
    answer_page = render_teacher(groups=groups, question_pages=questions, slug=slug, title=title,
                                 source_link=source_link, render_task=task_body)
    inspirations = ('<a href="https://fr.wikisource.org/wiki/Page:Poincar%C3%A9_-_Science_et_m%C3%A9thode_'
                    '%28%C3%89dition_d%C3%A9finitive%29.djvu/47" target="_blank" rel="noopener">'
                    '庞加莱《科学与方法》</a>'
                    '<a href="https://yauc.seu.edu.cn/2022/0602/c27551a410474/page.htm" target="_blank" '
                    'rel="noopener">丘成桐《数学之美与应用》</a>')
    references = {page['id']: reference for page, reference in lecture_sources(source_link)}
    notes = [
        *((page, page['teacher_body'], references[page['id']]) for page in slides if 'teacher_body' in page),
        (intro_page, intro_page['body']+lines('引言为面向学生撰写的原创表达。灵感来自以下两篇资料。'), inspirations),
        (number_page, number_page['body'], references[number_page['id']]),
        (function_page, function_lesson(function_proof), references[function_page['id']]),
    ]
    lectures = ''.join(
        f'<article id="n{page["id"]}"><small>课件第 {page["id"]} 页</small>'
        f'<h3>{page["title"]}</h3>{body}<div class="ref">{reference}'
        f'<a href="{slug}#p{page["id"]}">返回本页</a></div></article>'
        for page, body, reference in notes
    )
    return answer_page.removesuffix('</article>')+lectures+'</article>'
