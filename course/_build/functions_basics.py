"""主教材第一册第 5 讲。由 build_function_domain.py 统一生成本章课件与目录。"""
import re
from html import escape
from build_inequalities import lines, controls, prompt

slug = '01-functions.html'
title = '函数'
description = '从 x 与 y 的对应关系理解定义域、对应法则和值域'
styles = ('inequalities.css', 'functions.css')
groups = []
slides = [dict(id=1, title=title, kind='封面')]
questions = []
question_pages = []  # 分页的小问分别提供解析和题源，同一题号只计一次。
notes = ('函数及其表示', '../../reference/高考教材/03-函数概念与基本初等函数/第1讲　函数及其表示.pdf')


SUPPLEMENT = (
    'Margaret H. Dean《3.2E: Exercises》',
    'https://math.libretexts.org/Courses/Borough_of_Manhattan_Community_College/'
    'MAT_206.5%3A_Intermediate_Algebra_and_Precalculus/03%3A_Functions/'
    '3.02%3A_Functions_and_Function_Notation/3.2.0E%3A_Section_3.2E%3A_Exercises',
)
CREDIT = ('<p>第 01、03、04、05 题选自 Margaret H. Dean 的 '
          f'<a href="{SUPPLEMENT[1]}">3.2E: Exercises</a>（LibreTexts）。'
          '题干译为中文并调整为填空，第 01 题选取前两问。译文沿用 '
          '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a> 许可。</p>')


def section(name):
    if groups:
        slides.append(dict(id=len(slides)+1, title='休息', kind='休息'))
    groups.append(name)


def board(name, en, text, art=''):
    group = len(groups)
    content = lines(text)
    if art:
        content = f'<div class="split"><div>{content}</div>{art}</div>'
    slides.append(dict(id=len(slides)+1, group=group, kind='讲解', title=name, en=en, body=content))


def format_math(html):
    return html.replace('√t', '<math><msqrt><mi>t</mi></msqrt></math>')


def solution_lines(text):
    html = format_math(lines(text))
    # Parentheses around a numerator or denominator group the terms for display.
    return re.sub(r'(?<!\w)(?!\d+/\d)(?:\(([^()<>]+)\)|(\d+))/(?:\(([^()<>]+)\)|(\d+|y))(?!\w)',
                  r'<span class="frac"><span>\1\2</span><span>\3\4</span></span>', html)


def add_question(target, page, source, question, keys, reasoning, answer, formula='', hard=False,
                 *, show_answer=True, lesson=5, pdf=None, local_source=False, part=0, alternative=''):
    if part > 1:
        assert question_pages[-1]['part'] == part-1 and question_pages[-1]['group'] == len(groups)
    num = len(questions) + (part <= 1)
    label = f'第{num}题（{part}）' if part else f'第 {num:02} 题'
    anchor = f'{num}-{part}' if part > 1 else num
    if local_source:
        ref = dict(local_source=source)
    elif page is None:
        ref = dict(web=SUPPLEMENT)
    elif page < 10:
        ref = dict(document=notes, pdf=page)
    else:
        ref = dict(lesson=lesson, printed=page, pdf=pdf if pdf is not None else page-3, supplement=False)
    formula = formula.replace('<mo>(</mo>', '<mo stretchy="false">(</mo>').replace('<mo>)</mo>', '<mo stretchy="false">)</mo>')
    item = dict(id=len(slides)+1, num=anchor, part=part, group=len(groups), title=label,
                kind='题目', show_answer=show_answer, target=target, level='难' if hard else '简单', source=source,
                prompt=question, keys=keys, choices=None, formula=formula, alternative=alternative,
                proof=solution_lines(reasoning), answer=solution_lines(answer), **ref)
    slides.append(item)
    question_pages.append(item)
    if part <= 1:
        questions.append(item)


def figure(label, w, h, drawing):
    return (f'<figure><svg viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}" '
            f'font-family="Cambria Math,Microsoft YaHei,serif" text-anchor="middle">{drawing}</svg></figure>')


def mapping(numbers=False, mode='good'):
    left, right = (('−1','0','1'),('0','1','2')) if numbers else (('a','b','c'),('u','v','w'))
    svg = ''
    for x, name, values in [(71, 'A', left), (289, 'B', right)]:
        svg += f'<ellipse cx="{x}" cy="137" rx="53" ry="102" fill="#eff5ed" stroke="#85a99c" stroke-width="1.6"/>'
        svg += f'<text x="{x}" y="24" font-size="24" fill="#096c59">{name}</text>'
        for j,v in enumerate(values):
            svg += f'<text x="{x}" y="{85+60*j}" font-size="24" fill="#163d36">{v}</text>'
    arrows = [(0,1),(1,0)]
    if mode!='missing':
        arrows.append((2,1))
    if mode=='double':
        arrows.append((2,2))
    for i,j in arrows:
        color = '#b44a26' if i==2 and mode=='double' else '#096c59'
        svg += (f'<g transform="translate(94 {77+60*i}) rotate({(j-i)*19.23})" stroke="{color}" '
                f'stroke-width="2.4" fill="none"><path d="M0 0H{182 if i!=j else 172}l-10 -5m10 5l-10 5"/></g>')
    if mode in ('missing','double'):
        svg += '<circle cx="71" cy="197" r="22" stroke="#b44a26" stroke-width="3" fill="none"/>'
    if mode in ('shared','unused'):
        cy = 137 if mode=='shared' else 197
        svg += f'<circle cx="289" cy="{cy}" r="22" stroke="#096c59" stroke-width="3" fill="none"/>'
    if mode=='good':
        svg += f'<text x="180" y="58" fill="#096c59" font-size="22">{"x ↦ x²" if numbers else "f"}</text>'
    label = '，'.join(left[i]+' 对应 '+right[j] for i,j in arrows)
    if mode=='missing':
        label += '，1 没有对应的数'
    return figure(label,360,250,svg)


