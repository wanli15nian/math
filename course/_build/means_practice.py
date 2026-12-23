"""第一册第 4、7 讲与配套练习。每个小节的练习按课堂顺序排列。"""
from html import escape
from inequality_inputs import controls
from parabola import formula as math


def question(page, source, level, target, prompt, answer, steps, *, key='', ask='', choices=(),
             suffix='', alternative=None, alternative_title='另一种证明', lesson=4, pdf=None,
             teacher_only=False, notice=""):
    return dict(lesson=lesson, printed=page, pdf=pdf or (page-2 if page is not None else None), source=source, supplement=False,
                level=level, target=target, prompt=prompt, answer=answer, steps=steps, teacher_only=teacher_only, notice=notice,
                key=key, ask=ask, choices=choices, suffix=suffix, alternative=alternative, alternative_title=alternative_title)


def supplement(page, *args, reference='第3讲　高效演练分层突破', **kwargs):
    q = question(page, *args, **kwargs)
    q.update(reference=reference, supplement=True, pdf=page)
    return q


def lines(items):
    return ''.join(f'<p>{item}</p>' for item in items)


def exercise_body(q, teacher=False):
    body = lines(q['prompt'])
    if q['key']:
        if q['choices']:
            body += '<div class="options">'
            for letter, option in zip('ABCD', q['choices']):
                text = f'{letter}.　{math(option)}'
                body += (f'<span>{text}</span>' if teacher else
                         f'<button type="button" value="{letter}" aria-pressed="false">{text}</button>')
            body += '</div>'
        blank = '<span class="paperblank"></span>' if teacher else (
            f'<label class="slot"><input class="short" data-key="{escape(q["key"])}" '
            f'aria-label="{q["ask"]}" autocomplete="off" maxlength="64" spellcheck="false">'
            '<b aria-live="polite"></b></label>')
        body += f'<p>{q["ask"]}　{blank}{q["suffix"]}</p>'
        if not teacher:
            body = '<form>'+body+controls([q['key']])+'</form>'
            if not q['worked']:
                return body
    if teacher:
        solution = f'<h3>答案</h3><p>{q["answer"]}</p><h3>解析</h3>'+lines(q['steps'])
        if q.get('alternative'):
            heading = q['alternative_title']
            solution += f'<h3>{heading}</h3>'+lines(q['alternative'])
        return body+solution
    if not q['key'] and not q['notice']:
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


triangle_sum = '{a/b+c-a}+{b/a+c-b}+{c/a+b-c}'
triangle_substitution = (
    '<math><mo stretchy="true">{</mo><mtable columnalign="left">'
    + ''.join('<mtr><mtd>' + math(expr).removeprefix('<math>').removesuffix('</math>') + '</mtd></mtr>'
              for expr in ('x=b+c-a', 'y=a+c-b', 'z=a+b-c'))
    + '</mtable></math>')


