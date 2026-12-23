"""第 7 章导入课，练习选自第一册第 4、8 讲、配套资料和指定真题。由 build_inequalities.py 生成离线课件。"""
from html import escape
from inequality_inputs import controls
import re
from inequality_sources import ABS, PRECALCULUS, openstax

lesson, printed, pdf_page = 4, 29, 27
label = '导入课'
title, slug = '不等式基本原理', '01-solving-inequalities.html'
description = '从差、商、积和数轴上的距离看不等式是怎样得到的'
script = ('solving.js', 'fraction_comparison.js')
styles = ('parabola.css', 'solving.css', 'fraction_comparison.css')
slides = [dict(id=1, kind='封面', title=title)]
groups, questions = [], []
NOTES = '第1讲　不等关系与不等式'
PPT = NOTES + '（课件）'
SET1 = '第1讲　高效演练分层突破'
SET2 = '第2讲　高效演练分层突破'
FRACTION_BOOK = 'https://www.kut.com.tw/Upload/ProductProbation/File/數學國一上第二單元主題2觀念1範例2.pdf'


def group(name, method):
    if groups:
        slides.append(dict(id=len(slides)+1, kind='休息', title='休息'))
    groups.append((name, len(slides)+1, method))


def inline_math(text):
    text = re.sub(r'\{([^{}|/]+)/([^{}|/]+)\}',
                  r'<span class="ratio"><span>\1</span><span>\2</span></span>', escape(text))
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'\^([−-]?\d+(?:\.\d+)?)', r'<sup>\1</sup>', text)


def paragraphs(content):
    """One line per idea. ~ marks a formula, {a/b} a stacked fraction."""
    html = []
    for line in content.splitlines():
        line = line.strip()
        if not line:
            continue
        body = inline_math(line.removeprefix('~'))
        cls = ' class="expr"' if line.startswith('~') else ''
        html.append(f'<p{cls}>{body}</p>')
    return ''.join(html)


def key(text):
    return '<div class="key">'+paragraphs(text)+'</div>'


def pair(left, right):
    return '<div class="pair">'+key(left)+key(right)+'</div>'


def slider(name, low, high, default):
    return f'''<label class="slider"><i>{name}</i>
        <input type="range" min="{low}" max="{high}" value="{default}">
        <output>{default}</output></label>'''


def explain(name, english, body, notes, art='', ref=None, *, example=None, rule_class=''):
    kind = '例题' if example else '图解' if art else '知识点'
    slides.append(dict(id=len(slides)+1, kind=kind, title=name, example=example, rule_class=rule_class,
                       english=english, body=body, notes=notes, art=art, ref=ref, group=len(groups)))


def task(target, source, page, prompt, solution, proof, *, ref=None, hard=False, field='解集',
         student_steps='', book_lesson=lesson, pdf_index=None, options=(), document=None, exam=False, web=None):
    num = len(questions)+1
    q = dict(id=len(slides)+1, num=num, kind='练习', title=f'第 {num:02} 题', group=len(groups),
             target=target, source=source, prompt=prompt, solution=solution, proof=proof, field=field,
             level='难' if hard else '简单', lesson=book_lesson, supplement=bool(ref),
             printed=page, pdf=pdf_index or (page if ref or page is None else page-2),
             student_steps=student_steps, options=options, interval_keys=field == '解集')
    if ref:
        q['reference'] = ref
    if web:
        q['web'] = web
        q['menu'] = f'{q["title"]} · {web[0]} · {source}'
    elif document:
        q['document'] = document
        q['pdf'] = page
        q['menu'] = f'{q["title"]} · {document[0]} · {source}'
        if exam:
            q['exam'] = f'{document[0]} · {source}'
    elif page is None:
        q['local_source'] = source
        q['menu'] = q['title'] + ' · ' + source
    else:
        q['menu'] = q['title'] + (' · 配套 ' if ref else ' · 教材 ') + f'第 {page} 页 {source}'
    questions.append(q)
    slides.append(q)


def comparison(name, method, condition=''):
    group(name, method)
    left = name.replace('a/b', '{a/b}')
    statement = (condition + '\n' if condition else '') + '~' + left + '　⇔　a > b'
    intro, instruction = method.split('，', 1)
    body = (paragraphs(condition) + '<div class="equivalence"><h1>' + inline_math(left) +
            '</h1><span>⇔</span><span>a &gt; b</span></div>' +
            f'<div class="key"><p>{escape(intro)}，<span>{escape(instruction)}</span></p></div>')
    explain(name, '', body, statement, ref=(PPT, 16), rule_class='comparison-rule')


comparison('a − b > 0', '比较两个数的大小，直接相减，看差是否大于 0。')

