"""第 11 模块第 02 课《相消》，由 build_math_techniques.py 统一生成。"""
from html import escape
import re
from types import SimpleNamespace
from build_inequalities import lines, prompt
from linear_practice import LinearDeck

BEI = 'https://oem-ningxia.oss-cn-shenzhen.aliyuncs.com/cms/news/2020-02-18/_lYf_WQ2R7KlwDbII2uiTg.pdf'
COR = ('Corbettmaths · Difference Between Two Squares', 'https://corbettmaths.com/wp-content/uploads/2018/09/Difference-Between-Two-Squares-pdf.pdf#page=1')
MILNE = ('Academic Algebra · 印刷第 66 页', 'https://archive.org/details/academicalgebra00milnrich/page/66/mode/1up')
MILNE65 = ('Academic Algebra · 印刷第 65 页','https://archive.org/details/academicalgebra00milnrich/page/65/mode/1up')



def book(page):
    return (f'《学习之友》七下 · §1.5 · 印刷第 {page} 页', f'{BEI}#page={page+6}')


def cover():
    shapes = ''.join(f'<circle cx="{x}" cy="{y}" r="12" fill="{color}"/>'
                     for y,color,xs in [(56,'#69ac90',range(102,319,36)),
                                        (119,'#08755e',range(66,355,36)),
                                        (182,'#c36939',range(30,391,36))]
                     for x in xs)
    shapes += '<path d="M210 24v190" stroke="#155a4e" stroke-dasharray="4 5" stroke-width="2"/>'
    return f'<figure><svg viewBox="0 0 420 255" aria-hidden="true"><g font-size="18" fill="#32685e" text-anchor="middle">{shapes}</g></svg></figure>'


def work(p):
    return p.get('work_html') or radicals(lines(p['proof']))


def answer(p):
    return p.get('answer_html') or radicals(p['answer'])