def comparison():
    def case(mode, rule, detail):
        return (f'<div class="correspondence">{mapping(True,mode)}'
                f'<div><b>{rule}</b><p>{detail}</p></div></div>')

    return ('<div class="compare-maps"><div><h2>允许</h2>'
            +case('shared','多个 x 对应同一个 y','y = x² 时，−1 和 1 都对应 1。')
            +case('unused','B 中有的数取不到','y = x² 时，x 取遍 A 中的数，y 只能取到 0 和 1，取不到 2。')
            +'</div><div class="invalid"><h2>不允许</h2>'
            +case('missing','有的 x 没有对应的 y','没有从 1 出发的箭头。')
            +case('double','一个 x 对应多个 y','从 1 出发的两条箭头分别指向 1 和 2。')
            +'</div></div>')


def graph():
    # 讲义第 2 页教材衍化 2，标出两段原图全部端点。
    svg = ''
    for x in range(-3,4):
        u = 184+46*x
        svg += f'<path d="M{u} 34V264" class="grid"/><text x="{u}" y="286">{x}</text>'
    for y in range(1,6):
        v = 264-46*y
        svg += f'<path d="M46 {v}H322" class="grid"/><text x="168" y="{v+5}">{y}</text>'
    svg += """<path d="M17 264H352l-8 -4m8 4l-8 4 M184 269V10l-4 8m4 -8l4 8" fill="none" stroke="#526e66" stroke-width="1.6"/>
    <text x="353" y="286">x</text><text x="168" y="17">y</text>
    <path d="M46 172C86 154 135 80 184 80 M276 218Q310 170 322 34" fill="none" stroke="#096c59" stroke-width="4"/>"""
    for x,y in [(46,172),(184,80),(276,218),(322,34)]:
        svg += f'<circle cx="{x}" cy="{y}" r="4.6" fill="#096c59"/>'
    return figure('两段上升曲线，端点分别为 (−3,2)、(0,4) 和 (2,1)、(3,5)，均为实心点',370,296,svg)


def domain_range_graph():
    # x = 2t，y = t³ + 3t² − 1，−1 ≤ t ≤ 1。图中 X = 180 + 72x，Y = 216 − 60y。
    return figure('曲线从左端点 (−2, 1) 下降到最低点 (0, −1)，再上升到右端点 (2, 3)，两端均取到', 368, 306,
        """<path class="grid" d="M36 216V156H180 M180 36H324V216"/>
        <path d="M10 216H356l-8 -4m8 4l-8 4 M180 294V10l-4 8m4 -8l4 8"
              fill="none" stroke="#59766e" stroke-width="1.5"/>
        <text x="356" y="237">x</text><text x="196" y="18">y</text>
        <text x="36" y="239">−2</text><text x="164" y="239">0</text><text x="324" y="239">2</text>
        <text x="160" y="299">−1</text><text x="194" y="162">1</text><text x="164" y="42">3</text>
        <g stroke="#096c59" fill="#096c59">
          <path d="M36 156C132 276 228 396 324 36" stroke-width="4" fill="none"/>
          <circle cx="36" cy="156" r="4.5"/><circle cx="180" cy="276" r="4.5"/><circle cx="324" cy="36" r="4.5"/>
        </g>""")


section('函数的定义')
board('映射','Mapping',
'''>A、B 是两个非空集合。|按法则 f，A 中的**每一个**元素在 B 中都有**唯一确定**的元素与之对应，就称 f：A → B 为**映射**。
图中这两种情况都允许：
1）a 和 c 都指向 v。
2）w 没有箭头指向它。''',mapping())
slides[-1]['topic'] = '映射'

board('函数','Function','')
slides[-1]['body'] = f"""
<div class="box function-definition">
  <p>当 A、B 都是<strong>数集</strong>时，<span>这样的映射称为<strong>函数</strong>。</span></p>
  <p>函数记作 y = f(x)，x ∈ A。</p>
  <p>A 中的<strong>每一个</strong>数 x，<span>B 中都有<strong>唯一的</strong> y 与之对应。</span></p>
</div>
<div class="split function-map">
  <div>
    <p>图中，A = {{−1, 0, 1}}，<span>B = {{0, 1, 2}}。</span></p>
    <p class="eq">y = f(x) = x²</p>
  </div>
  {mapping(True)}
</div>"""

board('每个 x 对应唯一的 y','',
      'A = {−1, 0, 1}，B = {0, 1, 2}。从 A 中的每个数出发，都有唯一的一条箭头。')
slides[-1]['body'] += comparison()

board('符号解释','Function notation','')
fx = '<mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo>'
slides[-1]['body'] = f"""
<div class="function-notation">
  <div class="notation-rule">
    <span>函数的记法</span>
    <math><mi>y</mi><mo>=</mo>{fx}
      <mo>,</mo><mspace width=".7em"/><mi>x</mi><mo>∈</mo><mi>ℝ</mi></math>
  </div>
  <div class="notation-columns">
  <table>
    <thead><tr><th scope="col">符号</th><th scope="col">含义</th></tr></thead>
    <tbody>
      <tr><th scope="row"><math><mi>x</mi></math></th><td>自变量</td></tr>
      <tr><th scope="row"><math><mi>y</mi></math></th><td>因变量</td></tr>
      <tr><th scope="row"><math><mi>f</mi></math></th><td>函数</td></tr>
      <tr><th scope="row"><math>{fx}</math></th><td>与 <math><mi>x</mi></math> 对应的函数值</td></tr>
    </tbody>
  </table>
  <div class="box">
    <p>在 <math><mi>y</mi><mo>=</mo>{fx}</math> 中，<strong><math><mi>y</mi></math> 和 <math>{fx}</math> 表示同一个量。</strong></p>
    <dl>
      <dt><math><mi>y</mi></math></dt><dd>强调它是因变量。</dd>
      <dt><math>{fx}</math></dt><dd>强调它是由自变量 <math><mi>x</mi></math> 通过函数 <math><mi>f</mi></math> 确定的。</dd>
    </dl>
  </div>
  </div>
</div>"""

