"""A1 第一册第 3 讲。每个问号占位符对应一空，按教材原题号计数。"""

GROUPS = ['不等式的基本性质']
PAGES = []
SET1 = '第1讲　高效演练分层突破'


def topic(number, method, example, notes, trap):
    if number > 1:
        PAGES.append(dict(kind='休息', title='休息', group=number))
    PAGES.append(dict(kind='组', title=GROUPS[number-1], group=number,
                      guide=(method, example, notes, trap)))


def learn(kind, title, english, body, diagram='', *, layout=''):
    PAGES.append(dict(kind=kind, title=title, en=english, body=body,
                      group=PAGES[-1]['group'], diagram=diagram, layout=layout))


def exercise(source, page, level, target, prompt, keys, answer, proof, choices=None, *, supplement=False, reference=None):
    n = 1 + sum('num' in p for p in PAGES)
    keys = keys.split()
    assert prompt.count('?') == len(keys), source
    PAGES.append(dict(kind='练习', source=source, group=PAGES[-1]['group'], num=n,
                      pdf=page, supplement=supplement, level=level, target=target, prompt=prompt,
                      keys=keys, answer=answer, proof=proof, choices=choices))
    if reference:
        PAGES[-1]['reference'] = reference


topic(1, '不等式的基本性质',
      '两边同加一个数，差不变。\n同向相加后，两边的差等于两个正差之和。\n若 a > b > 0，c > d > 0，则 ac > bc > bd。\n第 02 题中，先把减 b 改成加 (−b)，再把两组上下界分别相加。\n若 a > b 且 ab > 0，将两边同除以 ab，得 1/b > 1/a。\n将 a > b > 0 重复相乘 n 次，就得到 aⁿ > bⁿ。\n当 b = 0 时，a 的正整数次幂和正 n 次方根都大于 0。\n当 b > 0 时，若 a 的正 n 次方根不大于 b 的正 n 次方根，两边取 n 次方就会得到 a ≤ b，与已知矛盾。',
      '第 01 题　由符号判断不等号的方向。\n第 02 题　先把 2 < b < 5 写成 1/5 < 1/b < 1/2，再求商的范围。\n第 03 题　用两个正数检验选项 B。\n第 04 题　把 m、−n、n、−m 排成一列。\n第 05 题　同号看顺序，异号看正负。\n第 06 题　由两个倒数的差反推乘积的符号。\n第 07 题　开平方保序，同乘 c² 时单独检查 c = 0。\n第 08 题　按同正、同负、异号或含零比较带符号的平方。\n第 09 题　分别检验正向和反向推理。\n第 10 题　两式都非负，可以比较平方。\n第 11 题　先确定 c 的符号，再试 b = 0。\n第 12 题　两边同乘正数 a²b²，检验分式的大小关系。\n第 13 题　试用同一组数否定两个命题。\n第 14 题　把减法改写成加法，再试同一个反例。\n第 15 题　按 a 的正负和零分类，检验连不等式两侧的条件。\n第 16 题　比较取相反数和取倒数对上下界的影响。\n第 17 题　由 x < y 判断差的正负，再看两点间距。\n第 18 题　把和与差当作两个可以独立取值的量。\n第 19 题　把 3x + 2y 写成 x + y 和 x − y 的组合。\n第 20 题　b 的范围随 a 变化，求出上下界后还要验证中间各值都能取到。',
      '分别求出的 a、b 不能随意组合，直接用它们的上下界会放宽 3a + b 的范围。')
