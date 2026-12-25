"""A1 教材与补充练习。每个小节的练习按课堂顺序排列。"""
from html import escape
from inequality_inputs import controls
from parabola import formula as math


def question(page, source, level, target, prompt, answer, steps, *, key='', ask='', choices=(),
             suffix='', alternative=None, alternative_title='另一种证明', lesson=4, pdf=None,
             teacher_only=False, notice="", worked=False):
    return dict(lesson=lesson, printed=page, pdf=pdf or (page-2 if page is not None else None), source=source, supplement=False,
                level=level, target=target, prompt=prompt, answer=answer, steps=steps,
                teacher_only=teacher_only, notice=notice, worked=worked,
                key=key, ask=ask, choices=choices, suffix=suffix, alternative=alternative, alternative_title=alternative_title)


def supplement(page, *args, reference='第3讲　高效演练分层突破', **kwargs):
    q = question(page, *args, **kwargs)
    q.update(reference=reference, supplement=True, pdf=page)
    return q


def transition(target, prompt, answer, steps, **kwargs):
    return dict(question(None, '原创过渡题', '简单', target, prompt, answer, steps, **kwargs),
                local_source='本节原创 · 过渡练习')


def lines(items):
    return ''.join(f'<p>{item}</p>' for item in items)


def answer_blank(key, label, teacher):
    if teacher:
        return '<span class="paperblank"></span>'
    return (f'<label class="slot"><input class="short" data-key="{escape(key)}" '
            f'aria-label="{escape(label)}" autocomplete="off" maxlength="64" spellcheck="false">'
            '<b aria-live="polite"></b></label>')


def exercise_body(q, teacher=False):
    body = lines(q['prompt'])
    if q.get('parts'):
        body += '<div class="mental">'
        for i, (expr, condition, ask, key) in enumerate(q['parts'], 1):
            blank = answer_blank(key, f'第 {i} 小题，{ask}', teacher)
            given = f'<span class="given">{math(condition)}</span>' if condition else ''
            body += (f'<div class="extreme-row"><span class="part-no">（{i}）</span>'
                     f'<span class="expression">{math(expr)}{given}</span>'
                     f'<span class="request">{ask}</span>{blank}</div>')
        body += '</div>'
        if not teacher:
            return '<form>'+body+controls([part[-1] for part in q['parts']])+'</form>'
    elif q['key']:
        if q['choices']:
            body += '<div class="options">'
            for letter, option in zip('ABCD', q['choices']):
                text = f'{letter}.　{math(option)}'
                body += (f'<span>{text}</span>' if teacher else
                         f'<button type="button" value="{letter}" aria-pressed="false">{text}</button>')
            body += '</div>'
        blank = answer_blank(q['key'], q['ask'], teacher)
        body += f'<p>{q["ask"]}　{blank}{q["suffix"]}</p>'
        if not teacher:
            attributes = ''.join(f' data-{outcome}-feedback="{escape(q[outcome + "_feedback"])}"'
                                 for outcome in ('wrong', 'right') if outcome + '_feedback' in q)
            body = f'<form{attributes}>'+body+controls([q['key']])+'</form>'
            if not q['worked']:
                return body
    if teacher:
        solution = f'<h3>答案</h3><p>{q["answer"]}</p><h3>解析</h3>'+lines(q['steps'])
        if q.get('alternative'):
            heading = q['alternative_title']
            solution += f'<h3>{heading}</h3>'+lines(q['alternative'])
        return body+solution
    if not q['key'] and not q['notice'] and q.get('proof', True):
        body += '<small>请在纸上写出证明。</small>'
    if q['teacher_only']:
        return body
    solution = lines(q['steps']) + f'<p class="result"><strong>答案　{q["answer"]}</strong></p>'
    return body+'<details><summary>查看答案</summary>'+solution+'</details>'


cubes = [f'<msup><mi>{v}</mi><mn>3</mn></msup>' for v in 'abc']
cube_sum = '<mo>+</mo>'.join(cubes)
abc = '<mi>a</mi><mi>b</mi><mi>c</mi>'
cube_bound = f'<math>{cube_sum}<mo>≥</mo><mn>3</mn>{abc}</math>'
three_term_bound = ('<math><mi>x</mi><mo>+</mo><mi>y</mi><mo>+</mo><mi>z</mi><mo>≥</mo><mn>3</mn>'
                    '<mroot><mrow><mi>x</mi><mi>y</mi><mi>z</mi></mrow><mn>3</mn></mroot></math>')
cube_proof = (f'<math>{cube_sum}<mo>≥</mo><mn>3</mn>'
              f'<mroot><mrow>{"".join(cubes)}</mrow><mn>3</mn></mroot>'
              f'<mo>=</mo><mn>3</mn>{abc}</math>')
cube_terms = '<math>' + '<mo>,</mo>'.join(
    f'<mi>{x}</mi><mo>=</mo>{v}' for x, v in zip('xyz', cubes)) + '</math>'

successive_power_bound = (
    '<math><msup><mrow><mo>(</mo><mn>1</mn><mo>+</mo><mfrac><mn>1</mn><mi>n</mi></mfrac><mo>)</mo></mrow>'
    '<mi>n</mi></msup><mo>&lt;</mo><msup><mrow><mo>(</mo><mn>1</mn><mo>+</mo>'
    '<mfrac><mn>1</mn><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac><mo>)</mo></mrow>'
    '<mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></msup></math>'
)


triangle_sum = '{a/b+c-a}+{b/a+c-b}+{c/a+b-c}'
triangle_substitution = (
    '<math><mo stretchy="true">{</mo><mtable columnalign="left">'
    + ''.join('<mtr><mtd>' + math(expr).removeprefix('<math>').removesuffix('</math>') + '</mtd></mtr>'
              for expr in ('x=b+c-a', 'y=a+c-b', 'z=a+b-c'))
    + '</mtable></math>')