board('自变量的记法','The independent variable',
      '>自变量可以用**任意英文字母**表示。')
slides[-1]['body'] += """
<table class="variable-examples">
  <thead><tr><th scope="col">用 x 表示</th><th scope="col">换个字母表示</th></tr></thead>
  <tbody>
    <tr>
      <td>f(x) = 2x + 1<span>x ∈ ℝ</span></td>
      <td>f(<b>t</b>) = 2<b>t</b> + 1<span><b>t</b> ∈ ℝ</span></td>
    </tr>
    <tr>
      <td>g(x) = x²<span>x ∈ ℕ</span></td>
      <td>g(<b>n</b>) = <b>n</b>²<span><b>n</b> ∈ ℕ</span></td>
    </tr>
  </tbody>
</table>
<p>每一行的两种写法表示同一个函数。</p>
<p>两种写法都正确，只是大家更习惯用 x 表示自变量。</p>"""

board('求函数值与反求自变量','', '')
slides[-1]['body'] += """
<div class="function-questions">
  <p class="eq">f(x) = x²，x ∈ ℝ</p>
  <div>
    <strong>题 1</strong>
    <p>已知 x = 3，求 f(3)。</p>
    <p class="eq">f(3) = 3² = 9</p>
  </div>
  <div>
    <strong>题 2</strong>
    <p>已知 f(x) = 4，求对应的 x。</p>
    <p class="eq">f(x) = x² = 4</p>
    <p class="eq">x = 2 或 x = −2</p>
  </div>
</div>"""
add_question('把括号里的数代入解析式',None,'1.1.27（前两问）',
'''已知 f(x) = 2x − 5。
=（1）f(−3) = ?
=（2）f(2) = ?''',['-11','-1'],
'''（1）求 f(−3)，就是把 2x − 5 中的 x 换成 −3。
~f(−3) = 2 × (−3) − 5
~　　　 = −6 − 5 = −11。
（2）求 f(2)，把同一个式子中的 x 换成 2。
~f(2) = 2 × 2 − 5 = −1。''',
'''（1）f(−3) = −11
（2）f(2) = −1''')
add_question('对应的 y 必须在指定集合内',3,'易错纠偏 1',
'''已知 P = {x | 0 ≤ x ≤ 4}，Q = {y | 0 ≤ y ≤ 2}。
下列从 P 到 Q 的对应关系中，哪一个不能构成函数？
:①　x ↦ x/2|②　x ↦ x/3|③　x ↦ 2x/3|④　x ↦ √x
=填写序号　?''',['3'],
'''每个式子对 P 中的每个 x 都给出唯一的数，还要检查这个数是否在 Q 中。
③ 取 x = 4，得到 y = 8/3 > 2。这个 y 不在 Q 中，所以③不符合要求。
① 0 ≤ x/2 ≤ 2
② 0 ≤ x/3 ≤ 4/3
④ 0 ≤ √x ≤ 2
其余三个式子得到的 y 都在 Q 中。''','③',hard=True)

add_question('给定自变量求函数值，再反求自变量',None,'1.1.35',
'''已知 f(x) = 8 − 3x。
=（1）f(−2) = ?
=（2）若 f(x) = −1，则 x = ?''',['14','3'],
'''（1）括号中是 −2，把 −2 代入解析式。
~f(−2) = 8 − 3 × (−2) = 14。
（2）已知函数值是 −1，令 8 − 3x 等于 −1。
~8 − 3x = −1
~−3x = −9，所以 x = 3。
代回得 f(3) = 8 − 9 = −1。''',
'''（1）14
（2）x = 3''',show_answer=False)
add_question('根式中的代入与反求',None,'1.1.38',
'''已知 {式}。
=（1）f(7) = ?
=（2）若 f(x) = 4，则 x = ?''',['3','14'],
'''（1）把 7 代入根号内的 x + 2。
~f(7) = √(7 + 2) = √9 = 3。
（2）已知 √(x + 2) = 4，两边平方。
~x + 2 = 16，所以 x = 14。
代回得 f(14) = √16 = 4。''',
'''（1）3
（2）x = 14''',
'<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><msqrt><mi>x</mi><mo>+</mo><mn>2</mn></msqrt></math>',show_answer=False)
add_question('同一个函数值可以对应两个不同的 x',None,'1.1.37',
'''已知 f(x) = x² − 3x。
=（1）f(5) = ?
=（2）若 f(x) = 4，则 x 的解集（解的集合）为 ?''',['10','{-1,4}'],
'''（1）式子里的两个 x 都要换成 5。
~f(5) = 5² − 3 × 5 = 10。
（2）令 x² − 3x = 4，移项后分解因式。
~x² − 3x − 4 = 0
~(x + 1)(x − 4) = 0
所以 x = −1 或 x = 4。代回得 f(−1) = f(4) = 4。
两个不同的 x 可以对应同一个函数值。''',
'''（1）10
（2）{−1, 4}''',hard=True,show_answer=False)