learn('性质', '不等式的基本性质', 'Properties of inequalities', """
<div class="box"><strong>对称性</strong>
  <p><span><i>a</i> &gt; <i>b</i></span><span>⇔</span><span><i>b</i> &lt; <i>a</i></span></p>
</div>
<div class="box"><strong>传递性</strong>
  <p><span><i>a</i> &gt; <i>b</i>，<i>b</i> &gt; <i>c</i></span><span>⇒</span><span><i>a</i> &gt; <i>c</i></span></p>
</div>
<div class="box"><strong>同加一个数</strong>
  <p><span><i>a</i> &gt; <i>b</i></span><span>⇒</span><span><i>a</i> + <i>c</i> &gt; <i>b</i> + <i>c</i></span></p>
</div>
<div class="box"><strong>同向可加性</strong>
  <p><span><i>a</i> &gt; <i>b</i>，<i>c</i> &gt; <i>d</i></span><span>⇒</span><span><i>a</i> + <i>c</i> &gt; <i>b</i> + <i>d</i></span></p>
</div>
""", layout='laws')
learn('性质', '同时乘以一个数', 'Multiplying both sides', """
<table>
  <thead><tr><th>例　5 &gt; 3</th><th>已知　<i>a</i> &gt; <i>b</i></th></tr></thead>
  <tbody>
    <tr><td><span>× 2</span><span>10 &gt; 6</span></td>
        <td><span><i>m</i> &gt; 0</span><span>⇒</span><span><i>am</i> &gt; <i>bm</i></span></td></tr>
    <tr><td><span>× 0</span><span>0 = 0</span></td>
        <td><span><i>m</i> = 0</span><span>⇒</span><span><i>am</i> = <i>bm</i> = 0</span></td></tr>
    <tr><td><span>× (−2)</span><span>−10 &lt; −6</span></td>
        <td><span><i>m</i> &lt; 0</span><span>⇒</span><span><i>am</i> &lt; <i>bm</i></span></td></tr>
  </tbody>
</table>
""", layout='multiply')
learn('性质', '同向可乘性', 'Multiplying inequalities', """
<div class="box"><strong>例</strong>
  <p><span>5 &gt; 3，4 &gt; 2</span><span>⇒</span><span>5 × 4 &gt; 3 × 2</span></p>
</div>
<div class="box"><strong>同向可乘性</strong>
  <p><span><i>a</i> &gt; <i>b</i> &gt; 0，<i>c</i> &gt; <i>d</i> &gt; 0</span><span>⇒</span><span><i>ac</i> &gt; <i>bd</i></span></p>
</div>
""", layout='laws products')


learn('性质', '取倒数', 'Reciprocals', """
<div class="box"><strong>例</strong>
  <div>
    <p><span>3 &gt; 2</span><span>⇒</span>
      <math><mfrac><mn>1</mn><mn>3</mn></mfrac><mo>&lt;</mo><mfrac><mn>1</mn><mn>2</mn></mfrac></math>
    </p>
    <p><span>−2 &gt; −3</span><span>⇒</span>
      <math><mo>−</mo><mfrac><mn>1</mn><mn>2</mn></mfrac><mo>&lt;</mo><mo>−</mo><mfrac><mn>1</mn><mn>3</mn></mfrac></math>
    </p>
  </div>
</div>
<div class="box"><strong><span class="condition">同号</span>取倒数</strong>
  <p><span><i>a</i> &gt; <i>b</i>，<i>ab</i> &gt; 0</span><span>⇒</span>
    <math><mfrac><mn>1</mn><mi>a</mi></mfrac><mo>&lt;</mo><mfrac><mn>1</mn><mi>b</mi></mfrac></math>
  </p>
</div>
""", layout='laws products')

learn('性质', '乘方与开方', 'Powers and roots', """
<p>已知　<i>a</i> &gt; <i>b</i> ≥ 0，<i>n</i> = 2, 3, 4, …</p>
<div class="box"><strong>乘方</strong>
  <div>3 &gt; 2　⇒　3² &gt; 2²</div>
  <math><msup><mi>a</mi><mi>n</mi></msup><mo>&gt;</mo><msup><mi>b</mi><mi>n</mi></msup></math>
</div>
<div class="box"><strong>开方</strong>
  <div>9 &gt; 4　⇒　<math><msqrt><mn>9</mn></msqrt><mo>&gt;</mo><msqrt><mn>4</mn></msqrt></math></div>
  <math><mroot><mi>a</mi><mi>n</mi></mroot><mo>&gt;</mo><mroot><mi>b</mi><mi>n</mi></mroot></math>
</div>
""", layout='powers')