task('作差后配方', '基础题组练 1', 1, '''已知
    ~f(x) = 3x² − x + 1
    ~g(x) = 2x² + x − 1
    比较两个函数在同一个实数 x 处的值。''', '>',
    '''~f(x) − g(x)
    ~= 3x² − x + 1 − (2x² + x − 1)
    ~= x² − 2x + 2
    ~= (x − 1)² + 1
    实数的平方非负，所以 (x − 1)² ≥ 0。
    ~f(x) − g(x) ≥ 1
    最小的差仍大于 0，故对所有实数 x 都有 f(x) > g(x)。''',
    ref=SET1, field='f(x)　□　g(x)',
    student_steps='''~f(x) − g(x) = (3x² − x + 1) − (2x² + x − 1)
    ~= x² − 2x + 2
    ~= (x − 1)² + 1
    因为 (x − 1)² ≥ 0，所以这个差至少是 1。''')
task('作差后提公因式', '基础题组练 9', 2, '''已知 a₁ < a₂，b₁ < b₂。
    ~A = a₁b₁ + a₂b₂
    ~B = a₁b₂ + a₂b₁
    比较 A 与 B 的大小。''', '>',
    '''~A − B
    ~= a₁(b₁ − b₂) − a₂(b₁ − b₂)
    ~= (a₁ − a₂)(b₁ − b₂)
    两个因子都为负，乘积为正。
    所以 A > B，不必假设四个数都为正。''', ref=SET1, hard=True, field='A　□　B')

reciprocal_steps = '''比较两个倒数，先用左边减去右边。
    ~{1/a} − {1/b} = {b − a/ab}
    因为 a < b，所以分子 b − a > 0。
    要使差为负，分母 ab 必须为负。
    反过来，若 ab < 0，正数除以负数，差就小于 0。'''
task('两个倒数作差，由差的符号判断分母的正负', '基础题组练 10', 2,
    '''已知 a、b 为非零实数，且 a < b。
    ~{1/a} < {1/b}
    要使上式成立，ab 应满足什么条件？''', '<',
    reciprocal_steps + '''
    所以条件是 ab < 0，即 a、b 异号。
    结合 a < b，得到 a < 0 < b。''',
    ref=SET1, hard=True, field='ab　□　0', student_steps=reciprocal_steps)

comparison('a/b > 1', '比较两个正数的大小，也可以相除，看商是否大于 1。', 'a > 0，b > 0')

power_steps = '''三个数都为正，可以把商与 1 比较。
    a 和 b 同底，相除时指数相减。
    ~{a/b} = 0.3^−1 = {10/3} > 1
    a 和 c 同指数，相除时底数相除。
    ~{a/c} = ({0.3/1.3})^0.3 < 1
    所以 a > b 且 a < c，合起来得 c > a > b。'''
task('用两个商判断三个数的大小', '例题 3（2）', 71, '''已知
    ~a = 0.3^0.3，b = 0.3^1.3，c = 1.3^0.3
    用相除的方法比较 a、b、c 的大小。''', 'A',
    power_steps, student_steps=power_steps,
    field='选项', options=('c > a > b', 'c > b > a', 'b > c > a', 'a > b > c'),
    book_lesson=8, pdf_index=65, hard=True)

negative_steps = '''相除后，分别比较 a 与 b、c 与 d。
    ~{a/d} ÷ {b/c} = {a/b} × {c/d}
    因为 a > b > 0，所以 a/b > 1。
    将 c < d 两边同除以负数 d，得 c/d > 1。
    两个因数都大于 1，所以商大于 1。
    ~{a/d} ÷ {b/c} > 1
    两边同乘负数 b/c，不等号反向。'''
task('作商比较两个负分数', '易错纠偏 1', 2,
    '''已知 a > b > 0，c < d < 0。
    比较下列两个数的大小。''', '<',
    negative_steps + '''
    ~{a/d} < {b/c}
    从 {A/B} > 1 推回 A 和 B 的大小关系时，要看除数 B 的正负。
    ~B > 0 时，A > B。
    ~B < 0 时，A < B。''',
    ref=NOTES, hard=True, field='{a/d}　□　{b/c}', student_steps=negative_steps)

task('相除后用对数法则化简', '考点一 第 3 题', 3, '''已知
    ~a = {ln 3/3}，　b = {ln 2/2}
    比较 a 和 b 的大小。''', '>',
    '''ln 3 和 ln 2 都是正数。
    所以 a > 0，b > 0。
    ~{a/b} = {ln 3/3} × {2/ln 2}
    ~= {2 ln 3/3 ln 2}
    ~= {ln 9/ln 8}
    这里用到 2 ln 3 = ln 9，3 ln 2 = ln 8。
    ln 在正数上递增，故 ln 9 > ln 8 > 0。
    ~{a/b} > 1
    因此 a > b。''', ref=NOTES, hard=True, field='a　□　b')