section('函数三要素')
board('函数的三个要素','',
'''这是一个完整定义的函数：
~f(x) = x²，　x ∈ {−1, 0, 1}
>**定义域**（Domain）是 x 可以取的所有数的集合。|这里的定义域是 {−1, 0, 1}。
>**对应法则**（Rule）规定了定义域中的每个 x 对应哪个函数值。|在这个函数中，x 对应的函数值是它的平方，即 f(x) = x²。|f(−1) = 1，f(0) = 0，f(1) = 1。
>**值域**（Range）是所有函数值组成的集合。定义域和对应法则决定了值域。|这里只得到 0 和 1，所以值域是 {0, 1}。''')
slides[-1]['body'] = '<div class="function-elements">' + slides[-1]['body'] + '</div>'

board('函数的解析式','Function formula',
'''>函数的**对应法则**规定怎样由 x 得到 f(x)。|表示这个对应法则的数学式子叫作函数的**解析式**。''')
slides[-1]['body'] += f"""
<div class="formula-contrast">
  <h2>这些是解析式</h2>
  <div class="formula-list">
    <math>{fx}<mo>=</mo><mn>2</mn><mi>x</mi><mo>+</mo><mn>1</mn></math>
    <math><mi>g</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><msqrt><mi>x</mi><mo>+</mo><mn>1</mn></msqrt></math>
    <math><mi>h</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mo>|</mo><mi>x</mi><mo>|</mo></math>
  </div>
  <h2>这些不是解析式</h2>
  <div class="formula-others">
    <div>
      <p><math><mi>y</mi><mo>=</mo>{fx}</math>　只写了函数记号。</p>
      <p><math><mi>f</mi><mo>(</mo><mn>2</mn><mo>)</mo><mo>=</mo><mn>5</mn></math>　只给出一个函数值。</p>
    </div>
    <table>
      <caption>函数值表</caption>
      <tbody>
        <tr><th scope="row">x</th><td>0</td><td>1</td><td>2</td></tr>
        <tr><th scope="row">f(x)</th><td>1</td><td>3</td><td>5</td></tr>
      </tbody>
    </table>
    <figure>
      <figcaption>函数图像</figcaption>
      <svg viewBox="0 0 230 148" role="img" aria-label="直线 y = 2x + 1 经过 (0, 1)、(1, 3)、(2, 5)" text-anchor="middle">
        <path class="grid" d="M45 65H113V119 M45 29H181V119"/>
        <path d="M8 119H219l-7 -4m7 4l-7 4 M45 142V6l-4 7m4 -7l4 7" fill="none" stroke="#59766e" stroke-width="1.5"/>
        <text x="216" y="138">x</text><text x="61" y="17">y</text>
        <text x="30" y="138">0</text><text x="113" y="138">1</text><text x="181" y="138">2</text>
        <text x="30" y="106">1</text><text x="30" y="70">3</text><text x="30" y="34">5</text>
        <path d="M11 119L215 11" stroke="#096c59" stroke-width="3"/>
        <g fill="#096c59"><circle cx="45" cy="101" r="4"/><circle cx="113" cy="65" r="4"/><circle cx="181" cy="29" r="4"/></g>
      </svg>
    </figure>
  </div>
</div>"""

board('函数示例','',
'''>用公式定义一个函数，必须明确**定义域**和**解析式**。|**值域**由这两者确定，通常不需要写在函数定义中。''')
slides[-1]['body'] += """
<table class="function-examples">
<thead><tr><th>函数的完整定义</th><th>定义域</th><th>解析式</th><th>值域</th></tr></thead>
<tbody>
<tr><td>f(x) = x²<span>x ∈ ℝ</span></td><td>ℝ</td><td>f(x) = x²</td><td>[0, +∞)</td></tr>
<tr><td>h(x) = sin x<span>x ∈ [0, π/2]</span></td><td>[0, π/2]</td><td>h(x) = sin x</td><td>[0, 1]</td></tr>
<tr><td>p(x) = 2x + 1<span>x ∈ [−1, 1]</span></td><td>[−1, 1]</td><td>p(x) = 2x + 1</td><td>[−1, 3]</td></tr>
<tr><td>q(x) = √x<span>x ∈ [0, +∞)</span></td><td>[0, +∞)</td><td>q(x) = √x</td><td>[0, +∞)</td></tr>
</tbody></table>"""

board('怎样从图像读出定义域和值域？','',
'''函数图像上的每个点都可以写成 (x, f(x))。
>看所有点的**横坐标**，得到定义域。|看所有点的**纵坐标**，得到值域。
定义域是 [−2, 2]，值域是 [−1, 3]。''',domain_range_graph())
slides[-1]['body'] = slides[-1]['body'].replace('class="split"', 'class="split domain-range"')
add_question('读出两段图像的定义域和值域',2,'教材衍化 2（前两空）',
'''函数 y = f(x) 的图像如图所示。
{式}
=定义域　?
=值域　?''',['[-3,0]U[2,3]','[1,5]'],
'''沿横轴读 x 的取值范围。左段从 −3 到 0，右段从 2 到 3，中间有空缺。
沿纵轴读 y 的取值范围。左段覆盖 [2, 4]，右段覆盖 [1, 5]。
两段的纵坐标范围有重叠，合并后没有空缺。实心端点可以取到。''',
'''定义域　[−3, 0] ∪ [2, 3]
值域　[1, 5]''',graph(),hard=True)

def domain_table(label, rows):
    body = ''.join(
        f'<tr><td><math>{fx}<mo>=</mo>{expr}</math></td><td>{domain}</td><td>{reason}</td></tr>'
        for expr, domain, reason in rows)
    return (f'<table aria-label="{label}"><thead><tr><th scope="col">函数</th>'
            '<th scope="col">x 的取值范围</th><th scope="col">原因</th></tr></thead>'
            f'<tbody>{body}</tbody></table>')