practice = [
    [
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
                 key='1/16', ask='ab 的最大值为'),
        question(32, '例题 2（1）', '简单', '两项的积为定值',
                 ['已知 x > 0。', math('f(x)={12/x}+3x')],
                 '最小值为 12。', [
                     '两项都是正数，积为 36。',
                     math('{12/x}+3x≥2√{36}=12'),
                     '当 12/x = 3x，即 x = 2 时，等号成立。'],
                 key='12', ask='f(x) 的最小值为'),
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
        question(32, '例题 2（2）', '难', '负数转正后求最大值',
                 ['已知 x < 0。', math('f(x)={12/x}+3x')],
                 '最大值为 −12。', [
                     '令 t = −x，则 t > 0。',
                     math('f(x)=-({12/t}+3t)'),
                     '括号内两项的积是 36，和至少是 12。',
                     '乘以 −1 后，得到 f(x) ≤ −12。',
                     '当 t = 2，即 x = −2 时取等号。'],
                 key='-12', ask='f(x) 的最大值为'),
        question(32, '变式 2（1）', '难', '把分母配成另一项',
                 ['已知 a > 3。', math('f(a)={4/a-3}+a')],
                 '最小值为 7。', [
                     '把 a 写成 (a − 3) + 3，前两项的积就是 4。',
                     math('f(a)={4/a-3}+(a-3)+3'),
                     math('≥2√{4}+3=7'),
                     '当 a − 3 = 2，即 a = 5 时取等号。'],
                 key='7', ask='f(a) 的最小值为'),
        question(32, '变式 2（2）', '简单', '把分母配成 x 加常数',
                 ['已知 '+math('x>-{1/2}')+'。', math('f(x)=x+{2/2x+1}')],
                 '最小值为 3/2。', [
                     '分母 2x + 1 可以写成 2(x + 1/2)。',
                     '令 t = x + 1/2，则 t > 0。',
                     math('{2/2x+1}={2/2t}={1/t}'),
                     math('f(x)=t+{1/t}-{1/2}'),
                     math('≥2-{1/2}={3/2}'),
                     '当 t = 1，即 x = 1/2 时取等号。'],
                 key='3/2', ask='f(x) 的最小值为'),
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
        question(32, '变式 2（3）', '难', '先拆分式再求最小值',
                 ['已知 x > 1。', math('f(x)={x²+8/x-1}')],
                 '最小值为 8。', [
                     '先把分子写成 (x − 1)(x + 1) + 9。',
                     math('f(x)=x+1+{9/x-1}'),
                     math('=(x-1)+{9/x-1}+2'),
                     '前两项都是正数，积为 9。',
                     math('f(x)≥2√{9}+2=8'),
                     '当 x − 1 = 3，即 x = 4 时取等号。'],
                 key='8', ask='f(x) 的最小值为'),
        question(32, '例题 2（3）', '难', '检查取等点是否在范围内',
                 ['已知 x ≥ 3。', math('f(x)={12/x}+3x')],
                 '最小值为 13。', [
                     '两项相等要求 x = 2，不在给定范围内。',
                     '先算端点值 f(3) = 13，再与它作差。',
                     math('f(x)-13=3(x-3)+{12/x}-4'),
                     math('=(x-3)(3-{4/x})'),
                     '因为 x ≥ 3，所以 x − 3 ≥ 0，且 3 − 4/x > 0。',
                     '因此 f(x) ≥ 13，x = 3 时取等号。'],
                 key='13', ask='f(x) 的最小值为'),
        question(35, '课后巩固 3', '难', '把分母整体换元',
                 ['已知 x > −1。', math('y={(x+5)(x+2)/x+1}')],
                 '最小值为 9。', [
                     '令 t = x + 1，则 t > 0。',
                     '分子里的两个因式分别是 t + 4 和 t + 1。',
                     math('y={(t+4)(t+1)/t}=t+5+{4/t}'),
                     '两项 t 和 4/t 的乘积为 4，和至少为 4。',
                     '因此 y ≥ 4 + 5 = 9。',
                     '当 t = 2，即 x = 1 时，原式取到 9。'],
                 key='9', ask='y 的最小值为'),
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
        question(33, '变式 3（2）', '难', '利用倒数和配成定积',
                 ['已知 x > 0，y > 0，且 x + 3y = 5xy。'],
                 '最小值为 5。', [
                     '两边除以正数 xy，得 3/x + 1/y = 5。',
                     '把目标式乘以这个定值，展开后只剩两项随 x、y 变化。',
                     '5(3x + 4y) = (3/x + 1/y)(3x + 4y)',
                     '= 13 + 3x/y + 12y/x。',
                     '后两项都为正，乘积为 36，所以和至少为 12。',
                     '因此 5(3x + 4y) ≥ 25，得到 3x + 4y ≥ 5。',
                     '取等要求 3x/y = 12y/x，即 x = 2y。',
                     '代回 3/x + 1/y = 5，得 x = 1，y = 1/2。'],
                 key='5', ask='3x + 4y 的最小值为'),
        question(33, '例题 4（1）', '难', '调整两个因式的系数配出定和',
                 ['已知 '+math('3a²+2b²=5')+'。', math('y=(2a²+1)(b²+2)')],
                 '最大值为 147/16。', [
                     '要利用已知的和，把两个因式中平方项的系数配成 3 和 2。',
                     '令 u = 3(2a² + 1)/2，v = 2(b² + 2)。',
                     'u、v 都为正，且 uv = 3y。',
                     'u + v = 3a² + 2b² + 3/2 + 4 = 21/2。',
                     '所以 3y = uv ≤ (21/4)² = 441/16。',
                     '两边除以 3，得 y ≤ 147/16。',
                     '取等要求 u = v = 21/4，即 a² = 5/4，b² = 5/8。',
                     '代入条件得到 15/4 + 5/4 = 5，上界能够达到。'],
                 key='147/16', ask='y 的最大值为'),
        question(33, '例题 4（2）', '难', '从最小值倒推恒成立的参数范围',
                 ['已知 a > b > c。', '若下式恒成立，求 m 的取值范围。',
                  math('{1/a-b}+{1/b-c}≥{m/a-c}')],
                 'm ∈ (−∞, 4]。', [
                     '令 u = a − b，v = b − c，则 u、v 都为正，a − c = u + v。',
                     '两边同乘 u + v，不等号方向不变。',
                     'm ≤ (u + v)(1/u + 1/v)',
                     '= 2 + u/v + v/u。',
                     '后两个正数互为倒数，和至少为 2，所以右边至少为 4。',
                     '只要 m ≤ 4，原不等式一定成立。',
                     '当 a = 3，b = 2，c = 1 时，u = v = 1，右边恰为 4。',
                     '这组数排除了所有 m > 4。'],
                 key='(-inf,4]', ask='m ∈'),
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
        supplement(3, '基础题组练 10（2）', '难', '先除以 xy，再配出乘积为 16 的两项',
                   ['已知 x > 0，y > 0，且', math('2x+8y-xy=0')+'。'],
                   '最小值为 18。', [
                       '两边同除以 xy，得',
                       math('{8/x}+{2/y}=1'),
                       math('x+y=(x+y)({8/x}+{2/y})'),
                       math('=10+{8y/x}+{2x/y}'),
                       math('≥10+2√{16}=18'),
                       '当 8y/x = 2x/y，即 x = 2y 时取等号。',
                       '代入条件，得 x = 12，y = 6。'],
                   key='18', ask='x + y 的最小值为'),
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
        question(33, '变式 4（2）', '简单', '比较根式的和与平方和',
                 ['已知 x > 0，y > 0。', '若下列不等式恒成立，求 a 的最小值。',
                  math('√{x}+√{y}≤a√{x+y}')],
                 '选 B，最小值为 √2。', [
                     '比较 √x 和 √y 的算术平均数与平方平均数。',
                     math('{√{x}+√{y}/2}≤√{x+y/2}'),
                     '两边乘 2，把右边的常数移入根号。',
                     math('√{x}+√{y}≤√{2}√{x+y}'),
                     '当 x = y > 0 时取等号，因此 a 不能小于 √2。'],
                 key='B', ask='选择', choices=('2√{2}', '√{2}', '2', '1')),
        question(34, '变式 5（2）', '难', '把三组平均数不等式相加',
                 ['已知 x ∈ (0, +∞)，a、b、c ∈ ℝ*。', '求证',
                  math('√{a²+b²}+√{b²+c²}+√{a²+c²}'),
                  math('≥√{2}(a+b+c)')],
                 '不等式成立。', [
                     '对每一对数，用平方平均数给出下界。',
                     '由 (a − b)² ≥ 0，得 2(a² + b²) ≥ (a + b)²。',
                     math('√{a²+b²}≥{|a+b|/√{2}}≥{a+b/√{2}}'),
                     '同理，另两项分别不小于 (b + c)/√2 和 (a + c)/√2。',
                     '三个下界相加为 2(a + b + c)/√2，即 √2(a + b + c)。',
                     '当 a = b = c > 0 时取等号。']),
        # 三种平均数
        supplement(4, '综合题组练 5（1）', '简单', '用平方和替换分子',
                   ['已知 x > 0，y > 0，且 x² + y² = x + y。', math('{1/x}+{1/y}')],
                   '最小值为 2。', [
                       '先通分，分子中就出现了已知条件里的 x + y。',
                       math('{1/x}+{1/y}={x+y/xy}={x²+y²/xy}'),
                       '比较平方平均数和几何平均数。',
                       math('√{x²+y²/2}≥√{xy}'),
                       '两边平方再乘 2，得 x² + y² ≥ 2xy。',
                       '因为 xy > 0，所以',
                       math('{x²+y²/xy}≥{2xy/xy}=2'),
                       '当 x = y 时，2x² = 2x。由 x > 0 得 x = y = 1。'],
                   key='2', ask='上式的最小值为'),
        question(33, '变式 4（1）', '难', '由平方和固定求乘积上界',
                 ['已知 a、b ∈ ℝ*，且 '+math('a²+{b²/2}=1')+'。', math('y=a√{1+b²}')],
                 '最大值为 3√2/4。', [
                     '把条件乘 2 再加 1，得 2a² + (1 + b²) = 3。',
                     '取 u = √2 · |a|，v = √(1 + b²)，则 u² + v² = 3。',
                     '几何平均数不超过平方平均数，所以 uv ≤ 3/2。',
                     '因为 a ≤ |a|，所以 y ≤ |a|v = uv/√2 ≤ 3√2/4。',
                     '取 a = √3/2，b = √2/2 时满足原条件且 u = v，达到上界。'],
                 key='3/4', ask='y 的最大值为', suffix=math('√{2}')),
    ],
    [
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
                      key='6', ask='上式的最小值为', alternative_title='另一种解法',
                      alternative=['把互为倒数的两项放在一起，分别对每一对用基本不等式。',
                                   math('{y/x}+{x/y}≥2'),
                                   math('{z/x}+{x/z}≥2'),
                                   math('{z/y}+{y/z}≥2'),
                                   '三式相加，得原式 ≥ 2 + 2 + 2 = 6。',
                                   '当 x = y = z 时取等号。']),
             local_source='课堂补充 · 根据三组倒数不等式编写'),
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
                     '当 a = b = c = 1/3 时，两次都取等号。']),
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
                      key='1/3', ask='x⁴ + y⁴ + z⁴ 的最小值为'),
             web=('UC Irvine · Math 2D 第 14 章练习', 'https://www.math.uci.edu/~ndonalds/math2d/exs-ch14.pdf#page=4')),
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
    ],
]