task('移项通分', '变式 1（2）', 30, '解不等式。\n~{x + 1/2x − 1} ≤ 1', '(-inf,1/2)U[2,inf)',
    '''分母 2x − 1 的正负还不确定，不能直接把它乘到两边并保留原不等号。
    原分母要求 x ≠ 1/2。
    先将右边的 1 移到左边，再通分。
    ~{x + 1/2x − 1} − 1 ≤ 0
    ~{(x + 1) − (2x − 1)/2x − 1} ≤ 0
    ~{2 − x/2x − 1} ≤ 0
    商为负时，分子、分母异号。
    ~2 − x > 0 且 2x − 1 < 0
    ~即 x < 2 且 x < 1/2，取 x < 1/2。
    或者
    ~2 − x < 0 且 2x − 1 > 0
    ~即 x > 2 且 x > 1/2，取 x > 2。
    当 x = 2 时，商为 0。
    ~x < 1/2 或 x ≥ 2''', hard=True)


task('相除比较两个正分数', '考点一 第 2 题', 3, '''已知 a > b > 0，m > 0。
    ~A = {b/a}，　B = {b + m/a + m}''', '<',
    '''A 和 B 都是正数。
    ~{A/B} = {b/a} ÷ {b + m/a + m}
    ~= {b/a} × {a + m/b + m}
    ~= {ab + bm/ab + am}
    因为 a > b，m > 0，所以 bm < am。
    分子小于分母，且分母为正。
    ~{A/B} < 1
    因此 A < B，填 <。''', ref=NOTES, field='A　□　B',
    student_steps='''A、B 都是正数，用 A 除以 B。
    ~{A/B} = {b/a} ÷ {b + m/a + m}
    ~= {b/a} × {a + m/b + m}
    ~= {ab + bm/ab + am}
    因为 a > b，m > 0，所以 bm < am。
    分子比分母小，分母为正，所以商小于 1。''')

fraction_condition = '若 a > b > 0，m > 0，则'
fraction_rule_1 = '~①　{b/a} < {b + m/a + m}'
fraction_rule_2 = '~②　{a/b} > {a + m/b + m}'
fraction_proof = '''由 a > b，m > 0，得 bm < am。
    ~{b/a} ÷ {b + m/a + m} = {ab + bm/ab + am} < 1
    ~所以　{b/a} < {b + m/a + m}'''

explain('分数的性质', 'Adding the same number to numerator and denominator',
    '<div class="fraction-property">' + paragraphs(fraction_condition) +
    '<div class="fraction-comparison">' + key(fraction_rule_1) + key(fraction_rule_2) + '</div>' +
    '<div class="fraction-proof"><strong>证明 ①</strong><div>' + paragraphs(fraction_proof) +
    '</div><strong>证明 ②</strong><p>同理。</p></div></div>',
    f'''{fraction_condition}
    {fraction_rule_1}
    {fraction_rule_2}
    证明 ①
    {fraction_proof}
    证明 ②
    ① 中的两个分数都大于 0。
    两边取倒数，不等号反向，就得到②。''', ref=(PPT, 6))


def fraction_shift(number, numerator, denominator, notes):
    values = {'a': 9, 'b': 5}
    n, d = values[numerator], values[denominator]
    control = 'fraction-m' if number == '①' else 'fraction-m-2'
    original = inline_math(f'{{{numerator}/{denominator}}}')
    shifted = inline_math(f'{{{numerator} + m/{denominator} + m}}')
    sign = '&lt;' if n < d else '&gt;'
    takeaway = ('m 越大，分数越接近 1，', 'm 越小，分数越远离 1。')
    body = f'''<div class="fraction-shift" data-numerator="{n}" data-denominator="{d}">
      <div class="shift-rows" aria-live="polite" aria-atomic="true">
        <div class="shift-row">
          <span class="shift-given">a &gt; b &gt; 0，<span class="shift-condition">m &gt; 0</span></span>
          <div class="shift-math">
            {original}<span class="relation">{sign}</span>{shifted}
          </div>
        </div>
        <div class="shift-row">
          <span class="shift-given">a = 9，b = 5</span>
          <div class="shift-math">
            {inline_math(f'{{{n}/{d}}}')}<span class="relation">{sign}</span>
            <span class="ratio substitution"><span>{n} + 2</span><span>{d} + 2</span></span>
            <span>=</span><span class="ratio result"><span>{n + 2}</span><span>{d + 2}</span></span>
          </div>
        </div>
      </div>
      <div class="shift-control">
        <label for="{control}">m = <output for="{control}">2</output></label>
        <div><input type="range" id="{control}" min="-4" max="10" step="1" value="2" aria-label="m">
          <div class="shift-ticks" aria-hidden="true"><span>−4</span><span>0</span><span>10</span></div>
        </div>
      </div>
    </div>'''
    body += '<div class="key shift-note">' + ''.join(f'<span>{part}</span>' for part in takeaway) + '</div>'
    explain(f'{number}　m 为负数时会怎样？', 'Adding a negative number', body,
            notes + '\n' + ''.join(takeaway), ref=(PPT, 6))