class Cancellation(LinearDeck):
    chapter = 11
    styles = ('inequalities.css', 'cancellation.css')
    script = ('inequalities.js', 'cancellation.js')

    category = '基础过关'

    def page(self, name, html, guide, menu=None, *, layout='discovery'):
        self.lesson(name, '', html, layout=layout)
        p = self.pages[-1]
        p.update(guide_note=guide, menu=menu or name)
        p['kind'] = '观察' if not menu else '知识点'

    def task(self, ref, number, target, expression, result, proof, *, mode='expand',
             question='', worked=False, feedback='', display=''):
        number_mode = mode == 'number'
        action = question or {'number':'计算', 'expand':'展开并化简', 'factor':'分解因式', 'paper':'计算'}[mode]
        text = f'{action}\n~' + ('{式}' if display else expression)
        keys = ''
        if number_mode:
            text += '\n=判断　?' if result in ('是','否') else '\n=结果　?'
            keys = result
        origin = dict(web=ref) if ref else dict(local_source=number)
        self.ask(number, target, text, keys, result, proof, worked=worked, formula=display, **origin)
        q = self.questions[-1]
        q.update(mode=mode, expression=expression, action=action, feedback=feedback)

    def render(self, p):
        # Keep the shared course shell, adding algebra controls only in this module.
        from build_inequalities import slide
        common = SimpleNamespace(**vars(self), chapter=self.chapter, toc=self.toc)
        if p['kind'] == '封面':
            return slide(common, p)
        if 'num' not in p:
            if p['layout'] == 'formula-summary':
                return (f'<section id="p{p["id"]}" aria-label="{escape(p["title"])}" hidden>'
                        f'{p["body"]}</section>')
            return (f'<section id="p{p["id"]}" hidden><div class="tag">{p["kind"]}</div>'
                    f'<h1>{p["title"]}</h1><div class="discovery">{p["body"]}</div></section>')
        i, n = p['id'], p['num']
        if p['mode'] == 'number':
            html = slide(common, p)
            return html.replace('<form>', f'<form data-wrong-feedback="{escape(p["feedback"])}">')
        expr = f'<p>{p["action"]}</p><p class="expr">{p["expression"]}</p>'
        if p['mode'] == 'paper':
            body = prompt(p) + '<p class="note">请在纸上写出你的思路。</p>'
        else:
            letters = sorted(set(p['expression']) & set('abcdefghijklmnopqrstuvwxyz'))
            symbols = letters + ['+', '−', '²', '^', '(', ')']
            keys = ''.join(f'<button type="button" data-char="{s}">{s}</button>' for s in symbols)
            body = f"""{expr}<div class="algebra" data-mode="{p['mode']}" data-result="{p['answer']}"
            data-feedback="{escape(p['feedback'])}">
            <input aria-label="代数式答案" autocomplete="off" spellcheck="false" maxlength="90" placeholder="写出结果">
            <div class="symbols" role="group" aria-label="输入符号">{keys}</div>
            <div class="submit"><button type="button" class="check-it">检查本题</button>
            <span role="status" aria-live="polite"></span></div></div>"""
        if p['worked'] or p['mode'] == 'paper':
            body += f"""<details><summary>查看答案</summary><div class="work">{work(p)}
            <div class="box">{answer(p)}</div></div></details>"""
        return f"""<section id="p{i}" data-num="{n}" hidden><div class="tag">{p["kind"]}</div>
        <h1>{p["title"]}</h1>{body}</section>"""

    def teacher(self, _, link):
        nav = ''.join(f'<a href="#q{q["num"]}">{q["num"]:02}</a>' for q in self.questions)
        parts = [f'<article hidden id="teacher"><a href="{self.slug}">← 学生课件</a>'
                 f'<h1>{self.title} · 参考答案</h1><nav>{nav}</nav>']
        for p in self.pages:
            q = 'num' in p
            anchor = 'q'+str(p['num']) if q else 'n'+str(p['id'])
            parts.append(f'<article id="{anchor}"><small>第 {p["id"]} 页</small><h3>{p["title"]}</h3>')
            if q:
                parts.append(prompt(p,True)+f'<div class="box">{answer(p)}</div>'
                             f'<h4>解析</h4>{work(p)}')
            else:
                parts.append(p['body'])
                if p['guide_note']:
                    parts.append('<h4>讲评</h4>'+lines(p['guide_note']))
            parts.append(f'<div class="ref">{link(p) if q else ""}<a href="{self.slug}#p{p["id"]}">返回这一页</a>'
                         '<a href="#teacher">回到目录 ↑</a></div></article>')
        return ''.join(parts)+'</article>'


deck = Cancellation('02-cancellation.html', '相消', 'Cancellation',
                '从平方差公式出发，在整式、根式和分式中找出能互相抵消的项。', cover())
deck.task(book(15),'课内 2','相距中点 1','49 × 51','2499',
           '把 49 看成 50 少 1，51 看成 50 多 1。\n~50 × 51 − 51 = 2550 − 51 = 2499', mode='number',worked=True)
deck.task(MILNE,'62','展开后中间两项抵消','95 × 105','9975',
           '把 95 和 105 分别写成 100 − 5 和 100 + 5。\n~(100 − 5)(100 + 5)\n~= 100² + 100 × 5 − 5 × 100 − 5²\n中间的 +100 × 5 和 −5 × 100 正好抵消。\n~10000 − 25 = 9975',mode='number')
deck.page('拆一块，补一块','''<div class="derivation">
<div>95 × 105</div>
<div>(100 <span class="take">− 5</span>)(100 <span class="give">+ 5</span>)</div>
<div>100² <span class="give cancel">+ 100 × 5</span> <span class="take cancel">− 5 × 100</span> − 5²</div>
<div>10000 − 25</div>
<div>9975</div></div>''',
           '补上的 100 × 5 和拆下的 5 × 100 正好抵消。最后一项来自 (−5) × 5，所以还要减 25。')
