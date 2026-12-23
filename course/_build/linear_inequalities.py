"""考纲 7.2 的一元部分。二元一次不等式组见第 6 章。"""
from inequality_sources import openstax
from linear_practice import LinearDeck, number_line

deck = LinearDeck('05-linear-inequalities.html', '一元一次不等式与不等式组',
                  'Linear inequalities in one variable',
                  '判断未知项相消后的解集，分情况取倒数，解连不等式与不等式组',
                  number_line('1 &lt; x ≤ 6'))
deck.cover_title = '一元一次不等式<br>与不等式组'
deck.pause_between_groups = False
deck.show_topics = True


def single(n, target, expr, key, result, proof, hard=False):
    deck.ask(f'练习 {n}', target, '解不等式，用区间表示解集。\n~'+expr+'\n=解集　?', key, result, proof, hard=hard, web=openstax('2.6'))


def system(n, target, expr, key, result, proof, hard=False):
    deck.ask(f'练习 {n}', target, '求同时满足下列条件的 x 的取值范围。\n~'+expr+'\n=解集　?', key, result, proof, hard=hard, web=openstax('2.7'))


deck.group('一元一次不等式', '把未知项合并到同一边，再判断余下的条件。',
      '第 02 题两边都化为 18n − 36。\n消去相同的项后得到 0 ≤ 0，任意实数都满足。',
      '01　展开后合并同类项。\n02、03　对照恒成立与无解。',
      '消去未知项后，直接判断常数之间的关系。\n第 2 页中，x − 1 > 0 保证两边的分数都为正。\n由 (x − 1)/2 < 3 得 x < 7，结合原条件得 1 < x < 7。\n两边同为负数也可以反向，例如 −4 < −2，取倒数后 −1/4 > −1/2。')
rules = [
    ('移项', '3x &lt; 8 <em>+ x</em>　⇔　3x <em>− x</em> &lt; 8', '移到另一边的项要变号，不等号不变。'),
    ('同乘（除）以正数', '3x ≥ 12　⇔　x ≥ 4', '两边同乘或同除以正数，不等号不变。'),
    ('同乘（除）以负数', '−2x &gt; 6　⇔　x &lt; −3', '两边同乘或同除以负数，不等号反向。'),
    ('两边换号', '−x ≤ 5　⇔　x ≥ −5', '两边换号相当于同乘 −1，不等号反向。'),
    ('取倒数', '<span class="sign-condition">当 x − 1 &gt; 0 时</span>'
     '<span class="frac"><span>2</span><span>x − 1</span></span>'
     ' &gt; <span class="frac"><span>1</span><span>3</span></span>　⇔　'
     '<span class="frac"><span>x − 1</span><span>2</span></span> &lt; 3',
     '两边同正或同负，取倒数后不等号反向。<br>两边异号，不等号不变。<br>0 没有倒数。'),
]
deck.lesson('不等式的基本变形', 'Equivalent transformations',
            ''.join(f'<div><strong>{name}</strong><span class="eq">{example}</span>'
                    f'<div class="box">{rule}</div></div>' for name, example, rule in rules),
            layout='linear-rules')
deck.lesson('未知项相消', 'Identities and contradictions', '''两边相同的未知项可以同时减去。
~2x + 1 < 2x + 4　⇔　1 < 4
>剩下的关系成立，每个实数都是解，解集是 ℝ。
~2x + 1 ≥ 2x + 4　⇔　1 ≥ 4
>剩下的关系不成立，没有解，解集是 ∅。''')

single(22, '展开括号', '9y + 5(y + 3) < 4y − 35', '(-inf,-5)', '(−∞, −5)',
       '将 5 乘入括号，得 14y + 15 < 4y − 35。\n~10y < −50\n~y < −5')
single(26, '恒成立', '6n − 12(3 − n) ≤ 9(n − 4) + 9n', '(-inf,inf)', 'ℝ',
       '左边 = 6n − 36 + 12n = 18n − 36。\n右边 = 9n − 36 + 9n = 18n − 36。\n两边相等，满足 ≤，所以任意实数都可以。')
single(28, '矛盾与空集', '9u + 5(2u − 5) ≥ 12(u − 1) + 7u', 'empty', '∅',
       '展开并合并同类项。\n~19u − 25 ≥ 19u − 12\n两边减去 19u，得到 −25 ≥ −12。\n这个判断是错的，所以没有符合条件的 u。')

deck.group('取倒数前先判号', '先排除分母为零的点，再判断两边的符号。',
           '设 a、b 都不为零。\n~1/a − 1/b = (b − a)/(ab)\n'
           '同号时，ab > 0，倒数之差与 a − b 异号。\n'
           '异号时，正数的倒数仍为正，负数的倒数仍为负，大小关系不变。\n第 06 题中，0 < x < 1 时左正右负，这一段都满足原式。',
           '04　右边是零，直接看左边的符号。\n05　先把左边拆成一个整数与一个分式的和。\n'
           '06、07　分别考察左正右负和左负右正，再解同号时的一次不等式。',
           '每段求出的解都要满足这一段的符号条件。\n第 07 题可取等号，但不能取使分母为零的值。')

crc = ('Cosumnes River College · Math 372 §4.3.1', 'https://math.libretexts.org/Courses/Cosumnes_River_College/Math_372%3A_College_Algebra_for_Calculus/04%3A_Rational_Functions/4.03%3A_Rational_Inequalities_and_Applications/4.3.01%3A_Exercises')
algebra = ('OpenStax · College Algebra §4.8.2E', 'https://math.libretexts.org/Courses/Las_Positas_College/Book%3A_College_Algebra/04%3A_Polynomial_and_Rational_Functions/4.08%3A_Non-linear_Inequalities/4.8.02%3A_Solve_Rational_Inequalities/4.8.2E%3A_Exercises')
siena = ('Lydia de Wolf · Siena College §6.1E · Polynomial and Rational Inequalities', 'https://math.libretexts.org/Courses/Siena_College/Preparation_for_College_Mathematics/Chapter_6%3A_Intro_to_More_Functions/6.1_Rational_Functions/6.1E_Exercises')