fraction_shift('①', 'b', 'a',
    '''取 a = 9，b = 5。把 m 从 2 拖到 0，再拖到 −2。
    ~m = 2　　{5/9} < {7/11}
    ~m = 0　　{5/9} = {5/9}
    ~m = −2　 {5/9} > {3/7}
    滑块最小值是 −4，分子最小是 1，分母最小是 5，两个分数始终为正。
    ~{b/a} ÷ {b + m/a + m} = {ab + bm/ab + am}
    m < 0 时，bm > am，商大于 1。
    ~{b/a} > {b + m/a + m}''')

fraction_shift('②', 'a', 'b',
    '''取 a = 9，b = 5。把 m 从 2 拖到 0，再拖到 −2。
    ~m = 2　　{9/5} > {11/7}
    ~m = 0　　{9/5} = {9/5}
    ~m = −2　 {9/5} < {7/3}
    滑块最小值是 −4，分子最小是 5，分母最小是 1，两个分数始终为正。
    ~{a/b} ÷ {a + m/b + m} = {ab + am/ab + bm}
    m < 0 时，am < bm，商小于 1。
    ~{a/b} < {a + m/b + m}''')

fraction_steps = '''从左往右，分子和分母每次都加 1。
    三个分数都小于 1，同加 1 后更接近 1，所以分数越来越大。'''
task('比较三个小于 1 的分数', '《分数的大小》例（1）', 69, '比较下列分数的大小。', '<',
    fraction_steps, field='{36/37}□{37/38}□{38/39}', ref=FRACTION_BOOK, pdf_index=2,
    student_steps=fraction_steps)

task('比较三个大于 1 的分数', '《分数的大小》例（2）', 69, '比较下列分数的大小。', '>',
    '''从右往左，分子和分母每次都减 100。
    每次减完，分子都比分母大 13，分母仍为正。
    分母越小，13 除以分母的商越大，所以从右往左分数越来越大。
    ~{111/98} > {211/198} > {311/298}''',
    field='{111/98}□{211/198}□{311/298}', ref=FRACTION_BOOK, pdf_index=2)


group('ab > 0，a/b ≥ 0', '两个因数同号，积就大于 0。分子和分母同号，商就大于 0。')
product_cases = '''~①　a > 0　且　b > 0
    ~②　a < 0　且　b < 0'''
square_case = '''**特例**
    当 b = a 且 a ≠ 0 时，两个因数同号，积为正。
    ~a² ≥ 0　（a = 0 时取等号）'''
explain('ab > 0', '',
    '<div class="key"><h1>ab &gt; 0</h1> 只有两种可能' + paragraphs(product_cases) + '</div>' +
    key(square_case),
    'ab > 0 只有两种可能\n' + product_cases + '\n' + square_case,
    rule_class='product-rule')


factor_steps = '''~x² − 5x + 6 = (x − 2)(x − 3) > 0
    则有两种情况
    **1）都大于 0**
    ~x − 2 > 0 且 x − 3 > 0
    ~即 x > 2 且 x > 3，得到 (3, +∞)。
    **2）都小于 0**
    ~x − 2 < 0 且 x − 3 < 0
    ~即 x < 2 且 x < 3，得到 (−∞, 2)。
    两种情况取并集。等于 2 或 3 时积为 0，都要排除。'''
task('两个因式同号', '本课指定练习', None, '解不等式。\n~x² − 5x + 6 > 0',
    '(−∞, 2) ∪ (3, +∞)', factor_steps, student_steps=factor_steps)

task('两个因式同时为正', '例题 1（1）', 30, '解不等式。\n~−x² + 2x + 3 > 0',
    '(-1,3)',
    '''~−x² + 2x + 3 = (3 − x)(x + 1)
    两个因式都大于 0 时
    ~3 − x > 0 且 x + 1 > 0
    ~即 x < 3 且 x > −1，得到 −1 < x < 3。
    两个因式都小于 0 时，要求 x > 3 且 x < −1，不能同时成立。
    ~解集为 (−1, 3)。''')

positive_square_steps = '''~x² + 2x + 1 = (x + 1)²
    平方不小于 0，只有 x + 1 = 0 时才等于 0。
    题目要求大于 0，所以只需排除 x = −1。'''
task('平方大于零', '课后巩固 1（1）', 35, '解不等式。\n~x² + 2x + 1 > 0',
    '(−∞, −1) ∪ (−1, +∞)', positive_square_steps, student_steps=positive_square_steps)


square_steps = '''因为 x > −1，所以分母 x + 1 > 0。
    分子 x² ≥ 0，所以整个分式不小于 0。
    当 x = 0 时，分子为 0，分母为 1，恰好取到 0。'''
task('用平方非负求最小值', '基础题组练 7', 2,
    '''求下列函数的最小值。
    ~y = {x²/x + 1}　（x > −1）''', '0', square_steps,
    ref='第3讲　高效演练分层突破', field='最小值', student_steps=square_steps)