exercise('例题 1（1）', 19, '简单', '正数的大小比较', """
若 a > b > 0，正确的是 ?
:A. −a > −b|B. 1/a > 1/b|C. a³ < 0|D. a² > b²
""", 'D', 'D　a² > b²', """
由 a > b > 0，得 a² > ab > b²。
两边同乘 −1 得 −a < −b。
a、b 都为正，取倒数得 1/a < 1/b。
又有 a³ > 0，故只有 D 正确。
""")
exercise('例题 1（2）', 19, '简单', '五个式子的取值范围（原题改为单选，选项补配）', """
已知 0 < a < 4，2 < b < 5。
哪一行全对？ ?
""", 'C', """
C
2 < a + b < 9
−5 < a − b < 2
6 < 2a + 3b < 23
0 < ab < 20
0 < a/b < 2
""", """
把两组界相加，得 0 + 2 < a + b < 4 + 5。
由 −5 < −b < −2，得 −5 < a − b < 2。
由 0 < 2a < 8 和 6 < 3b < 15，得 6 < 2a + 3b < 23。
两数都为正，所以 0 < ab < 4 × 5。
由 1/5 < 1/b < 1/2，得 0 < a/b < 4 × (1/2)。
a、b 可独立取值，各式能连续取遍两界之间的值，两端均取不到。
""", choices=[
    ('a + b', 'a − b', '2a + 3b', 'ab', 'a/b'),
    ('(2, 9)', '(−2, −1)', '(6, 23)', '(0, 20)', '(0, 2)'),
    ('(2, 9)', '(−5, 2)', '(6, 23)', '(0, 20)', '(0, 4/5)'),
    ('(2, 9)', '(−5, 2)', '(6, 23)', '(0, 20)', '(0, 2)'),
    ('(2, 9)', '(−5, 2)', '(4, 22)', '(0, 20)', '(0, 2)'),
])
exercise('变式 1（1）', 19, '简单', '同乘负数与不等号方向', """
若 a > b，正确的是 ?
:A. a − 3 < b − 3|B. 1/a > 1/b|C. −3a < −3b|D. am > bm
""", 'C', 'C　−3a < −3b', """
两边同乘 −3，不等号反向，故选 C。
减 3 不改变方向，故 A 错。
取 a = 2，b = 1 可否定 B。
取 m = 0 可否定 D。
""")
exercise('基础题组练 3', 7, '简单', '同加一个数、对称性与传递性', """
~m < 0，n > 0，m + n < 0
正确的是 ?
:A. −n < m < n < −m|B. −n < m < −m < n
:C. m < −n < −m < n|D. m < −n < n < −m
""", 'D', 'D　m < −n < n < −m', """
由 m + n < 0，得 m < −n，n < −m。
由 n > 0，得 −n < 0 < n。
连起来得 m < −n < n < −m。
""", supplement=True)
exercise('基础题组练 6', 8, '简单', '同为正数、同为负数时取倒数', """
能推出 1/a < 1/b 的有 ? 个。
=① b > 0 > a|② 0 > a > b
=③ a > 0 > b|④ a > b > 0
""", '3', '3 个，①②④。', """
②④ 中，a、b 同号，且 a > b，所以 1/a < 1/b。
① 中，1/a < 0 < 1/b。
③ 中，1/a > 0 > 1/b。
""", supplement=True)
exercise('基础题组练 2', 1, '简单', '由倒数的大小反推同号', '''
已知 a、b 为实数，且下面两个不等式同时成立。
~a > b，1/a < 1/b
一定成立的是 ?
:A. ab > 0|B. ab < 0|C. a + b > 0|D. a + b < 0
''', 'A', 'A　ab > 0', '''
两个倒数都有意义，所以 a、b 都不为零。
~1/a − 1/b = (b − a)/(ab) < 0
分子 b − a < 0，要使商为负，分母 ab 必须为正。
两数可以同正，也可以同负，和的符号不确定。
''', reference=SET1)