deck.page('平方差公式','''<p>用 <b>m</b> 表示中间的数，用 <b>d</b> 表示两边各离它多远。</p>
<div class="box identity">(m − d)(m + d) = m² − d²</div>
<details><summary>代数推导过程</summary><div class="derivation">
<div>(m <span class="take">− d</span>)(m <span class="give">+ d</span>)</div>
<div>m² <span class="give cancel">+ md</span> <span class="take cancel">− md</span> − d²</div>
<div>m² − d²</div></div>
<p>这个等式对任意实数 m、d 都成立。</p></details>''',
           '这里的 +md 和 −md 对应上一页的 +100 × 5 和 −5 × 100。若孩子自己认出这是同一个关系，告诉他：“你的数学直觉就是数学本质。”',menu='平方差公式')
deck.task(book(13),'课内 6','把乘积看成一个数','(ab + 1)(ab − 1)','a²b² − 1',
           '中间的数是 ab。\n~(ab)² − 1² = a²b² − 1',feedback='中间的数是整个 ab。平方时，两个因数都要平方。')
deck.task(book(14),'课内 11（1）','两个量都有系数','(2a − 3b)(2a + 3b)','4a² − 9b²',
           '相同的部分是 2a，变号的部分是 3b。\n~(2a)² − (3b)² = 4a² − 9b²',feedback='检查两个系数是否也各自平方了。')
deck.task(book(15),'课后 9','把四次方看成整体','(a⁴ + b)(a⁴ − b)','a⁸ − b²',
           '把 a⁴ 整体平方，就是两个 a⁴ 相乘。\n~(a⁴)² − b² = a⁸ − b²')
deck.task(MILNE65,'36','把 y + c 看成一个数','(y + c + d)(y + c − d)','y² + 2yc + c² − d²',
           '两个括号里都有 y + c，一个加 d，一个减 d。\n~原式 = (y + c)² − d²\n~　　 = y² + 2yc + c² − d²',worked=True)
deck.task(MILNE65,'35','把 c + d 看成一个数','(y + c + d)(y − c − d)','y² − c² − 2cd − d²',
           '后一个括号里的 c 和 d 都变了号。\n~y − c − d = y − (c + d)\n~原式 = y² − (c + d)²\n~　　 = y² − (c² + 2cd + d²)\n~　　 = y² − c² − 2cd − d²',
           feedback='再看第二个括号，哪些项变了号？')

deck.task(book(13),'课内 8','负数也能作整体','(−2x + y)(−2x − y)','4x² − y²',
            '相同的部分是 −2x。\n~(−2x)² − y² = 4x² − y²',feedback='看清两个括号中相同的那一项。负数平方后符号怎样变化？')
deck.task(book(14),'课内 11（2）','辨认变号的量','(−p + q)(−p − q)','p² − q²',
            '两个括号里的 −p 都没变，q 变号。\n~(−p)² − q² = p² − q²')
deck.task(book(15),'课后 2','连续认出同一个关系','(x + 1)(x − 1)(x² + 1)','x⁴ − 1',
            '前两个括号的积是 x² − 1。\n~(x² − 1)(x² + 1) = (x²)² − 1\n这样就连续用了两次同一个关系。')


def factor(n, target, expr, ans, proof, **props):
    deck.task(COR, 'Workout · '+n, target, expr, ans, proof, mode='factor',**props)
factor('1(s)','两个平方都有系数','9x² − 4y²','(3x − 2y)(3x + 2y)',
       '两项分别是 3x 和 2y 的平方。\n~(3x)² − (2y)² = (3x − 2y)(3x + 2y)')
factor('2(a)','先提公因式','2x² − 32','2(x − 4)(x + 4)',
       '两项都含有因数 2。\n~2x² − 32 = 2(x² − 16)\n括号里还可以写成 (x − 4)(x + 4)。',feedback='先检查有没有漏掉公因数，再看括号里能否继续分解。')
factor('3(e)','把平方看成一个数','h² − p⁴','(h − p²)(h + p²)',
       'p⁴ 是 p² 的平方。\n~h² − (p²)² = (h − p²)(h + p²)')
factor('3(b)','分解两次','y⁴ − 16','(y − 2)(y + 2)(y² + 4)',
       '先把 y² 和 4 作为两个数。\n~y⁴ − 16 = (y² − 4)(y² + 4)\n其中 y² − 4 = (y − 2)(y + 2)。\ny² + 4 在整系数范围内不能再分解。')
