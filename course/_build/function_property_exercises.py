"""《函数性质》第三步已审习题。编号为审阅题单中的编号。"""
from base64 import b64encode
from html import escape
from pathlib import Path
import re
from urllib.parse import quote

from build_inequalities import prompt
from functions_basics import figure, solution_lines, task
from inequality_inputs import controls

EXERCISES = {}
GAOKAO = '../../reference/高考教材/03-函数概念与基本初等函数/'
SCIE_EXAM_BOOK = ('深国交入学数学 A1真题分类合集（学生版）',
                 quote('../../reference/分类真题/深国交入学数学 A1真题 分类合集（2018-2026）学生版_第2版(1).docx'))
FIGURES = Path(__file__).with_name('function_property_figures')
BLOG = ('湛江贵哥讲数学《高一函数专题 抽象函数》',
        'https://www.cnblogs.com/zhgmaths/p/16005241.html')
PARITY_PAIRS = ('奇与奇', '奇与偶', '偶与奇', '偶与偶')
PARITY_CONCLUSIONS = {'奇': '一定是奇函数', '偶': '一定是偶函数', '不定': '不能确定'}


def local_book(page):
    return dict(lesson=6, printed=page+4, pdf=page, supplement=False)


def gaokao(chapter, name, page):
    return dict(document=(f'高考教材《第{chapter}讲　{name}》',
                          f'{GAOKAO}第{chapter}讲　{name}.pdf'), pdf=page)


def pep(edition, page):
    url = 'https://gaokaodb.com/jiaocai/pdf/' + quote(
        f'人教{edition}版/普通高中教科书·数学（{edition}版）必修 第一册.pdf')
    return ('人教'+edition+f'版必修第一册 · 第 {page-7} 页', f'{url}#page={page}')


def exercise(number, target, stem, answer, proof, source, reference, *,
             keys=(), options=(), check='', feedback='', graph=None, show_answer=False,
             choice_values='ABCD', reasons=()):
    EXERCISES[number] = dict(
        kind='题目', target=target, prompt=stem, answer=answer, proof=proof, source=source,
        show_answer=show_answer, keys=keys, choices=None, options=options, check=check,
        choice_values=choice_values,
        feedback=feedback, reasons=reasons, graph=graph, review=number, **reference)


def scie_exam_source(topic):
    book, url = SCIE_EXAM_BOOK
    return dict(web=(f'{book}· {topic} · 真题练习', url))


def exam_exercise(number, exam, target, stem, answer, proof, *, keys, check='', topic='抽象函数',
                  separate_stem=False):
    reference = scie_exam_source(topic)
    if separate_stem:
        reference['separate_exam_stem'] = True
    separator = '\n' if separate_stem else ''
    exercise(number, target, f'（真题：{exam}）{separator}{stem}', answer, proof, exam,
             reference, keys=keys, check=check)


def math_markup(text, math, render=solution_lines):
    formulas = {}

    def reserve(match):
        marker = chr(0xE400+len(formulas))
        formulas[marker] = math(match[1])
        return marker

    html = render(re.sub(r'\$([^$]+)\$', reserve, text))
    for marker, formula in formulas.items():
        html = html.replace(marker, formula)
    return html


def render_graphs(graphs):
    images = []
    for filename, label in graphs:
        encoded = b64encode((FIGURES/filename).read_bytes()).decode('ascii')
        images.append(f'<img src="data:image/png;base64,{encoded}" alt="{escape(label)}">')
    name = 'practice-graph-pair' if len(graphs) == 2 else 'practice-graph'
    return f'<figure class="{name}">'+''.join(images)+'</figure>'


def parity_solution():
    # Control points relative to the origin of the right half in the source figure.
    curve = ('M0 0C0 0 6.62 -20.60 14.14 -20.60C20.67 -20.60 24.25 -16.31 27.08 -14.35'
             'C29.92 -12.39 39.53 -7.11 46.81 -7.11C56.67 -7.11 71.21 -13.74 71.21 -13.74')
    panels = []
    for label, transform in (('f','scale(-1 1)'),('g','scale(-1 -1)')):
        drawing = ('<path class="property-axis" d="M8 43H184l-5 -3m5 3l-5 3'
                   ' M96 75V9l-3 5m3 -5l3 5"/>'
                   '<text x="185" y="56">x</text><text x="102" y="13">y</text>'
                   '<text x="82" y="57">O</text>'
                   f'<g transform="translate(96 43)"><path class="property-curve" d="{curve}"/>'
                   f'<path class="property-curve" transform="{transform}" d="{curve}"/></g>'
                   f'<text x="145" y="25">{label}(x)</text>')
        panels.append(figure(f'{label}(x) 补全后的图像',200,80,drawing))
    return '<div class="practice-graph-pair">'+''.join(panels)+'</div>'


def feedback_reasons(p, math):
    if not p['reasons']:
        return ''
    contents = ''.join(f'<div data-reason-for="{i}" hidden>{math_markup(text, math)}</div>'
                       for i,text in enumerate(p['reasons']))
    return f'<div class="practice-reasons" aria-live="polite" hidden>{contents}</div>'


def parity_fills(p, math, teacher):
    body = math_markup(p['prompt'], math)
    options = ''.join(f'<option value="{value}">{label}</option>'
                      for value, label in PARITY_CONCLUSIONS.items())
    rows = []
    for index, (pair, key, reason) in enumerate(zip(PARITY_PAIRS, p['keys'], p['reasons'], strict=True), 1):
        if teacher:
            rows.append(f'<div class="parity-fill-line"><span>{pair}</span><span>________</span></div>')
            continue
        row_id = f'q{p["num"]}-pair{index}'
        rows.append(f'<div class="parity-fill-row"><div class="parity-fill-line">'
                    f'<label for="{row_id}">{pair}</label>'
                    f'<select id="{row_id}" data-key="{key}"><option value="">请选择</option>{options}</select>'
                    '<span class="parity-result"></span></div>'
                    f'<div class="practice-reasons" id="{row_id}-reason" hidden>{math_markup(reason, math)}</div></div>')
    body += '<div class="parity-fill-rows">'+''.join(rows)+'</div>'
    if teacher:
        return body
    return f'<form class="parity-fill">{body}{controls(p["keys"])}</form>'