practice = [
    [
        dict(question(None, '利用基本不等式求最值（2）', '简单', '已知和，直接求积的最大值',
                      ['已知 x、y 都是正数，且 '+math('x+y=40')+'。'],
                      '最大值为 400。', [
                          '题目给出了两个正数 x、y 的和，要求它们的积的最大值。',
                          '积不超过这两个数的算术平均数的平方。',
                          math('xy≤({x+y/2})²=({40/2})²=400'),
                          '当 x = y 时取等号。取 x = y = 20，和是 40，积正好是 400。'],
                      key='400', ask='xy 的最大值为'),
             web=('人教 A 版同步讲义 §2.2', 'https://zy.21cnjy.com/27149281')),
        dict(question(None, '第 61 页练习 1', '简单', '已知积，直接求和的最小值',
                      ['已知 m > 0，n > 0，且 '+math('mn=81')+'。'],
                      '最小值为 18。', [
                          '两个正数 m、n 的积固定，所以用基本不等式给它们的和求下界。',
                          math('m+n≥2√{mn}=2√{81}=18'),
                          '当 m = n 时取等号。取 m = n = 9，积是 81，和正好是 18。'],
                      key='18', ask='m + n 的最小值为'),
             web=('苏教版必修第一册 · 讲义转载', 'https://zy.21cnjy.com/26392373')),
        dict(question(None, '习题 2.2 第 2 题 · 对应小题（2）（1）', '简单', '定和求积的最大值，定积求和的最小值',
                      [], '（1）81<br>（2）12<br>（3）36<br>（4）14', [
                          '和固定时，由 '+math('(x-y)²≥0')+' 得 '+math('4xy≤(x+y)²')+'。',
                          '两个正数的积固定时，由基本不等式得 '+math('x+y≥2√{xy}')+'。',
                          '（1）和为 18，'+math('xy≤(18÷2)²=81')+'。取 x = y = 9。',
                          '（2）积为 36，'+math('x+y≥2√{36}=12')+'。取 x = y = 6。',
                          '（3）和为 12，'+math('xy≤(12÷2)²=36')+'。取 x = y = 6。',
                          '（4）积为 49，'+math('x+y≥2√{49}=14')+'。取 x = y = 7。']),
             parts=(('x+y=18', '', 'xy 的最大值为', '81'),
                    ('xy=36', 'x,y>0', 'x + y 的最小值为', '12'),
                    ('x+y=12', '', 'xy 的最大值为', '36'),
                    ('xy=49', 'x,y>0', 'x + y 的最小值为', '14')),
             web=('（1）（2）人教 A 版必修第一册',
                  'https://gaokaowiki.com/math/数学教材/必修第一册/第2章/22-基本不等式/'),
             related_web=(('（3）（4）人教 B 版必修第一册 · 第 80 页练习 A 第 3 题（2）（1）',
                           'https://gaokaodb.com/jiaocai/pdf/人教B版/普通高中教科书·数学（B版）必修%20第一册.pdf#page=87'),)),
        question(32, '例题 3（1）', '简单', '固定 4a 与 b 的和',
                 ['已知 a > 0，b > 0，且 4a + b = 1。'],
                 '最大值为 1/16。', [
                     '由 4a + b = 1，知道 4a 和 b 这两个正数的和固定。',
                     '它们的积是 4ab，恰好是所求的 ab 的 4 倍。',
                     '和一定时，两个正数的积不超过它们的平均数的平方。',
                     math('4a×b≤({4a+b/2})²=({1/2})²={1/4}'),
                     '两边除以 4，得 '+math('ab≤{1/16}')+'。',
                     '两个数相等时取等号，即 4a = b。',
                     '又因为 4a + b = 1，所以 4a = b = 1/2。',
                     '取 a = 1/8，b = 1/2，恰好有 ab = 1/16。'],
                 key='1/16', ask='ab 的最大值为', worked=True),
        supplement(2, '基础题组练 8（第 1 空）', '简单', '认出 a 和 2b 的和固定',
                   ['已知 a > 0，b > 0，且 '+math('a+2b-4=0')+'。'],
                   '最大值为 2。', [
                       '由 a + 2b = 4，看到和固定的两个正数是 a 和 2b。',
                       math('a⋅(2b)≤({a+2b/2})²=({4/2})²=4'),
                       '左边是 2ab，所以 ab ≤ 2。',
                       '当 a = 2b 时取等号。由 a + 2b = 4，得 a = 2、b = 1，确实能取到。'],
                   key='2', ask='ab 的最大值为'),
        dict(question(None, '第 5 题', '简单', '判断两项的正负，利用定积求和的最值',
                      [], '（1）2<br>（2）12<br>（3）−12<br>（4）8<br>（5）4', [
                          '先看两项的正负。两个正数的积固定时，两数相等，和最小。',
                          '（1）'+math('x⋅{1/x}=1')+'，最小值为 2。取 x = 1。',
                          '（2）'+math('{12/x}⋅3x=36')+'，最小值为 12。取 x = 2，两项都等于 6。',
                          '（3）x < 0 时，两项都为负。令 t = −x > 0，提出负号，括号里就是第（2）问的式子。',
                          math('{12/x}+3x=-({12/t}+3t)≤-12'),
                          '当 t = 2，即 x = −2 时，两项都等于 −6，和的最大值为 −12。',
                          '（4）'+math('x²⋅{16/x²}=16')+'，最小值为 8。取 x = 2 或 −2，两项都等于 4。',
                          '（5）'+math('{x/y}⋅{4y/x}=4')+'，最小值为 4。取 x = 2y，例如 x = 2，y = 1，两项都等于 2。']),
             parts=(('x+{1/x}', 'x>0', '最小值为', '2'),
                    ('{12/x}+3x', 'x>0', '最小值为', '12'),
                    ('{12/x}+3x', 'x<0', '最大值为', '-12'),
                    ('x²+{16/x²}', 'x≠0', '最小值为', '8'),
                    ('{x/y}+{4y/x}', 'x,y>0', '最小值为', '4')),
             web=('（1）EastMath §12.6', 'https://eastmath.com/lessons/the-basic-inequality'),
             related_web=(('（2）（3）第一册第 4 讲第 32 页例题 2（1）（2）', '../../reference/A1教材/textbook1.pdf#page=30'),
                          ('（4）Sarthaks · 平方与倒数平方（取最小值一问）',
                           'https://www.sarthaks.com/1935407/find-the-maximum-and-minimum-of-the-following-functions-f-x-x-2-16-x-2'),
                          ('（5）Testbook · Maxima and Minima 第 5 题解析的第一组',
                           'https://testbook.com/objective-questions/mcq-on-maxima-and-minima--5eea6a1039140f30f369e815'))),
        dict(question(None, '第 146 题（和为 6，改编）', '简单', '口算两个因式的和，再求积的最大值',
                      [], '（1）1/4<br>（2）9<br>（3）25<br>（4）100', [
                          '先把两个因式相加。含 x 的两项抵消，剩下的和是定值。',
                          '由 '+math('(a-b)²≥0')+' 得 '+math('ab≤({a+b/2})²')+'。两因式相等时，积最大。',
                          '（1）'+math('3x+(1-3x)=1')+'。取 x = 1/6，两因式都是 1/2，积为 1/4。',
                          '（2）'+math('(2x+1)+(5-2x)=6')+'。取 x = 1，两因式都是 3，积为 9。',
                          '（3）'+math('(x²+1)+(9-x²)=10')+'。取 x = 2 或 −2，两因式都是 5，积为 25。',
                          '（4）'+math('(6+√{x})+(14-√{x})=20')+'。取 x = 16，两因式都是 10，积为 100。']),
             parts=(('3x(1-3x)', '', '最大值为', '1/4'),
                    ('(2x+1)(5-2x)', '', '最大值为', '9'),
                    ('(x²+1)(9-x²)', '', '最大值为', '25'),
                    ('(6+√{x})(14-√{x})', 'x≥0', '最大值为', '100')),
             local_source='（1）课堂指定式',
             web=('（2）Precalculus 第 3 章',
                  'https://www.vaia.com/en-us/textbooks/math/precalculus-2014-edition/chapter-3/problem-146-among-all-of-the-pairs-of-numbers-whose-sum-is-6/'),
             related_web=(('（3）David Morin · Algebra 第 8 章例 8.10（和为 10，改编）',
                           'https://davidmorin.physics.fas.harvard.edu/sites/g/files/omnuum12331/files/2025-10/AlgebraChap8d090924.pdf#page=33'),
                          ('（4）Word Problems with Quadratics（和为 20，改编）',
                           'https://camerongeisler.github.io/algebra-precalculus/sec-word-problems-with-quadratics.html'))),
        supplement(2, '易错纠偏 3', '简单', '从两个正数的和判断取等条件',
                   ['已知 0 < x < 1。', math('y=2x(1-x)')],
                   '最大值为 1/2。', [
                       'x 和 1 − x 都是正数，和恰好为 1。',
                       math('x(1-x)≤({1/2})²={1/4}'),
                       '因此 y ≤ 1/2。',
                       '当 x = 1 − x，即 x = 1/2 时取等号。',
                       '1/2 在给定范围内，所以这个最大值能取到。'],
                   key='1/2', ask='y 的最大值为', reference='第3讲　基本不等式'),
        question(35, '课后巩固 2', '简单', '提出常数后配出定和',
                 ['已知 '+math('0<x<{5/2}')+'。', math('y=4x⋅(5-2x)')],
                 '最大值为 25/2。', [
                     '把 4x 写成 2 × 2x。',
                     '2x 与 5 − 2x 都为正，和为 5。',
                     math('y=2⋅2x(5-2x)'),
                     math('≤2⋅({5/2})²={25/2}'),
                     '当 2x = 5 − 2x，即 x = 5/4 时取等号。'],
                 key='25/2', ask='y 的最大值为'),
        supplement(3, '考点一 · 角度一（1）', '简单', '反求取得最大值时的自变量',
                   ['已知 0 < x < 1。', math('y=x(4-3x)')],
                   'x = 2/3。', [
                       '把 x 乘以 3，另一项中的 −3x 就能抵消。',
                       math('3y=3x(4-3x)'),
                       '3x 与 4 − 3x 都为正，和为 4。',
                       '两项相等时乘积最大，y 也最大。',
                       '3x = 4 − 3x，解得 x = 2/3。',
                       '这个值在 (0, 1) 内。'],
                   key='2/3', ask='y 取得最大值时，x =', reference='第3讲　基本不等式'),
        question(33, '变式 3（1）', '简单', '把指数和转为两项的积',
                 ['已知实数 a、b 满足 a + b = 2。', '<math><msup><mn>2</mn><mi>a</mi></msup><mo>+</mo><msup><mn>2</mn><mi>b</mi></msup></math>'],
                 '最小值为 4。', [
                     '两个幂都为正，乘积为 2ᵃ⁺ᵇ = 2² = 4。',
                     '所以它们的和至少是 2 × √4 = 4。',
                     '当 a = b = 1 时，两个幂都等于 2。'],
                 key='4', ask='上式的最小值为'),
        question(32, '变式 2（1）', '难', '把分母配成另一项',
                 ['已知 a > 3。', math('f(a)={4/a-3}+a')],
                 '最小值为 7。', [
                     '把 a 写成 (a − 3) + 3，前两项的积就是 4。',
                     math('f(a)={4/a-3}+(a-3)+3'),
                     math('≥2√{4}+3=7'),
                     '当 a − 3 = 2，即 a = 5 时取等号。'],
                 key='7', ask='f(a) 的最小值为'),
        question(32, '变式 2（2）', '简单', '把第一项配成分母 2x + 1',
                 ['已知 '+math('x>-{1/2}')+'。', math('f(x)=x+{2/2x+1}')],
                 '最小值为 3/2。', [
                     '要让两项相乘时约掉分母，就把第一项 x 变成 2x + 1。',
                     '先把整个式子乘以 2，再加 1。',
                     math('2f(x)+1=(2x+1)+{4/2x+1}'),
                     '由 '+math('x>-{1/2}')+' 得 '+math('2x+1>0')+'。两项都为正，积为 4。',
                     math('2f(x)+1≥2√{4}=4'),
                     math('⇒f(x)≥{4-1/2}={3/2}'),
                     '两项相等时，各自都等于 2。',
                     math('2x+1=2⇒x={1/2}'),
                     '此时 '+math('f({1/2})={1/2}+{2/2}={3/2}')+'，所以最小值为 '+math('{3/2}')+'。'],
                 key='3/2', ask='f(x) 的最小值为'),
        dict(question(None, '课堂补充', '简单', '把 x + 5 和它的倒数看成一对',
                      ['已知 x > −5。', math('f(x)=(x+5)+{1/x+5}+3')],
                      '最小值为 5。', [
                          '由 x > −5 得 x + 5 > 0。前两项互为倒数，积是 1。',
                          math('(x+5)+{1/x+5}≥2'),
                          '最后一项是常数 3，所以 '+math('f(x)≥2+3=5')+'。',
                          '当 x + 5 = 1，即 x = −4 时，前两项都等于 1，最小值为 5。'],
                      key='5', ask='f(x) 的最小值为'),
             local_source='课堂指定式 · 正数与倒数的和加常数'),
        supplement(2, '易错纠偏 2（换元改写）', '简单', '把常数拆开，配出分母',
                   ['已知 x > −4。', math('f(x)=x+5+{4/x+4}')],
                   '最小值为 5。', [
                       '分母是 x + 4。为了凑出 x + 4，把 5 拆成 4 + 1。',
                       math('x+5=(x+4)+1'),
                       math('f(x)=(x+4)+{4/x+4}+1'),
                       '因为 x > −4，前两项都是正数，积为 4。',
                       math('f(x)≥2√{4}+1=5'),
                       '当 x + 4 = 2，即 x = −2 时，前两项都等于 2，最小值为 5。'],
                   key='5', ask='f(x) 的最小值为', reference='第3讲　基本不等式'),
        question(35, '课后巩固 6', '难', '从负分母转为正数求上界',
                 ['已知 '+math('x<{5/4}')+'。', math('f(x)=4x-2+{1/4x-5}')],
                 '最大值为 1。', [
                     '分母为负，令 t = 5 − 4x > 0。',
                     '此时 4x − 2 = 3 − t，4x − 5 = −t。',
                     math('f(x)=3-(t+{1/t})'),
                     '括号内两项都是正数，乘积为 1，和至少为 2。',
                     '因此 f(x) ≤ 3 − 2 = 1。',
                     '当 t = 1，即 x = 1 时，等号成立。'],
                 key='1', ask='f(x) 的最大值为'),
        question(64, '例题 5（2）', '简单', '拆出分母的倍式',
                 ['已知 x > 1。', math('y={x²-x+1/x-1}')],
                 '最小值为 3。', [
                     '分子前两项可以提出 x。',
                     math('x²-x+1=x(x-1)+1'),
                     math('y=x+{1/x-1}'),
                     math('=(x-1)+{1/x-1}+1'),
                     '前两项均为正，积为 1，和至少为 2。',
                     '当 x − 1 = 1，即 x = 2 时，y = 3。'],
                 key='3', ask='y 的最小值为', lesson=7, pdf=59),
        dict(question(None, '第 8 题（取化简部分）', '简单', '通分后用平方差公式约分',
                      ['已知 x ≠ 1。化简下式。', math('{x²/x-1}+{1/1-x}')],
                      '选 C，原式等于 x + 1。', [
                          '两个分母互为相反数。把 1 − x 写成 −(x − 1)，就能合并两个分式。',
                          math('{x²/x-1}+{1/1-x}={x²-1/x-1}'),
                          '分子是平方差，分解后正好有因式 x − 1。',
                          math('{x²-1/x-1}={(x-1)(x+1)/x-1}'),
                          '因为 x ≠ 1，约去 x − 1，得 x + 1，选 C。'],
                      key='C', ask='选择', choices=('x-1', 'x', 'x+1', '{x²+1/x-1}'), worked=True),
             web=('2012 年浙江衢州中考 · 分式练习',
                  'https://resource.bszhihui.com/res/other/20210519/79e37ce48ded3340ac11bae7e8218a57.pdf#page=11')),
        question(32, '变式 2（3）', '难', '先拆分式再求最小值',
                 ['已知 x > 1。', math('f(x)={x²+8/x-1}')],
                 '最小值为 8。', [
                     '分母是 x − 1。要像上一题那样约分，先从分子中拆出 x² − 1。',
                     math('x²+8=(x²-1)+9'),
                     math('=(x-1)(x+1)+9'),
                     math('f(x)=x+1+{9/x-1}'),
                     math('=(x-1)+{9/x-1}+2'),
                     '前两项都是正数，积为 9。',
                     math('f(x)≥2√{9}+2=8'),
                     '当 x − 1 = 3，即 x = 4 时取等号。'],
                 key='8', ask='f(x) 的最小值为'),
        question(35, '课后巩固 3（换元改写，求取等点）', '简单', '展开分子后逐项除以 x',
                 ['已知 x > 0。', math('y={(x+4)(x+1)/x}')],
                 '当 x = 2 时，y 取得最小值 9。', [
                     '展开分子，再把每一项都除以 x。',
                     math('y={x²+5x+4/x}=x+5+{4/x}'),
                     '因为 x > 0，x 与 4/x 都为正，积为 4。',
                     math('y≥2√{4}+5=9'),
                     '当 x = 4/x 时取等号。由 x² = 4 且 x > 0，得 x = 2。'],
                 key='2', ask='当 x =', suffix=' 时，y 取得最小值。'),
        question(35, '课后巩固 3', '难', '把分母整体换元',
                 ['已知 x > −1。', math('y={(x+5)(x+2)/x+1}')],
                 '最小值为 9。', [
                     '和上一题一样，分子里的两个因式分别比分母大 4 和 1。',
                     math('x+5=(x+1)+4'),
                     math('x+2=(x+1)+1'),
                     '令 t = x + 1。因为 x > −1，所以 t > 0。',
                     math('y={(t+4)(t+1)/t}=t+5+{4/t}'),
                     '这就是上一题的式子。由基本不等式得',
                     math('y≥2√{4}+5=9'),
                     '当 t = 2，即 x = 1 时，y 取得最小值 9。'],
                 key='9', ask='y 的最小值为'),
        question(32, '例题 3（2）', '难', '乘以 x + y，配出乘积为 4 的两项',
                 ['已知 x > 0，y > 0，且 x + y = 1。', math('{4/x}+{1/y}')],
                 '最小值为 9。', [
                     '因为 x + y = 1，所以',
                     math('{4/x}+{1/y}=(x+y)({4/x}+{1/y})'),
                     math('=5+{4y/x}+{x/y}'),
                     math('≥5+2√{4}=9'),
                     '当 4y/x = x/y，即 x = 2y 时取等号。',
                     '由 x + y = 1，得 x = 2/3，y = 1/3。'],
                 key='9', ask='上式的最小值为'),
        supplement(5, '第 3 题（条件等价改写）', '简单', '用等于 1 的分式和乘以 x + y',
                   ['已知 x > 0，y > 0，且', math('{16/x}+{1/y}=1')+'。'],
                   '最小值为 25。', [
                       '上一题中，x + y 等于 1。这一题中，等于 1 的是 16/x + 1/y。',
                       '把 x + y 乘以这个式子，值不变。',
                       math('x+y=(x+y)({16/x}+{1/y})'),
                       math('=17+{16y/x}+{x/y}'),
                       '后两项都是正数，积为 16。',
                       math('x+y≥17+2√{16}=25'),
                       '当 16y/x = x/y，即 x = 4y 时取等号。',
                       '代入已知条件，得 x = 20，y = 5，此时 x + y = 25。'],
                   key='25', ask='x + y 的最小值为', reference='第3讲　基本不等式', worked=True),
        dict(supplement(4, '综合题组练 4（取原题条件，改为去分母）', '简单', '把分式方程化成整式方程',
                        ['已知 x > 0，y > 0。把下列分式方程化成整式方程。', math('{1/x}+{2/y}=1')],
                        '2x + y − xy = 0。', [
                            '因为 x、y 都是正数，等式两边可以同乘 xy。',
                            math('{1/x}⋅xy+{2/y}⋅xy=xy'),
                            math('y+2x=xy'),
                            '最后把右边的 xy 移到左边。']),
             proof=False),
        supplement(3, '基础题组练 10（2）', '难', '先除以 xy，再配出乘积为 16 的两项',
                   ['已知 x > 0，y > 0，且', math('2x+8y-xy=0')+'。'],
                   '最小值为 18。', [
                       '上一题乘以 xy 去掉分母。这一题反过来，把 2x + 8y = xy 的两边同除以 xy，得',
                       math('{8/x}+{2/y}=1'),
                       math('x+y=(x+y)({8/x}+{2/y})'),
                       math('=10+{8y/x}+{2x/y}'),
                       math('≥10+2√{16}=18'),
                       '当 8y/x = 2x/y，即 x = 2y 时取等号。',
                       '代入条件，得 x = 12，y = 6。'],
                   key='18', ask='x + y 的最小值为'),
        dict(question(None, '两正数的和与倒数和的乘积', '简单', '展开后找出互为倒数的两项',
                      ['已知 x > 0，y > 0。', math('(x+y)({1/x}+{1/y})')],
                      '最小值为 4。', [
                          '展开后，有两项都等于 1。',
                          math('(x+y)({1/x}+{1/y})=2+{x/y}+{y/x}'),
                          '另两项都是正数，互为倒数，所以',
                          math('{x/y}+{y/x}≥2'),
                          '当 x = y 时，两个分式都等于 1，原式取得最小值 4。'],
                      key='4', ask='上式的最小值为', worked=True),
             web=('Socratic',
                  'https://socratic.com/questions/if-x-and-y-are-positive-numbers-what-is-the-minimum-possible-value-of-x-y-left-f')),
        supplement(1, '教材衍化 2（改编）', '难', '把两个差看成和固定的两个正数',
                   ['已知 a > b > c，且 a − c = 10。', math('(a-b)(b-c)')],
                   '最大值为 25。', [
                       '要求两个因式的积，先看它们的和。',
                       math('(a-b)+(b-c)=a-c=10'),
                       '因为 a > b > c，所以 a − b 和 b − c 都是正数。对这两个数用基本不等式，得',
                       math('10≥2√{(a-b)(b-c)}'),
                       math('(a-b)(b-c)≤5²=25'),
                       '当 a − b = b − c = 5 时取等号，例如 a = 11，b = 6，c = 1。'],
                   key='25', ask='上式的最大值为', reference='第3讲　基本不等式', worked=True),
        question(33, '例题 4（2）（改求商的最小值）', '难', '看出前两个分母的和等于第三个分母',
                 ['已知 a > b > c。', math('({1/a-b}+{1/b-c})÷{1/a-c}')],
                 '最小值为 4。', [
                     '前两个分母就是上一题的两个因式。它们的和恰好是第三个分母。',
                     math('(a-b)+(b-c)=a-c'),
                     '令 x = a − b，y = b − c，则 x > 0，y > 0，且 a − c = x + y。',
                     '除以一个分数，等于乘以它的倒数。原式可写成',
                     math('({1/x}+{1/y})÷{1/x+y}'),
                     math('=(x+y)({1/x}+{1/y})'),
                     '由第 26 题，原式至少为 4。当 a − b = b − c 时取等号，例如 a = 3，b = 2，c = 1。'],
                 key='4', ask='上式的最小值为', worked=True),
        dict(question(None, '正数与倒数的和（改求参数范围）', '简单', '用最小值确定 m 的取值范围',
                      ['若对任意 x > 0，下列不等式恒成立，求实数 m 的取值范围。',
                       math('x+{1/x}≥m')],
                      'm ∈ (−∞, 2]。', [
                          '当 x = 1 时，x 和它的倒数相等。不等式在此时也要成立，所以',
                          math('1+1≥m'),
                          '这就说明 m 不能超过 2。',
                          '反过来，若 m ≤ 2，对任意 x > 0，由基本不等式得',
                          math('x+{1/x}≥2√{1}=2≥m'),
                          '因此，所有小于或等于 2 的实数都符合条件。'],
                      key='(-inf,2]', ask='m ∈', worked=True),
             web=('GMAT Club',
                  'https://gmatclub.com/forum/if-x-0-what-is-the-least-possible-value-for-x-1-x-187201.html')),
        question(33, '例题 4（2）', '难', '从最小值倒推恒成立的参数范围',
                 ['已知 a > b > c。', '若下式恒成立，求 m 的取值范围。',
                  math('{1/a-b}+{1/b-c}≥{m/a-c}')],
                 'm ∈ (−∞, 4]。', [
                     '因为 a > c，所以 1/(a − c) 是正数。两边同除以它，不等号方向不变。',
                     math('({1/a-b}+{1/b-c})÷{1/a-c}≥m'),
                     '左边就是第 28 题的式子。像第 29 题一样，先看左边取到最小值时，m 能有多大。',
                     '取 a = 3，b = 2，c = 1，左边等于 4，所以 m ≤ 4。',
                     '反过来，由第 28 题，左边的最小值为 4。因此只要 m ≤ 4，不等式就恒成立。',
                     '因此 m 的取值范围是 (−∞, 4]。'],
                 key='(-inf,4]', ask='m ∈'),
    ],
    [
        # 平方平均数与算术平均数
        supplement(4, '综合题组练 3①', '简单', '已知和，求平方和的最小值',
                   ['已知正实数 x、y 满足 x + y = 1。'],
                   '最小值为 1/2。', [
                       '已知 x + y，要求 x² + y²。算术平均数和平方平均数正好包含这两个式子。',
                       'x、y 都是正数，算术平均数不超过平方平均数。',
                       math('{1/2}={x+y/2}≤√{x²+y²/2}'),
                       '两边都是正数，平方得',
                       math('{1/4}≤{x²+y²/2}'),
                       '两边乘 2，得 x² + y² ≥ 1/2。',
                       '当 x = y 时取等号。由 x + y = 1，得 x = y = 1/2。'],
                   key='1/2', ask='x² + y² 的最小值为'),
        transition('已知平方和，反求和的最大值',
                   ['已知 x、y 都是正数，且 '+math('x²+y²=18')+'。'],
                   '6。', [
                       '平方平均数是 '+math('√{18/2}=3')+'，所以算术平均数不超过 3。',
                       math('{x+y/2}≤3'),
                       '两边乘 2，得到 x + y ≤ 6。',
                       '取 x = y = 3，平方和是 18，和恰好为 6。'],
                   key='6', ask='x + y 的最大值为'),
        question(34, '变式 5（2）', '难', '逐对估计三个根式再相加',
                 ['若 '+math('a,b,c∈ℝ*')+'，证明：',
                  math('√{a²+b²}+√{b²+c²}+√{a²+c²}')+'<br>'+math('≥√{2}(a+b+c)')+'。'],
                 '不等式成立，当且仅当 a = b = c > 0 时取等号。', [
                     'a、b、c 都是非零实数，所以它们的绝对值都是正数。',
                     '先对 ∣a∣、∣b∣ 比较两个平均数：',
                     math('{|a|+|b|/2}≤√{a²+b²/2}'),
                     '两边乘 √2，再利用 ∣a∣ ≥ a、∣b∣ ≥ b，得到',
                     math('√{a²+b²}≥{|a|+|b|/√{2}}≥{a+b/√{2}}'),
                     '用同样的方法处理另两对：',
                     math('√{b²+c²}≥{b+c/√{2}}'),
                     math('√{a²+c²}≥{a+c/√{2}}'),
                     '三式相加，右边是 '+math('{2(a+b+c)/√{2}}=√{2}(a+b+c)')+'，得证。',
                     '三个估计同时取等，要求三个数的绝对值相等，且三个数都为正。所以取等条件是 a = b = c > 0。'],
                 teacher_only=True),
    ],
    [
        # 两个实数的平方和
        dict(transition('在两个负数中检查乘积能否取到上界',
                        ['已知 x < 0，y < 0，且 '+math('x²+y²=18')+'。'],
                        '9。', [
                            '这条不等式允许两个量都为负。',
                            math('2xy≤x²+y²=18'),
                            '取 x = y = −3，两数均为负，且满足平方和为 18，此时 xy = 9。'],
                        key='9', ask='xy 的最大值为'),
             wrong_feedback='先求 2xy 的上界，再检查 x、y 能否取相同的负数。',
             right_feedback='x = y = −3 符合条件，乘积可以达到 9。'),
        transition('把平方和与乘积的关系写成商',
                   ['已知 x、y 都是正数。', math('{x²+y²/xy}')],
                   '2。', [
                       '平方和至少是乘积的两倍：'+math('x²+y²≥2xy')+'。',
                       '因为 xy > 0，同除以 xy 不改变不等号方向。',
                       '任取相等的正数 x、y，上式等于 2。'],
                   key='2', ask='上式的最小值为'),
        transition('平方项带系数，找出两个平方的底数',
                   ['已知 x、y 都是正数，且 '+math('x²+4y²=8')+'。'],
                   '2。', [
                       '4y² 是 (2y)²，所以两个量是 x 和 2y。',
                       math('8=x²+(2y)²≥2x(2y)=4xy'),
                       '除以 4，得 xy ≤ 2。',
                       '取 x = 2，y = 1，两项 x 和 2y 相等，且满足平方和条件。'],
                   key='2', ask='xy 的最大值为'),
        transition('从系数 2 认出平方中的根号',
                   ['已知 u、v 都是正数，且 '+math('2u²+v²=8')+'。'],
                   '2√2。', [
                       '2u² 是 (√2 · u)²。这次平方中的两个量是 √2 · u 和 v。',
                       math('8=(√{2}u)²+v²≥2√{2}uv'),
                       '同除以 2√2，得到 uv ≤ 2√2。',
                       '取 u = √2，v = 2，两个量相等，原条件成立。'],
                   key='2', ask='uv 的最大值为', suffix=math('√{2}')),
        supplement(4, '综合题组练 5（1）', '简单', '用平方和替换分子',
                   ['已知 x > 0，y > 0，且 x² + y² = x + y。', math('{1/x}+{1/y}')],
                   '最小值为 2。', [
                       '先通分，分子中就出现了已知条件里的 x + y。',
                       math('{1/x}+{1/y}={x+y/xy}={x²+y²/xy}'),
                       '用 x² + y² ≥ 2xy。因为 xy > 0，所以',
                       math('{x²+y²/xy}≥{2xy/xy}=2'),
                       '当 x = y 时，2x² = 2x。由 x > 0 得 x = y = 1。'],
                   key='2', ask='上式的最小值为'),
    ],
    [
        question(31, '知识点二 · 基本不等式的拓展（改编）', '简单', '三个正数的立方和',
                 ['已知 a、b、c 均为正数。', '求证', cube_bound],
                 '不等式成立，当且仅当 a = b = c 时取等号。', [
                     '对三个正数 x、y、z，有',
                     three_term_bound,
                     '要让左边变成 a³ + b³ + c³，只需取',
                     cube_terms,
                     '代入得',
                     cube_proof,
                     '当且仅当 x = y = z，即 a = b = c 时取等号。']),
        question(34, '变式 5（1）', '简单', '分别比较三个数和三个倒数',
                 ['已知 a、b、c 均为正数，且 a + b + c = 1。', '求证',
                  math('{1/a}+{1/b}+{1/c}≥9')],
                 '不等式成立，a = b = c = 1/3 时取等号。', [
                     '对 a、b、c 应用基本不等式。',
                     '1 = a + b + c ≥ 3∛(abc)，所以 ∛(abc) ≤ 1/3。',
                     '再对 1/a、1/b、1/c 应用基本不等式。',
                     '1/a + 1/b + 1/c ≥ 3/∛(abc) ≥ 9。',
                     '当 a = b = c = 1/3 时，两次都取等号。'], teacher_only=True),
        question(35, '课后巩固 5', '简单', '用三项的和限制乘积，再求两项的和',
                 ['已知 x > 0，y > 0，'+math('x+3y+xy=9')+'。'],
                 '最小值为 6。', [
                     '题设给了三个正数 x、3y、xy 的和，要求的 x + 3y 等于 9 − xy。',
                     '对这三个数用基本不等式，再把两边立方，得',
                     math('27≥x·3y·xy=3(xy)²'),
                     '由 xy > 0 得 xy ≤ 3，所以 x + 3y ≥ 6。',
                     '当 x = 3y = xy 时取等。取 x = 3、y = 1，满足题设，此时 x + 3y = 6。'],
                 key='6', ask='x + 3y 的最小值为', teacher_only=True),
        dict(question(None, '课堂补充', '简单', '把互为倒数的两项配成一组',
                      ['已知 x、y、z 均为正数。', math('{y/x}+{z/y}+{x/z}+{z/x}+{x/y}+{y/z}')],
                      '最小值为 6。', [
                          '要求六个正数的和的最小值，先看它们的积是否固定。',
                          '把互为倒数的两项配成一对，每对的积都是 1。',
                          math('{y/x}×{x/y}=1')+'，'+math('{z/y}×{y/z}=1')+'，'+math('{x/z}×{z/x}=1')+'。',
                          '所以六项的积为 1。记六项的和为 S。',
                          '对这六个正数用基本不等式，得',
                          '<math><mfrac><mi>S</mi><mn>6</mn></mfrac><mo>≥</mo><mroot><mn>1</mn><mn>6</mn></mroot><mo>=</mo><mn>1</mn></math>',
                          '因此 S ≥ 6。当 x = y = z 时，六项都等于 1，S = 6。'],
                      key='6', ask='上式的最小值为', worked=True, alternative_title='另一种解法',
                      alternative=['把互为倒数的两项放在一起，分别对每一对用基本不等式。',
                                   math('{y/x}+{x/y}≥2'),
                                   math('{z/x}+{x/z}≥2'),
                                   math('{z/y}+{y/z}≥2'),
                                   '三式相加，得原式 ≥ 2 + 2 + 2 = 6。',
                                   '当 x = y = z 时取等号。']),
             local_source='课堂补充 · 根据三组倒数不等式编写'),
        question(34, '例题 5', '难', '对三个正数和分别估计后相乘',
                 ['已知 x、y、z 均为正数。', '求证',
                  math('({y/x}+{z/x})({x/y}+{z/y})({x/z}+{y/z})≥8')],
                 '不等式成立，x = y = z 时取等号。', [
                     '先把每个括号通分，左边变为',
                     '(y + z)(x + z)(x + y)/(xyz)。',
                     '每个分子都是两个正数的和，分别用基本不等式。',
                     'y + z ≥ 2√(yz)，',
                     'x + z ≥ 2√(xz)，',
                     'x + y ≥ 2√(xy)。',
                     '三式两边都为正，可以同向相乘。',
                     '分子 ≥ 8√(x²y²z²) = 8xyz。',
                     '再除以正数 xyz，就得到所证的下界 8。',
                     '三个等号同时成立，恰好要求 x = y = z。'],
                 teacher_only=True, alternative=[
                     '把三个括号相乘。八项中有两项是 1，其余六项分成两组。',
                     '左边 = 2 + (x/y + y/z + z/x)',
                     '　　　　+ (y/x + z/y + x/z)。',
                     '第一组的三项相乘等于 1。',
                     '令 a = ∛(x/y)，b = ∛(y/z)，c = ∛(z/x)，则 abc = 1。',
                     '由立方和不等式，第一组的和为',
                     'a³ + b³ + c³ ≥ 3abc = 3。',
                     '第二组的三项互为第一组对应项的倒数，乘积也等于 1，和至少为 3。',
                     '所以左边 ≥ 2 + 3 + 3 = 8。',
                     '当 x = y = z 时，两组都取等号。']),
        dict(question(74, '变式 9', '难', '选择 n + 1 个正数证明整数幂不等式',
                      ['对于 <math><mi>n</mi><mo>∈</mo><msup><mi>ℕ</mi><mo>*</mo></msup></math>，求证：',
                       successive_power_bound],
                      '不等式成立。', [
                          '右边是 n + 1 个相等的正数相乘。把左边也写成 n + 1 个正数的积，看看两组数的和是否相同。',
                          '左边有 n 个 '+math('1+{1/n}')+'，再乘一个 1，积不变。它们的和为',
                          math('n(1+{1/n})+1=n+2'),
                          '把这个和平均分成 n + 1 份，每份恰好是右边的底数：',
                          math('{n+2/n+1}=1+{1/n+1}'),
                          '左边的各数不全相等，平均分后乘积严格增大。因此',
                          successive_power_bound],
                      lesson=8, pdf=67, teacher_only=True),
             document=('第四册 · 第 8 讲 · 印刷第 74 页', '../../reference/A1教材/textbook4.pdf')),
        question(35, '课后巩固 7', '难', '用三个正分母换元，将互为倒数的项配对',
                 ['设 a、b、c 是三角形 ABC 的三边。', '求证', math(triangle_sum+'≥3')],
                 '不等式成立，三角形为等边三角形时取等号。', [
                     '设　'+triangle_substitution,
                     '三角形两边之和大于第三边，所以 '+math('x>0, y>0, z>0')+'。',
                     '将上面三式两两相加，得',
                     math('a={y+z/2}, b={x+z/2}, c={x+y/2}'),
                     '代入原式左边，得',
                     math(triangle_sum),
                     math('={y+z/2x}+{x+z/2y}+{x+y/2z}'),
                     math('={1/2}({y/x}+{z/x}+{x/y}+{z/y}+{x/z}+{y/z})'),
                     '由基本不等式，',
                     math('{y/x}+{x/y}≥2')+'，　'+math('{z/x}+{x/z}≥2')+'，　'+math('{z/y}+{y/z}≥2')+'。',
                     '三式相加，得',
                     math('{y/x}+{x/y}+{z/x}+{x/z}+{z/y}+{y/z}≥6'),
                     '所以',
                     math(triangle_sum+'≥{1/2}×6=3'),
                     '当且仅当 x = y = z，即 a = b = c 时取等号。此时三角形 ABC 是等边三角形。证毕。'],
                 teacher_only=True, notice='（很难，可以不答）'),
    ],
    [
        dict(question(None, '课堂补充', '难', '已知三个数的和，求平方和的最小值',
                      ['已知 a、b、c 为实数，且', math('a+b+c=6')+'。'],
                      '最小值为 12。', [
                          '将等式两边平方，得',
                          math('36=(a+b+c)²'),
                          math('=a²+b²+c²+2(ab+bc+ca)'),
                          '由 '+math('ab+bc+ca≤a²+b²+c²')+'，得',
                          math('36≤3(a²+b²+c²)'),
                          math('a²+b²+c²≥12'),
                          '当 a = b = c = 2 时，等号成立。'],
                      key='12', ask='a² + b² + c² 的最小值为'),
             local_source='课堂补充 · 三个数的平方和（2）'),
        dict(question(None, '§14.8 第 1 题（d）最小值部分', '难', '把四次方和看成三个数的平方和',
                      ['已知 x、y、z 为实数，且', math('x²+y²+z²=1')+'。'],
                      '最小值为 1/3。', [
                          '因为 x⁴ = (x²)²，可以把 x²、y²、z² 看成三个数。',
                          '令 a = x²，b = y²，c = z²，则 a + b + c = 1。',
                          '要求的四次方和就是 '+math('S=a²+b²+c²')+'。',
                          '把已知的和平方，得到',
                          math('1=(a+b+c)²'),
                          math('=S+2(ab+bc+ca)'),
                          '由三个数的平方和不等式，'+math('ab+bc+ca≤S')+'。',
                          math('1≤S+2S=3S'),
                          '所以 S ≥ 1/3。当 a = b = c = 1/3 时取等号。',
                          '例如取 '+math('x=y=z={1/√{3}}')+'，就能达到这个下界。'],
                      key='1/3', ask='x⁴ + y⁴ + z⁴ 的最小值为', worked=True),
             web=('UC Irvine · Math 2D 第 14 章练习', 'https://www.math.uci.edu/~ndonalds/math2d/exs-ch14.pdf#page=4')),
    ],
]