deck.task(book(15),'课后 10','从和与差求值','½a² − ½b²','-6',
            '已知的和与差相乘，正好得到 a² − b²。\n~a² − b² = 4 × (−3) = −12\n再取一半，得到 −6。',mode='number',question='已知 a + b = 4，a − b = −3。求下式的值。',worked=True)

for exercise in deck.questions:
    exercise['title'] += '（口算）'

deck.contents = [(2, '平方差公式')]


def section(title):
    deck.slides.append(dict(kind='休息', title='休息', id=len(deck.slides)+1))
    deck.contents.append((len(deck.slides)+1, title))


section('加减相消')

deck.page('加减相消', '''<div class="derivation powers">
<div>(1 − q)(1 + q + q² + ⋯ + q<sup>n</sup>)</div>
<div>1 <span class="give cancel">+ q</span> <span class="give cancel">+ q²</span> <span class="give cancel">+ ⋯</span> <span class="give cancel">+ q<sup>n</sup></span>
<span class="negative-powers"><span class="take cancel">− q</span> <span class="take cancel">− q²</span> <span class="take cancel">− ⋯</span> <span class="take cancel">− q<sup>n</sup></span> − q<sup>n+1</sup></span></div>
<div>1 − q<sup>n+1</sup></div>
</div>''', '')

MILNE102 = ('Academic Algebra · 印刷第 102 页', 'https://archive.org/details/academicalgebra00milnrich/page/102/mode/1up')
CUBES = ('《学习之友》七下 · 印刷第 13 页', BEI+'#page=19')
CHAIN = ('《数学同步练习册》七下 · 印刷第 78 页', 'https://dianzijiaocai.oss-cn-beijing.aliyuncs.com/ShuXue/JiaoFu/%E6%95%B0%E5%AD%A6%E5%90%8C%E6%AD%A5%E7%BB%83%E4%B9%A0%E5%86%8C7%E5%B9%B4%E7%BA%A7%E4%B8%8B%E5%86%8C.pdf#page=83')
TUP = ('清华大学出版社《管理类联考数学高分突破》印刷第 5 页', 'https://www.tup.tsinghua.edu.cn/upload/books/yz/079013-01.pdf#page=26')
ROOT = ('2019 广东初二期中 · 二次根式', 'https://dfiles.jiajiaoban.com/ohr/2021/01/19/164832_60069ce065877.pdf#page=9')

deck.task(MILNE102,'§133 第 9 题','从首尾两项还原乘积','a⁷ − 1','(a − 1)(a⁶ + a⁵ + a⁴ + a³ + a² + a + 1)',
          '把上一页的等式从右往左读。要留下 a⁷，括号里最高次是 a⁶。\n~(1 − a)(1 + a + ⋯ + a⁶) = 1 − a⁷\n两边都变号，就得到 a⁷ − 1 的分解。',mode='factor',worked=True)
deck.task(MILNE102,'§132 第 7 题','把负数放进变量','1 + x⁵','(x + 1)(x⁴ − x³ + x² − x + 1)',
          '五次方保留负号，所以 1 + x⁵ = 1 − (−x)⁵。\n把 q 换成 −x，中间的幂就会正负交替。\n~(1 + x)(1 − x + x² − x³ + x⁴) = 1 + x⁵',mode='factor')
deck.task(CUBES,'第 15 题（2）','相消后留下两项','(a − b)(a² + ab + b²)','a³ − b³',
          '分别用 a 和 −b 乘第二个括号。\n~a³ + a²b + ab²\n~　 − a²b − ab² − b³\n两行相加，只剩 a³ − b³。')
deck.task(CUBES,'第 15 题（1）','换符号后的相消','(a + b)(a² − ab + b²)','a³ + b³',
          '上一题中的 b 换成 −b，平方项不变，奇次项变号。\n~a³ − (−b)³ = a³ + b³')