quotient_signs = '''~①　a ≥ 0　且　b > 0
    ~②　a ≤ 0　且　b < 0'''
zero_note = '分子 a 可以为 0，分母 b 不能为 0。'
explain('a/b ≥ 0', '',
    '<div class="key"><h1>' + inline_math('{a/b} ≥ 0') + '</h1> 只有两种可能' +
    paragraphs(quotient_signs) + '</div>' + key(zero_note),
    '~{a/b} ≥ 0 只有两种可能\n' + quotient_signs + '\n' + zero_note,
    ref=('第2讲　一元二次不等式及其解法', 1), rule_class='product-rule')


quotient_cases = '''~同正　x + 2 > 0 且 x − 1 > 0，得 x > 1。
    ~同负　x + 2 < 0 且 x − 1 < 0，得 x < −2。'''
task('分子与分母同号', '本课分式例题', None, '解不等式。\n~{x + 2/x − 1} > 0',
    '(−∞, −2) ∪ (1, +∞)',
    f'''商为正，分子与分母必须同号。
    {quotient_cases}
    x = −2 时商为 0，x = 1 时分式无意义。
    ~所以 x < −2 或 x > 1。''',
    student_steps='''商为正，分子和分母必须同号。
    ~同正　x + 2 > 0 且 x − 1 > 0
    ~即 x > −2 且 x > 1，取 x > 1。
    ~同负　x + 2 < 0 且 x − 1 < 0
    ~即 x < −2 且 x < 1，取 x < −2。
    x = −2 时商为 0，x = 1 时分母为 0，两点都不取。''')

task('分子与分母的零点', '例题 1（2）', 30, '解不等式。\n~{x − 3/1 − x} ≥ 0', '(1,3]',
    '''①　分母为正，分子非负。
    ~1 − x > 0 且 x − 3 ≥ 0
    x < 1 与 x ≥ 3 不能同时成立。
    ②　分母为负，分子非正。
    ~1 − x < 0 且 x − 3 ≤ 0
    ~即 x > 1 且 x ≤ 3。
    x = 1 时分母为 0，不能取。
    x = 3 时分子为 0，可以取。
    ~解集为 (1, 3]。''')


task('移项后判断商的符号', '基础题组练 2', 1,
    '解不等式。\n~{2/x + 1} < 1', '(−∞, −1) ∪ (1, +∞)',
    '''分母 x + 1 的符号不确定，先移项通分。
    ~{2/x + 1} − 1 = {1 − x/x + 1} < 0
    分子与分母必须异号。
    ~①　1 − x > 0 且 x + 1 < 0，得 x < −1。
    ~②　1 − x < 0 且 x + 1 > 0，得 x > 1。
    x = −1 时分母为零，x = 1 时原式两边相等。
    两个端点都要排除。''', ref=SET2)

task('分母有两个零点时分段判号', '练习 4（2）', None,
    '解不等式。\n~{4x − 4/x² − 4} ≥ 0', '(−2, 1] ∪ (2, +∞)',
    '''先分解分母，找出不能取的点。
    ~x² − 4 = (x + 2)(x − 2)，x ≠ ±2。
    ①　当 x < −2 或 x > 2 时，分母为正。
    此时要求 4x − 4 ≥ 0，即 x ≥ 1。
    取交集得 x > 2。
    ②　当 −2 < x < 2 时，分母为负。
    此时要求 4x − 4 ≤ 0，即 x ≤ 1。
    取交集得 −2 < x ≤ 1。
    合并两段。只有分子的零点 1 可以取到。''', web=PRECALCULUS, hard=True)


group('绝对值', '|a| 是 a 到 0 的距离，|a − b| 是 a 到 b 的距离。')
absolute_nonnegative = '~|a| ≥ 0　（a = 0 时取等号）'
absolute_rule = '~**|a| ≥ b　⇔　a ≥ b 或 a ≤ −b**'
explain('绝对值的基本性质', 'Absolute value',
    '<div class="absolute-basics"><div class="key">' +
    '''<math display="block" aria-label="a 大于等于零时，绝对值为 a。a 小于零时，绝对值为负 a。">
      <mrow><mo stretchy="false">|</mo><mi>a</mi><mo stretchy="false">|</mo></mrow>
      <mo>=</mo><mo stretchy="true">{</mo>
      <mtable>
        <mtr><mtd><mi>a</mi></mtd><mtd><mi>a</mi><mo>≥</mo><mn>0</mn></mtd></mtr>
        <mtr><mtd><mo>−</mo><mi>a</mi></mtd><mtd><mi>a</mi><mo>&lt;</mo><mn>0</mn></mtd></mtr>
      </mtable>
    </math>''' + paragraphs(absolute_nonnegative) + '</div>' +
    key(absolute_rule) + key('~**|a| ≤ b　⇔　−b ≤ a ≤ b**') + '</div>',
    f'''a ≥ 0 时，|a| = a。a < 0 时，|a| = −a。
    {absolute_nonnegative}
    由分段定义，|a| ≥ b 等价于 a 和 −a 中至少有一个不小于 b。
    把 −a ≥ b 写成 a ≤ −b，得到
    {absolute_rule}
    反过来看，|a| ≤ b 要求 a 和 −a 都不超过 b。
    ~|a| ≤ b　⇔　−b ≤ a ≤ b
    这两条等价关系对任意实数 a、b 都成立。
    当 b < 0 时，|a| ≥ b 一定成立，|a| ≤ b 无解。''')