def render_task(p, math, teacher=False):
    if p.get('check') == 'parity-fills':
        return parity_fills(p, math, teacher)
    if 'check' not in p:
        body = task(p, teacher)
        return body if teacher else body.replace('</form>',feedback_reasons(p, math)+'</form>')
    if p['keys']:
        body = math_markup(p['prompt'], math, lambda text: prompt(dict(p, prompt=text), teacher))
    else:
        body = math_markup(p['prompt'], math)
    if p['options']:
        items = []
        for value, option in zip(p['choice_values'], p['options']):
            label = math_markup(option, math, escape)
            marker = f'（{value}）' if value.isdigit() else value
            if teacher:
                items.append(f'<div>{marker}　{label}</div>')
            else:
                items.append(f'<button type="button" value="{value}" aria-pressed="false">'
                             f'<b>{marker}</b><span>{label}</span></button>')
        classes = 'practice-options'
        if not teacher and p['check'] != 'letters':
            classes += ' options'
        label = '作答' if p['check'] == 'parity' else '选项'
        options = f'<div class="{classes}" role="group" aria-label="{label}">'+''.join(items)+'</div>'
        pos = body.index('<div class="fields">')
        body = body[:pos]+options+body[pos:]
    if p['graph']:
        lead, fields, tail = body.partition('<div class="fields">')
        classes = ['practice-with-graph']
        if len(p['graph']) == 2:
            classes.append('practice-pair')
        body = (f'<div class="{" ".join(classes)}"><div class="practice-stem">{lead}</div>'
                f'{render_graphs(p["graph"])}{fields+tail}</div>')
    if p.get('separate_exam_stem'):
        body = body.replace('<div class="fields">', '<div class="exam-ask">')
        body = f'<div class="exam-stem">{body}</div>'
    if not p['keys']:
        return f'<div class="practice-paper">{body}</div>'
    if teacher:
        return body
    symbols = '≥≤∞' if p['check'] == 'parameter-range' else ''
    keypad = controls(() if symbols else p['keys'], symbols=symbols)
    return (f'<form class="practice-form" data-property-check="{escape(p["check"])}" '
            f'data-wrong-feedback="{escape(p["feedback"] if not p["reasons"] else "")}">'
            f'{body}{keypad}{feedback_reasons(p, math)}</form>')


exercise(1, '区分一对输入与任意两个输入',
         '''判断正误（正确的打“√”，错误的打“×”）。
若定义在 $ℝ$ 上的函数 $f(x)$，有 $f(-1)<f(3)$，则函数 $f(x)$ 在 $ℝ$ 上为增函数。
=?''',
         '否。', '''例如 $f(x)=x²$，有 $f(-1)=1<9=f(3)$。
但 $-2<-1$ 时，$f(-2)=4>1=f(-1)$。增函数要求区间内任意两个不同的自变量都满足相应的次序。''',
         '思考辨析（1）', gaokao(2, '函数的单调性与最值', 2),
         keys=('否',), reasons=('一对自变量符合条件，不能代替任意两点。例如 $f(x)=x²$，$f(-1)=1<9=f(3)$，但 $-2<-1$ 时，$f(-2)=4>1=f(-1)$。',))

exercise(2, '辨认单调递增的等价条件',
         '''（多选）已知 $f(x)$ 是定义在 $[0,+∞)$ 上的函数，根据下列条件，可以断定 $f(x)$ 是增函数的是（　）。
=?''',
         'C、D。', '''A 只检查相距 1 的输入。例如把 $x$ 向下取整，每次向右走 1，值都增加，但 $0.2$ 与 $0.8$ 的值相等。
B 允许函数值相等，常函数也满足。
C 中 $x_1-x_2<0$ 就是 $x_1<x_2$，结论正是 $f(x_1)<f(x_2)$。
D 的分子与分母同号。若 $x_1<x_2$，分母为负，分子也必须为负。''',
         '基础第 4 题', gaokao(2, '高效演练分层突破', 1),
         keys=('CD',), check='letters',
         reasons=('''A：只比较相距 1 的点。把 $x$ 向下取整时，$0.2$ 和 $0.8$ 的值相同。
B：允许函数值相等，常函数也满足。
C：$x_1-x_2<0$ 时 $f(x_1)-f(x_2)<0$，正是增函数的定义。
D：商为正，所以分子与分母同号。$x_1<x_2$ 时 $f(x_1)<f(x_2)$。''',),
         options=('对任意 $x≥0$，都有 $f(x+1)>f(x)$',
                  '对任意 $x_1,x_2∈[0,+∞)$，且 $x_1≥x_2$，都有 $f(x_1)≥f(x_2)$',
                  '对任意 $x_1,x_2∈[0,+∞)$，且 $x_1-x_2<0$，都有 $f(x_1)-f(x_2)<0$',
                  '对任意 $x_1,x_2∈[0,+∞)$，且 $x_1≠x_2$，都有 ${f(x_1)-f(x_2)/x_1-x_2}>0$'))

exercise(3, '作差证明单调递增',
         '''已知函数 $f(x)={1/a}-{1/x}$（$a>0$，$x>0$）。
（1）求证：$f(x)$ 在 $(0,+∞)$ 上是增函数。''',
         '$f(x)$ 在 $(0,+∞)$ 上是增函数。',
         '''任取 $0<x_1<x_2$，相减时常数项抵消。
~$f(x_2)-f(x_1)={1/x_1}-{1/x_2}$
通分得 ${x_2-x_1/x_1x_2}$。
分子与分母均为正，所以 $f(x_2)>f(x_1)$。''',
         '基础第 9 题（1）', gaokao(2, '高效演练分层突破', 2))

