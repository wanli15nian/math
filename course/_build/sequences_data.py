"""The sequence lessons, following the A1 textbook and exam syllabus."""


def D(title, definition, example, *, intro=''):
    return dict(kind='定义', title=title, body=f'{intro}<div class="callout">{definition}</div>{example}')


def P(title, statement, explanation, kind='定理'):
    return dict(kind=kind, title=title, body=f'<div class="callout formula">{statement}</div>{explanation}')


def M(title, body):
    return dict(kind='方法', title=title, body=body)


def Q(level, prompt, keys, answer, h1, h2, mistake, source='自编基础练习', purpose=''):
    return dict(kind='练习', text=prompt, keys=[str(k) for k in keys], solution=answer,
                hints=[h1, h2], mistake=mistake, source=source, level=level, purpose=purpose or level)


def F(prompt, keys, purpose, source='自编基础练习', level='简单题', *, reason=''):
    return dict(kind='练习', text=prompt, keys=[str(k) for k in keys],
                source=source, level=level, purpose=purpose, reason=reason)


def O(title, prompt, answer, purpose, *, short_answer, source='新增题', level='简单题'):
    return dict(kind='思考题', title=title, text=prompt, solution=answer,
                short_answer=short_answer, purpose=purpose, source=source, level=level)


def blank_page():
    return dict(kind='空白页', title='', body='')


def L(slug, title, subtitle, ids, pre, discussion, pages):
    return dict(slug=slug, title=title, sub=subtitle, ids=ids, pre=pre,
                discussion=discussion, pages=pages)


BOOK = '教材3'


def sum_rows(*rows):
    """Keep the first equals sign aligned as students read down the column."""
    return '<div class="sum-rows formula">' + ''.join(
        f'<div><span>{left}</span><span>{right}</span></div>' for left, right in rows
    ) + '</div>'


def expanded_pair(first, last, change):
    return (f'= {first} <span class="cancel">+ {change}</span> + {last} '
            f'<span class="cancel">− {change}</span> = {first} + {last}')


def progression_diagram(terms, *, geometric=False, pairing=''):
    operation, action = ('×q', '乘以公比 q') if geometric else ('+d', '加上公差 d')
    labels = []
    for i, term in enumerate(terms):
        adjacent = i + 1 < len(terms) and '…' not in (term, terms[i + 1])
        step = f'<span class="seq-step">{operation}</span>' if adjacent else ''
        labels.append(f'<span class="seq-term">{term}{step}</span>')
    kind = 'ap-pairs' if pairing else 'seq-intro'
    links = '<span class="ap-link"></span>' * 3 if pairing else ''
    return (f'<div class="seq-diagram {kind} formula" role="img" '
            f'aria-label="{pairing}从左到右，前一项{action}就得到后一项。">'
            + links + ''.join(labels) + '</div>')


FIRST_SEVEN = ['a₁', 'a₂', 'a₃', 'a₄', 'a₅', 'a₆', 'a₇']
GP_TERM_DIAGRAM = (
    '<div class="gp-term-range">' + progression_diagram(
        ['a<sub>m</sub>', 'a<sub>m+1</sub>', 'a<sub>m+2</sub>', '…',
         'a<sub>n−2</sub>', 'a<sub>n−1</sub>', 'a<sub>n</sub>'], geometric=True)
    + '<div class="gp-distance">从第 m 项到第 n 项，乘 n − m 次 q（n &gt; m）</div></div>')


def geometric_products():
    questions, expansions = [], []
    for terms, last in [
        (['q'], 'q²'),
        (['q', 'q²'], 'q³'),
        (['q', 'q²', 'q³'], 'q⁴'),
        (['q', 'q²', '⋯', 'q<sup>n−1</sup>'], 'q<sup>n</sup>'),
    ]:
        product = '(1 + ' + ' + '.join(terms) + ')(1 − q)'
        questions.append(f'<p>{product} = ？</p>')
        positive = ' + '.join(terms)
        negative = ' − '.join(terms)
        expansions.append(
            f'<div class="gp-product"><span>{product}</span>'
            '<div class="gp-expand"><span>=</span>'
            f'<span>1</span><span class="gp-common">+ {positive}</span><span></span>'
            f'<span></span><span class="gp-common">− {negative}</span><span>− {last}</span></div>'
            f'<span>= 1 − {last}</span></div>')
    return ('<div class="gp-products formula">' + ''.join(questions) + '</div>',
            '<div class="gp-work"><p>第一行乘 1，第二行乘 −q。上下相加，红色的项正好抵消。</p>'
            '<div class="formula">' + ''.join(expansions) + '</div></div>')


GP_PRODUCTS, GP_EXPANSIONS = geometric_products()
GP_SUM_TITLE = 'S = 1＋q＋⋯＋qⁿ⁻¹＝？'
GP_SUM_QUESTION = '怎样把中间这一长串项消掉？'
GP_PRODUCT_RULE = '<div class="formula">S(1 − q) = 1 − q<sup>n</sup></div>'
GP_POWER_RESULTS = (
    '<div class="callout formula">S = <span class="fraction"><span>1 − q<sup>n</sup></span>'
    '<span>1 − q</span></span>　（q ≠ 1 时）</div>'
    '<div class="callout formula">S = 1 + 1 + ⋯ + 1 = n　（q = 1 时）</div>')
GP_SUM_PROOF = (
    '<div class="gp-proof"><div class="formula">'
    'S<sub>n</sub> = a₁ + a₁q + a₁q² + ⋯ + a₁q<sup>n−1</sup>'
    '<br>　 = a₁(1 + q + q² + ⋯ + q<sup>n−1</sup>)</div>'
    '<p>括号里正是上一页的 S，所以 S<sub>n</sub> = a₁S。</p>'
    '<div class="formula">q ≠ 1 时，1 + q + q² + ⋯ + q<sup>n−1</sup> = '
    '<span class="fraction"><span>1 − q<sup>n</sup></span><span>1 − q</span></span></div>'
    '<p>q = 1 时，括号里有 n 个 1，和为 n。</p></div>')
GP_SUM_RESULTS = (
    '<div class="callout formula">S<sub>n</sub> = <span class="fraction">'
    '<span>a₁(1 − q<sup>n</sup>)</span><span>1 − q</span></span>　（q ≠ 1 时）</div>'
    '<div class="callout formula">S<sub>n</sub> = na₁　（q = 1 时）</div>')


AP_LAST = 'a<sub>n</sub>'
AP_MEAN = '<span class="fraction"><span>a₁ + a<sub>n</sub></span><span>2</span></span>'
AP_PAIRS = progression_diagram(
    ['a₁', 'a₂', 'a₃', '…', 'a<sub>n−2</sub>', 'a<sub>n−1</sub>', AP_LAST],
    pairing='首尾配对：第一项和末项，第二项和倒数第二项，第三项和倒数第三项。')
AP_PROOF = AP_PAIRS + sum_rows(
    ('a₁ + a<sub>n</sub>', '= a₁ + a<sub>n</sub>'),
    ('a₂ + a<sub>n−1</sub>', expanded_pair('a₁', AP_LAST, 'd')),
    ('a₃ + a<sub>n−2</sub>', expanded_pair('a₁', AP_LAST, '2d')),
    ('⋮', ''),
) + ('<div class="sum-mean">每一对的平均数都是 ' + AP_MEAN +
     '。如果中间还剩一项，它也等于这个平均数。</div>')
AP_SUM = 'S<sub>n</sub> = n × ' + AP_MEAN

