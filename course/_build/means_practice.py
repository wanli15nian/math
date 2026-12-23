"""第一册第 4 讲。每个小节的练习按课堂顺序排列。"""
from html import escape
from parabola import formula as math


def question(page, source, level, target, prompt, answer, steps, *, key='', ask='', choices=(), suffix=''):
    return dict(lesson=4, printed=page, pdf=page-2, source=source, supplement=False,
                level=level, target=target, prompt=prompt, answer=answer, steps=steps,
                key=key, ask=ask, choices=choices, suffix=suffix)


def supplement(page, *args, **kwargs):
    q = question(page, *args, **kwargs)
    q.update(reference='第3讲　高效演练分层突破', supplement=True, pdf=page)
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
            return ('<form>'+body+'<div class="submit"><button>检查</button>'
                    '<span role="status">按回车也能检查</span></div></form>')
    solution = f'<h3>答案</h3><p>{q["answer"]}</p><h3>解析</h3>'+lines(q['steps'])
    if teacher:
        return body+solution
    return (body+'<small>请在纸上写出证明。</small>'
            '<details><summary>查看答案</summary>'+solution+'</details>')


practice = [
    [
        question(32, '例题 2（1）', '简单', '两项的积为定值',
                 ['已知 x > 0。', math('f(x)={12/x}+3x')],
                 '最小值为 12。', [
                     '两项都是正数，积为 36。',
                     math('{12/x}+3x≥2√{36}=12'),
                     '当 12/x = 3x，即 x = 2 时，等号成立。'],
                 key='12', ask='f(x) 的最小值为'),
        question(32, '例题 3（1）', '简单', '固定 4a 与 b 的和',
                 ['已知 a > 0，b > 0，且 4a + b = 1。'],
                 '最大值为 1/16。', [
                     '和为 1 的两个正数是 4a 和 b。',
                     math('4ab≤({4a+b/2})²={1/4}'),
                     '两边除以 4，得 ab ≤ 1/16。',
                     '当 4a = b = 1/2，即 a = 1/8，b = 1/2 时取到最大值。'],
                 key='1/16', ask='ab 的最大值为'),
        question(35, '课后巩固 2', '简单', '提出常数后配出定和',
                 ['已知 '+math('0<x<{5/2}')+'。', math('y=4x⋅(5-2x)')],
                 '最大值为 25/2。', [
                     '把 4x 写成 2 × 2x。',
                     '2x 与 5 − 2x 都为正，和为 5。',
                     math('y=2⋅2x(5-2x)'),
                     math('≤2⋅({5/2})²={25/2}'),
                     '当 2x = 5 − 2x，即 x = 5/4 时取等号。'],
                 key='25/2', ask='y 的最大值为'),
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
                     math('f(x)-13=(x-3)(3-{4/x})'),
                     '因为 x ≥ 3，所以 x − 3 ≥ 0，且 3 − 4/x > 0。',
                     '因此 f(x) ≥ 13，x = 3 时取等号。'],
                 key='13', ask='f(x) 的最小值为'),
    ],
    [
        supplement(4, '综合题组练 3①', '简单', '已知和，求平方和的最小值',
                   ['已知正实数 x、y 满足 x + y = 1。'],
                   '最小值为 1/2。', [
                       '算术平均数不超过平方平均数。',
                       math('{1/2}={x+y/2}≤√{x²+y²/2}'),
                       '两边平方后乘 2，得 x² + y² ≥ 1/2。',
                       '当 x = y = 1/2 时取等号。'],
                   key='1/2', ask='x² + y² 的最小值为'),
        supplement(4, '综合题组练 5（1）', '简单', '用平方和替换分子',
                   ['已知 x > 0，y > 0，且 x² + y² = x + y。', math('{1/x}+{1/y}')],
                   '最小值为 2。', [
                       '由几何平均数不超过平方平均数，得 x² + y² ≥ 2xy。',
                       math('{1/x}+{1/y}={x+y/xy}'),
                       math('={x²+y²/xy}≥{2xy/xy}=2'),
                       '等号要求 x = y。代回条件得 x = y = 1。'],
                   key='2', ask='上式的最小值为'),
        question(33, '变式 4（2）', '简单', '比较根式的和与平方和',
                 ['已知 x > 0，y > 0。', '若下列不等式恒成立，求 a 的最小值。',
                  math('√{x}+√{y}≤a√{x+y}')],
                 '选 B，最小值为 √2。', [
                     '比较 √x 和 √y 的算术平均数与平方平均数。',
                     math('{√{x}+√{y}/2}≤√{x+y/2}'),
                     math('√{x}+√{y}≤√{2}√{x+y}'),
                     '当 x = y > 0 时取等号，因此 a 不能小于 √2。'],
                 key='B', ask='选择', choices=('2√{2}', '√{2}', '2', '1')),
        question(33, '变式 4（1）', '难', '由平方和固定求乘积上界',
                 ['已知 a、b ∈ ℝ*，且 '+math('a²+{b²/2}=1')+'。', math('y=a√{1+b²}')],
                 '最大值为 3√2/4。', [
                     '把条件乘 2 再加 1，得 2a² + (1 + b²) = 3。',
                     '取 u = √2 · |a|，v = √(1 + b²)，则 u² + v² = 3。',
                     '几何平均数不超过平方平均数，所以 uv ≤ 3/2。',
                     '因此 y ≤ uv/√2 ≤ 3√2/4。',
                     '取 a = √3/2，b = √2/2 时满足原条件且 u = v，达到上界。'],
                 key='3/4', ask='y 的最大值为', suffix=math('√{2}')),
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
    ],
    [
        question(34, '变式 5（1）', '简单', '分别比较三个数和三个倒数',
                 ['已知 a、b、c 均为正数，且 a + b + c = 1。', '求证',
                  math('{1/a}+{1/b}+{1/c}≥9')],
                 '不等式成立，a = b = c = 1/3 时取等号。', [
                     '对 a、b、c 应用基本不等式。',
                     '1 = a + b + c ≥ 3∛(abc)，所以 ∛(abc) ≤ 1/3。',
                     '再对 1/a、1/b、1/c 应用基本不等式。',
                     '1/a + 1/b + 1/c ≥ 3/∛(abc) ≥ 9。',
                     '当 a = b = c = 1/3 时，两次都取等号。']),
        question(32, '例题 3（2）', '难', '把两个变量拆成三个正数',
                 ['已知 x > 0，y > 0，且 x + y = 1。', math('{4/x}+{1/y}')],
                 '最小值为 9。', [
                     '把 4/x 写成 2/x + 2/x。',
                     '它们与 1/y 分别是 x/2、x/2、y 的倒数。',
                     '这三个正数的和为 x + y = 1。',
                     '由上一题，三个倒数的和至少为 9。',
                     '当 x/2 = y = 1/3，即 x = 2/3，y = 1/3 时取等号。'],
                 key='9', ask='上式的最小值为'),
        supplement(3, '基础题组练 10（2）', '难', '先除以乘积，再拆成三项',
                   ['已知 x > 0，y > 0，且', math('2x+8y-xy=0')+'。'],
                   '最小值为 18。', [
                       '两边除以 xy，得 8/x + 2/y = 1。',
                       '拆成三个正数，4/x + 4/x + 2/y = 1。',
                       '这三个数的倒数之和至少为 9。',
                       math('{x/4}+{x/4}+{y/2}≥9'),
                       '所以 x + y ≥ 18。',
                       '当 4/x = 2/y = 1/3，即 x = 12，y = 6 时取等号。'],
                   key='18', ask='x + y 的最小值为'),
        question(34, '例题 5', '难', '把乘积展开，分成两组三项',
                 ['已知 x、y、z 均为正数。', '求证',
                  math('({y/x}+{z/x})({x/y}+{z/y})({x/z}+{y/z})≥8')],
                 '不等式成立，x = y = z 时取等号。', [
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
        question(35, '课后巩固 7', '难', '利用三边关系把分母换成三个正数',
                 ['设 a、b、c 是三角形 ABC 的三边。', '求证',
                  math('{a/b+c-a}+{b/a+c-b}+{c/a+b-c}≥3')],
                 '不等式成立，等边三角形取等号。', [
                     '设 x = b + c − a，y = a + c − b，z = a + b − c。',
                     '三角形两边之和大于第三边，所以 x、y、z 都是正数。',
                     '记 s = x + y + z = a + b + c，则 2a = s − x。',
                     '所以 a/x = s/(2x) − 1/2，另两项同理。',
                     '左边 = (s/2)(1/x + 1/y + 1/z) − 3/2。',
                     '要证左边 ≥ 3，只需证 s(1/x + 1/y + 1/z) ≥ 9。',
                     '记 t = xy + yz + zx。',
                     '由三个数的平方和不等式，x² + y² + z² ≥ t，所以 s² ≥ 3t。',
                     '再对 xy、yz、zx 用同一不等式，',
                     '(xy)² + (yz)² + (zx)² ≥ xyz(x + y + z)，所以 t² ≥ 3xyzs。',
                     '将 s² ≥ 3t 和 t² ≥ 3xyzs 相乘，约去正数 st，得 st ≥ 9xyz。',
                     '因此 s(1/x + 1/y + 1/z) = st/(xyz) ≥ 9，原不等式成立。',
                     '当 a = b = c 时，x = y = z，等号成立。']),
    ],
]
