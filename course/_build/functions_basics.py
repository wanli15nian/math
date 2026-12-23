"""主教材第一册第 5 讲。由 build_function_domain.py 统一生成本章课件与目录。"""
from html import escape
from build_inequalities import lines, controls, prompt

slug = '05-functions.html'
title = '函数'
description = '从 x 与 y 的对应关系理解定义域、对应法则和值域'
styles = ('inequalities.css', 'functions.css')
groups = []
slides = [dict(id=1, title=title, kind='封面')]
questions = []
notes = ('函数及其表示', '../../reference/pdf/03-函数概念与基本初等函数/第1讲　函数及其表示.pdf')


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


def example(target, page, source, question, keys, reasoning, answer, formula='', hard=False, practice=False):
    num = len(questions)+1
    kind = '练习' if practice else '例题'
    if page is None:
        ref = dict(web=SUPPLEMENT)
    elif page < 10:
        ref = dict(document=notes, pdf=page)
    else:
        ref = dict(lesson=5, printed=page, pdf=page-3, supplement=False)
    formula = formula.replace('<mo>(</mo>', '<mo stretchy="false">(</mo>').replace('<mo>)</mo>', '<mo stretchy="false">)</mo>')
    item = dict(id=len(slides)+1, num=num, group=len(groups), title=f'{kind} {num:02}',
                kind=kind, target=target, level='难' if hard else '简单', source=source,
                prompt=question, keys=keys, choices=None, formula=formula, proof=lines(reasoning),
                answer=lines(answer), **ref)
    slides.append(item)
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
        color = '#b44a26' if (i==2 and mode=='double') or (i==0 and mode=='first') else '#096c59'
        svg += (f'<g transform="translate(94 {77+60*i}) rotate({(j-i)*19.23})" stroke="{color}" '
                f'stroke-width="2.4" fill="none"><path d="M0 0H{182 if i!=j else 172}l-10 -5m10 5l-10 5"/></g>')
    if mode in ('missing','double'):
        svg += '<circle cx="71" cy="197" r="22" stroke="#b44a26" stroke-width="3" fill="none"/>'
    if mode in ('shared','unused'):
        cy = 137 if mode=='shared' else 197
        svg += f'<circle cx="289" cy="{cy}" r="22" stroke="#096c59" stroke-width="3" fill="none"/>'
    if mode=='first':
        svg += '<g fill="none" stroke="#b44a26" stroke-width="3"><circle cx="71" cy="77" r="22"/><circle cx="289" cy="137" r="22"/></g>'
    if mode in ('good','first'):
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


def squares(discrete):
    path = '' if discrete else '<path d="M48 38 Q168 246 288 38" fill="none" stroke="#096c59" stroke-width="4"/>'
    for x,y in [(48,38),(168,142),(288,38)]:
        path += f'<circle cx="{x}" cy="{y}" r="5" fill="#096c59"/>'
    return figure('平方函数，定义域为'+('三个数' if discrete else '闭区间'),336,182,
        """<path d="M18 142H320l-8 -4m8 4l-8 4 M168 156V8l-4 8m4 -8l4 8" stroke="#59766e" fill="none"/>
        <path d="M48 142V38H288V142" class="grid"/><text x="48" y="166">−1</text>
        <text x="168" y="166">0</text><text x="288" y="166">1</text>
        <text x="150" y="44">1</text><text x="320" y="163">x</text><text x="185" y="18">y</text>"""+path)


section('函数的定义')
board('映射','Mapping',
'''>A、B 是两个非空集合。|按法则 f，A 中的**每一个**元素在 B 中都有**唯一确定**的元素与之对应，就称 f：A → B 为**映射**。
图中这两种情况都允许：
1）a 和 c 都指向 v。
2）w 没有箭头指向它。''',mapping())
slides[-1]['topic'] = '映射'

board('函数','Function',
'''>当 A、B 都是**数集**时，这样的映射称为**函数**。|函数记作 y = f(x)，x ∈ A。|A 中的**每一个**数 x，都有**唯一的** y 与之对应。
图中，A = {−1, 0, 1}，B = {0, 1, 2}。
~y = f(x) = x²''',mapping(True))