exercise(4, '从图上两点读出函数值并反推输入',
         '''已知函数 $f(x)$ 是 $ℝ$ 上的增函数，$A(0,-3)$，$B(3,1)$ 是其图象上的两点，那么不等式 $-3<f(x+1)<1$ 的解集为
=?''',
         '$(-1,2)$。',
         '''图上的点给出 $f(0)=-3$、$f(3)=1$。
因此不等式就是 $f(0)<f(x+1)<f(3)$。由 $f(x)$ 单调递增，得 $0<x+1<3$。
两端同时减 1，得 $-1<x<2$。''',
         '基础第 8 题', gaokao(2, '高效演练分层突破', 2),
         keys=('(-1,2)',), feedback='把两端的数认作函数值后，再比较相应的输入。')

exercise(5, '单调递减时反向比较并检查分式输入',
         '''已知函数 $f(x)$ 为 $ℝ$ 上的减函数，则满足 $f(|{1/x}|)<f(1)$ 的实数 $x$ 的取值范围是（　）。
=?''',
         'C。$(-1,0)∪(0,1)$。',
         '''原式要求 $x≠0$。由 $f(x)$ 单调递减，得 $|{1/x}|>1$。
在 $x≠0$ 时，$|{1/x}|={1/|x|}$，因此 $0<|x|<1$。''',
         '基础第 3 题', gaokao(2, '高效演练分层突破', 1),
         keys=('C',), options=('$(-1,1)$','$(0,1)$','$(-1,0)∪(0,1)$','$(-∞,-1)∪(1,+∞)$'),
         reasons=('由 $f(x)$ 单调递减，原式等价于 $|{1/x}|>1$。再排除 $x=0$，得到 $0<|x|<1$，所以选 C。',))

exercise(6, '由绝对值图像找单调递增区间',
         '''函数 $f(x)=|x+2|$ 的单调递增区间是
=?''',
         '$[-2,+∞)$。',
         '''图像的折点是 $(-2,0)$。右边包括折点，$f(x)=x+2$，单调递增。
折点左边 $f(x)=-x-2$，单调递减。''',
         '填空第 16 题', dict(document=('练习《函数的应用》',
                                          '../../reference/练习/函数的应用.pdf'), pdf=2),
         keys=('[-2,inf)',), feedback='先确定图像转折的位置，再看哪一侧向右上升。')

exercise(7, '读图分别列出两段单调递减区间',
         '''如图，已知函数 $y=g(x)$ 的图象（包括端点），根据图象写出函数的单调区间，以及在每一个区间上，函数是增函数还是减函数。
=单调递增 ?|单调递减 ?''',
         '''单调递增区间为 $[-1.5,1.5]$。
单调递减区间为 $[-3,-1.5]$、$[1.5,3]$。''',
         '''从左往右看，曲线从 $x=-3$ 下降到 $x=-1.5$，再上升到 $x=1.5$，最后下降到 $x=3$。
各段分别写出，转折点可以作为相邻两段的端点。''',
         '§3.1.2 练习 A 第 2 题图（2）', dict(web=pep('B',114)),
         keys=('[-1.5,1.5]','[-3,-1.5]U[1.5,3]'), check='intervals',
         reasons=('从图上看，$x=-1.5$ 到 $x=1.5$ 向右上升，所以这段单调递增。',
                  '两侧分别从 $-3$ 到 $-1.5$、从 $1.5$ 到 $3$ 向右下降，所以是两个单调递减区间。'),
         graph=(('monotonicity-b.png','人教 B 版练习 A 第 2 题右图，函数 g(x) 的图像'),))

exercise(8, '从三个转折点读出四段单调区间',
         '''根据下图说出函数的单调区间及在每一单调区间上的单调性。
=单调递增 ?|单调递减 ?''',
         '''单调递增区间为 $[0,2]$、$[4,5]$。
单调递减区间为 $[-1,0]$、$[2,4]$。''',
         '''图像从 $x=-1$ 开始，先下降，在 $x=0,2,4$ 处改变方向，最后上升到 $x=5$。
把四段对应的横坐标范围分别列出。''',
         '习题 3.2 复习巩固第 1 题', dict(web=pep('A',92)),
         keys=('[0,2]U[4,5]','[-1,0]U[2,4]'), check='intervals',
         reasons=('从图上看，$[0,2]$ 和 $[4,5]$ 上向右升高，所以这两段单调递增。',
                  '从图上看，$[-1,0]$ 和 $[2,4]$ 上向右降低，所以这两段单调递减。'),
         graph=(('monotonicity-a.png','人教 A 版习题 3.2 第 1 题函数图像'),))

exercise(9, '从两段二次式判断单调增区间',
         '''函数 $f(x)=|x|·(1-x)$ 的单调增区间为
=?''',
         '$[0,{1/2}]$。',
         '''$x<0$ 时，$f(x)=x²-x$，顶点的横坐标是 $0.5$，这一支一直单调递减到 0。
$x≥0$ 时，$f(x)=-x²+x$，开口向下。从 0 到 $0.5$ 单调递增，之后单调递减。''',
         '例题 1（3）', local_book(43), keys=('[0,1/2]',),
         feedback='分别检查零的两侧，再看哪段到达抛物线顶点。')

exercise(10, '判断二次函数取绝对值后的单调增区间',
         '''函数 $y=|x²-2x|$ 的单调增区间为
=?''',
         '$[0,1]$、$[2,+∞)$。',
         '''原二次式 $x(x-2)$ 的零点为 0、2，对称轴为 $x=1$。
取绝对值后，0 到 2 之间的图像翻到横轴上方，在 $[0,1]$ 上单调递增，在 $[1,2]$ 上单调递减。
图像的其余部分不翻转，$x≤0$ 时单调递减，$x≥2$ 时单调递增。''',
         '例题 1（2）', local_book(43), keys=('[0,1]U[2,inf)',), check='intervals',
         feedback='检查二次式取负值的那一段，以及绝对值对这段走势的影响。')

