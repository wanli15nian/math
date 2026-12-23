"""第 7 章独立补充课。配套第 1、2 讲中尚未使用的题目。"""
from solving import NOTES, PPT, SET1, SET2, paragraphs, key, pair, task_html, slider

label = '补充课'
slug = '05-inequality-skills.html'
title = '不等式的基础技巧'
description = '比较根式、寻找反例、求相互制约的量的范围、分类讨论与换元'
styles = ('parabola.css', 'solving.css', 'inequality_skills.css')
script = ('solving.js', 'inequality_skills.js')
slides = [dict(id=1, kind='封面', title=title)]
groups, questions = [], []


def topic(name, english, caption, body, notes, ref, art=''):
    if groups:
        slides.append(dict(id=len(slides)+1, kind='休息', title='休息'))
    page = dict(id=len(slides)+1, title=name, english=english, kind='图解' if art else '知识点',
                caption=caption, body=body, notes=notes, ref=ref, art=art)
    groups.append(page)
    slides.append(page)


def exercise(target, source, pdf, reference, prompt, field, solution, proof, hard=False):
    n = len(questions)+1
    q = dict(id=len(slides)+1, num=n, title=f'第 {n:02} 题', kind='练习',
             menu=f'第 {n:02} 题 · {reference[:3]} PDF 第 {pdf} 页 · {source}',
             target=target, level='难' if hard else '简单', reference=reference,
             pdf=pdf, source=source, prompt=prompt, field=field, solution=solution, proof=proof)
    questions.append(q)
    slides.append(q)


def figure(scene):
    return f'<figure><svg data-skill="{scene}" viewBox="0 0 500 318" role="img"></svg></figure>'


topic('用平方差去掉根号', 'Rationalising the denominator', '分母有理化',
    paragraphs('''√5 − 2 与 √5 + 2 只有中间的符号不同。
    ~(√5 − 2)(√5 + 2) = 5 − 4 = 1''') +
    paragraphs('''分子和分母同乘 √5 + 2，分数的值不变。
    ~{1/√5 − 2} = {√5 + 2/(√5 − 2)(√5 + 2)}
    ~　　　 = √5 + 2''') +
    key('''把这样的两个式子称为共轭式。
    ~(√a − √b)(√a + √b) = a − b
    a、b 非负，作分母的因子不能为零。'''),
    '''相乘后，两个含根号的交叉项抵消。
    ~{1/√5 − 2} = {√5 + 2/5 − 4} = √5 + 2
    若分母是两个根式的和，改乘它们的差之前还要确认差不为零。
    把待比较的两式写成相同的形式后，消去公共项。''', (PPT,17))

exercise('分母有理化', '教材衍化 1', 2, NOTES,
    '''比较 A 和 B 的大小。
    ~A = {1/√2 − 1}
    ~B = √3 + 1''', 'A　□　B', '<',
    '''分子、分母同乘 √2 + 1。
    ~A = {√2 + 1/2 − 1}
    ~　= √2 + 1
    因为 2 < 3，所以 √2 < √3。
    两边同加 1，得到 A < B。''')

topic('举例、反例与证明', 'Counterexamples', '反例与证明',
    paragraphs('''检验“只要 a > b，就有 a² > b²”。''') +
    pair('''符合结论的例子
    ~2 > 1，4 > 1
    只验证了这一组数。''',
    '''推翻结论的反例
    ~−1 > −2，但 1 < 4
    这就说明原命题不成立。''') +
    key('''找反例时，先满足全部已知条件，再让结论失败。
    对严格不等式，两边相等也足够。'''),
    '''取 a = 2，b = 1，平方后有 4 > 1。
    取 a = −1，b = −2，平方后却有 1 < 4。
    取 a = 1，b = −1，平方后两边相等，这也是反例。
    用平方差找到缺少的条件。
    ~a² − b² = (a − b)(a + b)
    在 a > b 的前提下，a² > b² 当且仅当 a + b > 0。''', (PPT,23))

exercise('用反例排除错误结论', '基础题组练 4', 1, SET1,
    '''已知 a、b 为非零实数，且 a < b。
    下列不等式中哪一个一定成立？
    ~A.　a² < b²
    ~B.　ab² > a²b
    ~C.　{1/ab²} < {1/a²b}
    ~D.　{b/a} < {a/b}''', '选项', 'C',
    '''A　取 a = −2，b = −1，得到 4 > 1。
    B　取 a = −1，b = 1，得到 −1 < 1。
    C　a、b 都不为零，故 a²b² > 0。
    ~{1/ab²} < {1/a²b}
    两边同乘 a²b²，恰好得到已知条件 a < b。
    D　取 a = 1，b = 2，得到 2 > 1/2。''', hard=True)