absolute_steps = '''~|a| ≥ b　⇔　a ≥ b 或 a ≤ −b
    这里 a = 2x − 1，b = x。
    ~①　2x − 1 ≥ x　⇒　x ≥ 1
    ~②　2x − 1 ≤ −x　⇒　3x ≤ 1　⇒　x ≤ 1/3
    两种情况满足一种即可，取并集。
    x < 0 时右边为负，必定满足原式，已包含在②中。'''
task('绝对值与并集', '变式 1（4）', 30, '解不等式。\n~|2x − 1| ≥ x',
    '(−∞, 1/3] ∪ [1, +∞)', absolute_steps, student_steps=absolute_steps)
task('绝对值与交集', '课后巩固 1（2）', 35, '解不等式。\n~|x − 1| ≤ 2x + 3', '[-2/3,inf)',
    '''~|a| ≤ b　⇔　−b ≤ a ≤ b
    取 a = x − 1，b = 2x + 3，得到
    ~−(2x + 3) ≤ x − 1 ≤ 2x + 3
    左右两个不等式要同时成立。
    ~①　−(2x + 3) ≤ x − 1
    ~3x ≥ −2　⇒　x ≥ −2/3
    ~②　x − 1 ≤ 2x + 3
    ~x ≥ −4
    取两个范围的交集，得 x ≥ −2/3。
    此时 2x + 3 ≥ 5/3 > 0。
    端点处两边同为 5/3。''')
task('绝对值与原式', '基础题组练 6', 2, '解不等式。\n~|x(x − 2)| > x(x − 2)', '(0,2)',
    '''记 u = x(x − 2)。
    u ≥ 0 时，|u| = u，不满足严格大于。
    u < 0 时，|u| = −u > u。
    ~x(x − 2) < 0
    两个因式异号，且 x > x − 2。
    所以 x > 0 且 x − 2 < 0。
    ~0 < x < 2''', ref=SET2, hard=True)


explain('绝对值表示距离', 'Distance on a number line',
    key('''数轴上固定一点 a，x 到 a 的距离就是
    ~|x − a| ≥ 0'''),
    '''数轴上固定一点 a，x 到 a 的距离是 |x − a|。
    ~|x − a| ≥ 0
    固定 a = 6，拖动 x，观察线段长度和 |x − a| 的值如何一起变化。
    x 与 a 重合时，距离为 0。''',
    '''<figure class="distance-plot fixed-distance">
      <svg data-plot="distance" viewBox="0 0 500 152" role="img"></svg>
      <input type="range" id="distance-x" min="-6" max="18" value="2" step="1" aria-label="移动点 x">
      <figcaption class="expr">|x − a| = <output for="distance-x">4</output></figcaption>
    </figure>''')

explain('到两点的距离和', 'Sum of distances',
    '''<div class="key distance-sum">
      <p>数轴上固定两点 a 和 b。</p>
      <p>x 到这两点的距离之和为</p>
      <p class="expr"><span>|x − a|</span> + <span>|x − b|</span> ≥ |a − b|</p>
      <p>x 在两点之间或端点上时取等号。</p>
    </div>''',
    '''数轴上固定两点 a 和 b。x 到这两点的距离分别为 |x − a| 和 |x − b|。
    ~|x − a| + |x − b| ≥ |a − b|
    两点之间，线段最短。x 在线段 ab 上时取等号，包括两个端点。
    图中 a = 0，b = 6。将 x 从两点之间拖到线段外，比较三条线段的长度。
    这也是三角不等式。取 u = x − a，v = b − x，得到
    ~|u| + |v| ≥ |u + v|''',
    '''<figure class="distance-plot two-distances">
      <svg data-plot="sum" viewBox="0 0 500 314" role="img"></svg>
      <input type="range" min="-4" max="10" value="8" step="1" aria-label="移动点 x">
      <figcaption class="expr" aria-live="polite"></figcaption>
    </figure>''')


distance_steps = '''点 x 到 6 的距离是 |x − 6|。
    ~|x − 6| ≤ 4
    从 6 向左、向右各数 4 个单位，得到两个端点。
    ~6 − 4 = 2，　6 + 4 = 10
    “不超过”包括等于 4，所以两个端点都取。'''