PARITY_OPTIONS = ('奇函数','偶函数','既非奇函数也非偶函数','既是奇函数又是偶函数')
PARITY_FEEDBACK = '先看定义域是否关于原点对称，再比较 f(−x) 和 f(x)。'

exercise(11, '判断奇函数',
         '''判断下列函数是否具有奇偶性。
~$f(x)=x+x^3$
=?''',
         '奇函数。',
         '''定义域是 $ℝ$，关于原点对称。对任意实数 $x$，有
~$f(-x)=-x-x^3=-f(x)$''',
         '§3.1.3 练习 A 第 2 题（1）', dict(web=pep('B',121)),
         keys=('A',), options=PARITY_OPTIONS, check='parity', feedback=PARITY_FEEDBACK,
         reasons=('定义域是 $ℝ$，且 $f(-x)=-x-x^3=-f(x)$，所以是奇函数。$f(1)=2$ 与 $f(-1)=-2$ 不相等。',))

exercise(12, '判断偶函数',
         '''判断下列函数是否具有奇偶性。
~$f(x)=-x²$
=?''',
         '偶函数。',
         '''定义域是 $ℝ$，关于原点对称。对任意实数 $x$，
~$f(-x)=-(-x)²=-x²$，所以 $f(-x)=f(x)$。
例如 $f(1)=f(-1)=-1$，不互为相反数，所以不是奇函数。''',
         '§3.1.3 练习 A 第 2 题（2）', dict(web=pep('B',121)),
         keys=('B',), options=PARITY_OPTIONS, check='parity', feedback=PARITY_FEEDBACK,
         reasons=('定义域是 $ℝ$，且 $f(-x)=-(-x)²=f(x)$，所以是偶函数。$f(1)=f(-1)=-1$，不互为相反数。',))

exercise(13, '检查给定的取值范围',
         '''判断下列函数是否具有奇偶性。
~$f(x)={1/x²+1}$，$x∈[-1,2]$
=?''',
         '既非奇函数也非偶函数。',
         '$2$ 在定义域内，$-2$ 不在。定义域不关于原点对称，所以奇、偶函数的必要条件都不满足。',
         '§3.1.3 练习 A 第 2 题（4）', dict(web=pep('B',122)),
         keys=('C',), options=PARITY_OPTIONS, check='parity', feedback=PARITY_FEEDBACK,
         reasons=('$2$ 在定义域 $[-1,2]$ 内，$-2$ 不在。定义域不关于原点对称，所以既不是奇函数也不是偶函数。',))

exercise(14, '用一对函数值排除两种奇偶性',
         '''判断下列函数是否具有奇偶性。
~$f(x)=x^3+1$
=?''',
         '既非奇函数也非偶函数。',
         '定义域为 $ℝ$。$f(1)=2$、$f(-1)=0$，既不相等，也不互为相反数。',
         '§3.1.3 练习 A 第 2 题（3）', dict(web=pep('B',122)),
         keys=('C',), options=PARITY_OPTIONS, check='parity', feedback=PARITY_FEEDBACK,
         reasons=('$f(1)=2$，$f(-1)=0$。这两个值既不相等，也不互为相反数，所以既不是奇函数也不是偶函数。',))

exercise(15, '构造同时满足两条定义的函数',
         '''是否存在函数 $f(x)$，其既是奇函数，又是偶函数？如果不存在，说明理由；如果存在，举出实例。
=是否存在 ?''',
         '存在，例如 $f(x)=0$，$x∈ℝ$。',
         '''若两条性质都成立，则任取 $x$，有 $f(x)=f(-x)=-f(x)$，所以函数值只能为 0。
实数上的零函数满足两条等式，且定义域关于原点对称。''',
         '§3.1.3 练习 B 第 6 题', dict(web=pep('B',122)), keys=('是',),
         reasons=('存在。实数上的零函数 $f(x)=0$ 同时满足 $f(-x)=f(x)$ 和 $f(-x)=-f(x)$。',))

exercise(16, '按不同的对称方式补图',
         '已知 $f(x)$ 是偶函数，$g(x)$ 是奇函数，试将下图补充完整。',
         '$f(x)$ 的左半图是右半图关于 $y$ 轴的镜像。$g(x)$ 的左半图是右半图绕原点旋转半圈所得。',
         '''$f$ 图上每个右边的点 $(x,f(x))$ 对应左边的点 $(-x,f(x))$，高度保持。
$g$ 图上每个右边的点 $(x,g(x))$ 对应左边的点 $(-x,-g(x))$，纵坐标变号。
原点在两图中均保持。按对应点补出左侧曲线，保留原图的右侧曲线。''',
         '§3.2.2 练习第 1 题', dict(web=pep('A',92)),
         graph=(('parity-f.png','人教 A 版练习第 1 题，f(x) 的待补全图像'),
                ('parity-g.png','人教 A 版练习第 1 题，g(x) 的待补全图像')))

exercise(17, '分别用偶性和奇性转写不等式',
         '''已知函数 $f(x)$ 满足 $f(-3)>f(-1)$，分别在下列各条件下比较 $f(3)$ 与 $f(1)$ 的大小。
（1）$f(x)$ 是偶函数；
（2）$f(x)$ 是奇函数。
=（1）$f(3)$ ? $f(1)$|（2）$f(3)$ ? $f(1)$''',
         '（1）$f(3)>f(1)$。 （2）$f(3)<f(1)$。',
         '''（1）偶函数在相反数处取同一个值，直接得到 $f(3)>f(1)$。
（2）奇函数在相反数处的值互为相反数，所以 $-f(3)>-f(1)$，即 $f(3)<f(1)$。''',
         '§3.1.3 练习 A 第 3 题（1）（2）', dict(web=pep('B',122)),
         keys=('>','<'),
         reasons=('（1）偶函数有 $f(3)=f(-3)$、$f(1)=f(-1)$，所以 $f(3)>f(1)$。',
                  '（2）奇函数有 $f(3)=-f(-3)$、$f(1)=-f(-1)$。同乘 −1，不等号反向，故 $f(3)<f(1)$。'))

