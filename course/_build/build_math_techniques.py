"""生成第 11 章数学技巧课件及课程目录。"""
from build_inequalities import COURSE, build_catalog, build_deck, build_index, link, source_rows, write
from inequality_sources import openstax
from linear_practice import LinearDeck
from cancellation import deck as cancellation
from mathematical_thinking import deck as thinking

OUT = COURSE / '11-math-techniques'
cover = """<figure><svg viewBox="0 0 400 250" role="img" aria-label="令 t 等于 x 平方，将四次式写成二次式">
<g text-anchor="middle" font-family="Cambria Math,serif" font-size="38" fill="#163d36">
<text x="200" y="51"><tspan fill="#096c59">(x²)²</tspan> − 5<tspan fill="#096c59">x²</tspan> + 4</text>
<path d="M200 78V171l-9 -10m9 10 9 -10" stroke="#87ac9d" stroke-width="2.5" fill="none"/>
<text x="261" y="134" font-size="28" fill="#b44a26">t = x²</text>
<text x="200" y="222"><tspan fill="#096c59">t²</tspan> − 5<tspan fill="#096c59">t</tspan> + 4</text>
</g></svg></figure>"""

deck = LinearDeck('01-substitution.html', '换元法', 'Substitution',
                  '把同一个式子看成整体，解方程时回代求根，求值域时确定新变量的范围', cover)
deck.category = '基础过关'
deck.chapter = 11
deck.contents = []
deck.styles = ('inequalities.css', 'substitution.css')
deck.script = ('inequalities.js', 'substitution.js')


def topic(name, principle, example, use, warning):
    deck.group(name, principle, example, use, warning)
    deck.contents.append((len(deck.slides) + 1, name))


def equation(n, target, expression, key, proof, *, hard=False, worked=False):
    variable = 'y' if 'y' in expression else 'x'
    deck.ask(f'练习 {n}', target, f'在实数范围内解方程。\n~{expression} = 0\n={variable} 的解集　?',
             key, key.replace('-', '−').replace(',', ', '), proof, hard=hard, worked=worked,
             web=openstax('9.5'), symbols='{},', hint='用花括号列出全部实数解，解的顺序不限。')


topic('整体替换与回代', '把重复出现的式子看成一个数。',
      '第 01 题中，x − 3 同时出现在平方项和一次项里。把它写成 t，就能直接分解因式。',
      '01　将两个 t 值分别代回。\n02　回代后再解一次方程。',
      '请学生说清 t 的含义。直接展开也能解，讲评时再指出保留括号能省去哪一步。')
deck.lesson('用一个字母表示整体', 'Substitution', """
<p>下面两处 <strong>x + 1</strong> 代表同一个数。</p>
<p class="eq"><strong>(x + 1)</strong>² − 5<strong>(x + 1)</strong> + 6 = 0</p>
<p>用新字母 <strong>t</strong> 代替整个 <strong>x + 1</strong>，这就是<strong>换元</strong>。</p>
<p class="eq"><strong>t</strong>² − 5<strong>t</strong> + 6 = 0</p>
<p class="eq">(t − 2)(t − 3) = 0</p>
<p class="eq">t = 2　或　t = 3</p>
<div class="box"><p>求的是 x，须把每个 t 值代回原来的关系。这一步叫<strong>回代</strong>。</p>
<p class="eq">x + 1 = 2　⇒　x = 1</p>
<p class="eq">x + 1 = 3　⇒　x = 2</p></div>""", layout='substitution')
equation(9, '把括号看成整体', '(x − 3)² − 5(x − 3) − 36', '{-1,12}',
         """平方项的底数和一次项里的括号都是 x − 3。令 t = x − 3。
~t² − 5t − 36 = 0
~(t − 9)(t + 4) = 0
两个根都能取到。将它们分别代回 t = x − 3。
~t = 9　⇒　x − 3 = 9　⇒　x = 12
~t = −4　⇒　x − 3 = −4　⇒　x = −1""", worked=True)
equation(11, '回代后解一次方程', '(3y + 2)² + (3y + 2) − 6', '{-5/3,0}',
         """两处 3y + 2 相同，令 t = 3y + 2。
~t² + t − 6 = 0
~(t − 2)(t + 3) = 0
~3y + 2 = 2　⇒　y = 0
~3y + 2 = −3　⇒　y = −5/3
两个值都满足原方程。""")

topic('用平方换元', '四次项是平方项的平方。',
      '第 03 题令 t = x²。直线与抛物线的交点横坐标给出回代后的实数解。',
      '03　两个正根各对应两个 x。\n04　一个根为负数，在回代前舍去。',
      't 是非负数，x 可以是负数。t 为零时只有一个实数解。')