section('具体函数的定义域')
board('常见函数的定义域限制','Domain restrictions','')
basic_limits = domain_table('基本限制', [
    ('<mfrac><mn>1</mn><mi>x</mi></mfrac>', 'x ≠ 0', '分母不能为零。'),
    ('<msqrt><mi>x</mi></msqrt>', 'x ≥ 0', '偶次根号内的数不能为负。'),
    ('<msup><mi>x</mi><mn>0</mn></msup>', 'x ≠ 0', '零次幂的底数不能为零。'),
    ('<msub><mi>log</mi><mn>2</mn></msub><mi>x</mi>', 'x &gt; 0', '对数的真数必须大于零。'),
    ('<msub><mi>log</mi><mi>x</mi></msub><mn>2</mn>', 'x &gt; 0 <span>且 x ≠ 1</span>', '对数的底数必须大于零且不等于 1。'),
])
derived_limits = domain_table('衍生限制', [
    ('<mfrac><mn>1</mn><msqrt><mi>x</mi></msqrt></mfrac>', 'x &gt; 0', '根号内的数不能为负，分母不能为零。'),
    ('<msup><mi>x</mi><mrow><mo>−</mo><mn>2</mn></mrow></msup>', 'x ≠ 0',
     '<span><math><msup><mi>x</mi><mrow><mo>−</mo><mn>2</mn></mrow></msup><mo>=</mo>'
     '<mfrac><mn>1</mn><msup><mi>x</mi><mn>2</mn></msup></mfrac></math></span>负整数次幂是正整数次幂的倒数，分母不能为零。'),
    ('<msup><mi>x</mi><mfrac><mn>1</mn><mn>2</mn></mfrac></msup>', 'x ≥ 0',
     '<span>相当于 <math><msqrt><mi>x</mi></msqrt></math></span>根号内的数不能为负。'),
    ('<msup><mi>x</mi><mrow><mo>−</mo><mfrac><mn>1</mn><mn>2</mn></mfrac></mrow></msup>', 'x &gt; 0',
     '<span>相当于 <math><mfrac><mn>1</mn><msqrt><mi>x</mi></msqrt></mfrac></math></span>平方根在分母上，必须大于零。'),
    ('<msup><mi>a</mi><mi>x</mi></msup>', 'x ∈ ℝ',
     '当 a &gt; 0 且 a ≠ 1 时，a 的任意实数次幂都有意义。'),
    ('<mi>tan</mi><mi>x</mi>', 'x ≠ π/2 + kπ',
     '<span><math><mi>tan</mi><mi>x</mi><mo>=</mo><mfrac><mrow><mi>sin</mi><mi>x</mi></mrow>'
     '<mrow><mi>cos</mi><mi>x</mi></mrow></mfrac></math></span>分母 cos x 不能为零。'),
    ('<mi>sec</mi><mi>x</mi>', 'x ≠ π/2 + kπ',
     '<span><math><mi>sec</mi><mi>x</mi><mo>=</mo><mfrac><mn>1</mn><mrow><mi>cos</mi><mi>x</mi></mrow></mfrac></math></span>分母 cos x 不能为零。'),
    ('<mi>cot</mi><mi>x</mi>', 'x ≠ kπ',
     '<span><math><mi>cot</mi><mi>x</mi><mo>=</mo><mfrac><mrow><mi>cos</mi><mi>x</mi></mrow>'
     '<mrow><mi>sin</mi><mi>x</mi></mrow></mfrac></math></span>分母 sin x 不能为零。'),
    ('<mi>csc</mi><mi>x</mi>', 'x ≠ kπ',
     '<span><math><mi>csc</mi><mi>x</mi><mo>=</mo><mfrac><mn>1</mn><mrow><mi>sin</mi><mi>x</mi></mrow></mfrac></math></span>分母 sin x 不能为零。'),
    ('<mi>arcsin</mi><mi>x</mi>', '−1 ≤ x ≤ 1', '正弦函数的值域是 [−1, 1]。'),
    ('<mi>arccos</mi><mi>x</mi>', '−1 ≤ x ≤ 1', '余弦函数的值域是 [−1, 1]。'),
    ('<mi>arcsec</mi><mi>x</mi>', '|x| ≥ 1', '正割是余弦的倒数，绝对值不小于 1。'),
    ('<mi>arccsc</mi><mi>x</mi>', '|x| ≥ 1', '余割是正弦的倒数，绝对值不小于 1。'),
])
slides[-1]['body'] = (
    f'<div class="limits">{basic_limits}'
    '<details><summary>衍生限制</summary>'
    f'<p class="note">三角函数用弧度表示，k ∈ ℤ。</p>{derived_limits}</details></div>')