exercise(18, '同题分别使用奇性与偶性',
         '''已知 $f(x)$ 是奇函数，$g(x)$ 是偶函数，且 $f(-1)+g(1)=2$，$f(1)+g(-1)=4$，则 $g(1)$ 等于（　）。
=?''',
         'B。$g(1)=3$。',
         '''把 $f(-1)$ 写成 $-f(1)$，把 $g(-1)$ 写成 $g(1)$。
两式相加，$f(1)$ 与 $-f(1)$ 抵消，得 $2g(1)=6$。''',
         '变式 3（1）', local_book(46), keys=('B',), options=('$4$','$3$','$2$','$1$'),
         reasons=('由奇偶性，两式化为 $-f(1)+g(1)=2$ 和 $f(1)+g(1)=4$。相加得 $2g(1)=6$，所以 $g(1)=3$。',))

exercise(19, '分辨会变号的项与常数项',
         '''已知函数 $f(x)=ax^5+bx^3+cx+3$，若 $f(5)=8$，则
=$f(-5)$ = ?''',
         '$f(-5)=-2$。',
         '''代入 $5$ 时，前三项之和为 $8-3=5$。
把输入换成 $-5$，前三项都变号，常数项仍为 3，所以 $f(-5)=-5+3=-2$。''',
         '变式 3（2）', local_book(46), keys=('-2',),
         feedback='把含有奇数次幂的项与常数项分开考虑。')

exercise(20, '由奇性求负半轴的表达式',
         '''已知函数 $f(x)$ 是定义在 $ℝ$ 上的奇函数，当 $x≥0$ 时，$f(x)=x(1+x)$，则 $x<0$ 时，
=$f(x)$ = ?''',
         '$f(x)=x(1-x)$，$x<0$。',
         '''当 $x<0$ 时，$-x>0$，可代入已知的一段。
~$f(-x)=(-x)(1-x)$
由奇性 $f(x)=-f(-x)$，得到 $f(x)=x(1-x)$。''',
         '易错纠偏第 1 题', gaokao(3, '函数的奇偶性及周期性', 2),
         keys=('x-x^2',), check='polynomial', feedback='先检查 −x 属于哪段，再用奇函数的关系。')

exercise(22, '从相反数输入证明奇性',
         '''定义在 $ℝ$ 上的单调增函数 $f(x)$ 满足：对任意 $x,y∈ℝ$ 都有 $f(x+y)=f(x)+f(y)$ 成立。
（2）求证：$f(x)$ 为奇函数；''',
         '$f(x)$ 是奇函数。',
         '''取 $x=y=0$，有 $f(0)=2f(0)$，所以 $f(0)=0$。
任取实数 $x$，令 $y=-x$，得 $f(x)+f(-x)=f(0)=0$。
定义域 $ℝ$ 关于原点对称，结合 $f(-x)=-f(x)$ 可知 $f(x)$ 是奇函数。''',
         '巩固练习 6（2）', dict(web=BLOG))

exercise(23, '由已知值求负有理数倍处的值',
         '''设函数 $f(x)$ 对任意 $x,y$ 满足 $f(x+y)=f(x)+f(y)$，且 $f(4)=2$，则 $f(-2)=$（　）。
=?''',
         'B。$f(-2)=-1$。',
         '''$f(4)=f(2+2)=2f(2)$，所以 $f(2)=1$。
由加法性质 $f(0)=0$，再用 $f(-2)+f(2)=f(0)$，得 $f(-2)=-1$。''',
         '第 59 题', dict(web=('大连职业技术学院《数学复习题题库》· 第 16 页',
                                'https://cms.dlvtc.edu.cn/UploadFile/11767/2023/1676369022263.pdf#page=18')),
         keys=('B',), options=('$±{1/2}$','$-1$','$±1$','$-2$'),
         reasons=('由 $f(4)=2f(2)=2$ 得 $f(2)=1$。又 $f(0)=0$，故 $f(-2)+f(2)=0$，所以 $f(-2)=-1$。',))

exercise(25, '在商关系中选择输入',
         '''若 $f(x)$ 是定义在 $(0,+∞)$ 上的增函数，且对一切 $x,y>0$，满足 $f({x/y})=f(x)-f(y)$。
=（1）$f(1)$ = ?''',
         '$f(1)=0$。',
         '取 $x=y>0$，则 $f({x/x})=f(x)-f(x)=0$，左边就是 $f(1)$。',
         '课后巩固第 4 题（1）', local_book(51), keys=('0',),
         feedback='想想哪些正数作商等于 1。')

exercise(26, '两次应用题给的乘积关系',
         '''已知函数 $f(x)$ 对任意正实数 $x,y$ 都有 $f(xy)=f(x)+f(y)$ 成立。
（2）若 $f(2)=a$，$f(3)=b$（$a,b$ 均为常数），求 $f(36)$ 的值。
=$f(36)$ = ?''',
         '$f(36)=2(a+b)$。',
         '''由 $6=2·3$，得 $f(6)=f(2)+f(3)=a+b$。
把 36 写成 $6·6$，得 $f(36)=2f(6)=2(a+b)$。''',
         '课时对点练·拓广探究第 16 题（2）',
         dict(web=('《3.1.1 函数的概念（一）》配套学案','https://zy.21cnjy.com/21258927')),
         keys=('2(a+b)',), check='polynomial', feedback='试着用已知输入的乘积表示要求的输入。')