topic('先固定一个量', 'Bounds with a shared variable', '相互制约的范围',
    paragraphs('''~1 ≤ a ≤ 4，a ≤ b ≤ 2a
    a 确定以后，b 的两个端点也确定了。''') +
    slider('a',1,4,2) + '<div class="readout" aria-live="polite"></div>' +
    key('''把 a ≤ b ≤ 2a 的三边都减去 a。
    ~0 ≤ b − a ≤ a
    让 a 取遍 [1, 4]，得到 0 ≤ b − a ≤ 4。'''),
    '''如果分别取 1 ≤ a ≤ 4 与 1 ≤ b ≤ 8，直接相减会得到 −3 ≤ b − a ≤ 7。
    其中 7 要求 b = 8 且 a = 1，这两个值不能同时出现。
    固定 a，差的范围是 [0, a]。
    a = 4 时让 b 从 4 变到 8，差就能取遍 [0, 4]。''', (SET1,3), figure('bounds'))

exercise('含关联条件的和', '综合题组练 1', 3, SET1,
    '''已知
    ~6 < a < 10
    ~{a/2} ≤ b ≤ 2a
    ~c = a + b
    求 c 的取值范围。''', 'c ∈', '(9,30)',
    '''把限制 b 的三边同加 a。
    ~3a/2 ≤ c ≤ 3a
    由 6 < a < 10 得
    ~9 < 3a/2 ≤ c ≤ 3a < 30
    两个端点都不能取到。
    还要验证区间内每个数都能取到。
    对 9 < c < 15，取 a = 2c/3，b = a/2。
    对 15 ≤ c ≤ 18，取 a = 8，b = c − 8。
    对 18 < c < 30，取 a = c/3，b = 2a。
    三种取法都满足题设。''', hard=True)

topic('连不等式中的公因子', 'Cases by sign', '公因子的正负',
    paragraphs('''~mx < m < 2m
    先只看右边两个量。
    ~m < 2m　⇔　0 < m''') +
    key('''确定 m 为正数后，三边才能直接同除以 m。
    ~x < 1 < 2''') +
    paragraphs('''公因子的符号不能确定时，分别讨论正、负、零。
    每种情况都要同时满足两边的条件。'''),
    '''m < 2m 两边减去 m 得 m > 0，已经排除了负数和零。
    所以原式等价于 m > 0 且 x < 1。
    若只问是否存在这样的 m，任取 m = 1 即可验证 x < 1 足够。
    若无法预先排除某一类符号，不能直接除以公因子。''', (SET1,4))

exercise('同时满足两条不等式', '综合题组练 4', 4, SET1,
    '''已知存在实数 a 满足
    ~ab² > a > ab
    求实数 b 的取值范围。''', 'b ∈', '(-inf,-1)',
    '''a = 0 时，三项相等，不符合严格不等式。
    a > 0 时，三边除以 a。
    ~b² > 1 > b
    b² > 1 要求 b < −1 或 b > 1。
    再与 b < 1 取交集，得到 b < −1。
    a < 0 时，三边除以 a，两个不等号都要反向。
    ~b² < 1 < b
    此时 −1 < b < 1 与 b > 1 矛盾。
    反过来，只要 b < −1，取 a = 1 就满足原式。''', hard=True)

topic('平方再开方', 'Principal square root', '平方根与绝对值',
    paragraphs('''根号表示非负的平方根。
    ~√(3²) = 3
    ~√((−3)²) = 3''') +
    slider('x',-4,4,-3) + '<div class="readout" aria-live="polite"></div>' +
    key('''~√(x²) = |x|
    若令 t = |x|，则 t ≥ 0，x² = t²。'''),
    '''在数轴上，x 与 −x 到原点的距离相同。
    x ≥ 0 时，√(x²) = x。
    x < 0 时，√(x²) = −x。
    式子里同时出现 x² 与 √(x²) 时，可以用同一个非负变量表示它们。''',
    (SET2,2), figure('root'))

exercise('代入定义后换元', '基础题组练 8', 2, SET2,
    '''对非负实数 a、b，定义
    ~a ⊙ b = √(ab) + a + b
    若 1 ⊙ k² < 3，求实数 k 的取值范围。''', 'k ∈', '(-1,1)',
    '''把 a = 1、b = k² 代入定义。
    ~√(k²) + 1 + k² < 3
    令 t = |k|，则 t ≥ 0。
    ~t² + t − 2 < 0
    ~(t + 2)(t − 1) < 0
    由于 t + 2 > 0，故 0 ≤ t < 1。
    还原为 |k| < 1，得到 −1 < k < 1。''', hard=True)