add_question('根号和分母的条件取交集',38,'例题 1（1）',
'''求下列函数的定义域，用区间表示。
~{式}
=定义域　?''',['(-inf,-1)U(-1,4]'],
'''根号内可以为零，分母不能为零。
~4 − x ≥ 0，得 x ≤ 4。
~x + 1 ≠ 0，得 x ≠ −1。
从不超过 4 的实数中去掉 −1。取 x = 4 时，分母为 5，允许取到。''',
'~(−∞, −1) ∪ (−1, 4]',
'<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mfrac><msqrt><mn>4</mn><mo>−</mo><mi>x</mi></msqrt><mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math>')
add_question('约分前的限制',38,'变式 1（1）',
'''求下列函数的定义域，用区间表示。
~{式}
=定义域　?''',['(-inf,-1)U(-1,1]'],
'''原式的分母是 x + 1。分子中也有这个因式，只有它不等于零时才能约掉。
~x + 1 ≠ 0，得 x ≠ −1。
根式还要求 1 − x ≥ 0，即 x ≤ 1。
把两个条件取交集。''','~(−∞, −1) ∪ (−1, 1]',
'<math><mi>y</mi><mo>=</mo><mfrac><msup><mrow><mo>(</mo><mi>x</mi><mo>+</mo><mn>1</mn><mo>)</mo></mrow><mn>2</mn></msup><mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow></mfrac><mo>−</mo><msqrt><mn>1</mn><mo>−</mo><mi>x</mi></msqrt></math>',True)
add_question('分母上的根式与区间内的排除点',38,'例题 1（2）',
'''求下列函数的定义域，用区间表示。
~{式}
=定义域　?''',['[-3/2,0)U(0,2)'],
'''第一个根号内的式子允许为零。
~2x + 3 ≥ 0，得 x ≥ −3/2。
第二个根式在分母中，不能为零。
~2 − x > 0，得 x < 2。
最后一项的分母要求 x ≠ 0。
从 [−3/2, 2) 中去掉 0，得到两段区间。''','~[−3/2, 0) ∪ (0, 2)',
('<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo>'
 '<msqrt><mn>2</mn><mi>x</mi><mo>+</mo><mn>3</mn></msqrt><mo>−</mo>'
 '<mfrac><mn>1</mn>'
 '<msqrt><mn>2</mn><mo>−</mo><mi>x</mi></msqrt></mfrac><mo>+</mo>'
 '<mfrac><mn>1</mn><mi>x</mi></mfrac></math>'), show_answer=False, hard=True)

section('抽象函数的定义域')
board('复合函数','Composition of functions',
'''>把 g(x) 作为 f 的输入，得到**复合函数** f(g(x))。
例如：
~g(x) = x + 2
~f(x) = x²
~f(g(x)) = f(x + 2) = (x + 2)²''')
board('复合函数的定义域','Domain of a composite function',
'''>求 f(g(x)) 的定义域，就是找出**同时满足**以下两个条件的所有 x。|①　x 在 g 的定义域内。|②　g(x) 在 f 的定义域内。''')
add_question('求复合函数 f(g(x)) 的定义域',None,'本课复合函数的定义域讲解示例',
'''已知函数 f 的定义域是 [1, 4]，
~g(x) = 2x，x ∈ ℝ。
求 f(g(x)) 的定义域。
=定义域　?''',['[1/2,2]'],
'''把 g(x) = 2x 代入 f，得
~f(g(x)) = f(2x)
任意实数 x 都能代入 g。
要把 g(x) 代入 f，还需满足
~1 ≤ g(x) ≤ 4
~1 ≤ 2x ≤ 4
各边同时除以 2，得
~½ ≤ x ≤ 2''',
'''f(g(x)) 的定义域为 [½, 2]。''',local_source=True)
add_question('由 x + 1 的范围求 x 的范围',38,'例题 2（1）',
'''已知函数 y = f(x) 的定义域为 (0, 1)。
求 f(x + 1) 的定义域。
=定义域　?''',['(-1,0)'],
'''在 f(x + 1) 中，括号里的 x + 1 必须在 (0, 1) 内。
~0 < x + 1 < 1
三边同时减 1。
~−1 < x < 0
当 x = −1 或 0 时，x + 1 等于 0 或 1，两个端点都要排除。''','~(−1, 0)',
alternative='''已知函数 y = f(x) 的定义域为 (0, 1)。
~g(x) = x + 1，x ∈ ℝ。
求 f(g(x)) 的定义域。''')
add_question('复合函数还要满足分母限制',39,'变式 2（4）',
'''已知 y = f(x) 的定义域为 [0, 2]。求下列函数的定义域。
~{式}
=定义域　?''',['[0,1)'],
'''2x 必须在 f 的定义域 [0, 2] 内，所以
~0 ≤ 2x ≤ 2，得 0 ≤ x ≤ 1。
当 x = 1 时，f(2) 有意义，但整个式子的分母为零。
~x − 1 ≠ 0，得 x ≠ 1。''','~[0, 1)',
'<math><mi>g</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mfrac><mrow><mi>f</mi><mo>(</mo><mn>2</mn><mi>x</mi><mo>)</mo></mrow><mrow><mi>x</mi><mo>−</mo><mn>1</mn></mrow></mfrac></math>')
add_question('同一函数的两个输入',44,'课后巩固 2',
'''已知函数 f(x) 的定义域为 [0, 1]。
求下列函数的定义域，用区间表示。
~{式}
=定义域　?''',['[0,1/3]'],
'''第一项要求 0 ≤ 2x ≤ 1。
~0 ≤ x ≤ 1/2
第二项要求 0 ≤ x + 2/3 ≤ 1。
~−2/3 ≤ x ≤ 1/3
同时满足两条限制，得到 0 ≤ x ≤ 1/3。''','~[0, 1/3]',
('<math><mi>y</mi><mo>=</mo><mi>f</mi><mo>(</mo><mn>2</mn><mi>x</mi><mo>)</mo><mo>+</mo><mi>f</mi><mo>(</mo><mi>x</mi><mo>+</mo>'
 '<mfrac><mn>2</mn><mn>3</mn></mfrac><mo>)</mo></math>'), show_answer=False)
add_question('定义域与单调性',48,'例题 2（2）',
'''函数 f(x) 的定义域为 (0, +∞)。
f(x) 在定义域上严格递增。
解不等式，用区间表示解集。
~{式}
=解集　?''',['(0,1/4]'],
'''两个输入都必须为正。
~x > 0，−x + 1/2 > 0
~0 < x < 1/2
原式等价于 f(x) ≤ f(−x + 1/2)。
由严格递增可知
~x ≤ −x + 1/2
~x ≤ 1/4
结合输入范围，得到 0 < x ≤ 1/4。''','~(0, 1/4]',
('<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>−</mo><mi>f</mi><mo>(</mo><mo>−</mo><mi>x</mi><mo>+</mo>'
 '<mfrac><mn>1</mn><mn>2</mn></mfrac><mo>)</mo><mo>≤</mo><mn>0</mn></math>'), show_answer=False, hard=True, lesson=6, pdf=44)