exercise(30, '在闭区间端点求增函数的最值',
         '''判断函数 $f(x)=5x+1$，$x∈[-2,7]$ 的单调性，并求这个函数的最值。
=单调性 ?|最大值 ?|最小值 ?''',
         '单调递增。最大值 36，最小值 −9。',
         '''输入增大时，$5x+1$ 也增大，所以 $f(x)$ 在 $[-2,7]$ 上是增函数。
两端都能取到。最小值 $f(-2)=-9$，最大值 $f(7)=36$。''',
         '§3.1.2 练习 A 第 3 题', dict(web=pep('B',114)),
         keys=('增','36','-9'), check='monotonicity', show_answer=True,
         reasons=('任取 $x_1<x_2$，有 $5x_1+1<5x_2+1$，所以 $f(x)$ 在 $[-2,7]$ 上是增函数。',
                  '在 $[-2,7]$ 上单调递增，最大值在右端点取到，所以 $f(7)=36$。',
                  '在 $[-2,7]$ 上单调递增，最小值在左端点取到，所以 $f(-2)=-9$。'))

exercise(31, '在闭区间端点求减函数的最值',
         '''已知函数 $f(x)={2/x-1}$，$x∈[2,6]$，则 $f(x)$ 的
=最大值为 ?，|最小值为 ?。''',
         '最大值 2，最小值 ${2/5}$。',
         '''$x$ 越大，正的分母 $x-1$ 越大，函数值越小，所以 $f(x)$ 在 $[2,6]$ 上是减函数。
最大值在 $x=2$ 取到，为 $f(2)=2$。最小值在 $x=6$ 取到，为 $f(6)={2/5}$。''',
         '教材衍化第 3 题', gaokao(2,'函数的单调性与最值',2),
         keys=('2','2/5'), feedback='先判断函数向右是上升还是下降。')

exercise(32, '判断单调函数是否一定取到最值',
         '''判断正误（正确的打“√”，错误的打“×”）。
所有的单调函数都有最值。
=?''',
         '否。',
         '''例如 $f(x)=x$，$0<x<1$。它单调递增，但 0 和 1 都取不到。
任给一个已取到的值，在这段范围内还有更小的值和更大的值，所以最大值、最小值都不存在。''',
         '思考辨析（4）', gaokao(2,'函数的单调性与最值',2),
         keys=('否',), reasons=('例如 $f(x)=x$，$0<x<1$。它单调递增，但 0 和 1 都取不到。任一函数值的两侧都还能取值，所以没有最大值或最小值。',))

exercise(33, '用单调性和函数值唯一确定两个端点',
         '''函数 $f(x)={1/x-1}$ 在区间 $[a,b]$ 上的最大值是 1，最小值是 ${1/3}$，则
=$a+b$ = ?''',
         '$a+b=6$。',
         '''区间上所有函数值都为正，所以 $a>1$。在 $(1,+∞)$ 上，$f(x)$ 单调递减。
于是 $f(a)=1$，$f(b)={1/3}$。计算得 $f(2)=1$，$f(4)={1/3}$。
在同一个单调区间内，两个不同自变量对应不同的函数值，所以 $f(x)=c$ 至多有一解。这里便有 $a=2$、$b=4$。''',
         '考点二·考法全练第 1 题', gaokao(2,'函数的单调性与最值',6),
         keys=('6',), show_answer=True, feedback='先确定区间在分界点哪一侧，再判断两个最值分别对应哪一端。')

exercise(34, '分两段比较函数值与最值',
         '''已知函数 $f(x)$ 的定义域为 $[-1,5]$，且在区间 $[-1,2]$ 上单调递增，在区间 $[2,5]$ 上单调递减，那么下列说法中，一定正确的是
=?''',
         '（1）（3）（4）（5）。',
         '''在左段有 $f(0)<f(2)$，在右段有 $f(3)<f(2)$，所以（1）正确，（2）错误。
两段的最大值都在 $x=2$ 取到，所以（3）正确。
左右两段的变化幅度未给出，$f(0)$ 和 $f(3)$ 的大小不能确定，所以（4）正确。
最小值是 $f(-1)$ 和 $f(5)$ 中较小的一个，所以（5）正确，（6）不一定成立。''',
         '§3.1.2 练习 B 第 1 题', dict(web=pep('B',114)),
         keys=('1345',), check='letters', choice_values='123456',
         options=('$f(0)<f(2)$；','$f(3)>f(2)$；',
                  '$f(x)$ 在区间 $[-1,5]$ 上有最大值，而且 $f(2)$ 是最大值；',
                  '$f(0)$ 与 $f(3)$ 的大小关系不确定；',
                  '$f(x)$ 在区间 $[-1,5]$ 上有最小值；',
                  '$f(x)$ 在区间 $[-1,5]$ 上的最小值是 $f(5)$。'),
         reasons=('''（1）对。在递增区间 $[-1,2]$ 内，$0<2$，所以 $f(0)<f(2)$。
（2）错。在递减区间 $[2,5]$ 内，$3>2$，所以 $f(3)<f(2)$。
（3）对。$f(2)$ 是两段共同的最大值。
（4）对。0、3 在不同的单调区间，两段的变化幅度未给出，不能比较这两个函数值。
（5）对。$f(-1)$ 和 $f(5)$ 中较小的一个一定能取到。
（6）不一定。$f(-1)$ 也可能小于 $f(5)$。''',))

exercise(35, '将同一区间内的两个增函数相加',
         '''函数 $y=x+√{x-1}$ 的最小值为
=?''',
         '最小值是 1，在 $x=1$ 时取到。',
         '''根号内非负，所以 $x≥1$。在这个区间内，$x$ 和 $√{x-1}$ 对应的函数都是增函数。
取 $1≤x_1<x_2$。第一项有 $x_1<x_2$，第二项有 $√{x_1-1}<√{x_2-1}$。
把两个不等式相加，和也单调递增。这一步对同一区间上的任意两个增函数都成立。
最左端 $x=1$ 可以取到，代入得到最小值 1。''',
         '考点二·例 3（1）', gaokao(2,'函数的单调性与最值',6),
         keys=('1',), show_answer=True, feedback='先确定 x 的取值范围，再分别看两项怎样随 x 变化。')