PAIR_TITLE = '下标和相等，两项的和就相等'
PAIR_RULE = f'等差数列中，如果{PAIR_TITLE}。'
PAIR_MEAN = '<div class="formula pair-mean">a₄ = <span class="fraction"><span>a₁ + a₇</span><span>2</span></span></div>'
MIDDLE_RULE = '如果两项之间正好有一项居中，两项的平均数就是中间那一项。'
PAIR_EXAMPLE = progression_diagram(
    FIRST_SEVEN, pairing='第一项和第七项、第二项和第六项、第三项和第五项配对，中间剩下第四项。'
) + ('<div class="ap-identities formula">'
     '<div>1 + 7 = 2 + 6 = 3 + 5 = 4 + 4</div>'
     '<div>a₁ + a₇ = a₂ + a₆ = a₃ + a₅ = 2a₄</div></div>')
PAIR_BODY = (PAIR_EXAMPLE + f'<div class="callout">{PAIR_RULE}</div>'
             + PAIR_MEAN + f'<div class="callout">{MIDDLE_RULE}</div>')
PAIR_ASSUMPTIONS = '设 <span class="formula">{a<sub>n</sub>}</span> 为等差数列。'
PAIR_FORMULAS = (
    '<div class="callout">（1）m、n、p、q 都是非零自然数。'
    '<div class="formula">若 m + n = p + q，'
    '<span>则 a<sub>m</sub> + a<sub>n</sub> = a<sub>p</sub> + a<sub>q</sub>。</span></div></div>'
    '<div class="callout">（2）m、n、k 都是非零自然数。'
    '<div class="formula">若 m + n = 2k，'
    '<span>则 a<sub>k</sub> = <span class="fraction"><span>a<sub>m</sub> + a<sub>n</sub></span>'
    '<span>2</span></span>。</span></div></div>')

AP_FIRST_BLOCK = '<span class="ap-block formula">a₁</span>'
AP_DIFF_BLOCK = '<span class="ap-block ap-diff formula">+d</span>'
AP_SUM_QUESTION = (
    '<div class="ap-question"><div class="formula">S<sub>n</sub> = a₁ + a₂ + a₃ + ⋯ + a<sub>n</sub></div>'
    '怎样用首项 a₁、公差 d 和项数 n 计算 S<sub>n</sub>？</div>')
AP_STAIRCASE = (
    '<div class="ap-stairs formula">'
    + ''.join(f'<span>{term}</span><div>{AP_FIRST_BLOCK}{AP_DIFF_BLOCK * i}</div>'
              for i, term in enumerate(('a₁', 'a₂ = a₁ + d', 'a₃ = a₁ + 2d', 'a₄ = a₁ + 3d')))
    + '<span>⋮</span><div class="ap-skip">⋮</div>'
    '<span>a<sub>n</sub> = a₁ + (n − 1)d</span>'
    f'<div>{AP_FIRST_BLOCK}{AP_DIFF_BLOCK * 3}<span>⋯</span>{AP_DIFF_BLOCK}</div>'
    '<div class="ap-bracket">n − 1 个 d</div></div>')
AP_DIFF_COUNT = '<span class="fraction"><span>n(n − 1)</span><span>2</span></span>'
AP_SUM_STEPS = (
    '<div class="ap-counts">'
    '<div class="formula">S<sub>n</sub> = a₁ + (a₁ + d) + (a₁ + 2d) <span>+ ⋯ + [a₁ + (n − 1)d]</span>'
    '<div class="ap-regroup">= na₁ + [0 + 1 + 2 + ⋯ + (n − 1)]d</div></div>'
    f'<div>{AP_FIRST_BLOCK} 每行 1 个，合起来是 <span class="formula">na₁</span>。</div>'
    f'<div>{AP_DIFF_BLOCK} 各行有 <span class="formula">0，1，2，…，n − 1</span> 个。</div>'
    '<div class="formula">0 + 1 + 2 + ⋯ + (n − 1) <span>= n × '
    '<span class="fraction"><span>0 + (n − 1)</span><span>2</span></span>'
    f' = {AP_DIFF_COUNT}</span></div></div>')
AP_SUM_BY_DIFF = f'<span class="formula">S<sub>n</sub> = na₁ + {AP_DIFF_COUNT}d</span>'