def reciprocal(book, n, target, expr, key, result, proof, hard=True):
    deck.ask(f'练习 {n}', target, '解不等式，用区间表示解集。\n~{式}\n=解集　?',
             key, result, proof, formula=f'<math>{expr}</math>', hard=hard, web=book)


reciprocal(crc, 7, '一边为零',
           '<mfrac><mn>1</mn><mrow><mi>x</mi><mo>+</mo><mn>2</mn></mrow></mfrac><mo>≥</mo><mn>0</mn>',
           '(-2,inf)', '(−2, +∞)',
           '右边是 0，不能两边取倒数。\n分子是 1，分式不可能等于 0。\n'
           '要使分式为正，分母必须为正。\n~x + 2 > 0\n~x > −2', hard=False)

reciprocal(algebra, 9, '化为两边同负',
           '<mfrac><mrow><mn>3</mn><mi>x</mi></mrow><mrow><mi>x</mi><mo>−</mo><mn>5</mn></mrow></mfrac>'
           '<mo>&lt;</mo><mn>1</mn>', '(-5/2,5)', '(−5/2, 5)',
           '先排除 x = 5。用分母改写分子。\n~3x = 3(x − 5) + 15\n'
           '~3 + 15/(x − 5) < 1\n~15/(x − 5) < −2\n'
           '左边必须为负，所以 x < 5。\n两边同负，取倒数后不等号反向。\n'
           '~(x − 5)/15 > −1/2\n~x > −5/2\n结合 x < 5，得 −5/2 < x < 5。')

reciprocal(siena, 4, '左正右负与两边同号',
           '<mfrac><mn>1</mn><mi>x</mi></mfrac><mo>&gt;</mo>'
           '<mfrac><mn>2</mn><mrow><mi>x</mi><mo>−</mo><mn>1</mn></mrow></mfrac>',
           '(-inf,-1)U(0,1)', '(−∞, −1) ∪ (0, 1)',
           '先排除 x = 0 和 x = 1。\n'
           '① 0 < x < 1 时，左正右负，整段都满足。\n取倒数仍是左正右负，不等号方向不变。\n'
           '② x < 0 时两边同负，x > 1 时两边同正。\n这两段取倒数都要反向。\n'
           '~x < (x − 1)/2\n~2x < x − 1\n~x < −1\n只有 x < 0 这一段有解。')

reciprocal(algebra, 31, '左负右正与取等条件',
           '<mfrac><mn>4</mn><mrow><mi>x</mi><mo>−</mo><mn>2</mn></mrow></mfrac><mo>≥</mo>'
           '<mfrac><mn>3</mn><mrow><mi>x</mi><mo>+</mo><mn>1</mn></mrow></mfrac>',
           '[-10,-1)U(2,inf)', '[−10, −1) ∪ (2, +∞)',
           '先排除 x = −1 和 x = 2。\n① −1 < x < 2 时，左负右正，整段都不满足。\n'
           '② x < −1 时两边同负，x > 2 时两边同正。\n取倒数后不等号反向，保留等号。\n'
           '~(x − 2)/4 ≤ (x + 1)/3\n~3x − 6 ≤ 4x + 4\n~x ≥ −10\n'
           '在左段得到 −10 ≤ x < −1，右段 x > 2 全部满足。')

deck.group('连不等式与不等式组', '分别找出每个条件允许的范围，保留同时满足所有条件的数。',
           '连不等式也可以拆成两个条件。\n第 09 题的两个条件分别给出 x ≤ 3/2 和 x > −1。\n'
           '要同时满足它们，x 就要在 −1 与 3/2 之间，且只能取到右端点。',
           '08　三边同除以负数，两个不等号都要反向。\n09　确定上下界和端点能否取到。\n'
           '10　判断上下界是否矛盾。\n11　比较两个下界的强弱。',
           '若两个条件都给出下界，取较大的下界。\n若上下界相等，只有两个条件都允许取等号时才有解。')

system('22（改编）', '连不等式同除以负数', '−3 < −2x − 5 ≤ 1', '[-3,-1)', '[−3, −1)',
       '三边同加 5。\n~2 < −2x ≤ 6\n三边同除以 −2，两个不等号都反向。\n~−1 > x ≥ −3\n按从小到大的顺序写成\n~−3 ≤ x < −1')

system(8, '上下界与端点', '4x − 2 ≤ 4\n~7x − 1 > −8', '(-1,3/2]', '(−1, 3/2]',
       '①　4x ≤ 6，得 x ≤ 3/2。\n②　7x > −7，得 x > −1。\n'
       '同时满足两个条件，得\n~−1 < x ≤ 3/2\n左端点 −1 不能取，右端点 3/2 可以取。')

system(17, '上下界矛盾', '5x − 2 ≤ 3x + 4\n~3x − 4 ≥ 2x + 1', 'empty', '∅', '①　2x ≤ 6，即 x ≤ 3。\n②　x ≥ 5。\n不可能同时不超过 3 又至少为 5，所以交集为空。')

system(14, '两个下界', '−3(x + 4) < 0\n~−1(3x − 1) ≤ 7', '[-2,inf)', '[−2, +∞)', '①　除以 −3，得 x + 4 > 0，即 x > −4。\n②　除以 −1，得 3x − 1 ≥ −7，即 x ≥ −2。\n满足第二条的数一定满足第一条，取 x ≥ −2。', True)