deck.page('立方和与立方差公式', '''<dl class="cube-identities">
<div><dt>立方和</dt><dd><span>a³ + b³</span> <span>=</span> <span>(a + b)(a² − ab + b²)</span></dd></div>
<div><dt>立方差</dt><dd><span>a³ − b³</span> <span>=</span> <span>(a − b)(a² + ab + b²)</span></dd></div>
</dl>''', '', layout='formula-summary')
deck.task(MILNE102,'§133 第 11 题','把平方当作整体','x⁶ − y³','(x² − y)(x⁴ + x²y + y²)',
          'x⁶ 也是一个数的立方。\n~x⁶ − y³ = (x²)³ − y³\n把第 18 题倒过来用，a 换成 x²，b 换成 y。',mode='factor')
deck.task(CHAIN,'开阔视野 · 连锁反应','补上一个值为 1 的因数','(2 + 1)(2² + 1)(2⁴ + 1)(2⁸ + 1)(2¹⁶ + 1)(2³² + 1)','2⁶⁴ − 1',
          '第一个括号前缺一个 2 − 1。它恰好等于 1，补上不改变乘积。\n~(2 − 1)(2 + 1) = 2² − 1\n~(2² − 1)(2² + 1) = 2⁴ − 1\n每乘一个括号，指数就翻一倍。\n~(2³² − 1)(2³² + 1) = 2⁶⁴ − 1',mode='paper',question='不用计算器，化简下式。')

def frac(top, bottom):
    return f'<span class="frac"><span>{top}</span><span>{bottom}</span></span>'


def radicals(text):
    def root(m):
        tag = 'mn' if m[1].isdigit() else 'mi'
        return f'<math><msqrt><{tag}>{m[1]}</{tag}></msqrt></math>'
    text = text.replace('√(n + 1)', '<math><msqrt><mi>n</mi><mo>+</mo><mn>1</mn></msqrt></math>')
    return re.sub(r'√([0-9]+|[abn])', root, text)


def reciprocal_sum(*denominators):
    parts = []
    for i, d in enumerate(denominators):
        term = '⋯' if d == '⋯' else frac('1', radicals(d))
        parts.append('<span>'+(' + ' if i else '')+term+'</span>')
    return '<span class="series">'+''.join(parts)+'</span>'

ODD = ('Math by First Principles · Telescoping Sums', 'https://mathbyfirstprinciples.org/intro-to-algebra/sequences-and-series/telescoping/practice/5/')
JEE = ('JEE Main 2021 · Sequence and Series', 'https://files.mathbyiiserite.com/2025/07/Sequence-Series-Solution-PYQ.pdf#page=139')

section('根式相消')
deck.page('根式相消', radicals(f'''<div class="identity">(a + b)(a − b) = a² − b²</div>
<div class="box identity conjugate">(√(n + 1) + √n)(√(n + 1) − √n) = 1</div>
<div class="box identity conjugate">{frac('1','√(n + 1) + √n')} = √(n + 1) − √n</div>
<p class="note">n 为非负整数。</p>'''),
          '把平方差公式中的 a 和 b 分别换成 √(n + 1) 和 √n，平方后相减得到 (n + 1) − n = 1。',menu='根式相消')

deck.task(ROOT,'第 12 题（1）','相邻整数的平方根','1/(√6 + √5)，1/(√100 + √99)','√6 − √5，10 − √99',
          '6 − 5 和 100 − 99 都是 1。把分母中的加号换成减号，和与差的乘积就是 1。\n~(√6 + √5)(√6 − √5) = 1\n~(√100 + √99)(√100 − √99) = 1',
          mode='paper',question='分别化简下列两式。',display=radicals(f"{frac('1','√6 + √5')}　，　{frac('1','√100 + √99')}"))
deck.task(ROOT,'第 12 题（3）· 改为前 n 项求和','根式相消后留下首尾','1/(√2 + 1) + 1/(√3 + √2) + 1/(√4 + √3) + ⋯ + 1/(√(n + 1) + √n)','√(n + 1) − 1',
          '每一项的分母乘以相应的差，结果都是 1。\n~(√2 − 1) + (√3 − √2) + (√4 − √3) + ⋯ + (√(n + 1) − √n)\n中间各项一正一负，抵消后只剩最后的 √(n + 1) 和最初的 −1。',
          mode='paper',question='设 n 为正整数，求下列 n 项的和。',display=reciprocal_sum('√2 + 1','√3 + √2','√4 + √3','⋯','√(n + 1) + √n'))