deck.lesson('从 t 的值求出所有的 x', 'Back-substitution',
            """遇到 x⁴ 和 x²，可以把 x⁴ 写成 (x²)²。
~令 t = x²，则 x⁴ = t²。
拖动滑块，看直线 y = t 与抛物线有几个交点。
交点的横坐标就是方程 x² = t 的解。
>t < 0　平方非负，无实数解。|t = 0　只有 x = 0。|t > 0　有两个解，x = ±√t。""",
            """<figure class="roots"><svg viewBox="0 0 400 276" role="img"></svg>
            <label>t <input type="range" min="-2" max="4" step="1" value="1" aria-label="水平线的高度 t">
            <output>1</output></label><figcaption aria-live="polite"></figcaption></figure>""")
equation(6, '一个正根对应两个实数', '4x⁴ − 5x² + 1', '{-1,-1/2,1/2,1}',
         """因为 x⁴ = (x²)²，令 t = x²，范围是 t ≥ 0。
~4t² − 5t + 1 = 0
~(4t − 1)(t − 1) = 0
两个根都是正数，分别回代。
~x² = 1/4　⇒　x = ±1/2
~x² = 1　⇒　x = ±1""", worked=True)
equation(4, '排除平方取不到的值', 'x⁴ + 5x² − 36', '{-2,2}',
         """x⁴ 是 x² 的平方，令 t = x² ≥ 0。
~t² + 5t − 36 = 0
~(t − 4)(t + 9) = 0
t = −9 时，没有实数的平方等于 −9。
t = 4 时，x² = 4，解得 x = −2 或 x = 2。""", hard=True)

topic('用根式换元', '根号外的 x 可以写成算术平方根的平方。',
      '第 05 题中，令 t = √x 后，x 就是 t²。负的 t 不满足算术平方根的定义。',
      '05　舍去负根再回代。\n06　两个正根都要保留。',
      '要检查的是平方前的 t。若把负的 t 也平方，会多出不满足原方程的值。')
deck.lesson('把根号外的 x 也换掉', 'Square roots', """
<p>在 x − 3√x 中，x 和 √x 之间也有平方关系。</p>
<p class="eq">x = (√x)²　（x ≥ 0）</p>
<p class="eq">令 t = √x，则 x − 3√x = t² − 3t。</p>
<div class="box"><p>算术平方根非负，所以 <strong>t ≥ 0</strong>。</p>
<p>每个符合条件的 t 只对应一个 x，即 <strong>x = t²</strong>。</p></div>
<p>例如 t = 3 时，x = 9。</p>
<p>若把 t = −3 也平方，同样得到 9，但 √9 = 3，取不到 −3。</p>""", layout='substitution')
equation(17, '先筛根再平方', 'x − √x − 20', '{25}',
         """x 是 √x 的平方。令 t = √x，则 t ≥ 0，x = t²。
~t² − t − 20 = 0
~(t − 5)(t + 4) = 0
t = −4 不符合 t ≥ 0，舍去。
~t = 5　⇒　x = 5² = 25
代回原式，25 − 5 − 20 = 0。""", worked=True)
equation(18, '两个根都在范围内', 'x − 8√x + 15', '{9,25}',
         """令 t = √x，则 x = t²，t ≥ 0。
~t² − 8t + 15 = 0
~(t − 3)(t − 5) = 0
3 和 5 都是非负数，可以分别回代。
~t = 3　⇒　x = 9
~t = 5　⇒　x = 25
代回原式，9 − 24 + 15 = 0，25 − 40 + 15 = 0。""", hard=True)

topic('换元求值域', '新变量必须恰好取遍原式能给出的值。',
      '第 07 题中，对任意 t ≥ 0，取 x = t² − 1 就能使 √(x + 1) = t。',
      '07　顶点在范围内。\n08　顶点在范围外，检查两个端点。',
      '让学生说明新变量为什么能取遍整个区间，不能只验证两个端点。')
deck.lesson('新变量的范围决定了值域', 'Range', """
<p>同一个式子 y = (t − 2)²，t 能取的值不同，最小值也可能不同。</p>
<div class="box"><p><strong>t = √x</strong>，其中 x ≥ 0。此时 t ≥ 0。</p>
<p>取 x = 4 就有 t = 2，因此 y 的最小值是 0。</p></div>
<div class="box"><p><strong>t = √x</strong>，其中 0 ≤ x ≤ 1。此时 0 ≤ t ≤ 1。</p>
<p>离 2 最近的是 1。取 x = 1 时，y 取得最小值 1。</p></div>
<p>这两个范围内的每个 t 都能取到。只要令 x = t²，就有 √x = t。</p>""", layout='substitution')