exercise(36, '把偶函数的输入化到非负一侧再比较',
         '''已知定义在 $ℝ$ 上的偶函数 $f(x)$ 在 $[0,+∞)$ 上递增，则不等式 $f(2x-1)<f({1/3})$ 的解集为
=?''',
         '$({1/3},{2/3})$。',
         '''由偶性，任意实数 $t$ 都有 $f(t)=f(|t|)$。若 $t<0$，这一等式就是 $f(t)=f(-t)$。
于是比较的是 $f(|2x-1|)$ 与 $f({1/3})$。两个自变量都在同一个单调增区间内。
原式等价于 $|2x-1|<{1/3}$，所以 $-{1/3}<2x-1<{1/3}$。
解得 ${1/3}<x<{2/3}$。''',
         '例题 5★★（2）', local_book(47), keys=('(1/3,2/3)',), show_answer=True,
         feedback='把两个自变量都写到同一个单调增区间上。')

exercise(37, '由奇性求对称区间上的走势和最值',
         '''如果奇函数 $f(x)$ 在区间 $[3,7]$ 上是增函数，且最小值为 5，那么 $f(x)$ 在区间 $[-7,-3]$ 上是（　）。
=?''',
         'B。是增函数，且最大值为 −5。',
         '''取 $-7≤x_1<x_2≤-3$。变号后 $-x_1>-x_2$，两数都在 $[3,7]$。
右侧是增函数，所以 $f(-x_1)>f(-x_2)$。再用奇性变号，得到 $f(x_1)<f(x_2)$。
右侧的值都不小于 5，而且 $f(3)=5$。左侧的值全部变号，都不大于 −5，且 $f(-3)=-5$。''',
         '课后巩固第 1 题', local_book(51), keys=('B',), show_answer=True,
         options=('增函数，且最小值为 −5','增函数，且最大值为 −5','减函数，且最小值为 5','减函数，且最大值为 5'),
         reasons=('奇函数在对称区间上的单调性相同，所以在 $[-7,-3]$ 上也是增函数。右侧函数值都不小于 5，按奇性变号后都不大于 −5，且 $f(-3)=-5$。',))

def parity_exercise(number, name, expression, keys, reasons):
    stem = f'''函数 $f(x)$ 和 $g(x)$ 的公共定义域非空。以下各行依次给出 $f(x)$ 和 $g(x)$ 的奇偶性。
对公共定义域上的 ${expression}$，根据已知条件，一定能得出什么结论？'''
    answers = '\n'.join(f'{pair}：{PARITY_CONCLUSIONS[key]}。' for pair, key in zip(PARITY_PAIRS, keys, strict=True))
    proof = ('两个定义域都关于原点对称，公共定义域也关于原点对称。'
             '比较 $x$ 与 $-x$ 处的值。\n'
             + '\n'.join(f'{pair}：{reason}' for pair, reason in zip(PARITY_PAIRS, reasons, strict=True))
             + '\n如果结果恒为零，它既是奇函数也是偶函数。')
    exercise(number, f'用定义判断{name}函数的奇偶性', stem, answers, proof,
             '家长指定，据奇偶运算性质①整理', gaokao(3,'函数的奇偶性及周期性（课件）',19),
             keys=keys, check='parity-fills', reasons=reasons)


parity_exercise(38, '和', 'f(x)+g(x)', ('奇', '不定', '不定', '偶'), (
    '换成 $-x$ 时，两项都变号，和也变号，一定是奇函数。',
    '奇函数的值变号，偶函数的值不变。和可以既非奇也非偶，例如 $x+1$。若其中一项恒为零，和就保留另一项的奇偶性。',
    '偶函数的值不变，奇函数的值变号。和可以既非奇也非偶，例如 $1+x$。若其中一项恒为零，和就保留另一项的奇偶性。',
    '换成 $-x$ 时，两项都不变，和也不变，一定是偶函数。',
))

parity_exercise(39, '积', 'f(x)g(x)', ('偶', '奇', '奇', '偶'), (
    '换成 $-x$ 时，两个因子都变号，积不变，一定是偶函数。',
    '换成 $-x$ 时，只有第一个因子变号，积变号，一定是奇函数。',
    '换成 $-x$ 时，只有第二个因子变号，积变号，一定是奇函数。',
    '换成 $-x$ 时，两个因子都不变，积也不变，一定是偶函数。',
))

exam_exercise(40, '2018 Q10', '由二次函数的对称轴确定参数范围',
              '''~$f(x)=-x²-4mx+12$
$(x>0)$ 单调递减，
=则 $m$ 的取值范围为|?。''',
              '$m≥0$，即 $[0,+∞)$。',
              '''抛物线开口向下，对称轴是 $x=-2m$。轴左侧单调递增，右侧单调递减。
若 $-2m>0$，区间 $(0,-2m)$ 内的函数值会随 $x$ 增大而增大，与题意矛盾。
所以 $-2m≤0$，即 $m≥0$。此时所有 $x>0$ 都在对称轴右侧。
$m=0$ 时，对称轴是 $x=0$，在 $x>0$ 上仍单调递减，所以 0 可取。''',
              keys=('[0,+∞)',), check='parameter-range', separate_stem=True)