section('分式相消')
deck.task(None,'家长提供的引导题','相邻两个倒数相减','1/n − 1/(n − 1)','−1/[n(n − 1)]',
          '通分后，分子是 (n − 1) − n = −1。',mode='paper',question='设 n 是大于 1 的整数，化简下式。',
          display=f"{frac('1','n')} − {frac('1','n − 1')}")
deck.questions[-1].update(
    work_html=f"""<div class="eq">{frac('1','n')} − {frac('1','n − 1')} = {frac('(n − 1) − n','n(n − 1)')}</div>""",
    answer_html=f"""<div class="eq">{frac('1','n')} − {frac('1','n − 1')} = −{frac('1','n(n − 1)')}</div>
    <div class="eq">{frac('1','n − 1')} − {frac('1','n')} = {frac('1','n(n − 1)')}</div>""")
deck.task(TUP,'题型 2 · 例 3','把乘积的倒数拆成差','1/(1×2) + 1/(2×3) + 1/(3×4) + ⋯ + 1/(10×11)','10/11',
          '试着把 1/2 − 1/3 通分，分子正好是 3 − 2 = 1。\n~1/[k(k + 1)] = 1/k − 1/(k + 1)\n~(1 − 1/2) + (1/2 − 1/3) + ⋯ + (1/10 − 1/11)\n相邻两项抵消，剩下 1 − 1/11。',mode='number',worked=True,
          display=reciprocal_sum('1 × 2','2 × 3','3 × 4','⋯','10 × 11'))
deck.task(ODD,'练习 2 · 第 8 题','分母两个因数相差 2','1/(3×5) + 1/(5×7) + 1/(7×9) + ⋯ + 1/(99×101)','49/303',
          '1/3 − 1/5 通分后是 2/(3 × 5)，恰好是第一项的两倍。\n~原式 ＝ ½ [(1/3 − 1/5) + ⋯ + (1/99 − 1/101)]\n~＝ ½ (1/3 − 1/101) ＝ 49/303',
          mode='number',display=reciprocal_sum('3 × 5','5 × 7','7 × 9','⋯','99 × 101'),
          feedback='把 1/3 − 1/5 通分，检查分子是多少。')
deck.task(JEE,'第 136 题','先把平方差还原成乘积','1/(3² − 1) + 1/(5² − 1) + 1/(7² − 1) + ⋯ + 1/(201² − 1)','25/101',
          '分母都是平方差。3² − 1 = 2 × 4，5² − 1 = 4 × 6，最后是 200 × 202。\n~原式 ＝ ½ [(1/2 − 1/4) + ⋯ + (1/200 − 1/202)]\n~＝ ½ (1/2 − 1/202) ＝ 25/101',
          mode='number',display=reciprocal_sum('3² − 1','5² − 1','7² − 1','⋯','201² − 1'))
deck.task(TUP,'题型 2 · 变式 1','隔一项才相消','1/(1×3) + 1/(2×4) + 1/(3×5) + 1/(4×6) + ⋯ + 1/[n(n+2)]','½ [1 + 1/2 − 1/(n + 1) − 1/(n + 2)]',
          '这次通分，分子变成了 2，所以拆开后要乘 ½。\n~1/[k(k + 2)] = ½ [1/k − 1/(k + 2)]\n前几项的括号里是\n~(1 − 1/3) + (1/2 − 1/4) + (1/3 − 1/5) + ⋯\n−1/3 和第三项里的 1/3 抵消。隔一项才相消，所以两头各留两项。',
          mode='paper',question='设 n 是正整数，计算下式。',display=reciprocal_sum('1 × 3','2 × 4','3 × 5','4 × 6','⋯','n(n + 2)'))

deck.catalog_sections = [dict(start=i, name=name) for i, name in deck.contents]