LESSONS = [
L('01-sequences-and-terms', '数列的基本概念', '用项、通项、递推和前 n 项和描述数列', '4.1',
  '正整数、分数运算、整数次幂和一元一次方程。',
  [], [
    dict(kind='定义', title='数列 (Sequence)', body=(
        '<p class="formula" style="font-size:1.35em">4，7，10，13，…</p>'
        '<div class="callout">像这样按顺序排成一列的数叫<strong>数列</strong>。<br>'
        '其中每个数叫一<strong>项</strong>（term）。</div>'
        '<p>第 1 项是 4，记作 <span class="formula">a₁ = 4</span>。<br>'
        '第 2 项是 7，记作 <span class="formula">a₂ = 7</span>。<br>'
        '第 3 项是 10，记作 <span class="formula">a₃ = 10</span>。</p>'
        '<div class="callout"><strong class="formula">a<sub>n</sub></strong> 表示第 n 项，n 是项号（1，2，3，…）。<br>'
        '<strong class="formula">{a<sub>n</sub>}</strong> 表示整个数列。</div>')),
    dict(kind='定义', title='通项公式 (nth term)', body=(
        '<div style="display:grid;gap:clamp(.5rem,1.4vw,.9rem);'
        'font-size:clamp(19px,6vw,1em)">'
        '<p class="formula" style="font-size:1.35em;margin:0">4，7，10，…</p>'
        '<p style="margin:0">这个数列可以用下面的公式表示。</p>'
        '<div class="callout" style="margin:0;padding-block:.45em">'
        '<p class="formula" style="font-size:1.2em;margin-bottom:.25em">a<sub>n</sub> = 3n + 1</p>'
        '<p style="margin-top:.25em">这个公式就叫<strong>通项公式</strong>。</p>'
        '</div>'
        '<div style="margin-top:.5em">'
        '<p style="margin:.2em 0">求第 3 项，就把 n 换成 3。</p>'
        '<p class="formula" style="margin:.3em 0">a₃ = 3 × 3 + 1 = 10</p>'
        '</div>'
        '</div>')),
    Q('简单题','数列的通项公式为 a<sub>n</sub>=3n−1。<p>求 <span class="answer-group">a₁=___，</span><span class="answer-group">a₈=___。</span></p>',[2,23], '将 n＝1、8 分别代入通项公式，得 a₁＝3×1−1＝2，a₈＝3×8−1＝23。','a₈ 的下标是多少？','把 8 代入公式。','a₈ 指第8项，不能把下标当作项的值。',purpose='读懂通项公式'),
    F('已知 aₙ＝4n−3。<p>aₙ＝29 时，<span class="answer-group">n＝___。</span></p>', [8], '由项值反求项号', reason='令 4n−3＝29，解得 4n＝32，所以 n＝8。'),
    Q('简单题','数列 −1，1，−1，1，−1，1，… 依次按 −1、1 交替重复。<p>写出通项公式 <span class="answer-group">a<sub>n</sub>=___。</span></p>',['(-1)^n'],'(−1)¹=−1，(−1)²=1，(−1)³=−1；奇数次幂为−1，偶数次幂为1，所以 aₙ=(−1)ⁿ。','观察奇数下标、偶数下标分别是什么值。','想一想 −1 的不同整数次幂。','负数底数需要括号；检查 n=1 时的值为−1。',purpose='发现正负交替可以用幂表示'),
    dict(Q('简单题','数列的前几项为 2，5，10，17，26，…<p>写出一种可能的通项公式 <span class="answer-group">a<sub>n</sub>=___。</span></p>',['n^2+1'],'例如 aₙ=n²+1，各项与对应平方相差1。只给出前几项时，可能还有别的通项公式。','比较 1²、2²、3² 与各项。','差值都相同。','验证 n=1 时是2。',purpose='由前几项观察一种可能规律'),
         prefix=[2, 5, 10, 17, 26]),
    blank_page(),
    dict(kind='定义', title='递推公式 (Recurrence relation)', body=(
        '<div style="display:grid;gap:clamp(.5rem,1.4vw,.9rem);'
        'font-size:clamp(19px,6vw,1em)">'
        '<p class="formula" style="font-size:1.35em;margin:0">3，5，7，9，…</p>'
        '<p style="margin:0">这个数列可以这样表示。</p>'
        '<div class="callout" style="margin:0;padding-block:.45em">'
        '<p class="formula" style="display:flex;flex-wrap:wrap;gap:.1em .6em;'
        'font-size:clamp(19px,5.4vw,1.2em);margin-bottom:.25em">'
        '<span>a₁ = 3，</span><span style="white-space:nowrap">a<sub>n+1</sub> = a<sub>n</sub> + 2</span></p>'
        '<p style="margin:.25em 0">用前面的项算出后面的项。</p>'
        '<p style="margin-top:.25em">这个公式就叫<strong>递推公式</strong>。</p>'
        '</div>'
        '<div style="margin-top:.5em">'
        '<p class="formula" style="margin:.3em 0">a₁ = 3<br>'
        'a₂ = a₁ + 2 = 5<br>'
        'a₃ = a₂ + 2 = 7<br>'
        'a₄ = a₃ + 2 = 9</p>'
        '</div></div>')),
    Q('简单题',
      '已知一个数列的递推表示为 a₁=4，a<sub>n+1</sub>=a<sub>n</sub>+3（n≥1）。<p>（1）求 <span class="answer-group">a₂=___，</span><span class="answer-group">a₃=___，</span><span class="answer-group">a₄=___。</span></p><p>（2）写出同一个数列的通项公式 <span class="answer-group">a<sub>n</sub>=___。</span></p>',
      [7,10,13,'3*n+1'],
      '逐次加3，得到7、10、13。从第1项到第 n 项增加3共 n−1 次，因此 aₙ=4+3(n−1)=3n+1。递推公式和通项公式表示的是同一个数列。',
      '先用递推式写出前4项。','第 n 项在4的基础上加了几次3？','首项对应 n=1，两种表示应给出相同的项。',
      purpose='将递推表示改写为通项表示'),
    dict(kind='小结', title='数列的两种公式表示方法', body='<p>数列 3，5，7，9，… 可以用两种公式表示。</p><div class="callout"><p><strong>通项公式</strong></p><p class="formula">a<sub>n</sub>=2n+1（n≥1）</p><p><strong>递推公式</strong></p><p class="formula">a₁=3，a<sub>n+1</sub>=a<sub>n</sub>+2（n≥1）</p></div><p>通常都是给出递推公式，求通项公式。</p>'),
    blank_page(),
    D('前 n 项和 (Partial sum)',
      '<p>数列 a₁，a₂，… 的前 n 项和记作 S<sub>n</sub>：</p>'
      '<p class="formula">S<sub>n</sub>=a₁+a₂+…+a<sub>n</sub></p><p>约定 S₀=0（没有任何项的和）。</p>',
      '<p>数列 2，4，6，8，… 的前三项</p>'
      '<p class="formula">a₁ = 2<br>a₂ = 4<br>a₃ = 6</p>'
      '<p class="formula">S₃ = 2 + 4 + 6 = 12</p>'),
    F('数列的通项公式为 aₙ＝n<sup>2</sup>。<p>求 <span class="answer-group">S₅＝___。</span></p>',
      [55], '把项号 1 到 5 代入通项，再把五项相加', reason='S₅＝1²＋2²＋3²＋4²＋5²＝55。'),
    F('已知 a₁＝10，a<sub>n+1</sub>＝aₙ−2（n≥1）。<p>求 <span class="answer-group">S₄＝___。</span></p>',
      [28], '先由递推式得到前四项，再把它们相加', reason='按递推关系得到前四项 10、8、6、4，相加得 S₄＝28。'),
    blank_page(),
    P('通项与前 n 项和的关系', '<p>a<sub>n</sub>=S<sub>n</sub>−S<sub>n−1</sub>（n≥1）</p>', '<p>从前 n 项的和中减去前 n−1 项的和，就剩下第 n 项。</p><p>首项 a₁＝S₁。</p>'),
    Q('简单题','已知前 n 项和 S<sub>n</sub>=5n。<p>求通项公式 <span class="answer-group">a<sub>n</sub>=___。</span></p>',[5],'a₁＝S₁＝5。当 n≥2 时，aₙ＝5n−5(n−1)＝5，故所有项都等于 5。','写出 Sₙ₋₁。','将 5n 与 5(n−1) 相减。','通项可以是常数。',purpose='由前项和公式求通项'),
    F('已知数列的前 n 项和 S<sub>n</sub>=2<sup>n</sup>+3（n≥1）。<p>求通项 a<sub>n</sub>。</p><p>n＝1 时，a₁＝___。</p><p>n≥2 时，a<sub>n</sub>＝___。</p>',
      [5, '2^(n-1)'], '判断相邻和相减得到的式子能否用于首项',
      '数列讲义 1 第 3 页 易错纠偏第 2 题（原题）', '难题',
      reason='首项 a₁＝S₁＝5。从第 2 项起，aₙ＝Sₙ−Sₙ₋₁。两式相减时，常数 3 抵消，得到 2ⁿ−2ⁿ⁻¹＝2ⁿ⁻¹。'),
    F('已知数列 {aₙ} 的前 n 项和 Sₙ＝n²＋2n＋1，n 为正整数。<p>求 aₙ。</p><p>n＝1 时，a₁＝___。</p><p>n≥2 时，a<sub>n</sub>＝___。</p>', [4, '2*n+1'], '由前项和求通项并检查首项', '讲1:5:考点二考法全练第 1 题', '简单题',
      reason='首项为 S₁＝4。n≥2 时，Sₙ−Sₙ₋₁＝(n＋1)²−n²＝2n＋1。这个式子在 n＝1 时只得到 3，首项要单列。'),
    F('设数列 {aₙ} 满足<p>a₁＋3a₂＋…＋(2n−1)aₙ＝2n。</p><p>求 a₁＝___ 及通项公式 aₙ＝___。</p>', ['2', '2/(2n-1)'], '相邻加权和相减后除以系数', '讲1:4:考点二例 1（2）', '难题',
      reason='令 n＝1 得 a₁＝2。对 n≥2，减去前 n−1 项的对应等式，留下 (2n−1)aₙ＝2n−2(n−1)＝2。首项也符合。'),
    F('设 Sₙ 是数列 {aₙ} 的前 n 项和。已知 a₁＝3，对每个正整数 n 有<p>a<sub>n＋1</sub>＝2Sₙ＋3。</p><p>求 aₙ＝___。</p>', ['3^n'], '由含前项和的递推式求通项', '技巧:2:例 2', '难题',
      reason='n≥2 时，aₙ₊₁−aₙ＝2(Sₙ−Sₙ₋₁)＝2aₙ，故 aₙ₊₁＝3aₙ。另算 a₂＝2×3＋3＝9，也等于 3a₁。'),
    F('已知 aₙ＝2<sup>n</sup>，记数列 {aₙbₙ} 的前 n 项和为 Sₙ。若<p>(Sₙ−2)/2<sup>n＋1</sup>＋1＝n，</p><p>求数列 {bₙ} 的通项公式 bₙ＝___。</p>', ['n'], '由对应项乘积的和还原单项', '配1:4:综合 3', '难题',
      reason='先还原 Sₙ＝(n−1)·2ⁿ⁺¹＋2。n≥2 时作差得 aₙbₙ＝[2(n−1)−(n−2)]·2ⁿ＝n·2ⁿ。除以 2ⁿ，再检验 b₁＝S₁/2＝1。'),
    blank_page(),
    P('连续若干项的和', '<p>a<sub>m</sub>+a<sub>m+1</sub>+…+a<sub>n</sub>=S<sub>n</sub>−S<sub>m−1</sub></p>', '<p>例如，a₄+a₅+a₆=S₆−S₃。</p><p>即 S₆ 去掉前3项的和 S₃，剩下的就是后面几项的和。</p>', '命题'),
    Q('简单题','已知 S<sub>n</sub>=4n。<p>求 <span class="answer-group">a₅+a₆+…+a₁₂=___。</span></p>',[32],'a₅＋⋯＋a₁₂＝S₁₂−S₄＝4×12−4×4＝32。','求从第5项到第12项的和，要去掉前几项？','分别求 S₁₂ 和 S₄。','应减去 S₄，而非 S₅。',purpose='由前项和公式求一段和'),
    F('已知 a₇+a₈+a₉+a₁₀=18，S₁₀=42。<p><span class="answer-group">S₆=___。</span></p>', [24], '由一段和反求区间之前的和', reason='后四项之和为 S₁₀−S₆＝18，故 S₆＝42−18＝24。'),
  ]),

L('02-arithmetic-progressions', '等差数列', '通项公式与前 n 项和', '4.2',
  '第 01 课、一次方程和一元一次不等式。',
  [], [
    O('观察数列的规律', '<p>1，2，3，4，5，6，…</p><p>3，7，11，15，…</p><p>5，2，−1，−4，…</p><p>4，4，4，4，…</p><p>这四个数列有什么共同规律？</p>', '<p>第一列每次增加1。</p><p>第二列每次增加4。</p><p>第三列每次减少3。</p><p>第四列每项都相同。</p><p>每个数列中，相邻两项的差都是一个固定的数。</p>', '观察并发现固定的相邻项差',
      short_answer='相邻两项的差固定，分别为 1、4、−3、0。'),
    D('等差数列 (Arithmetic progression, AP)',
      '<p>如果一个数列中，后一项减去前一项，总是得到同一个数，这个数列就叫等差数列。</p>'
      '<p>这个数叫公差 (common difference)，记作 d。</p>',
      '<p>1，2，3，4，5，6，… 的公差是1。</p><p>3，7，11，15，… 的公差是4。</p>'
      '<p>5，2，−1，−4，… 的公差是−3。</p><p>4，4，4，… 的公差是0。</p>',
      intro=progression_diagram(FIRST_SEVEN)),
    F('等差数列 2，8，14，20，… 的公差 d=___，下一项是 ___。', [6, 26], '从相邻项求公差并补出下一项', reason='公差 d＝8−2＝6，下一项为 20＋6＝26。'),
    F('等差数列 11，7，3，−1，… 的公差 d=___，下一项是 ___。', [-4, -5], '按后一项减前一项求负公差', reason='公差 d＝7−11＝−4，下一项为 −1−4＝−5。'),
    F('已知数列 {aₙ} 中，a₁＝1，<p>aₙ＝a<sub>n−1</sub>＋<span class="fraction"><span>1</span><span>2</span></span>（n≥2）。</p>'
      '<p>前 9 项的和 S₉＝___。</p>', [27], '由递推关系逐项写出前九项并求和',
      '数列讲义 2 第 2 页 易错纠偏第 1 题',
      reason='从 1 开始，每次加 0.5。加 8 次就到第 9 项，a₉＝1＋8×0.5＝5。<br>'
             'S₉＝1＋1.5＋2＋2.5＋3＋3.5＋4＋4.5＋5＝27。'),
    Q('简单题','<p>等差数列 a₁=−2，公差 d=5，求 <span class="answer-group">a₄=___。</span></p><p>若 a<sub>n</sub>=38，则 <span class="answer-group">n=___。</span></p>',[13,9],'aₙ＝−2＋5(n−1)＝5n−7，所以 a₄＝13。令 5n−7＝38，解得 n＝9。','从首项到第4项走几步？','令通项等于38并解 n。','n−1 是相邻项之间的步数。',purpose='应用通项与求下标'),
    F('等差数列中，a₃＝−4，a₁₀＝24。<p>公差 d＝___，<span class="answer-group">首项 a₁＝___。</span></p>', [4,-12], '由两个已知项确定公差和首项', reason='a₁₀−a₃＝7d＝24−(−4)＝28，故 d＝4。a₁＝a₃−2d＝−12。'),
    F('等差数列中，a₄=19，a₁₀=1。<p>d=___，a₇=___。</p>', [-3, 10], '由两个已知项反求负公差和中间项', reason='6d＝a₁₀−a₄＝1−19＝−18，故 d＝−3。a₇＝19＋3×(−3)＝10。'),
    F('等差数列中，a₇=13，d=−3。<p>若 a<sub>n</sub>=25，则 n=___。</p>', [3], '由中间项向前寻找项号', reason='aₙ＝13−3(n−7)。令其等于 25，得 n−7＝−4，所以 n＝3。'),
    F('已知等差数列 −8，−3，2，7，… 。<p>求第 100 项 a₁₀₀=___。</p>', [487], '由前几项求公差并计算远项', '数列讲义 2 第 2 页 教材衍化第 1 题（原题）', reason='首项为 −8，公差为 5。因此 a₁₀₀＝−8＋99×5＝487。'),
    F('在等差数列中，a₄＝−3，a₅＝1。<p>首项 a₁＝___，<br>第一个正项是第 ___ 项。</p>', [-15,5], '由相邻项反推起点和符号变化', reason='d＝1−(−3)＝4，a₁＝−3−3×4＝−15。通项为 4n−19，令其大于 0 得 n＞19/4，最小正整数是 5。'),
    F('<div class="ap-minimum">已知数列 {aₙ} 中，a₃＝−13，<br>aₙ＝a<sub>n−1</sub>＋4（n＞1）。'
      '<p>（1）<span class="answer-group">a₁＝___，</span><span class="answer-group">a₂＝___，</span>'
      '<br>　　 aₙ＝___。</p>'
      '<p>（2）记前 n 项和为 Sₙ。<br>　　 当 n＝___ 时，Sₙ 最小。</p></div>',
      [-21, -17, '4n-25', 6], '由第三项反推首项，观察项的正负怎样影响前 n 项和',
      '数列讲义 2 第 13 页 综合题组练第 5 题',
      reason='（1）每往前走一步就减 4，得 a₂＝−17，a₁＝−21。<br>'
             '从第 1 项到第 n 项共加了 n−1 次 4，所以 aₙ＝−21＋4(n−1)＝4n−25。<br>'
             '（2）a₆＝−1，a₇＝3。前 6 项都是负数，越加和越小。从第 7 项起都是正数，越加和越大。所以 S₆ 最小。'),
    F('等差数列 {aₙ} 的前 n 项和为 Sₙ。<p>已知 a₂＋a₃＝10，S₆＝54。</p><p>公差 d＝___。</p>',
      [4], '比较相邻两项的和，由前六项和反推公差',
      '数列讲义 2 第 9 页 基础题组练第 1 题（单选转填空）', '难题',
      reason='把 a₂ 和 a₃ 同时往前移一项，两项各减 d。往后移一项，两项各加 d。<br>'
             'a₁＋a₂＝10−2d，<br>a₃＋a₄＝10＋2d，<br>a₅＋a₆＝10＋6d。<br>'
             '把这三行相加，S₆＝30＋6d＝54，所以 d＝4。'),
    F('设数列 {aₙ} 和 {bₙ} 都是等差数列，且 a₁＝25，b₁＝75，a₂＋b₂＝100。<p>则 a₃₇＋b₃₇＝___。</p>', [100], '发现两个数列对应项相加时公差恰好抵消', BOOK+' 第6讲 第54页 例题1(3)（单选转填空）', '难题', reason='令 cₙ＝aₙ＋bₙ，则 {cₙ} 为等差数列，首项为 100，第二项也为 100，故公差为 0，每项均为 100。'),
    Q('简单题','等差数列 a₁₀₀=100，d=2。<p>a₁₀=___</p><p>a₂₀=___</p><p>a₂₀₀=___</p><p>a₃₀₀=___</p>',[-80,-60,300,500],'由 aₙ＝a₁₀₀＋(n−100)d＝100＋2(n−100)，分别代入 10、20、200、300 得 −80、−60、300、500。','从第100项向前、向后分别怎样计算？','确定两个下标相差几步。','向前求项时要减去相应数量的公差。',purpose='从任意一项计算具体项'),
    dict(kind='定理', title='等差数列的通项公式', body=(
        '<div class="callout formula"><p>a<sub>n</sub>=a<sub>m</sub>+(n−m)d</p></div>'
        '<div class="callout"><p class="formula">a<sub>n</sub>=a₁+(n−1)d</p><p>实际上就是 m=1 时的特例。</p></div>')),
    dict(kind='定理', title='等差数列通项公式的一般形式', body=(
      '<div style="font-size:.9em">'
      '<p>例1　a₁=3，d=4。</p><p class="formula">a<sub>n</sub>=3+4(n−1)=4n−1</p>'
      '<p>例2　a₈=10，d=−2。</p><p class="formula">a<sub>n</sub>=10−2(n−8)=−2n+26</p>'
      '<p>例3　a₁=6，d=3。</p><p class="formula">a<sub>n</sub>=6+3(n−1)=3n+3</p>'
      '</div>'
      '<div class="callout"><p>都可以写成 <span class="formula">a<sub>n</sub> = An + B</span> 的形式。</p>'
      '<p>其中 A 和 B 都是常数，A实际上就是公差。</p></div>'),
      teacher=[
        ('例1', '<p>等差数列 a₁=3，d=4。写出并化简通项公式。</p>', 'aₙ＝4n−1', 'aₙ＝3＋4(n−1)＝4n−1。'),
        ('例2', '<p>等差数列 a₈=10，d=−2。写出并化简通项公式。</p>', 'aₙ＝−2n＋26', 'aₙ＝10−2(n−8)＝−2n＋26。'),
        ('例3', '<p>等差数列 a₁=6，d=3。写出并化简通项公式。</p>', 'aₙ＝3n＋3', 'aₙ＝6＋3(n−1)＝3n＋3。')]),
    M('反之',
      '<div class="callout"><p>已知 <span class="formula">a<sub>n</sub>=An+B</span>，那么 <span class="formula">a<sub>n</sub></span> 必然是等差数列。</p></div>'
      '<p>证明：</p>'
      '<p class="formula">a<sub>n+1</sub> − a<sub>n</sub> = [A(n + 1) + B] − (An + B) = A</p>'
      '<p>即前后两项的差是常数。</p>'),
    blank_page(),
    O('从 1 加到 99', '<p>怎样快速计算 1＋2＋3＋…＋98＋99？</p>' + sum_rows(
        ('1 + 99', '= 100'),
        ('2 + 98', '= 100'),
        ('3 + 97', '= 100'),
        ('⋮', ''),
        ('49 + 51', '= 100'),
        ('50', ''),
      ),
      '<div class="formula">100 = 2 × 50</div>'
      '<div class="formula">1 + 2 + … + 99 = 49 × 2 × 50 + 50 = 99 × 50 = 4950</div>',
      '探索快速求和方法', short_answer='4950。'),
    O('从 1 加到 n', '<p>怎样计算 1＋2＋3＋…＋n（n 为正整数）？</p>' + sum_rows(
        ('1 + n', '= 1 + n'),
        ('2 + (n − 1)', expanded_pair('1', 'n', '1')),
        ('3 + (n − 2)', expanded_pair('1', 'n', '2')),
        ('⋮', ''),
      ),
      '<div class="sum-mean">每一对的平均数都是 <span class="fraction"><span>1 + n</span><span>2</span></span>。'
      '如果中间还剩一项，它也等于这个平均数。</div>'
      '<div class="formula">1 + 2 + … + n = n × <span class="fraction"><span>1 + n</span><span>2</span></span>'
      ' = <span class="fraction"><span>n(n + 1)</span><span>2</span></span></div>',
      '由具体求和发现一般公式', short_answer='n(n＋1)/2。'),
    dict(kind='定理', title='等差数列的求和公式',
         body=AP_PROOF + '<div class="callout formula">' + AP_SUM + '</div>',
         teacher_kind='推导', teacher=[('等差数列的求和公式', '怎样用首尾配对推导等差数列的前 n 项和？',
                                       '<span class="formula">' + AP_SUM + '</span>', AP_PROOF)]),
    F('在等差数列 {aₙ} 中，<p>a₁＝4，a₅＝2。</p><p>S₅＝___。</p>',
      [15], '已知首项和第五项，直接求前五项和', '讲5:3:考点二考法全练第 1 题（用数列符号表述，单选转填空）',
      reason='前 5 项的首项是 4，末项是 2。由首尾配对求和公式，S₅＝5×(4＋2)÷2＝5×3＝15。'),
    Q('简单题','等差数列 a₁=−3，S₆=27。<p>a₆=___</p><p>d=___</p>',[12,3],'27＝6×(−3＋a₆)/2，故 a₆＝12。再由 a₆−a₁＝5d＝15 得 d＝3。','用首项和末项表示 S₆。','先求第6项，再求公差。','求和公式也可以反过来用。',purpose='由前项和反求末项和公差'),
    F('记 Sₙ 为等差数列 {aₙ} 的前 n 项和。<p>若 a₃＝5，a₇＝13，</p><p>则 S₁₀＝___。</p>', ['100'],
      '由两项求首项和第十项，再求和', '配2:2:基础 6', reason='d＝(13−5)/4＝2。首项 a₁＝5−2×2＝1，末项 a₁₀＝13＋3×2＝19，所以 S₁₀＝10×(1＋19)/2＝100。'),
    dict(kind='性质', title=PAIR_TITLE, body=PAIR_BODY,
         teacher_kind='推导', teacher=[(PAIR_TITLE,
             PAIR_EXAMPLE, '<div>' + PAIR_RULE + PAIR_MEAN + MIDDLE_RULE + '</div>',
             '从两端往里移一步，一项加 d，另一项减 d，和不变。三对的下标和都是 8，'
             '所以每一对的和都等于 a₄＋a₄＝2a₄。把 a₁＋a₇＝2a₄ 的两边同时除以 2，就得到 a₄＝(a₁＋a₇)/2。')]),
    dict(kind='性质', title='严格的数学语言表达：',
         body='<div class="ap-formal"><p>' + PAIR_ASSUMPTIONS + '</p>' + PAIR_FORMULAS + '</div>',
         teacher_kind='推导', teacher=[('下标和与中间项的数学表达',
             PAIR_ASSUMPTIONS + '分别写出 m＋n＝p＋q 和 m＋n＝2k 时各项之间的关系。',
             '<div class="ap-formal">' + PAIR_FORMULAS + '</div>',
             '<div><p>（1）aₘ＋aₙ＝2a₁＋(m＋n−2)d，aₚ＋a<sub>q</sub>＝2a₁＋(p＋q−2)d。'
             '当 m＋n＝p＋q 时，两式相等。</p>'
             '<p>（2）取 p＝q＝k，就有 aₘ＋aₙ＝aₖ＋aₖ＝2aₖ。两边除以 2 即得。'
             '若 m＋n 是奇数，两个下标的平均数不是整数，就没有正好居中的一项。</p></div>')]),
    F('已知等差数列 {aₙ} 中，<p>a₇＋a₉＝16，a₄＝1，</p><p>则 a₁₂＝___。</p>', [15],
      '由下标和相同直接换一对项', '主3:55:第 6 讲例题 2（1）',
      reason='因为 4＋12＝7＋9，所以 a₄＋a₁₂＝a₇＋a₉＝16。已知 a₄＝1，故 a₁₂＝16−1＝15。'),
    F('等差数列 {aₙ} 中，<p>a₃＋a₄＋a₅＋a₆＋a₇＝450。</p><p>求前 9 项和 S₉＝___。</p>', ['810'],
      '两段的中间项相同', '主3:55:第 6 讲例题 2（2）', reason='a₃＋a₇＝a₄＋a₆＝2a₅，所以 5a₅＝450，a₅＝90。前九项的中间项也是 a₅，故 S₉＝9a₅＝810。'),
    F('已知等差数列 {aₙ}，<p>a₂＋a₆＋a₁₀＋a₁₄＝56，</p><p>则 a₈＝___。</p>', [14],
      '把四项配成两对，求共同的中间项', '主3:55:第 6 讲例题 2（3）',
      reason='因为 2＋14＝6＋10＝8＋8，<br>所以 a₂＋a₁₄＝a₆＋a₁₀＝2a₈。<br>两对相加，4a₈＝56，故 a₈＝14。'),
    F('等差数列 {aₙ} 的前 n 项和为 Sₙ。<p>已知 a₂＋a₃＋a₄＝15。</p><p>求 S₅＝___。</p>', ['25'],
      '由三项的和求前五项和', '讲2:4:考点一跟踪第 1 题（删去多余条件）', reason='这三项的均值为 a₃＝15÷3＝5。前五项的中间项也是 a₃，故 S₅＝5a₃＝25。'),
    blank_page(),
    dict(kind='推导', title='Sₙ 的通项公式', body=AP_SUM_QUESTION + AP_STAIRCASE,
         teacher_kind='推导', teacher=[('把每一项拆开', AP_SUM_QUESTION + AP_STAIRCASE, AP_SUM_BY_DIFF,
             '每行都有一个 a₁。从第一行开始，每往下一行就多一个 d。第 n 行有 n−1 个 d，'
             '所以前 n 行共有 n 个 a₁ 和 0＋1＋…＋(n−1)＝n(n−1)/2 个 d。')]),
    dict(kind='定理', title='Sₙ 的通项公式',
         body=AP_SUM_STEPS + f'<div class="callout ap-result">{AP_SUM_BY_DIFF}</div>',
         teacher_kind='推导', teacher=[('Sₙ 的通项公式', '把图中的各行相加，a₁ 和 d 分别出现了多少次？',
                                      AP_SUM_BY_DIFF, AP_SUM_STEPS)]),
    Q('简单题','等差数列 a₁=4，d=3。<p>S₈=___</p>',[116],'S₈＝8×4＋8×7×3/2＝116。','已知首项、公差和项数。','直接代入求和公式。','公差项需要除以2。',purpose='已知首项和公差求和'),
    F('等差数列中，a₂=4，S₄=22，a<sub>n</sub>=28。<p>n=___。</p>', [10], '把前四项和写成含第二项与公差的式子', '数列讲义 2 第 4 页 考点一跟踪第 2 题（单选转填空）', '难题', reason='由 a₂＝4 得 a₁＝4−d。代入 S₄＝4a₁＋6d，得 4(4−d)＋6d＝22，解得 d＝3。再令 aₙ＝4＋3(n−2)＝28，得 n＝10。'),
    dict(kind='定理', title='等差数列前 n 项和的一般形式', body=(
      '<div style="font-size:.9em">'
      '<p>例1　a₁=2，d=4。</p><p class="formula">S<sub>n</sub>=2n+2n(n−1)=2n²</p>'
      '<p>例2　a₁=5，d=−2。</p><p class="formula">S<sub>n</sub>=5n−n(n−1)=−n²+6n</p>'
      '</div>'
      '<div class="callout"><p>等差数列的前 n 项和都能写成这种形式：</p><p class="formula">S<sub>n</sub>=An²+Bn</p><p>A、B 为常数</p></div>'),
      teacher_kind='例题', teacher=[
        ('例1', '<p>等差数列 a₁=2，d=4。写出并化简 Sₙ。</p>', 'Sₙ＝2n²', 'Sₙ＝2n＋2n(n−1)＝2n²。'),
        ('例2', '<p>等差数列 a₁=5，d=−2。写出并化简 Sₙ。</p>', 'Sₙ＝−n²＋6n', 'Sₙ＝5n−n(n−1)＝−n²＋6n。')]),
    M('反之',
      '<div class="callout"><p>已知 <span class="formula">S<sub>n</sub>=An²+Bn</span>，那么 <span class="formula">a<sub>n</sub></span> 必然是等差数列。</p></div>'
      '<p>证明：</p>'
      '<p class="formula">a<sub>n</sub>=S<sub>n</sub>−S<sub>n−1</sub><br>=An²+Bn−[A(n−1)²+B(n−1)]<br>=2An+B−A</p>'
      '<p>即通项具有等差数列的一般形式，公差为 2A。</p>'),
    Q('简单题','等差数列中，S₄=28，S₈=88。<p>求 S<sub>n</sub>=___。</p>',['n^2+3*n'],'设 Sₙ=An²+Bn。由16A+4B=28、64A+8B=88，得到 A=1、B=3，所以 Sₙ=n²+3n。','先写出前项和的一般形式。','把两个已知前项和代入，解方程组。','前项和的一般形式中没有独立常数项。',purpose='从两个前项和确定一般形式'),
  ]),

L('03-geometric-progressions', '等比数列', '公比、通项公式与前 n 项和', '4.3',
  '第 01、02 课、整数次幂、分数运算和简单的一元二次方程。', [], [
    O('观察下面的无穷数列',
      '<p>①　2，6，18，54，162，486，1458，…</p>'
      '<p>②　16，8，4，2，1，1/2，1/4，…</p>'
      '<p>③　1，−2，4，−8，16，−32，64，…</p>'
      '<p>④　−64，32，−16，8，−4，2，−1，…</p>'
      '<p>⑤　7，7，7，7，7，7，7，…</p>'
      '<p>有什么规律？</p>',
      '<p>① 每次乘 3。　② 每次乘 1/2。</p>'
      '<p>③ 每次乘 −2。　④ 每次乘 −1/2。<br>⑤ 每次乘 1，所以每一项都相同。</p>',
      '观察相邻两项之间的倍数关系', short_answer='每次乘的数依次为 3、1/2、−2、−1/2、1。'),
    D('等比数列 (Geometric progression, GP)',
      '<p>从第二项起，每一项除以前一项，商都是同一个非零常数，这样的数列叫等比数列。</p>'
      '<p>这个常数叫公比（common ratio），记作 q。</p>',
      '<p>例如，从 3 开始，每次乘 4。</p><p>3，12，48，192，768，3072，…</p>'
      '<p>12÷3＝48÷12＝192÷48＝⋯＝4</p><p>这个数列的公比是 4。</p>',
      intro=progression_diagram(FIRST_SEVEN, geometric=True)),
    F('等比数列 4，12，36，108，324，972，… 的公比 q＝___。', [3], '求相邻两项的商', reason='相邻两项的商为 12/4＝3，即公比为 3。'),
    F('等比数列 −5，−5，−5，−5，−5，−5，… 的公比 q＝___。', [1], '非零常数列的公比', reason='相邻两项的商为 (−5)/(−5)＝1，即公比为 1。'),
    F('等比数列 48，24，12，6，3，3/2，… 的公比 q＝___。', ['1/2'], '求分数公比', reason='相邻两项的商为 24/48＝1/2，即公比为 1/2。'),
    F('等比数列 3，−6，12，−24，48，−96，… 的公比 q＝___。', [-2], '辨认负公比', reason='相邻两项的商为 −6/3＝−2，即公比为 −2。'),
    F('观察下面两个无穷数列。'
      '<p>甲　3，6，9，12，15，18，…</p><p>乙　3，6，12，24，48，96，…</p>'
      '<p>甲、乙各是什么数列？</p><p>甲是 ___，乙是 ___。</p>', ['等差数列','等比数列'], '比较相同开头的两种变化规律',
      reason='甲每次加 3，相邻两项的差固定，所以是等差数列，公差为 3。乙每次乘 2，相邻两项的商固定，所以是等比数列，公比为 2。'),
    F('下面的数列每四项一组，不断重复。'
      '<p>1，−1，−1，1，1，−1，−1，1，…</p><p>这是等比数列吗？___</p>',
      ['不是'], '区分绝对值相同和公比相同',
      reason='第 2 项除以第 1 项得 −1，第 3 项除以第 2 项得 1。两个商不同。'),
    F('一个数列的首项是 5，从第二项起每一项都等于 0。'
      '<p>5，0，0，0，0，0，…</p><p>这是等比数列吗？___</p>', ['不是'], '检查相邻比是否有意义',
      reason='第 2 项除以第 1 项得 0，公比不能为 0。再往后，0÷0 也没有意义。'),
    F('判断正误。<p>等比数列中不存在数值为 0 的项。___</p>', ['正确'],
      '判断等比数列能否含有零项', '讲3:2:思考辨析（5）',
      reason='首项不能是 0，否则第二项除以首项没有意义。从第二项起，每一项都是前一项乘以非零的公比，所以也不会是 0。'),
    F('在 9 与 243 中间插入两个数，使这四个数成等比数列。'
      '<p>9，___，___，243。</p>', [27,81],
      '由三个相同的倍数关系补出中间两项', '讲3:2:教材衍化第 3 题',
      reason='从 9 到 243 连续乘了 3 次公比。<br>243÷9＝27＝3×3×3，所以公比是 3。'
      '<br>第二项是 9×3＝27，第三项是 27×3＝81。'),
    blank_page(),
    F('等比数列中，a₅＝96，q＝2。'
      '<p>a₄＝___</p><p>a₆＝___</p><p>a₂＝___</p><p>a₈＝___</p>',
      [48,192,12,768], '从第五项向前和向后求项', '自编基础练习（按要求仿照第 02 课第 13 题）',
      reason='从 a₅＝96 出发，向前一步除以 2，向后一步乘 2。'
      '<br>a₄＝96÷2＝48'
      '<br>a₆＝96×2＝192'
      '<br>a₂＝96÷2³＝12'
      '<br>a₈＝96×2³＝768'),
    dict(kind='定理', title='等比数列的通项公式', body=(
        GP_TERM_DIAGRAM +
        '<div class="callout formula"><p>a<sub>n</sub>=a<sub>m</sub>q<sup>n−m</sup></p></div>'
        '<div class="callout"><p class="formula">a<sub>n</sub>=a₁q<sup>n−1</sup></p><p>这是 m=1 时的特例。</p></div>'),
      teacher_kind='例题', teacher=[
        ('例 1　从首项出发', '等比数列 a₁＝2，q＝4。从首项到第 3 项、第 4 项分别乘几次 4？求 a₃ 和 a₄。',
         '分别乘 2 次和 3 次。a₃＝32，a₄＝128。', '从第 1 项到第 n 项要乘 n−1 次公比。<br>a₃＝2×4²＝32。<br>a₄＝2×4³＝128。'),
        ('例 2　从第 m 项出发', '等比数列 a₄＝12，q＝2。求 a₂、a₅ 和 a₇。', 'a₂＝3，a₅＝24，a₇＝96。',
         '从第 m 项到第 n 项，公比的指数是 n−m。<br>向前两步，a₂＝12×2<sup>−2</sup>＝12÷2²＝3。<br>向后一步，a₅＝12×2＝24。<br>向后三步，a₇＝12×2³＝96。'),
        ('例 3　公比为负数', '等比数列 a₆＝12，q＝−2。求 a₈ 和 a₃。', 'a₈＝48，a₃＝−3/2。',
         '向后两步，a₈＝12×(−2)²＝48。向前三步，a₃＝12÷(−2)³＝−3/2。')]),
    F('等比数列 a₅＝7，q＝1/3。用第 5 项写出通项公式 aₙ＝___。', ['7*(1/3)^(n-5)'], '用给定项作起点', reason='从第 5 项到第 n 项，公比的指数为 n−5。代入 aₙ＝a₅q<sup>n−5</sup>，得 aₙ＝7×(1/3)<sup>n−5</sup>。'),
    F('已知 aₙ＝−2<sup>n</sup>。求首项 a₁＝___，公比 q＝___。', [-2,2], '负号在幂外', reason='负号在幂外。把 −2<sup>n</sup> 写成 (−2)×2<sup>n−1</sup>，与 a₁q<sup>n−1</sup> 对照，得到 a₁＝−2，q＝2。'),
    F('已知 aₙ＝(−2)<sup>n</sup>。求首项 a₁＝___，公比 q＝___。', [-2,-2], '负号在幂内', reason='负号在括号内。把 (−2)<sup>n</sup> 写成 (−2)×(−2)<sup>n−1</sup>，得到 a₁＝−2，q＝−2。'),
    F('等比数列 a₆＝−4，q＝−1/2。<p>a₄＝___，a₉＝___。</p>', [-16,'1/2'], '从任意一项向两个方向计算', reason='从第 6 项出发，向前两步除以公比的平方，向后三步乘以公比的立方。<br>a₄＝(−4)÷(−1/2)²＝−16。<br>a₉＝(−4)×(−1/2)³＝1/2。'),
    F('等比数列 a₁＝2，q＝−2。若 aₙ＝−64，则 n＝___。', [6], '由项值与符号检查项号', reason='由 2(−2)^(n−1)＝−64 得 (−2)^(n−1)＝−32＝(−2)⁵，因此 n＝6。'),
    F('等比数列满足 a₃＝−12，a₄＝6。<p>q＝___，a₁＝___，aₙ＝___。</p>', ['-1/2',-48,'-48*(-1/2)^(n-1)'], '从相邻项恢复通项', reason='q＝a₄÷a₃＝6÷(−12)＝−1/2。<br>a₁＝a₃÷q²＝−12÷(1/4)＝−48。<br>所以 aₙ＝−48×(−1/2)<sup>n−1</sup>。'),
    blank_page(),
    O('乘以 (1 − q)，有什么规律？', GP_PRODUCTS, GP_EXPANSIONS,
      '从平方差出发，观察展开后哪些项会抵消', short_answer='依次为 1 − q²、1 − q³、1 − q⁴、1 − qⁿ。'),
    O(GP_SUM_TITLE, f'<p>{GP_SUM_QUESTION}</p>', GP_PRODUCT_RULE + GP_POWER_RESULTS +
      '<p>q ≠ 1 时，两边同除以 1 − q。q = 1 时，指数从 0 到 n−1，共有 n 个 1。</p>',
      '利用乘以 (1 − q) 的规律推导求和公式',
      short_answer='q ≠ 1 时，S = (1 − qⁿ)/(1 − q)；q = 1 时，S = n。', source=None),
    dict(kind='定理', title='等比数列的前 n 项和', body=GP_SUM_PROOF + GP_SUM_RESULTS,
         teacher_kind='推导', teacher=[('等比数列的前 n 项和', '已知首项 a₁ 和公比 q，怎样计算前 n 项和？',
             GP_SUM_RESULTS, GP_SUM_PROOF)]),
    F('等比数列 a₁＝6，q＝1。求 S₈＝___。', [48], '所有项相等时求和', reason='q＝1 时每项都为 6，所以 S₈＝8×6＝48。'),
    F('等比数列 a₁＝2，q＝3。求 S₄＝___。', [80], '代入有限和公式', reason='S₄＝2(1−3⁴)/(1−3)＝80。'),
    F('等比数列 a₁＝7，q＝−1。<p>S₆＝___，S₇＝___。</p>', [0,7], '比较抵消后有无剩余项', reason='公比为 −1，前两项是 7 和 −7。每两项相加为 0，所以 S₆＝0，S₇＝S₆＋7＝7。'),
    F('等比数列 a₁＝64，q＝1/2。求 S₆＝___。', [126], '公比在 0 与 1 之间', reason='S₆＝64[1−(1/2)⁶]/(1−1/2)＝126。'),
    F('等比数列 a₁＝2，q＝−2。求 S₅＝___。', [22], '负公比的奇数项和', reason='S₅＝2[1−(−2)⁵]/[1−(−2)]＝22。'),
    F('等比数列 a₁＝8，q＝1/2。<p>写出 aₙ＝___，Sₙ＝___。</p>', ['8*(1/2)^(n-1)','16*(1-(1/2)^n)'], '比较通项和前 n 项和的指数', reason='第 n 项从首项起乘了 n−1 次公比，所以 aₙ＝8×(1/2)<sup>n−1</sup>。<br>求和公式中的指数是 n，故 Sₙ＝8[1−(1/2)<sup>n</sup>]÷(1−1/2)＝16[1−(1/2)<sup>n</sup>]。'),
    F('等比数列 q＝2，S₅＝93。求 a₁＝___。', [3], '由有限和反求首项', reason='S₅＝a₁(2⁵−1)/(2−1)＝31a₁＝93，故 a₁＝3。'),
    F('等比数列 a₁＝2，q＝2，Sₙ＝62。求 n＝___。', [5], '由有限和反求项数', reason='62＝2(2ⁿ−1)，故 2ⁿ＝32，解得 n＝5。'),
    F('等比数列的前 n 项和为 Sₙ。<p>若 a₁＝1，S₃＝3/4，则 S₄＝___。</p>',
      ['5/8'], '从三项的和确定负公比，再补上第四项',
      '数列讲义 3 第 3 页，考点一例 1（1）', '难题', reason='S₃＝1＋q＋q²＝3/4，整理得 (q＋1/2)²＝0，所以 q＝−1/2。<br>第四项是 (−1/2)³＝−1/8，故 S₄＝3/4−1/8＝5/8。'),
    F('等比数列中，a₃＝7，前三项的和 S₃＝21。<p>写出公比 q 的所有可能值，从小到大填入 ___，___。</p>',
      ['-1/2', 1], '由第三项倒推前两项，检验常数列和符号交替的两种情形',
      '数列讲义 3 第 2 页，易错纠偏第 1 题（单选转填空）', '难题', reason='从第三项往前推，a₂＝7/q，a₁＝7/q²。由 S₃＝21 得 7/q²＋7/q＋7＝21。<br>两边乘以 q²/7，整理得 (2q＋1)(q−1)＝0。<br>q＝−1/2 时前三项为 28、−14、7，q＝1 时前三项都是 7，两种情况的和都是 21。'),
    F('等比数列的前 n 项和为 Sₙ。<p>若 a₁＝1/3，a₄²＝a₆，则 S₅＝___。</p>',
      ['121/3'], '将第四项和第六项用公比表示，约去非零的公比幂',
      '数列讲义 3 第 10 页，基础题组练第 6 题', '难题', reason='由 a₄²＝a₆ 得 (a₁q³)²＝a₁q⁵。因 a₁ 和 q 均非零，两边同除以 a₁q⁵，得 a₁q＝1，所以 q＝3。<br>S₅＝(1/3)×(1−3⁵)÷(1−3)＝121/3。'),
    F('等比数列中，对任意自然数 n，都有 a₁＋a₂＋⋯＋aₙ＝2<sup>n</sup>−1。'
      '<p>求 a₁²＋a₂²＋⋯＋aₙ²＝___。</p>',
      ['(4^n-1)/3'], '由前两项确定公比，再对平方后的等比数列求和',
      '教材3 第7讲 第63页 例题3（1）（单选转填空）', '难题', reason='a₁＝S₁＝1，a₂＝S₂−S₁＝3−1＝2，所以公比为 2。<br>各项平方后仍成等比数列，首项为 1，公比为 2²＝4。<br>故 a₁²＋a₂²＋⋯＋aₙ²＝(1−4<sup>n</sup>)÷(1−4)＝(4<sup>n</sup>−1)/3。'),
    F('已知等比数列的前 n 项和 Sₙ＝t×2<sup>n−1</sup>＋1。<p>求实数 t＝___。</p>',
      [-2], '由相邻前项和确定公比，再用求和公式反求参数',
      '教材3 第7讲 第64页 例题3（2）', '难题', reason='a₁＝S₁＝t＋1，a₂＝S₂−S₁＝t，a₃＝S₃−S₂＝2t。<br>等比数列的项非零，所以 t≠0，q＝a₃÷a₂＝2。<br>由求和公式，S₂＝(t＋1)(1−2²)÷(1−2)＝3(t＋1)。又 S₂＝2t＋1，解得 t＝−2。<br>检验时取 a₁＝−1，q＝2，得 Sₙ＝1−2<sup>n</sup>，与题设相符。'),
  ]),
]