exercise('基础题组练 8', 2, '简单', '开平方与同乘平方的区别', '''
设 b > a > 0，c ∈ ℝ。
下列各式恒成立的有 ? 个。
=① √a < √b|② 1/a − c > 1/b − c
=③ (a + 2)/(b + 2) > a/b|④ ac² < bc²
''', '3', '3 个，①②③。', '''
① 两个正数开平方后仍保持原来的大小关系。
② 由 0 < a < b 得 1/a > 1/b，再同时减去 c。
③ 两个分数作差。
~(a + 2)/(b + 2) − a/b = 2(b − a)/[b(b + 2)] > 0
④ 取 c = 0，两边都等于 0，严格小于不成立。
''', reference=SET1)
exercise('考点二 例题（1）', 4, '难', '比较 a|a| 与 b|b|', '''
设 a、b 为实数。
~p：a > b
~q：a|a| > b|b|
p 是 q 的 ?
:A. 充分不必要条件|B. 必要不充分条件
:C. 充要条件|D. 既不充分又不必要条件
''', 'C', 'C　充要条件', '''
先假设 a > b。
① a > b ≥ 0 时，a|a| = a² > b² = b|b|。
② 0 ≥ a > b 时，0 ≤ −a < −b，所以 a² < b²。
~a|a| = −a² > −b² = b|b|
③ a > 0 > b 时，左边为正，右边为负。
反过来，若 a = b，两式相等。
若 a < b，交换 a、b，由上面的结论得 a|a| < b|b|。
所以 q 成立时只能有 a > b。
''', supplement=True)