section('求函数解析式')
definition_x = 'f(x) = (x − 7)/2，x ∈ [1, 5]'
definition_t = 'f(2t + 1) = t − 3，t ∈ [0, 2]'


def definition_task(given, target):
    return f'已知\n~{given}\n写出\n~{target} 的解析式和定义域。'


add_question('由 f(x) 求 f(2t + 1)',None,'本课配对练习（1）',
definition_task(definition_x, 'f(2t + 1)'), [],
'''把 f(x) 中的 x 换成 2t + 1，得
~f(2t + 1) = (2t + 1 − 7)/2 = t − 3
因为 f 的定义域是 [1, 5]，所以
~1 ≤ 2t + 1 ≤ 5
~0 ≤ t ≤ 2''',
'~'+definition_t,local_source=True,part=1)
add_question('由 f(2t + 1) 求 f(x)',None,'本课配对练习（2）',
definition_task(definition_t, 'f(x)'), [],
'''令 x = 2t + 1，则 t = (x − 1)/2。
~f(x) = (x − 1)/2 − 3 = (x − 7)/2
因为 0 ≤ t ≤ 2，所以
~1 ≤ 2t + 1 ≤ 5
~1 ≤ x ≤ 5''',
'~'+definition_x,local_source=True,part=2)
add_question('换元求解析式',40,'例题 3（1）',
definition_task('f(√t − 1) = t + 2√t，t ≥ 0', 'f(x)'), [],
'''令 x = √t − 1，则 √t = x + 1，t = (x + 1)²。
~f(x) = (x + 1)² + 2(x + 1)
~　　 = x² + 4x + 3
当 t ≥ 0 时，√t 可以取任意非负数，所以
~x = √t − 1 ≥ −1''',
'~f(x) = x² + 4x + 3，x ∈ [−1, +∞)',hard=True)

board('分段函数','Piecewise function',
'''>在定义域的不同部分，用不同的解析式表示的函数，称为**分段函数**。
例如：''')
slides[-1]['body'] += (
    '<p class="eq"><span class="piece">f(x) = |x| = <span class="brace">{</span>'
    '<span>x，<br>−x，</span><span>x ≥ 0<br>x &lt; 0</span></span></p>')
add_question('分段函数的两次代入',2,'教材衍化 4',
'''已知
~{式}
=f(−2) = ?|f[f(−2)] = ?''',['4','5'],
'''先代入 −2。因为 −2 < 0，选第二段。
~f(−2) = (−2)² = 4
再代入 4。因为 4 ≥ 0，改用第一段。
~f[f(−2)] = f(4) = 4 + 1 = 5''','第一空　4　　　　第二空　5',
'<span class="piece">f(x) = <span class="brace">{</span><span>x + 1，　x ≥ 0<br>x²，　　 x &lt; 0</span></span>')

section('求函数值域')
board('定义域对值域的影响','How the domain affects the range',
      '>解析式相同，定义域不同，值域**可能不同**。')
slides[-1]['body'] += """
<table class="function-examples range-comparison">
  <thead><tr><th scope="col">完整的函数定义</th><th scope="col">定义域</th><th scope="col">值域</th></tr></thead>
  <tbody>
    <tr><td>f(x) = x²<span>x ∈ {−1, 0, 1}</span></td><td>{−1, 0, 1}</td><td>{0, 1}</td></tr>
    <tr><td>f(x) = x²<span>x ∈ [−1, 1]</span></td><td>[−1, 1]</td><td>[0, 1]</td></tr>
  </tbody>
  <tbody>
    <tr><td>g(x) = 2x + 1<span>x ∈ [0, 1]</span></td><td>[0, 1]</td><td>[1, 3]</td></tr>
    <tr><td>g(x) = 2x + 1<span>x ∈ [0, 2]</span></td><td>[0, 2]</td><td>[1, 5]</td></tr>
  </tbody>
</table>"""
add_question('整数定义域的值域',41,'变式 4',
'''已知 f(x) = x² + 2x，−2 ≤ x ≤ 1 且 x ∈ ℤ。
求 f(x) 的值域，用集合列举法表示。
=值域　?''',['{-1,0,3}'],
'''方程 **f(x) = y** 在**定义域内**有解，y 就在值域中。
例如，要看 0 能不能取到，令 f(x) = 0。
~x² + 2x = 0
~x(x + 2) = 0
两个解 −2 和 0 都在定义域内，所以能取到 0。
定义域中还剩 −1 和 1，分别代入。
~f(−1) = 1 − 2 = −1
~f(1) = 1 + 2 = 3
0 出现两次，在集合中只写一次。''','~{−1, 0, 3}')
add_question('用方程求值域',41,'例题 4',
'''求下列函数的值域。
~{式}
=值域　?''',['(0,1]'],
'''令 f(x) = y。分子和分母都为正，所以 y > 0。
~y(1 + x²) = 1
~x² = 1/y − 1
只要右边大于或等于 0，就能找到实数 x。
~1/y − 1 ≥ 0
两边同乘正数 y，得 1 − y ≥ 0，即 y ≤ 1。
x = 0 时，y = 1。分子恒为 1，y 取不到 0。''','~(0, 1]',
'<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mfrac><mn>1</mn><mrow><mn>1</mn><mo>+</mo><msup><mi>x</mi><mn>2</mn></msup></mrow></mfrac><mspace width="1em"/><mi>x</mi><mo>∈</mo><mi>ℝ</mi></math>',True)
add_question('分式函数取不到的值',41,'例题 5（1）',
'''求下列函数的值域，用区间表示。
~{式}
=值域　?''',['(-inf,2)U(2,inf)'],
'''令 f(x) = y。由 x ≠ −1，两边同乘 x + 1，得
~y(x + 1) = 2x − 1
~(2 − y)x = y + 1
当 y = 2 时，方程变成 0 = 3，无解。
当 y ≠ 2 时，解得
~x = (y + 1)/(2 − y)
此时 x + 1 = 3/(2 − y) ≠ 0，符合定义域的要求。
所以除 2 以外，每个实数都能取到。''','~(−∞, 2) ∪ (2, +∞)',
f'<math>{fx}<mo>=</mo><mfrac><mrow><mn>2</mn><mi>x</mi><mo>−</mo><mn>1</mn></mrow>'
'<mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math>',hard=True)
add_question('含平方根的分式函数的值域',42,'变式 5 第 1 题（2）',
'''求下列函数的值域，用区间表示。
~{式}
=值域　?''',['[-1,1)'],
'''令 t = √x，t 可以取任意非负数。
~y = (t − 1)/(t + 1)
分母为正，且分子比分母小 2，所以 y < 1。
~y(t + 1) = t − 1
~t = (1 + y)/(1 − y)
分母 1 − y 为正。要使 t ≥ 0，分子也要非负。
~1 + y ≥ 0，即 y ≥ −1
当 −1 ≤ y < 1 时，取 x = t² 就能得到这个 y。''','~[−1, 1)',
f'<math>{fx}<mo>=</mo><mfrac><mrow><msqrt><mi>x</mi></msqrt><mo>−</mo><mn>1</mn></mrow>'
'<mrow><msqrt><mi>x</mi></msqrt><mo>+</mo><mn>1</mn></mrow></mfrac></math>',hard=True)