task('到一个定点的距离', '检查站 2', 15,
    '''数轴上，点 x 到 6 的距离不超过 4。
    求 x 的取值范围。''', '[2, 10]', distance_steps, student_steps=distance_steps,
    document=('《微积分精华版》1.2', 'https://mail.knu.edu.tw/syokou/Calculus/CH1.2.pdf'))

distance_sum_steps = '''|x − 3| 和 |x + 1| 分别是 x 到 3 和 −1 的距离。
    ~|x − 3| + |x + 1| ≥ |3 − (−1)| = 4
    x 在 [−1, 3] 内时，距离和等于 4。
    在区间外，往返多走了一段路，距离和大于 4。
    所以所有实数都满足这个不等式。'''
task('到两个定点的距离和', '2021.04.11 第 8 题', 2,
    '''已知
    ~|x − 3| + |x + 1| ≥ 4
    求 x 的取值范围。''', '(−∞, +∞)', distance_sum_steps, student_steps=distance_sum_steps,
    document=('深国交真题 · A1', '../../reference/深国交A1入学数学/真题/21年4年11日深国交A1入学数学真题.pdf'),
    exam=True)


explain('绝对值与不等号', 'Strict inequalities',
    key('''~|u| < t　⇔　−t < u < t
    两个条件要同时满足。
    当 t ≤ 0 时，无解。''') +
    key('''~|u| > t　⇔　u < −t 或 u > t
    满足任意一个条件即可。
    当 t < 0 时，所有实数都满足。'''),
    '''|u| 是 u 和 −u 中较大的数。
    要使较大的数小于 t，两个数都必须小于 t。
    要使较大的数大于 t，只需一个数大于 t。
    t = 0 时，|u| > 0 恰好排除 u = 0。''')

task('绝对值的上界为负', '练习 30', None, '解不等式。\n~|3x − 7| + 3 < 1', '∅',
     '''两边减 3，得 |3x − 7| < −2。
     绝对值至少为 0，不可能小于 −2，所以无解。''', web=openstax('2.8'))
task('绝对值的下界为负', '练习 40', None, '解不等式。\n~|x − 5| > −2', '(−∞, +∞)',
     '''对每个实数 x，都有 |x − 5| ≥ 0 > −2。
     即使 x = 5，左边达到最小值 0，原式仍成立。''', web=openstax('2.8'))
task('严格不等式取并集', '练习 42', None, '解不等式。\n~|2x − 1| > 5', '(−∞, −2) ∪ (3, +∞)',
     '''2x − 1 到 0 的距离超过 5。
     ~①　2x − 1 < −5，得 x < −2。
     ~②　2x − 1 > 5，得 x > 3。
     取两支的并集。两个端点都使左边等于 5，均不取。''', web=openstax('2.8'))
task('比较到两个定点的距离', '例 2', None, '解不等式。\n~|x + 1| > |x − 2|', '(1/2, +∞)',
     '''左边是 x 到 −1 的距离，右边是 x 到 2 的距离。
     两点的中点为 (−1 + 2)/2 = 1/2。
     在中点右侧，x 到 −1 更远。中点处两段距离相等，应排除。
     也可以将两边同时平方，因为两边都非负。
     ~(x + 1)² − (x − 2)² > 0
     ~3(2x − 1) > 0
     ~x > 1/2''', web=ABS, hard=True)
task('距离和超过两点间距', '例 3', None, '解不等式。\n~|x − 1| + |x + 2| > 5', '(−∞, −3) ∪ (2, +∞)',
     '''两定点是 −2 和 1，相距 3。
     在 [−2, 1] 内，距离和恰为 3，不满足要求。
     在区间外，每离开最近的端点 d 个单位，两段距离各增加 d。
     ~3 + 2d > 5　⇔　d > 1
     左侧要求 x < −2 − 1，右侧要求 x > 1 + 1。
     所以 x < −3 或 x > 2，两个端点都不取。
     分段核对
     ~x < −2 时，左边为 1 − x − x − 2 = −2x − 1。
     ~−2x − 1 > 5　⇔　x < −3
     ~x > 1 时，左边为 x − 1 + x + 2 = 2x + 1。
     ~2x + 1 > 5　⇔　x > 2''', web=ABS, hard=True)