exercise('基础题组练 5', 8, '难', '同向相加与同向相乘，检验逆命题', """
设 a，b ∈ ℝ。
~p：a > 2 且 b > 1
~q：a + b > 3 且 ab > 2
p 是 q 的 ?
:A. 充分不必要条件|B. 必要不充分条件
:C. 充要条件|D. 既不充分又不必要条件
""", 'A', 'A　充分不必要条件', """
同向相加，得 a + b > 2 + 1 = 3。
四个数都为正，同向相乘，得 ab > 2 × 1 = 2。
反过来，取 a = 6，b = 1/2。
此时 a + b > 3，ab = 3 > 2，但 b < 1。
""", supplement=True)
exercise('考点一 第 01 题', 3, '难', '平方与开方，判断能否取等号', """
设 a ≥ 0，b ≥ 0。
~A = √a + √b，B = √(a + b)
一定成立的是 ?
:A. A ≤ B|B. A ≥ B|C. A < B|D. A > B
""", 'B', 'B　A ≥ B', """
A² = a + b + 2√(ab) ≥ a + b = B²。
A、B 都非负，两边开平方，得 A ≥ B。
a 或 b 为 0 时，A = B。
a、b 都为正时，A > B。
""", supplement=True)
exercise('考点二 考法全练 2', 5, '难', '判断乘数的正负与零', """
已知 a < b < c，a + b + c = 0。
恒成立的是 ?
:A. a² < b² < c²|B. a∣b∣ < c∣b∣
:C. ba < ca|D. ca < cb
""", 'D', 'D　ca < cb', """
若 c ≤ 0，则 a + b + c < 0，与已知矛盾。
所以 c > 0。
由 a < b，得 ca < cb。
取 a = −1，b = 0，c = 1。
此时 A、C 都不成立，B 的两边都等于 0。
""", supplement=True)
exercise('基础题组练 4', 1, '难', '用正因子比较分式，检验反例', """
已知 a、b 为非零实数，且 a < b。
下列不等式中一定成立的是 ?
:A. a² < b²|B. ab² > a²b
:C. 1/(ab²) < 1/(a²b)|D. b/a < a/b
""", 'C', 'C　1/(ab²) < 1/(a²b)', """
a、b 都不为零，所以 a²b² > 0。
将 C 的两边同乘 a²b²，不等号方向不变。
~1/(ab²) < 1/(a²b)　⇔　a < b
这恰好是已知条件。
A　取 a = −2，b = −1，得到 4 > 1。
B　取 a = −1，b = 1，得到 −1 < 1。
D　取 a = 1，b = 2，得到 2 > 1/2。
""", supplement=True, reference=SET1)
exercise('综合题组练 2', 10, '难', '用反例检验减法、乘法和取倒数的条件', """
正确的命题有 ? 个。
~① a > |b| ⇒ a² > b²
~② a > b，c > d ⇒ a − c > b − d
~③ a > b，c > d ⇒ ac > bd
~④ a > b > 0 ⇒ c/a > c/b
""", '1', '1 个，只有①正确。', """
① 由 a > |b| ≥ 0，得 a² > |b|² = b²。
②③ 取 a = 3，b = 1，c = −2，d = −5。
② a − c = 5 < 6 = b − d。
③ ac = −6 < −5 = bd。
④ 取 c = 1，则 1/a < 1/b。
""", supplement=True)
exercise('综合题组练 3', 4, '难', '将交叉相减改成同向相加', '''
已知 x > y，a > b。
下列式子中恒成立的有 ? 个。
~① a − x > b − y
~② a + x > b + y
~③ ax > by
~④ x − b > y − a
~⑤ a/y > b/x
''', '2', '2 个，②④。', '''
②　把 a > b 和 x > y 同向相加即可。
④　由 a > b 得 −b > −a，再与 x > y 同向相加。
其余三项用同一组数检验。
~x = −2，y = −3，a = 3，b = 2
①　a − x = b − y = 5。
③　ax = by = −6。
⑤　a/y = b/x = −1。
这三项都要求严格大于，所以都不能保证成立。
''', reference=SET1)

exercise('综合题组练 4', 4, '难', '同除以一个数时判断符号与方向', """
已知存在实数 a 满足
~ab² > a > ab
求实数 b 的取值范围。
=b ∈ ?
""", '(-inf,-1)', 'b ∈ (−∞, −1)', """
当 a = 0 时，三项相等，不符合严格不等式。
当 a > 0 时，三边同除以 a。
~b² > 1 > b
由 b² > 1 得 b < −1 或 b > 1。
再与 b < 1 取交集，得到 b < −1。
当 a < 0 时，三边同除以 a，两个不等号都要反向。
~b² < 1 < b
此时 −1 < b < 1 与 b > 1 矛盾。
反过来，只要 b < −1，取 a = 1 就满足原式。
""", supplement=True, reference=SET1)

PAGES.append(dict(kind='休息', title='休息', group=1))
learn('方法', '怎样确定取值范围', 'Finding the range', '''
例如 1 < u < 3，2 < v < 4，u、v 可独立取值。
~−4 < −v < −2
~−3 < u − v < 1
>求差时，先把减 v 写成加 (−v)。|求商时，先确认分母不为零，再求倒数的范围。
若还有 u < v，则 u − v 一定小于 0。
>各自的范围不能代替两者之间的限制。|还要核对端点和中间的值能否取到。
''')
exercise('基础题组练 12', 3, '简单', '独立变量的差与商', '''
已知 12 < a < 60，15 < b < 36。
分别求下列表达式的取值范围。
=① a − b ∈ ?|② a/b ∈ ?
''', '(-24,45) (1/3,4)', '''① (−24, 45)
② (1/3, 4)''', '''
①　由 15 < b < 36 得 −36 < −b < −15。
与 a 的范围同向相加。
~12 − 36 < a − b < 60 − 15
~−24 < a − b < 45
②　b 为正，取倒数得 1/36 < 1/b < 1/15。
与 a 的范围同向相乘。
~12/36 < a/b < 60/15
~1/3 < a/b < 4
a、b 可独立取值。让 a 从 12 增至 60，同时让 b 从 36 减至 15，两式都连续增大，两端都取不到。
讲义解析中算得 12 − 36 = −24，答案栏误印为 −21。
''', reference=SET1)