exam_exercise(41, '2018 Q17', '由奇函数定义域的对称性确定参数',
              '''已知函数 $f(x)={x/x+a}$，
若函数 $y=f(x+2)-1$ 为奇函数，
=则实数 $a=$|?。''',
              '$a=-2$。',
              '''先从原分式的分母得 $x+2+a≠0$，即 $x≠-2-a$。
~$f(x+2)-1={x+2/x+2+a}-1$
~$={-a/x+2+a}$
即使 $a=0$，原式的定义域仍缺 $-2$，不能把它当作定义在全体实数上的零函数。
奇函数的定义域关于 0 对称。如果实数中只排除一个点，这个点必须是 0。于是 $-2-a=0$，即 $a=-2$。
代回得到 $y={2/x}$，$x≠0$。定义域关于 0 对称，且 $y(-x)=-y(x)$，满足奇函数定义。''',
              keys=('-2',), check='parameter-value', separate_stem=True)

FORM_QUESTION = '的解析式可以是什么样的？可以含有未知数，未知数的取值有什么限制？'
EXAM_POWER_DEFINITION = '函数 $F(n)$ 定义为能使 $3^m$ 整除正整数 $n$ 的最大幂指数 $m$。'
EXAM_POWER_EXAMPLE_18 = '如：18 能使 $3^2$ 整除而不能被 $3^3$ 整除，所以 $F(18)=2$'
EXAM_POWER_EXAMPLE_54 = '又如 $F(54)=3$'

exercise(42, '从函数满足的条件猜解析式',
         f'''$F(x)$，$x∈ℝ$。对任意实数 $x,y$，都有 $F(x+y)=F(x)+F(y)$。若 $x<0$，则 $F(x)>0$。
$F(x)$ {FORM_QUESTION}
$F(x)$ 与 $f(x)$ 的记法相同，只是函数名字换了一个字母。''',
         '一族可行的解析式是 $F(x)=kx$，其中 $k<0$。',
         '''取 $x=y=0$，得到 $F(0)=F(0)+F(0)$，所以 $F(0)=0$。
图像经过原点，可以先猜一条过原点的直线 $F(x)=kx$，再检验。
~$k(x+y)=kx+ky$，满足加法关系。
当 $x<0$ 时，要让 $kx>0$，就要 $k<0$。每个这样的 $k$ 都给出一个可行的解析式。''',
         '例题 6★★★ 第 2 题（采用原题条件，家长改问）', local_book(50), show_answer=True)

exercise(46, '从乘法关系猜解析式并验证',
         f'''已知 $F(x)$，$x∈ℝ$，对于任意实数 $x,y$，都有
$F(xy)=F(x)F(y)$，
且 $F(2)=4$。
$F(x)$ {FORM_QUESTION}''',
         '一种可能的解析式是 $F(x)=x²$。',
         '''由 $F(2)=4$，想到 $4=2²$，可以试试 $F(x)=x²$。
对任意实数 $x,y$，都有
~$F(xy)=(xy)²=x²y²$，
~$F(x)F(y)=x²y²$。
这个例子满足两个条件，不需要另设参数。''',
         '第 6 题改编（选用条件 1、2、4，改问一种可能的解析式）',
         dict(web=('2022 年德国数学奥林匹克 · 第 2 页',
                   'https://artofproblemsolving.com/downloads/printable_post_collections/3069972.pdf#page=2')))

exercise(43, '由两次代入确定一次函数',
         f'''已知 $F(x)$ 是一次函数，且 $F(F(x))=9x+1$。
$F(x)$ {FORM_QUESTION}''',
         '$F(x)=3x+{1/4}$ 或 $F(x)=-3x-{1/2}$。',
         '''设 $F(x)=ax+b$，其中 $a≠0$。
~$F(F(x))=a(ax+b)+b$
~$=a²x+(a+1)b$
比较系数，得 $a²=9$，$(a+1)b=1$。
当 $a=3$ 时，$b={1/4}$。
~$4·{1/4}=1$，所以 $F(F(x))=9x+1$。
当 $a=-3$ 时，$b=-{1/2}$。
~$(-2)·(-{1/2})=1$，所以 $F(F(x))=9x+1$。
两种解析式都满足题给条件。''',
         '例题 3★（2）（采用原题条件，家长改问）',
         dict(lesson=5, printed=40, pdf=37, supplement=False))

exercise(44, '用幂与余下的因数表示正整数',
         f'''{EXAM_POWER_DEFINITION}
如 18 能被 $3^2$ 整除而不能被 $3^3$ 整除，所以 $F(18)=2$。
{EXAM_POWER_EXAMPLE_54}。
$F(n)$ {FORM_QUESTION}''',
         '$F(3^m t)=m$，其中 $m$ 为非负整数，$t$ 为不被 3 整除的正整数。',
         '''把 $n$ 中的因数 3 一个个提出来，直到余下的数 $t$ 不能被 3 整除。
~$n=3^m t$
这里 $m$ 为非负整数，$t$ 为不被 3 整除的正整数。如果 $n$ 本来就不能被 3 整除，则 $m=0$。
$3^m$ 能整除 $n$，再多一个因数 3 就不能整除，所以 $F(3^m t)=m$。''',
         '2019 Q11（第 3 题，摘录定义和例子，家长追加追问）', scie_exam_source('幂运算'))

exam_exercise(45, '2019 Q11', '用提出的因数求 F(3a+3b)',
              f'''{EXAM_POWER_DEFINITION}
{EXAM_POWER_EXAMPLE_18}，{EXAM_POWER_EXAMPLE_54}，
若 $F(a)=5$，$F(b)=4$，则 $F(3a+3b)$ = ?''',
              '$F(3a+3b)=5$。',
              '''由 $F(a)=5$、$F(b)=4$，可写成 $a=3^5 u$、$b=3^4 v$，其中 $u,v$ 是不被 3 整除的正整数。
~$3a+3b=3^6 u+3^5 v$
~$=3^5(3u+v)$
$3u$ 能被 3 整除，$v$ 不能，所以 $3u+v$ 也不能被 3 整除。
因此 $3a+3b$ 恰好能提出 5 个因数 3，$F(3a+3b)=5$。''',
              keys=('5',), topic='幂运算')