def task(p, teacher=False):
    if not p['keys']:
        return f'<div class="written-problem">{solution_lines(p["prompt"])}</div>'
    body = format_math(prompt(p, teacher))
    if p['formula'].startswith('<figure'):
        before, after = body.split('<p>'+p['formula']+'</p>')
        body = f'<div class="split"><div>{before}{after}</div>{p["formula"]}</div>'
    if not teacher:
        symbols = '{},' if any(k.startswith('{') for k in p['keys']) else ''
        buttons = controls(p["keys"], symbols=symbols)
        body = f'<form>{body}{buttons}</form>'
    if p['alternative']:
        body = (f'<div class="split with-alternative"><div>{body}</div>'
                f'<aside class="box"><strong>另一种问法</strong>{lines(p["alternative"])}</aside></div>')
    return body


def render_slide(p, *, slides, groups, slug, title, category, artwork, subtitle='', render_task=task):
    attr = f'id="p{p["id"]}" data-num="{p.get("num","")}" hidden'
    if p['kind']=='封面':
        toc = ''.join(f'<a href="#p{next(s["id"] for s in slides if s.get("group")==i)}"><small>{i:02}</small>{name}</a>'
                      for i,name in enumerate(groups,1))
        subtitle = f'<p lang="en">{subtitle}</p>' if subtitle else ''
        return f"""<section {attr} class="cover split"><div><div class="tag">A1 数学　/　第 2 章　/　{category}　/　{slug[:2]}</div>
        <h1>{title}</h1>{subtitle}<nav>{toc}</nav></div>{artwork}</section>"""
    topic = p.get('topic', groups[p["group"]-1])
    prefix = "讲解　/　" if p["kind"] == "讲解" else ""
    intro = f'<div class="tag">{prefix}{p["group"]:02}　{topic}</div>'
    if p['kind']=='讲解':
        en = f' <span lang="en">{p["en"]}</span>' if p['en'] else ''
        return f'<section {attr}>{intro}<h1>{p["title"]}{en}</h1>{p["body"]}</section>'
    answer = ''
    if p['show_answer']:
        answer = (f'<details><summary>查看答案</summary><div class="work">{p["proof"]}'
                  f'<div class="box">{p["answer"]}</div></div></details>')
    return f'<section {attr} class="example">{intro}<h1>{p["title"]}</h1>{render_task(p)}{answer}</section>'


def render(p):
    return render_slide(p, slides=slides, groups=groups, slug=slug, title=title,
                        category='基础过关', artwork=mapping(True) if p['kind']=='封面' else '',
                        subtitle='Functions')


def render_teacher(*, groups, question_pages, slug, title, source_link, credit='', render_task=task):
    nav = ''.join(f'<a href="#g{i}">{i}　{name}</a>' for i,name in enumerate(groups,1))
    out = [f'<article id="teacher" hidden><a href="{slug}">← 学生课件</a><h1>{title} · 参考答案</h1><nav>{nav}</nav>']
    current_group = None
    for p in question_pages:
        if p['group'] != current_group:
            current_group = p['group']
            out.append(f'<h2 id="g{p["group"]}">{p["group"]}　{groups[p["group"]-1]}</h2>')
        out.append(f"""<article id="q{p['num']}"><small>课件第 {p['id']} 页</small>
        <h3>{p['title']}　{p['target']}</h3>{render_task(p,True)}
        <h4>答案</h4><div class="box">{p['answer']}</div><h4>解析</h4>{p['proof']}
        <div class="ref">{source_link(p)}<a href="{slug}#p{p['id']}">返回本题</a><a href="#teacher">回到目录 ↑</a></div></article>""")
    return ''.join(out)+credit+'</article>'


def teacher(book, source_link):
    return render_teacher(groups=groups, question_pages=question_pages, slug=slug,
                          title=title, source_link=source_link, credit=CREDIT)