exercise('考点三 · 迁移探究 1', 6, '简单', '有顺序约束的差', """
已知 −1 < x < y < 3。
求 x − y 的取值范围。
=x − y ∈ ?
""", '(-4,0)', 'x − y ∈ (−4, 0)', """
x 在 y 左边，故 x − y < 0。
两点都在 (−1, 3) 内，间距小于 4。
~0 < y − x < 4
~−4 < x − y < 0
任取 0 < d < 4，可取 x = 1 − d/2，y = 1 + d/2。
此时 x − y = −d，区间内的每个值都能取到。
""", supplement=True)
exercise('变式 1（2）', 19, '难', '把所求量写成和与差的组合', """
已知 3 < a + b < 7，−1 < a − b < 5。
分别写出下列各式的取值范围。
=a ?|b ?|3a + b ?
""", '(1,6) (-1,4) (5,19)', """
1 < a < 6
−1 < b < 4
5 < 3a + b < 19
""", """
令 u = a + b，v = a − b，则 3 < u < 7，−1 < v < 5。
相加得 2 < 2a = u + v < 12，故 1 < a < 6。
把 −1 < v < 5 写成 −5 < −v < 1。
再同向相加得 −2 < 2b = u − v < 8，故 −1 < b < 4。
3a + b = 2(a + b) + (a − b) = 2u + v。
所以 2 × 3 − 1 < 3a + b < 2 × 7 + 5。
每组 u、v 都能还原出唯一的 a、b，因此所得范围恰好。
""")
exercise('考点三 · 迁移探究 2', 6, '难', '用和与差表示所求量', """
已知
~−1 < x + y < 4
~2 < x − y < 3
求 3x + 2y 的取值范围。
=3x + 2y ∈ ?
""", '(-3/2,23/2)', '3x + 2y ∈ (−3/2, 23/2)', """
把目标式写成两个已知量的组合。
~3x + 2y = m(x + y) + n(x − y)
比较 x 和 y 的系数。
~m + n = 3，m − n = 2
~m = 5/2，n = 1/2
两个系数都为正，分别乘入两个范围。
~−5/2 < 5(x + y)/2 < 10
~1 < (x − y)/2 < 3/2
同向相加得
~−3/2 < 3x + 2y < 23/2
任取符合条件的和 u 与差 v，都有 x = (u + v)/2，y = (u − v)/2。
因此和与差可以独立取值，整个开区间都能取到。
""", supplement=True)
exercise('综合题组练 1', 3, '难', '两个量相互制约时求和的范围', """
已知
~6 < a < 10
~a/2 ≤ b ≤ 2a
~c = a + b
求 c 的取值范围。
=c ∈ ?
""", '(9,30)', 'c ∈ (9, 30)', """
把限制 b 的三边同加 a。
~3a/2 ≤ c ≤ 3a
由 6 < a < 10 得
~9 < 3a/2 ≤ c ≤ 3a < 30
两个端点都不能取到。
还要验证区间内每个数都能取到。
当 b = a/2 时，c = 3a/2，可取遍 (9, 15)。
当 b = a 时，c = 2a，可取遍 (12, 20)。
当 b = 2a 时，c = 3a，可取遍 (18, 30)。
三个区间首尾交叠，并集正好是 (9, 30)。
""", supplement=True, reference=SET1)