deck.ask('例题 5（2）', '根式换元后配方', """求下列函数的值域。
~{式}
=值域　?""", '[-5/4,inf)', '[−5/4, +∞)',
         """根号内要求 x ≥ −1。令 t = √(x + 1)，则 t ≥ 0。
任取 t ≥ 0，取 x = t² − 1 即可，所以 t 能取遍 [0, +∞)。
~f(x) = t² − 1 − t
~　　 = (t − 1/2)² − 5/4
t = 1/2 时，x = −3/4，最小值为 −5/4。
当 t 从 1/2 起增大时，t − 1/2 取遍所有非负数，它的平方也取遍所有非负数。""",
         formula='<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mi>x</mi><mo>−</mo>'
                 '<msqrt><mi>x</mi><mo>+</mo><mn>1</mn></msqrt></math>',
         lesson=5, printed=41, pdf=38, supplement=False, worked=True)
deck.ask('变式 5 第 2 题', '由函数值域限制新变量', """已知 f(x) 的值域是 [3/8, 4/9]。
~{式}
求 g(x) 的值域。
=值域　?""", '[7/9,7/8]', '[7/9, 7/8]',
         """把根式换成 t，就能用 t² 表示根号里的式子。
~令 t = √(1 − 2f(x))。
~3/8 ≤ f(x) ≤ 4/9
~1/9 ≤ 1 − 2f(x) ≤ 1/4
~1/3 ≤ t ≤ 1/2
由 t² = 1 − 2f(x) 得 f(x) = (1 − t²)/2。
这个区间内的每个 t 都对应已知值域中的一个函数值。
~g(x) = (1 − t²)/2 + t
~　　 = 1 − (1 − t)²/2
1 − t 取遍 [1/2, 2/3]，平方后取遍 [1/4, 4/9]。
~最小值为 1 − 2/9 = 7/9。
~最大值为 1 − 1/8 = 7/8。""",
         formula='<math><mi>g</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo>'
                 '<mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>+</mo>'
                 '<msqrt><mn>1</mn><mo>−</mo><mn>2</mn><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo></msqrt></math>',
         lesson=5, printed=42, pdf=39, supplement=False, hard=True, worked=True)


def build():
    OUT.mkdir(exist_ok=True)
    lessons = [deck, cancellation, thinking]
    for lesson in lessons:
        build_deck(lesson, out=OUT)
    rows = ''.join(f'<div class="row"><a href="{cancellation.slug}#p{q["id"]}">{q["title"]}</a>'
                   f'<span>{q["expression"]}</span>{link(q)}</div>' for q in cancellation.questions)
    build_catalog(lessons, OUT, 11, '数学技巧', 'Mathematical techniques',
                  '从不同题目中找出相同的数学关系，把新问题化成会做的问题。')
    write('sources.html', '数学技巧题源索引', f"""<article class="catalog">
    <a href="index.html">← 数学技巧</a><h1>数学技巧 · 题源索引</h1>
    <p>共 {sum(len(lesson.questions) for lesson in lessons)} 题。点击题号打开课件，有链接的出处可点击查看原题。</p>
    <nav><a href="#substitution">01　换元法</a>　<a href="#cancellation">02　相消</a>　<a href="#thinking">03　{thinking.title}</a></nav>
    <h2 id="substitution">01　换元法</h2>
    <p>第 01–06 题译自 OpenStax《Intermediate Algebra》第一版 §9.5E，经 LibreTexts 发布
    （<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>）。只求实数解，解析另写。原题链接需联网。</p>
    <p>第 07、08 题取自 A1 教材第一册第 5 讲，链接指向本地 PDF。</p>
    {source_rows(deck)}
    <h2 id="cancellation">02　相消</h2>
    <p>第 06、07 题取自 Academic Algebra 印刷第 65 页，按原题第 36、35 题排列。第 4 页展开第 02 题，不另计题量。</p>
    <p>第 22、23 题的原卷链接可能失效，题目和解析均已保存在课件中。</p>
    {rows}
    <h2 id="thinking">03　{thinking.title}</h2>
    <p><a href="{thinking.slug}">专题讲解</a>以三角函数、虚数和分数指数的讨论为例，不计入练习题量。
    <a href="{thinking.slug}?teacher#teacher">教学提示</a>说明推导、定义约定和适用范围。</p>
    </article>""", styles=('inequalities.css','cancellation.css'), out=OUT)
    build_index()


if __name__ == '__main__':
    build()