board('每个 x 恰好对应一个 y','',
      'A = {−1, 0, 1}，B = {0, 1, 2}。从 A 中的每个数出发，都应恰有一条箭头。')
slides[-1]['body'] += comparison()

board('f(−1) 表示什么？','Function value',
'''图中的函数是 f(x) = x²。它把每个数平方。
f(−1) 表示 x = −1 时的函数值。
把 x² 中的 x 换成 −1，就得到
~f(−1) = (−1)² = 1。
这就是图中从 −1 指向 1 的那条箭头。
>在 y = f(x) 中，x 叫作**自变量**。|当 x 取一个确定的数时，对应的 y 叫作**函数值**。''',mapping(True,'first'))
example('把括号里的数代入解析式',None,'1.1.27（前两问）',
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
example('对应的 y 必须在指定集合内',3,'易错纠偏 1',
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

board('求 f(3) 和解 f(x) = 3 有什么区别？','',
'''设 f(x) = 2x + 1，x 可以取任意实数。
>**求 f(3)**，已知 x = 3，求对应的 y。
把 3 代入 2x + 1。
~f(3) = 2 × 3 + 1 = 7。
>**解 f(x) = 3**，已知 y = 3，求对应的 x。
把 f(x) 换成 2x + 1，得到方程
~2x + 1 = 3，所以 x = 1。''')
example('给定自变量求函数值，再反求自变量',None,'1.1.35',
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
（2）x = 3''',practice=True)
example('根式中的代入与反求',None,'1.1.38',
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
'<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><msqrt><mi>x</mi><mo>+</mo><mn>2</mn></msqrt></math>',practice=True)
example('同一个函数值可以对应两个不同的 x',None,'1.1.37',
'''已知 f(x) = x² − 3x。
=（1）f(5) = ?
=（2）若 f(x) = 4，则 x 的解集为 ?''',['10','{-1,4}'],
'''（1）式子里的两个 x 都要换成 5。
~f(5) = 5² − 3 × 5 = 10。
（2）令 x² − 3x = 4，移项后分解因式。
~x² − 3x − 4 = 0
~(x + 1)(x − 4) = 0
所以 x = −1 或 x = 4。代回得 f(−1) = f(4) = 4。
两个不同的 x 可以对应同一个函数值。''',
'''（1）10
（2）{−1, 4}''',hard=True,practice=True)

section('函数三要素')
board('函数的三个要素','',
'''以 f：A → B，f(x) = x² 为例。
>**定义域**（Domain）是 x 可以取的所有数的集合。|这里的定义域是 A = {−1, 0, 1}。
>**对应法则**（Rule）规定了每个 x 对应哪个 y。|这里的计算方法是把 x 平方。(−1)² = 1，0² = 0，1² = 1。
>**值域**（Range）是 y 实际能取到的所有数的集合。|这里 B = {0, 1, 2}，但 y 取不到 2，所以值域是 {0, 1}。
定义域和对应法则一旦确定，值域也就确定了。''')

board('三个具体的函数','', '')
slides[-1]['body'] = """
<table class="function-examples">
<thead><tr><th>定义域</th><th>对应法则</th><th>值域</th></tr></thead>
<tbody>
<tr><td>{−1, 0, 1}</td><td>f(x) = x²<span>把 x 平方</span></td><td>{0, 1}</td></tr>
<tr><td>{−1, 0, 1}</td><td>g(x) = 2x + 1<span>先乘 2，再加 1</span></td><td>{−1, 1, 3}</td></tr>
<tr><td>{0, 1, 2}</td><td>h(x) = x²<span>把 x 平方</span></td><td>{0, 1, 4}</td></tr>
</tbody></table>"""
slides[-1]['body'] += """
<p>第二个函数的值域是怎样算出来的？</p>
<div class="function-values">
  <span>g(−1) = 2 × (−1) + 1 = −1</span>
  <span>g(0) = 2 × 0 + 1 = 1</span>
  <span>g(1) = 2 × 1 + 1 = 3</span>
</div>"""

example('值域与集合 B',2,'思考辨析（1）',
'''对于函数 f：A → B，它的值域就是集合 B。
=是否一定成立？　?''',['否'],
'''定义只要求每个函数值都属于 B。
取 A = {0, 1}，B = {0, 1, 2}，令 f(x) = x。
f(0) = 0，f(1) = 1，取不到 2。''','否。值域是 B 的子集，可以比 B 小。')
board('怎样从图像读出定义域和值域？','',
'''函数图像上的每个点都可以写成 (x, f(x))。
>看所有点的**横坐标**，得到定义域。|看所有点的**纵坐标**，得到值域。
图中，y = x²，−1 ≤ x ≤ 1。
横坐标从 −1 到 1，定义域是 [−1, 1]。
纵坐标从 0 到 1，值域是 [0, 1]。
两个端点和最低点都在图像上。''',squares(False))
example('读出两段图像的定义域和值域',2,'教材衍化 2（前两空）',
'''函数 y = f(x) 的图像如图所示。
{式}
=定义域　?
=值域　?''',['[-3,0]U[2,3]','[1,5]'],
'''沿横轴读 x 的取值范围。左段从 −3 到 0，右段从 2 到 3，中间有空缺。
沿纵轴读 y 的取值范围。左段覆盖 [2, 4]，右段覆盖 [1, 5]。
两段的纵坐标范围有重叠，合并后没有空缺。实心端点可以取到。''',
'''定义域　[−3, 0] ∪ [2, 3]
值域　[1, 5]''',graph(),hard=True)

section('具体函数的定义域')
board('常见函数的定义域限制','Domain restrictions','')
slides[-1]['body'] = """
<div class="limits">
<table aria-label="实数范围内的常见限制">
<thead><tr><th>函数</th><th>x 的取值范围</th><th>原因</th></tr></thead>
<tbody>
<tr><td><math><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mfrac><mn>1</mn><mi>x</mi></mfrac></math></td><td>x ≠ 0</td><td>分母不能为零。</td></tr>
<tr><td><math><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><msqrt><mi>x</mi></msqrt></math></td><td>x ≥ 0</td><td>偶次根号内的数不能为负。</td></tr>
<tr><td><math><mi>f</mi><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mfrac><mn>1</mn><msqrt><mi>x</mi></msqrt></mfrac></math></td><td>x &gt; 0</td><td>平方根在分母上，不能等于零。</td></tr>
<tr><td>f(x) = x<sup>0</sup></td><td>x ≠ 0</td><td>零次幂的底数不能为零。</td></tr>
<tr><td>f(x) = x<sup>−2</sup></td><td>x ≠ 0</td><td>负整数次幂要取倒数。</td></tr>
</tbody></table>
<details><summary>查阅幂、对数、三角函数和反三角函数的限制</summary>
<table aria-label="后续课程的常见限制"><thead><tr><th>函数</th><th>x 的取值范围</th></tr></thead><tbody>
<tr><td>f(x) = x<sup>1/2</sup></td><td>x ≥ 0</td></tr>
<tr><td>f(x) = x<sup>−1/2</sup></td><td>x &gt; 0</td></tr>
<tr><td>f(x) = log₂ x</td><td>x &gt; 0</td></tr>
<tr><td>f(x) = log<sub>x</sub> 2</td><td>x &gt; 0 且 x ≠ 1</td></tr>
<tr><td>f(x) = tan x 或 sec x</td><td>x 不能取 90° 的奇数倍，如 −90°、90°、270°。<br>用弧度表示为 x ≠ π/2 + kπ，k 为整数。</td></tr>
<tr><td>f(x) = cot x 或 csc x</td><td>x 不能取 180° 的整数倍，如 −180°、0°、180°。<br>用弧度表示为 x ≠ kπ，k 为整数。</td></tr>
<tr><td>f(x) = arcsin x 或 arccos x</td><td>−1 ≤ x ≤ 1</td></tr>
<tr><td>f(x) = arcsec x 或 arccsc x</td><td>|x| ≥ 1</td></tr>
</tbody></table>
<p>tan x 和 sec x 的分母是 cos x，cot x 和 csc x 的分母是 sin x。上面排除的角会使相应的分母为零。</p>
<p>指数函数 f(x) = aˣ 要求常数 a &gt; 0 且 a ≠ 1。此时 x 可取任意实数。</p>
</details></div>"""
example('根号和分母的条件取交集',38,'例题 1（1）',
'''求下列函数的定义域，用区间表示。
~{式}
=定义域　?''',['(-inf,-1)U(-1,4]'],
'''根号内可以为零，分母不能为零。
~4 − x ≥ 0，得 x ≤ 4。
~x + 1 ≠ 0，得 x ≠ −1。
从不超过 4 的实数中去掉 −1。取 x = 4 时，分母为 5，允许取到。''',
'~(−∞, −1) ∪ (−1, 4]',
'<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mfrac><msqrt><mn>4</mn><mo>−</mo><mi>x</mi></msqrt><mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math>')
example('约分前的限制',38,'变式 1（1）',
'''求下列函数的定义域，用区间表示。
~{式}
=定义域　?''',['(-inf,-1)U(-1,1]'],
'''原式的分母是 x + 1。分子中也有这个因式，只有它不等于零时才能约掉。
~x + 1 ≠ 0，得 x ≠ −1。
根式还要求 1 − x ≥ 0，即 x ≤ 1。
把两个条件取交集。''','~(−∞, −1) ∪ (−1, 1]',
'<math><mi>y</mi><mo>=</mo><mfrac><msup><mrow><mo>(</mo><mi>x</mi><mo>+</mo><mn>1</mn><mo>)</mo></mrow><mn>2</mn></msup><mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow></mfrac><mo>−</mo><msqrt><mn>1</mn><mo>−</mo><mi>x</mi></msqrt></math>',True)

section('抽象函数的定义域')
board('f(g(x)) 先算哪一步？','Composition of functions',
'''设 g(x) = x + 2，f(x) = x²。
求 f(g(3))，先算里面的 g(3)，再把算出的数代入 f。
~g(3) = 3 + 2 = 5
~f(g(3)) = f(5) = 5² = 25
把 3 换成 x，仍然先加 2，再平方。
>把 g(x) 代入 f，得到**复合函数**。|(f ∘ g)(x) = f(g(x)) = (x + 2)²''')
board('怎样求 f(g(x)) 的定义域？','Domain of a composite function',
'''已知 f 的定义域是 [1, 4]。这句话告诉我们，只有括号里的数在 [1, 4] 内，f 才有意义。
例如要算 f(2x)，就要让 2x 落在 [1, 4] 内。
~1 ≤ 2x ≤ 4
~1/2 ≤ x ≤ 2
所以 f(2x) 的定义域是 [1/2, 2]。
>一般地，先要能算出 g(x)，再要求 g(x) 在 f 的定义域内。|满足这两步的所有 x 组成 f(g(x)) 的定义域。''')
example('由 x + 1 的范围求 x 的范围',38,'例题 2（1）',
'''已知函数 y = f(x) 的定义域为 (0, 1)。
求 f(x + 1) 的定义域。
=定义域　?''',['(-1,0)'],
'''在 f(x + 1) 中，括号里的 x + 1 必须在 (0, 1) 内。
~0 < x + 1 < 1
三边同时减 1。
~−1 < x < 0
当 x = −1 或 0 时，x + 1 等于 0 或 1，两个端点都要排除。''','~(−1, 0)')
example('复合函数还要满足分母限制',39,'变式 2（4）',
'''已知 y = f(x) 的定义域为 [0, 2]。求下列函数的定义域。
~{式}
=定义域　?''',['[0,1)'],
'''2x 必须在 f 的定义域 [0, 2] 内，所以
~0 ≤ 2x ≤ 2，得 0 ≤ x ≤ 1。
当 x = 1 时，f(2) 有意义，但整个式子的分母为零。
~x − 1 ≠ 0，得 x ≠ 1。''','~[0, 1)',
'<math><mi>g</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mfrac><mrow><mi>f</mi><mo>(</mo><mn>2</mn><mi>x</mi><mo>)</mo></mrow><mrow><mi>x</mi><mo>−</mo><mn>1</mn></mrow></mfrac></math>')

section('求函数解析式')
board('怎样由 f(x) 写出 f(a + 1)？','Substitution',
'''设 f(x) = x² − 3x。式子里有两处 x。
求 f(2) 时，两处 x 都换成 2。
~f(2) = 2² − 3 × 2 = −2
求 f(a + 1) 时，两处 x 都换成整个 a + 1。
~f(a + 1) = (a + 1)² − 3(a + 1)
>f 的括号里写的是哪个式子，就用这个式子替换原解析式中的每一个 x。''')
board('分段函数该用哪一个式子？','Piecewise function',
'''同一个函数可以在不同的范围内用不同的式子表示，这样的函数称为**分段函数**。
例如绝对值函数 f(x) = |x|。
~当 x ≥ 0 时，f(x) = x。
~当 x < 0 时，f(x) = −x。
求 f(−3) 时，−3 < 0，选第二段，得到 f(−3) = −(−3) = 3。
求 f(0) 时，0 属于第一段，得到 f(0) = 0。
>每次代入时，都要看括号里的数满足哪一段的条件。''')
example('分段函数的两次代入',2,'教材衍化 4',
'''已知
~{式}
=f(−2) = ?|f[f(−2)] = ?''',['4','5'],
'''先代入 −2。因为 −2 < 0，选第二段。
~f(−2) = (−2)² = 4
再代入 4。因为 4 ≥ 0，改用第一段。
~f[f(−2)] = f(4) = 4 + 1 = 5''','第一空　4　　　　第二空　5',
'<span class="piece">f(x) = <span class="brace">{</span><span>x + 1，　x ≥ 0<br>x²，　　 x &lt; 0</span></span>')
board('已知 f(2x + 1)，怎样还原 f(x)？','Change of variable',
'''已知 f(2x + 1) = x − 3，其中 0 ≤ x ≤ 2。
要把左边写成 f(t)，就把括号里的 2x + 1 记作 t。
~t = 2x + 1，所以 x = (t − 1)/2。
用这个式子替换等号右边的 x。
~f(t) = (t − 1)/2 − 3 = (t − 7)/2
当 x 从 0 变到 2 时，t 从 1 变到 5。
>把 t 改写为 x，得到 f(x) = (x − 7)/2，1 ≤ x ≤ 5。|题设只能确定这段范围内的函数值。''')
example('换元求解析式',40,'例题 3（1）',
'''已知 f(√x − 1) = x + 2√x，求 f(x)。
请在纸上写出解析式。根据题设，在哪个范围内可以确定 f(x)？
=x 的范围　?''',['[-1,inf)'],
'''令 t = √x − 1。由于 √x ≥ 0，t ≥ −1，且每个这样的 t 都能取到。
~√x = t + 1，x = (t + 1)²
把右边的 x 和 √x 分别换掉。
~f(t) = (t + 1)² + 2(t + 1)
~　　 = t² + 4t + 3
最后把自变量 t 改写为 x。''',
'''f(x) = x² + 4x + 3，x ∈ [−1, +∞)。
题设没有给出 x < −1 时的函数值。''',hard=True)

section('求函数值域')
board('同样是平方，为什么值域不同？','Range of a function',
'''保持 f(x) = x²，只改变定义域。观察图上能取到哪些纵坐标。''')
slides[-1]['body'] += ('<div class="pair"><div>定义域　{−1, 0, 1}'+squares(True)+'<b>值域　{0, 1}</b></div>'
                       '<div>定义域　[−1, 1]'+squares(False)+'<b>值域　[0, 1]</b></div></div>')
slides[-1]['body'] += lines('>当 x 只能取 −1、0、1 时，算出的函数值只有 0 和 1。|当 −1 ≤ x ≤ 1 时，任取 0 ≤ y ≤ 1，都可以取 x = √y 使 x² = y。')
example('整数定义域的值域',41,'变式 4',
'''已知 f(x) = x² + 2x，−2 ≤ x ≤ 1 且 x ∈ ℤ。
求 f(x) 的值域，用集合列举法表示。
=值域　?''',['{-1,0,3}'],
'''x 必须是整数，所以只需代入 −2、−1、0、1。
~f(−2) = 4 − 4 = 0
~f(−1) = 1 − 2 = −1
~f(0) = 0，f(1) = 1 + 2 = 3
0 出现两次，列举集合元素时只写一次。''','~{−1, 0, 3}')
board('怎样证明一个数在值域里？','Attainable values',
'''求值域时，找到上下界后，还要检查中间有没有空缺。
>y 在值域内，当且仅当方程 f(x) = y 在定义域内有解。
例如 f(x) = x² + 2，x ∈ ℝ。
~x² ≥ 0，所以 y ≥ 2。
反过来，任取 y ≥ 2，取 x = √(y − 2)，就有 x² + 2 = y。
因此值域是 [2, +∞)。''')
example('倒数的范围与端点',41,'例题 4',
'''求下列函数的值域。
~{式}
=值域　?''',['(0,1]'],
'''x² ≥ 0，所以分母 1 + x² ≥ 1。分子为 1，商恒正。
~0 < y ≤ 1
x = 0 时 y = 1。分母再大，商也不会等于 0。
再检查中间的值。任取 0 < y ≤ 1，由 y = 1/(1 + x²) 得
~x² = 1/y − 1 ≥ 0。
取 x = √(1/y − 1) 就能得到这个 y。''','~(0, 1]',
'<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mfrac><mn>1</mn><mrow><mn>1</mn><mo>+</mo><msup><mi>x</mi><mn>2</mn></msup></mrow></mfrac><mspace width="1em"/><mi>x</mi><mo>∈</mo><mi>ℝ</mi></math>',True)


def task(p, teacher=False):
    body = prompt(p, teacher)
    if p['formula'].startswith('<figure'):
        before, after = body.split('<p>'+p['formula']+'</p>')
        body = f'<div class="split"><div>{before}{after}</div>{p["formula"]}</div>'
    if teacher:
        return body
    symbols = '{},' if any(k.startswith('{') for k in p['keys']) else ''
    buttons = controls(p["keys"], symbols=symbols)
    if '纸上' in p['prompt']:
        buttons = buttons.replace('检查本题', '检查取值范围')
    return f'<form>{body}{buttons}</form>'


def render(p):
    attr = f'id="p{p["id"]}" data-num="{p.get("num","")}" hidden'
    if p['kind']=='封面':
        toc = ''.join(f'<a href="#p{next(s["id"] for s in slides if s.get("group")==i)}"><small>{i:02}</small>{name}</a>'
                      for i,name in enumerate(groups,1))
        return f"""<section {attr} class="cover split"><div><div class="tag">A1 数学　/　第 2 章　/　基础过关　/　05</div>
        <h1>函数</h1><p lang="en">Functions</p><nav>{toc}</nav></div>{mapping(True)}</section>"""
    topic = p.get('topic', groups[p["group"]-1])
    intro = f'<div class="tag">{p["kind"]}　/　{p["group"]:02}　{topic}</div>'
    if p['kind']=='讲解':
        en = f' <span lang="en">{p["en"]}</span>' if p['en'] else ''
        return f'<section {attr}>{intro}<h1>{p["title"]}{en}</h1>{p["body"]}</section>'
    answer = ''
    if p['kind'] == '例题':
        answer = (f'<details><summary>查看答案</summary><div class="work">{p["proof"]}'
                  f'<div class="box">{p["answer"]}</div></div></details>')
    return f'<section {attr} class="example">{intro}<h1>{p["title"]}</h1>{task(p)}{answer}</section>'


def teacher(book, source_link):
    nav = ''.join(f'<a href="#g{i}">{i}　{name}</a>' for i,name in enumerate(groups,1))
    out = [f'<article id="teacher" hidden><a href="{slug}">← 学生课件</a><h1>函数 · 参考答案</h1><nav>{nav}</nav>']
    current_group = None
    for p in questions:
        if p['group'] != current_group:
            current_group = p['group']
            out.append(f'<h2 id="g{p["group"]}">{p["group"]}　{groups[p["group"]-1]}</h2>')
        out.append(f"""<article id="q{p['num']}"><small>课件第 {p['id']} 页</small>
        <h3>{p['title']}　{p['target']}</h3>{task(p,True)}
        <h4>答案</h4><div class="box">{p['answer']}</div><h4>解析</h4>{p['proof']}
        <div class="ref">{source_link(p)}<a href="{slug}#p{p['id']}">返回本题</a><a href="#teacher">回到目录 ↑</a></div></article>""")
    return ''.join(out)+CREDIT+'</article>'