topic('把函数的输入看成整体', 'Substitution in inequalities', '从输入范围求解',
    paragraphs('''已知 f(t) > 0 的解集是 (−2, 4)。
    把 t 换成 −2x。
    ~f(−2x) > 0
    ~⇔ −2 < −2x < 4''') +
    key('''三边同除以 −2，再按从小到大排列。
    ~1 > x > −2
    ~−2 < x < 1'''),
    '''输入 t 从 −2 增加到 4 时，x = −t/2 从 1 减少到 −2。
    数轴上，原来的左端点对应新的右端点。
    如果原条件允许某个端点取等号，换元后仍在它对应的端点取等号。''',
    (SET2,1), figure('map'))

exercise('从正值区间推回输入范围', '基础题组练 4', 1, SET2,
    '''已知函数
    ~f(x) = (ax − 1)(x + b)
    不等式 f(x) > 0 的解集是 (−1, 3)。
    求不等式 f(−2x) < 0 的解集。''', '解集', '(-inf,-3/2)U(1/2,inf)',
    '''若 a = 0，函数是一次函数，正值区间不可能有两个有限端点。
    所以 f 是二次函数，两根为 −1 和 3。
    两根之间为正，两侧为负。
    ~f(t) < 0 ⇔ t < −1 或 t > 3
    代入 t = −2x，分别求解。
    ~−2x < −1　⇔　x > 1/2
    ~−2x > 3　⇔　x < −3/2
    合并两部分，两个端点都不能取到。''', hard=True)


def question(q, teacher=False):
    if q['field'] != '选项':
        return task_html(q, teacher)
    body = paragraphs(q['prompt'])
    if teacher:
        return body + '<p>选项　<span class="paperblank"></span></p>'
    return f'''<form class="compare letter">{body}
        <div class="field">选项 <label class="slot">
        <input aria-label="选项" maxlength="1" autocomplete="off" data-answer="{q['solution']}"><b></b></label></div>
        <div class="submit"><button>检查</button><span role="status">回车也可检查</span></div>
        <small>输入 A、B、C 或 D。</small></form>'''


def render(p):
    if p['id'] == 1:
        nav = ''.join(f'<a href="#p{t["id"]}"><small>{i:02}</small>{t["caption"]}</a>'
                      for i,t in enumerate(groups,1))
        return f'''<section id="p1" class="front" hidden><div><div class="type">第 7 章 · 补充课</div>
            <h1>{title}<small lang="en">Techniques for inequalities</small></h1>
            <nav>{nav}</nav></div>{figure('map')}</section>'''
    num = p.get('num','')
    cls = 'practice' if num else 'paired' if p['art'] else 'board'
    body = question(p) if num else p['body']
    return f'''<section id="p{p['id']}" data-num="{num}" class="{cls}" hidden><div>
        <div class="type">{p['kind']}</div><h1>{p['title']}<small lang="en">{p.get('english','')}</small></h1>
        {body}</div>{p.get('art','')}</section>'''


def teacher(book, link):
    nav = ''.join(f'<a href="#n{p["id"]}">{p["caption"]}</a>' for p in groups)
    html = [f'''<article id="teacher" hidden><a href="{slug}">← 学生课件</a>
        <h1>{title} · 参考答案</h1><nav>{nav}</nav>''']
    for p,q in zip(groups,questions,strict=True):
        src,page = p['ref']
        ref = link(dict(reference=src,pdf=page,source='讲解依据'))
        answer = q['solution'].replace('-','−').replace('U',' ∪ ').replace('−inf','−∞').replace('inf','+∞')
        if '□' in q['field']:
            answer = q['field'].replace('□',answer)
        html.append(f'''<div class="solution" id="n{p["id"]}">
            <h2>{p["title"]} <small>课件第 {p["id"]} 页</small></h2>
            {paragraphs(p["notes"])}{ref}<a href="{slug}#p{p["id"]}">返回讲解</a></div>
            <div class="solution" id="q{q["num"]}"><h2>{q["title"]} <small>课件第 {q["id"]} 页</small></h2>
            {question(q, True)}<h3>答案</h3>{key("~"+answer)}
            <h3>解析</h3>{paragraphs(q["proof"])}
            {link(q)}<a href="{slug}#p{q["id"]}">返回本题</a><a href="#teacher">回到目录 ↑</a></div>''')
    return ''.join(html)+'</article>'