def task_html(q, teacher=False):
    compare = '□' in q['field']
    answer = q['solution']
    options = q.get('options')
    def blank(index=1):
        if teacher:
            return '<span class="paperblank"></span>'
        return (f'<label class="slot"><input aria-label="第 {q["num"]} 题第 {index} 空" data-answer="{escape(answer)}" '
                'autocomplete="off" spellcheck="false" maxlength="120"><b></b></label>')
    if compare:
        field = ''.join((blank(i) if i else '') + f'<span>{inline_math(part.strip() if "{" in part else part)}</span>'
                        for i, part in enumerate(q['field'].split('□')))
    else:
        field = q['field']+'　'+blank()
    body = paragraphs(q['prompt'])
    if options:
        body += '<div class="order-options">'
        for letter, option in zip('ABCD', options):
            text = f'{letter}　{escape(option)}'
            body += (f'<span>{text}</span>' if teacher else
                     f'<button type="button" data-order="{letter}" aria-pressed="false">{text}</button>')
        body += '</div>'
    interval = q.get('interval_keys')
    body += f'<div class="field">{field}</div>'
    if teacher:
        return body
    hint = '点击选项或填写字母。' if options else ''
    symbols = '<>=' if compare else ('∞∪∅' if interval else '')
    reveal = ''
    if q.get('student_steps'):
        result = q['field'].replace('□', answer) if compare else answer
        label = '解集' if interval else '答案'
        reveal = (f'<details class="worked-answer"><summary>查看答案</summary>'
                  f'<div class="key">{paragraphs(q["student_steps"])}'
                  f'<strong>{label}　{inline_math(result)}</strong></div></details>')
    return f'''<form class="{'compare' if compare or options else ''}">{body}
        {controls([answer], hint, symbols=symbols)}</form>{reveal}'''


def render(p):
    page = p['id']
    num = p.get('num', '')
    if page == 1:
        topics = [(name, n) for name,n,_ in groups]
        nav = ''.join(f'<a href="#p{n}"><small>{i:02}</small>{name}</a>'
                      for i, (name,n) in enumerate(topics,1))
        return f'''<section id="p1" class="front" hidden><div><div class="type">01　/　导入课 · 不等式从哪里来</div>
        <h1>{title}<small lang="en">How inequalities arise</small></h1>
        <nav>{nav}</nav></div>
        <figure><svg viewBox="0 0 500 278" role="img" aria-label="a 在 b 的右边，a − b 大于 0">
          <g fill="none" stroke="#657e76" stroke-width="2">
            <path d="M20 172H478l-10 -6m10 6 -10 6"/>
            <path d="M128 165V97H372V165" stroke="#b34b21" stroke-dasharray="6 5"/>
            <path d="M128 172H372" stroke="#006950" stroke-width="7"/>
          </g>
          <g fill="#006950"><circle cx="128" cy="172" r="8"/><circle cx="372" cy="172" r="8"/></g>
          <g text-anchor="middle" fill="#163933">
            <text x="250" y="45" style="font-size:34px">a &gt; b</text>
            <text x="250" y="87" fill="#b34b21">a − b</text>
            <text x="128" y="212">b</text><text x="372" y="212">a</text>
          </g></svg></figure></section>'''
    if p.get('rule_class'):
        return f'''<section id="p{page}" class="{p['rule_class']}" hidden>
        <div><div class="type">知识点　/　{p['group']:02}</div>{p['body']}</div></section>'''
    style = 'practice' if num else 'paired' if p['art'] else 'board'
    tag = p.get('exam', '练习') if num else p['kind']+'　/　'+groups[p['group']-1][0]
    body = task_html(p) if num else p['body']
    return f'''<section id="p{page}" data-num="{num}" class="{style}" hidden>
        <div><div class="type">{tag}</div><h1>{p['title']}<small lang="en">{p.get('english','')}</small></h1>
        {body}</div>{p.get('art','')}</section>'''


def teacher(book, link):
    nav = ''.join(f'<a href="#g{i}">{g[0]}</a>' for i,g in enumerate(groups,1))
    html = [f'''<article id="teacher" hidden><a href="{slug}">← 学生课件</a>
        <h1>{title} · 参考答案</h1><nav>{nav}</nav>
        <p><a href="{book}#page={pdf_page}" target="_blank" rel="noopener">第一册 · 第 4 讲 · 第 29 页 · 知识点一 ↗</a></p>''']
    for i,(name,_,method) in enumerate(groups,1):
        html.append(f'<h2 id="g{i}">{name}</h2>'+key(method))
        for p in slides:
            if p.get('group') != i:
                continue
            n = p['id']
            anchor = f'n{n}'
            if 'num' in p:
                anchor = 'q'+str(p['num'])
                answer = p['solution'].replace('-','−').replace('U',' ∪ ').replace('−inf','−∞').replace('inf','+∞')
                if '□' in p['field']:
                    answer = p['field'].replace('□',answer)
                content = (task_html(p, True)+'<h3>答案</h3>'+key('~'+answer)+
                           '<h3>解析</h3>'+paragraphs(p['proof'])+link(p))
            else:
                content = paragraphs(p['notes'])
                if p['ref']:
                    file, page = p['ref']
                    content += link(dict(reference=file, pdf=page, source='讲解依据'))
            html.append(f'''<div class="solution" id="{anchor}"><h2>{p["title"]} <small>课件第 {n} 页</small></h2>
                {content}<a href="{slug}#p{n}">返回本页</a><a href="#teacher">回到目录 ↑</a></div>''')
    return ''.join(html)+'</article>'
