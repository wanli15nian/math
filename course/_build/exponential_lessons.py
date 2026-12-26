"""第一册第 8 讲的两份独立基础课件。"""
from base64 import b64encode
from math import log
from pathlib import Path
import re

from build_inequalities import lines, slide
from function_property_exercises import math_markup
from functions_basics import figure, render_slide
from functions_properties import model_math
from inequality_inputs import controls
from inequality_nav import HEADER_CSS, header

HERE = Path(__file__).resolve().parent


def expression(text):
    if (text[0], text[-1]) in (('(', ']'), ('[', ')')) and ',' in text:
        body = expression(text[1:-1])[6:-7]
        return f'<math><mo>{text[0]}</mo>{body}<mo>{text[-1]}</mo></math>'
    bracketed = re.fullmatch(r'\[(.+)\]\^\[([^\[\]]+)\]', text)
    if bracketed:
        base, index = (expression(part)[6:-7] for part in bracketed.groups())
        return f'<math><msup><mrow><mo>[</mo>{base}<mo>]</mo></mrow><mrow>{index}</mrow></msup></math>'
    fragments = []

    def marker(markup):
        fragments.append(markup)
        return chr(0xE600 + len(fragments) - 1)

    def reserve(match):
        index, square, radicand = match.groups()
        body = model_math(radicand)[6:-7]
        if square:
            return marker(f'<msqrt>{body}</msqrt>')
        tag = 'mi' if index == 'n' else 'mn'
        return marker(f'<mroot><mrow>{body}</mrow><{tag}>{index}</{tag}></mroot>')

    root = re.compile(r'(?:∛([n34])|(√))\{([^{}]+)\}')
    while root.search(text):
        text = root.sub(reserve, text)
    text = re.sub(r'(\d+\.\d+)\^(?:\[([^\]]+)\]|([a-z0-9]))',
                  lambda m: marker(f'<msup><mn>{m[1]}</mn><mrow>{expression(m[2] or m[3])[6:-7]}</mrow></msup>'), text)
    text = re.sub(r'\^\[([^\]]+)\]', lambda m: '^[' + m[1].replace('^2', '²') + ']', text)
    if '(a^r)^s' in text:
        text = text.replace('(a^r)^s', marker('<msup><mrow><mo>(</mo><msup><mi>a</mi><mi>r</mi></msup>'
                                            '<mo>)</mo></mrow><mi>s</mi></msup>'))
    html = model_math(text)
    for i in reversed(range(len(fragments))):
        html = html.replace(f'<mo>{chr(0xE600 + i)}</mo>', fragments[i])
    return re.sub(r'<mn>(\d+)</mn><mo>\.</mo><mn>(\d+)</mn>', r'<mn>\1.\2</mn>', html)


def prose(text):
    return math_markup(text, expression)


def box(text):
    return f'<div class="box">{prose(text)}</div>'


def rule(name, text, example):
    heading = f'<strong>{name}</strong>' if name else ''
    return f'<div class="exp-rule"><div class="box">{heading}{prose(text)}</div>{prose(example)}</div>'


def columns(*panels):
    return '<div class="exp-columns">' + ''.join(f'<div>{panel}</div>' for panel in panels) + '</div>'


def source(page, label):
    return dict(lesson=8, printed=page, pdf=page-6, source=label, supplement=False)


def gaokao(page, label):
    title = '第5讲　指数与指数函数'
    return dict(document=(f'高考教材《{title}》', f'../../reference/高考教材/03-函数概念与基本初等函数/{title}.pdf'),
                pdf=page, source=label)


def question_body(page, teacher=False):
    keys, options = page['keys'], page['options']
    inline_fields = bool(keys and not options and '?' in page['prompt'])
    if inline_fields:
        body = math_markup(page['prompt'], expression, lambda text: lines(text, keys, teacher=teacher))
    else:
        body = prose(page['prompt'])
    body += page['graphic']
    if options:
        items = []
        for value, content in options:
            if teacher:
                items.append(f'<div><b>{value}</b>{content}</div>')
            else:
                items.append(f'<button type="button" value="{value}" aria-pressed="false"><b>{value}</b>{content}</button>')
        body += f'<div class="options exp-options" role="group" aria-label="选项">{"".join(items)}</div>'
    if not keys or teacher:
        return body
    if not inline_fields:
        body += lines('=?', keys)
    reason = page['feedback']
    feedback = '<div class="exp-check-reason" aria-live="polite" hidden>'+prose(reason)+'</div>' if reason else ''
    return f'<form class="exp-question">{body}{controls(keys)}{feedback}</form>'


class Lesson:
    def __init__(self, slug, title, english, description, artwork):
        self.slug, self.title, self.english = slug, title, english
        self.description, self.artwork = description, artwork
        self.slides = [dict(id=1, title=title, kind='封面')]
        self.groups = []
        self.questions = []

    def section(self, title):
        if self.groups:
            self.slides.append(dict(id=len(self.slides)+1, title='休息', kind='休息'))
        self.groups.append(title)

    def lecture(self, title, body, *references, en='', note='', teacher_body=None):
        self.slides.append(dict(id=len(self.slides)+1, title=title, body=body, kind='讲解',
                                group=len(self.groups), en=en, references=references,
                                note=note, teacher_body=teacher_body))

    def question(self, target, prompt, proof, answer, *references, keys=(), options=(), feedback='', graphic=''):
        num = len(self.questions)+1
        page = dict(id=len(self.slides)+1, num=num, title=f'第 {num:02} 题', kind='例题',
                    target=target, group=len(self.groups), prompt=prompt, proof=prose(proof),
                    answer=prose(answer), show_answer=True, keys=keys, options=options,
                    feedback=feedback, graphic=graphic, references=references, **references[0])
        self.questions.append(page)
        self.slides.append(page)

    def render(self, page):
        cover = page['kind'] == '封面'
        markup = render_slide(page, slides=self.slides, groups=self.groups, slug=self.slug,
                              title=self.title, category='基础', artwork=self.artwork if cover else '',
                              subtitle=self.english,
                              render_task=lambda p: f'<div class="exp-prompt">{question_body(p)}</div>')
        if cover:
            return markup
        if page['kind'] == '例题':
            markup = markup.replace('<div class="tag">', '<div class="tag">例题　/　', 1)
        start, _, body = markup.partition('</h1>')
        return f'{start}</h1><div class="exp-body">{body.removesuffix("</section>")}</div></section>'

    def lecture_sources(self, source_link):
        return [(p, '<div class="exp-refs">' + ''.join(map(source_link, p['references'])) + '</div>')
                for p in self.slides if p['kind'] == '讲解']

    def teacher(self, source_link):
        lectures = {p['id']: refs for p, refs in self.lecture_sources(source_link)}
        pages = [page for page in self.slides if page['kind'] in ('讲解', '例题')]
        notes = []
        nav = []
        for p in pages:
            if p['kind'] == '讲解':
                anchor = f'n{p["id"]}'
                refs = lectures[p['id']]
                body = p['teacher_body'] if p['teacher_body'] is not None else p['body']
                body += prose(p['note'])
            else:
                anchor = f'q{p["num"]}'
                refs = '<div class="exp-refs">' + ''.join(map(source_link, p['references'])) + '</div>'
                body = (question_body(p, True) + f'<h4>答案</h4><div class="box">{p["answer"]}</div>'
                        f'<h4>解析</h4>{p["proof"]}')
            nav.append(f'<a href="#{anchor}">{p["title"]}</a>')
            notes.append(f'<article id="{anchor}"><small>课件第 {p["id"]} 页</small><h3>{p["title"]}</h3>'
                         f'{body}<div class="ref">{refs}'
                         f'<a href="{self.slug}#p{p["id"]}">返回本页</a></div></article>')
        return (f'<article id="teacher" hidden><a href="{self.slug}">← 学生课件</a>'
                f'<h1>{self.title} · 教师说明</h1><nav aria-label="教师说明目录">{"".join(nav)}</nav>'
                f'{"".join(notes)}</article>')

    def build(self, out, source_link):
        options = ''.join(f'<option value="{p["id"]}">{p["id"]:02}　{p["title"]}</option>' for p in self.slides)
        css = '\n'.join((HERE / name).read_text('utf-8') for name in
                        ('inequalities.css', 'inequality_inputs.css', 'exponential_lessons.css'))
        scripts = ['inequalities.js', 'teacher_shortcut.js', 'inequality_inputs.js', 'exponential_questions.js']
        if self is functions:
            scripts.append('exponential_explorer.js')
        js = '\n'.join((HERE / name).read_text('utf-8') for name in scripts)
        (out / self.slug).write_text(f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{self.title} · A1 数学</title><style>{css}{HEADER_CSS}</style></head>
<body><div id="deck">
{header(self.slug[:2], self.title)}
<main>{''.join(slide(self, p) for p in self.slides)}</main>
<footer><select aria-label="跳转到页面">{options}</select>
<span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer>
<div class="progress"></div></div>{self.teacher(source_link)}<script>{js}</script></body></html>
''', encoding='utf-8')


def operation_cover():
    return '<div class="exp-cover-powers">' + prose('''~$2^3=2×2×2$
~$2^[−3]={1/2^3}$
~$2^[{1/2}]=√{2}$''') + '</div>'


operations = Lesson('04-exponent-operations.html', '指数运算', 'Laws of exponents',
                    '从乘方、倒数和根式理解有理指数，按底数条件使用运算律', operation_cover())

operations.section('整数指数幂')
operations.lecture('正整数次幂',
    prose('~$2^3=2×2×2=8$')
    + box('''~$a^n=a×a×⋯×a$
把 $n$ 个 $a$ 相乘，结果叫作 $a$ 的 $n$ 次幂。
$a$ 叫作**底数**，$n$ 叫作**指数**。''')
    + prose('底数 $a$ 可以是任何实数，指数 $n$ 是正整数。'),
    source(66, '知识点一 · 正整数指数幂'), en='Positive integer powers',
    note='负底数要用括号括起来。例如 $(−2)^2=4$，而 $−2^2=−4$。$0$ 的正整数次幂等于 $0$。')

operations.lecture('零次幂与负整数次幂',
    prose('底数 $a≠0$，$n$ 是正整数。')
    + columns(
        rule('零次幂', '~$a^0=1$', '~$2^3÷2^3=2^0=1$'),
        rule('负整数次幂', '~$a^[−n]={1/a^n}$', '~$2^1÷2^3=2^[−2]={1/4}$'))
    + prose('底数为 $0$ 时，上面的两个商都不能计算。$0^0$ 和 $0^[−n]$ 在本课中都无意义。'),
    source(66, '知识点一 · 整数指数幂'), en='Zero and negative integer powers',
    note='用同底数相除的约定统一指数写法：相同幂的商等于 1；分母多出的幂留在分母。整数次幂中的负底数仍然合法，教材第 68 页例题 1（1）利用了这一点。')

operations.section('根式与分数指数幂')
operations.lecture('奇次方根与偶次方根',
    box('''若 $x^n=a$，$x$ 就是 $a$ 的一个 $n$ 次方根（$n$ 是大于 $1$ 的整数）。
$∛n{a}$ 叫作**根式**。$n$ 是根指数，$a$ 是被开方数。''')
    + columns(
        rule('根指数是奇数', '每个实数 $a$ 都有一个实数 $n$ 次方根。',
             '~$(−2)^3=−8$，所以 $∛3{−8}=−2$。'),
        rule('根指数是偶数', '$a>0$ 时有两个实数 $n$ 次方根 $±∛n{a}$。\n$a=0$ 时只有 $0$。$a<0$ 时没有实数根。',
             '~$x^2=4$ 的解是 $±2$，$√{4}=2$。')),
    source(66, '知识点一 · 根式定义与 n 次方根'), gaokao(1, '知识梳理 · 根式（1）'), en='Roots and radicals',
    note='教材偶次根写了两个根，讲解时要补上 $a>0$，并说明 $a=0$ 和 $a<0$。偶次根式 $∛n{a}$ 在有实数值时取非负根。平方根的根指数 $2$ 通常省略。')

operations.lecture('先乘方再开方',
    prose('设 $a$ 为实数，$n$ 是大于 $1$ 的整数。')
    + columns(
        rule('开奇次方', '~$∛n{a^n}=a$', '~$∛3{(−2)^3}=∛3{−8}=−2$'),
        rule('开偶次方', '~$∛n{a^n}=|a|$', '~$√{(−2)^2}=√{4}=2$'))
    + prose('先开方再乘方时，只要根式有实数值，就有 $(∛n{a})^n=a$。'),
    source(67, '知识点一 · 根式恒等式'), gaokao(1, '知识梳理 · 根式（2）'),
    note='偶次根式取非负值，故先作偶次乘方再开方会得到 $|a|$。先开方再乘方时，偶次根要求 $a≥0$。')

judgment = (('A', '正确'), ('B', '错误'))
operations.question('认出根号里的四次幂，再按已知符号去绝对值',
    '化简 $∛4{16x^8y^4}$（$x<0$，$y<0$）得（　）。',
    '''先把被开方数整体看成四次幂。
~$16x^8y^4=(2x²y)^4$
四次根取非负值，所以原式为 $|2x^2y|$。
由 $x<0$、$y<0$，得 $2x^2y<0$，去绝对值时变号。''',
    'D，$−2x^2y$。', gaokao(3, '易错纠偏第 1 题'), keys=('D',),
    options=tuple(zip('ABCD', map(expression, ('2x^2y', '2xy', '4x^2y', '−2x^2y')))),
    feedback='根号内是 $(2x²y)^4$，开四次方得 $|2x^2y|$。因 $y<0$，结果是 $−2x^2y$。')

operations.lecture('正分数次幂',
    prose('底数 $a>0$。指数 ${m/n}$ 是既约正分数。\n$m$、$n$ 是正整数，且 $n>1$。')
    + box('''~$a^[{1/n}]=∛n{a}$
~$a^[{m/n}]=∛n{a^m}=(∛n{a})^m$
分母 $n$ 决定开几次方，分子 $m$ 决定取几次幂。''')
    + prose('''~$8^[{2/3}]=(∛3{8})^2=2^2=4$
先开三次方，再平方。
$0$ 的正分数次幂等于 $0$。'''),
    source(67, '知识点一 · 正分数指数幂'), gaokao(1, '知识梳理 · 幂的有关概念'), en='Positive fractional powers',
    note='''先把指数约成既约分数。若约成整数，就用整数指数。
在实数范围内，$∛3{−8}$ 有意义。正底数是教材给出这组通用分数指数公式的条件。''')

operations.lecture('负分数次幂',
    prose('底数 $a>0$。设 ${m/n}$ 是既约正分数。\n$m$、$n$ 是正整数，且 $n>1$。')
    + box('''~$a^[−{1/n}]={1/∛n{a}}$
~$a^[−{m/n}]={1/a^[{m/n}]}$
先算对应的正分数次幂，再取倒数。''')
    + prose('''~$8^[−{2/3}]={1/4}$
$0$ 的负分数次幂无意义，因为取倒数时分母为 $0$。'''),
    source(67, '知识点一 · 负分数指数幂'), gaokao(1, '知识梳理 · 幂的有关概念'),
    en='Negative fractional powers',
    note='单位分数的负指数对应根式的倒数，更一般的负分数指数照样先去掉负号，算出正分数幂，再取倒数。')

operations.question('约分后检查负底数和偶次根',
    '判断正误（正确的打“√”，错误的打“×”）。\n~$(−1)^[{2/4}]=(−1)^[{1/2}]=−1$',
    '''${2/4}$ 和 ${1/2}$ 是同一个数。底数是 $−1$，开平方在实数范围内无意义。
辅助讲义另有约成奇数分母、按奇次实根解释的算式。那种扩充写法只在奇次实根可用时才成立。''',
    '错误。', gaokao(3, '思考辨析（2）'), gaokao(4, '考点一第 1 题中的奇次实根约定'),
    keys=('B',), options=judgment, feedback='${2/4}={1/2}$，而 $√{−1}$ 没有实数值。')

operations.question('先核对内层的底数，再取外层的负分数幂',
    '计算 $[(−√{2})^[−2]]^[−{1/2}]$ 的结果是（　）。',
    '''先算括号内。底数 $−√{2}≠0$，可以取负整数次幂。
~$(−√{2})^[−2]={1/2}$
外层的底数 ${1/2}>0$。先开平方，再取倒数。
~$({1/2})^[−{1/2}]=√{2}$''',
    'A，$√{2}$。', source(68, '例题 1（1）'), keys=('A',),
    options=tuple(zip('ABCD', map(expression, ('√{2}', '−√{2}', '{√{2}/2}', '−{√{2}/2}')))),
    feedback='括号内先算得 ${1/2}$，开平方后再取倒数得 $√{2}$。')

operations.section('有理指数的运算律')
operations.lecture('同底数幂相乘与相除',
    prose('底数 $a>0$，$r$、$s$ 是有理数。')
    + columns(
        rule('同底数相乘，指数相加', '~$a^r·a^s=a^[r+s]$',
             '~$a^[{1/3}]·a^[{1/2}]=a^[{5/6}]$'),
        rule('同底数相除，指数相减', '~$a^r÷a^s=a^[r−s]$',
             '~$b^[{7/6}]÷b^[{1/6}]=b$　（$b>0$）')),
    source(67, '知识点一 · 有理数指数幂（1）（2）'), gaokao(1, '知识梳理 · 有理数指数幂的运算性质'),
    note='第二个示例的底数 $b$ 同样要求 $b>0$。先给分数指数通分，例如两项 $a$ 的幂可以看成同一个六次方根的二次幂与三次幂。商的指数按被除数减除数的顺序相减。')

operations.question('系数单独算，相同底数分别合并',
    '化简：\n~$(−3a^[{1/3}]·b^[{2/3}])(a^[{1/2}]·b^[{1/2}])$ $÷(−2a^[{5/6}]·b^[{1/6}])=$ ______。',
    '''按本课分数指数的定义及原式分母的条件，$a>0$、$b>0$。
系数：$−3÷(−2)={3/2}$。
底数 $a$ 的指数：${1/3}+{1/2}−{5/6}=0$。
底数 $b$ 的指数：${2/3}+{1/2}−{1/6}=1$。''',
    '$({3/2})b$。', source(68, '例题 1（2）'))

operations.lecture('幂的乘方与积的乘方',
    prose('$r$、$s$ 是有理数。')
    + columns(
        rule('幂的乘方，指数相乘', '$a>0$\n~$(a^r)^s=a^[r·s]$',
             '~$(√{2})^3=2^[{3/2}]$'),
        rule('积的乘方，每个因数都乘方', '$a>0$，$b>0$\n~$(a·b)^s=a^s·b^s$',
             '~$√{4·9}=√{4}·√{9}=6$')),
    source(67, '知识点一 · 有理数指数幂（3）（4）'), gaokao(1, '知识梳理 · 有理数指数幂的运算性质'),
    note='积的乘方可以从两个正的方根相乘来理解。它们的平方等于被开方数的积，所以乘积是该积的非负平方根。')

operations.question('嵌套根式从里到外逐层改成幂',
    '计算 $a√{a√{a√{a}}}$ 的结果是（　）。',
    '''当 $a>0$ 时，从最里面开始，每次遇到平方根就把整体的指数乘 ${1/2}$。
~$√{a}=a^[{1/2}]$
~$√{a√{a}}=a^[{3/4}]$
~$√{a√{a√{a}}}=a^[{7/8}]$
最外面再乘一个 $a$，指数加 $1$。$a=0$ 时，原式和结果也都等于 $0$。''',
    'B，$a^[{15/8}]$。', source(68, '变式 1（2）'), keys=('B',),
    options=tuple(zip('ABCD', map(expression, ('a^[{7/8}]', 'a^[{15/8}]', 'a^[{7/4}]', 'a^[{17/8}]')))),
    feedback='三层根式从里向外得到的指数依次是 ${1/2}$、${3/4}$、${7/8}$。还要乘最外面的 $a$，指数加 $1$。')

operations.question('分配后分别合并指数，并统一结果写法',
    '化简：\n~$2x^[−{1/3}]({1/2}x^[{1/3}]−2x^[−{2/3}])=$ ______。',
    '''先看底数 $x>0$。把括号外的乘式分别乘到括号内两项，再按同底数幂的乘法合并。
第一项中，系数为 $1$，指数是 $−{1/3}+{1/3}=0$，得 $1$。
第二项中，系数为 $−4$，指数是 $−{1/3}−{2/3}=−1$，得 $−4x^[−1]$。
最后可以统一成含正指数的分式写法。''',
    '$1−{4/x}$。', gaokao(2, '教材衍化 1（2）'), gaokao(5, '有理指数幂运算的一般原则'))

operations.question('平方后把互为倒数的两项成组整理',
    '已知 $x^[{1/2}]+x^[−{1/2}]=3$，则 $x^2+x^[−2]+3=$?',
    '''两项相乘是 $1$。第一次平方后，中间项是 $2$。
~$x+x^[−1]+2=9$
~$x+x^[−1]=7$
$x$ 与 $x^[−1]$ 相乘也是 $1$，再平方一次。
~$x^2+x^[−2]+2=49$''',
    '$50$。', gaokao(4, '考点一第 4 题'), source(68, '变式 1（3）同类的互为倒数结构'), keys=('50',))

operations.lecture('从有理指数到实数指数',
    prose('整数和分数都是有理数。')
    + box('底数 $a>0$ 时，指数可以取任意实数 $α$，$a^α$ 都有意义。')
    + prose('例如，$2^[√{2}]$ 也表示一个确定的正数。'),
    source(67, '知识点一 · 实数指数幂'), gaokao(4, '考点一 · 复习指导'), en='Real exponents',
    note='实数指数幂是教材本节最后一项。这里只说明正底数可配任意实数指数。有理数指数的底数条件并不排除底数 $1$。')


PLOT = dict(origin_x=220, origin_y=213, unit_x=68, unit_y=36, limit_x=2.65, limit_y=5.25)


def plot_xy(x, y):
    return PLOT['origin_x'] + x * PLOT['unit_x'], PLOT['origin_y'] - y * PLOT['unit_y']


def curve_path(base):
    limit_x, limit_y = PLOT['limit_x'], PLOT['limit_y']
    edge = log(limit_y) / log(base)
    left, right = (-limit_x, min(limit_x, edge)) if base > 1 else (max(-limit_x, edge), limit_x)
    points = [left + (right-left) * i/120 for i in range(121)]
    return 'M' + 'L'.join(f'{px:.2f} {py:.2f}' for px, py in (plot_xy(x, base**x) for x in points))


def dot(x, y, style):
    px, py = plot_xy(x, y)
    return f'<circle class="exp-dot {style}" cx="{px}" cy="{py}" r="5"/>'


def graph(bases, label, *, points=False, fixed=False, positive=False, unit_guide=False):
    drawing = ['<path class="exp-positive" d="M40 24H400V213H40Z"/>'] if positive else []
    for x in (-2, -1, 0, 1, 2):
        px, _ = plot_xy(x, 0)
        drawing.append(f'<path class="exp-grid" d="M{px} 24V213"/>')
        number = '−'+str(-x) if x < 0 else str(x)
        drawing.append(f'<text x="{px - (13 if x == 0 else 0)}" y="237">{number}</text>')
    for y in (1, 2, 3, 4, 5):
        _, py = plot_xy(0, y)
        grid = 'exp-grid exp-unit' if unit_guide and y == 1 else 'exp-grid'
        drawing.append(f'<path class="{grid}" d="M40 {py}H400"/>')
    drawing.append('<path class="exp-axis" d="M28 213H417l-7 -5m7 5l-7 5 M220 228V15l-5 7m5 -7l5 7"/>'
                   '<text x="424" y="230" class="exp-axis-label">x</text>'
                   '<text x="235" y="22" class="exp-axis-label">y</text>')
    for base in bases:
        style = 'increasing' if base > 1 else 'decreasing'
        drawing.append(f'<path class="exp-curve {style}" d="{curve_path(base)}"/>')
        if points:
            drawing.extend(dot(x, base**x, style) for x in (-1, 1))
    for y in (1, 2, 3, 4, 5):
        _, py = plot_xy(0, y)
        drawing.append(f'<text x="204" y="{py+6}" class="exp-tick">{y}</text>')
    drawing.append(dot(0, 1, 'exp-fixed'))
    if fixed:
        drawing.append('<path class="exp-guide" d="M222 171L234 130"/>'
                       '<text x="235" y="124" text-anchor="start" class="exp-fixed-label">(0, 1)</text>')
    return figure(label, 440, 247, ''.join(drawing))


def value_table():
    rows = [('increasing', '2^x', ('{1/2}', '1', '2')),
            ('decreasing', '({1/2})^x', ('2', '1', '{1/2}'))]
    headings = ''.join(f'<th scope="col">{expression(x)}</th>' for x in ('x', '−1', '0', '1'))
    cells = ''.join(f'<tr class="{style}"><th scope="row">{expression(name)}</th>'
                    + ''.join(f'<td>{expression(value)}</td>' for value in row) + '</tr>'
                    for style, name, row in rows)
    return f'<table class="exp-values" aria-label="两条指数函数的函数值"><thead><tr>{headings}</tr></thead><tbody>{cells}</tbody></table>'


def monotone_panels():
    panels = []
    for base, name, direction, bound, left, right in (
        (2, '2^x', '增', 'a>1', '0<y<1', 'y>1'),
        (.5, '({1/2})^x', '减', '0<a<1', 'y>1', '0<y<1'),
    ):
        color = 'increasing' if base > 1 else 'decreasing'
        panels.append(f'<div class="exp-case {color}">'
                      f'<div class="box"><strong>{expression(bound)}</strong><span>在 ℝ 上是{direction}函数</span></div>'
                      f'<div class="exp-plot-title">{expression("y="+name)}</div>'
                      + graph((base,), f'{direction}函数的图像，过定点（0，1）', unit_guide=True)
                      + f'<div class="exp-height"><div>{expression("x<0")}{expression(left)}</div>'
                        f'<div>{expression("x>0")}{expression(right)}</div></div></div>')
    return '<div class="exp-case-grid">' + ''.join(panels) + '</div>'


def explorer():
    choices = [(1.25, 4, 5), (1.5, 2, 3), (2, 1, 2), (3, 1, 3), (4, 1, 4)]
    buttons = ''.join(f'<button type="button" data-base="{a}" data-numerator="{n}" data-denominator="{d}" '
                      f'aria-pressed="{str(a == 2).lower()}">{a}</button>' for a, n, d in choices)
    data = ' '.join(f'data-{key.replace("_", "-")}="{value}"' for key, value in PLOT.items())
    return (f'<div class="exp-explorer" {data}>' + monotone_panels()
            + f'<div class="exp-controls"><p>改变左图底数，观察互为倒数的两条图像。</p>'
            f'<div role="group" aria-label="左图底数">{buttons}</div></div></div>')


functions = Lesson('05-exponential-functions.html', '指数函数', 'Exponential functions',
                   '固定底数，让指数变化，从图像读出共性和升降',
                   graph((2, .5), '一增一减的两条指数函数图像交于（0，1）', fixed=True))

functions.section('定义与底数')
functions.lecture('指数函数的定义',
    box('''~$y=a^x$　（$a>0$，$a≠1$，$x∈ℝ$）
底数 $a$ 是常数，指数 $x$ 是自变量。''')
    + prose('''例如 $y=2^x$，底数始终是 $2$。
指数取 ${1/2}$ 时，函数值是 $√{2}$。
指数也可以取无理数，例如 $√{2}$。'''),
    source(69, '知识点二 · 指数函数的定义'), source(67, '知识点一 · 实数指数幂'),
    gaokao(1, '知识梳理 · 指数函数'), en='Exponential function',
    note='正底数的实数指数幂给每个实数 $x$ 一个确定的正数。本课从这条性质开始，选取根式作一次代入，不要求先学另一份课件。')

functions.lecture('指数函数的底数',
    '<div class="exp-base-cases">'
    + rule('', '~$a=0$', '~$0^0$ 无意义。')
    + rule('', '~$a<0$', '~$(−2)^[{1/2}]$ 没有实数值。')
    + rule('', '~$a=1$', '~$1^x=1$，得到常函数。')
    + '</div>'
    + prose('要让 $a^x$ 对每个实数 $x$ 都有意义，取 $a>0$。定义再排除常函数的情形 $a=1$。'),
    source(69, '知识点二 · 定义中的底数条件'), gaokao(1, '知识梳理 · 指数函数'),
    note='教材第 70 页例题 2（2）写「任意实数 a」。应结合指数函数的底数条件，课件用辅助讲义给足条件的定点题。')

functions.question('检查指数函数的式子形状，再筛掉非法底数',
    '若函数 $f(x)=(a^2−3)·a^x$ 为指数函数，则 $a=$?。',
    '''指数函数的形式是 $y=a^x$，所以前面的系数必须为 $1$。
~$a^2−3=1$
解得 $a=2$ 或 $a=−2$。底数必须是正数且不等于 $1$，只剩 $2$。''',
    '$a=2$。', gaokao(3, '易错纠偏第 2 题'), keys=('2',))

functions.section('图像与共同性质')
functions.lecture('从函数值画图像',
    '<div class="exp-graph-row">'
    + graph((2, .5), '两条指数函数的图像及描出的点。绿色曲线上升，棕色曲线下降。', points=True)
    + '<div>' + prose('先取 $x=−1$、$0$、$1$。\n对应高度是 ${1/a}$、$1$、$a$。') + value_table()
    + prose('把对应的点描在坐标系里，画出平滑曲线。') + '</div></div>',
    source(69, '知识点二 · 图像性质表（图像栏）'), gaokao(2, '图像性质表与三个关键点'), en='Graph',
    note='教材扫描的两栏只印有函数式与底数条件，图像栏留白。课件以第 72 页出现的底数 $2$ 和 ${1/2}$ 填同尺度数值表并重画。描几个点用于认图，曲线的连续性和单调性来自指数函数本身。')

functions.lecture('指数函数的共同性质',
    '<div class="exp-graph-row">'
    + graph((2, .5), '两条曲线都在 x 轴上方，经过同一个点（0，1）', fixed=True, positive=True)
    + '<div class="exp-common">'
    + box('''**定义域**　$ℝ$
每个实数 $x$ 都可以作指数。''')
    + box('''**值域**　$(0,+∞)$
图像始终在 $x$ 轴上方，能取到每个正数。''')
    + box('''**过定点**　$(0,1)$
$x=0$ 时，$a^0=1$。''') + '</div></div>',
    source(69, '知识点二 · 定义域、值域、过定点'), gaokao(2, '图像性质表'), en='Domain and range',
    note='两类曲线都在 $x$ 轴上方。一端无限接近 $y=0$，另一端能超过任意正数，曲线连续，所以能取到每个正数。以 $a>1$ 为例，正整数幂可任意大，负整数幂取其倒数，可任意接近 0。底数小于 1 时，左右两端互换。')

functions.question('用指数为零的位置找到平移后仍固定的点',
    '已知函数 $f(x)=a^[x−2]+2$（$a>0$ 且 $a≠1$）的图象恒过定点 $A$，则 $A$ 的坐标为 ______。',
    '''要让函数值与 $a$ 无关，可以让指数等于 $0$。
~$x−2=0$，所以 $x=2$。
此时 $f(2)=a^0+2=3$。图形上相当于把共同点 $(0,1)$ 向右、向上各移两个单位。''',
    '$(2,3)$。', gaokao(2, '教材衍化第 3 题（答案续见第 3 页）'), source(70, '例题 2（2）的定点方法'))

functions.section('单调性')
functions.lecture('底数决定升降方向', explorer(),
    source(69, '知识点二 · 单调性'), gaokao(2, '单调性与 x 的正负如何决定 y 和 1 的关系'), en='Monotonicity',
    teacher_body=monotone_panels(),
    note='''从同一个固定底数出发，$x$ 增加一个正数 $t$，函数值就乘上 $a^t$。
$a>1$ 时 $a^t>1$，所以函数值严格增加。$0<a<1$ 时 $0<a^t<1$，所以函数值严格减少。
图中的一对底数互为倒数，来自 $a^[−x]=({1/a})^x$，两条曲线关于 $y$ 轴对称。换底数时，固定点和坐标尺度保持一致。''')

functions.question('判断指数互为相反数的两条图像的对称轴',
    '函数 $y=2^x$ 与 $y=2^[−x]$ 的图象关于 ______ 对称。',
    '''第一条图像在横坐标 $x$ 的高度是 $2^x$。第二条图像在横坐标 $−x$ 的高度也是 $2^x$。
两点的横坐标互为相反数，纵坐标相同。还可把第二式写成 $y=({1/2})^x$，它正是图中下降的那条曲线。''',
    '$y$ 轴。', gaokao(2, '教材衍化第 2 题'))

functions.question('由同一正指数的图像高度判断底数大小',
    '已知 $a$、$b∈(0,1)∪(1,+∞)$，当 $x>0$ 时，$1<b^x<a^x$，则（　）。',
    '''在 $y=b^x$ 上，$x>0$ 时图像在 $y=1$ 上方，说明 $b>1$。
比较同一个正横坐标上的高度。取 $x=1$，两条曲线的高度正好是各自的底数。
~$1<b^1<a^1$
固定的指数若是负数，先看对应的正指数。教材中 $5^[1.1]<6^[1.1]$，两边取倒数后，$5^[−1.1]>6^[−1.1]$。''',
    'C，$1<b<a$。', gaokao(9, '考法全练第 2 题'), gaokao(2, '第一象限同一正横坐标的图像高度与底数'),
    source(71, '例题 3（1）的同指数比较'),
    keys=('C',), options=tuple(zip('ABCD', map(expression, ('0<b<a<1', '0<a<b<1', '1<b<a', '1<a<b')))),
    feedback='取 $x=1$，图像高度就是底数，由 $1<b^1<a^1$ 得 $1<b<a$。')

functions.question('比较不同底数时，先找同底的一对，再以 1 为界',
    '''已知
~$a=({3/5})^[{1/3}]$，$b=({3/5})^[{1/2}]$，$c=({4/3})^[{1/2}]$，
则 $a$、$b$、$c$ 三个数的大小关系是（　）。''',
    '''$a$ 与 $b$ 的底数都是 ${3/5}$。底数小于 $1$，指数 ${1/3}<{1/2}$，所以 $a>b$。
两者的指数为正，所以 $a<1$。而 $c$ 的底数大于 $1$，指数为正，所以 $c>1$。
~$c>1>a>b$''',
    'D，$b<a<c$。', source(75, '课后巩固第 1 题'), gaokao(7, '比较幂大小的中间值法'),
    keys=('D',), options=tuple(zip('ABCD', map(expression, ('c<a<b', 'c<b<a', 'a<b<c', 'b<a<c')))),
    feedback='$({3/5})^x$ 随 $x$ 增大而减小，所以 $a>b$。正指数时，$a<1<c$。')

functions.question('识别互为倒数的底数，再比较指数',
    '已知 $a=({1/2})^[{2/3}]$，$b=2^[−{4/3}]$，$c=({1/2})^[{1/3}]$，则下列关系式中正确的是（　）。',
    '''先把 $b$ 改写成以 ${1/2}$ 为底的幂。
~$b=({1/2})^[{4/3}]$
底数 ${1/2}<1$，所以指数越大，幂越小。${4/3}>{2/3}>{1/3}$。''',
    'B，$b<a<c$。', gaokao(7, '考点三 · 角度一例题'), source(71, '例题 3 的同底数比较'),
    keys=('B',), options=tuple(zip('ABCD', map(expression, ('c<a<b', 'b<a<c', 'a<c<b', 'a<b<c')))),
    feedback='$b=({1/2})^[{4/3}]$。化为同底后，底数小于 $1$，指数越大，幂越小。')

functions.section('应用')


def textbook_graphs():
    asset = HERE / 'exponential_figures' / 'gaokao-graph-options.png'
    encoded = b64encode(asset.read_bytes()).decode('ascii')
    return (f'<figure class="exp-source-figure"><img src="data:image/png;base64,{encoded}" '
            'alt="原题四幅候选图像。A、B 递减，A 的纵截距在 1 上方，B 的纵截距在 1 下方。'
            'C、D 递增，C 的纵截距在 1 下方，D 的纵截距在 1 上方。"></figure>')


functions.question('用升降和纵截距一起辨认变换后的图像',
    '函数 $f(x)=2^[1−x]$ 的大致图象为（　）。',
    '''把指数 $1−x$ 拆开，$f(x)=2·({1/2})^x$，所以它严格递减。留下 A、B。
取 $x=0$，得 $f(0)=2$。和 $y$ 轴的交点在 $1$ 的上方，所以选 A。''',
    'A。', gaokao(5, '考点二 · 例 1（1）及原图'), source(70, '例题 2（1）同类的辨图方法'),
    keys=('A',), options=tuple((choice, '') for choice in 'ABCD'), graphic=textbook_graphs(),
    feedback='改写为 $2·({1/2})^x$ 可见图像递减，且 $f(0)=2$，只有 A 同时满足。')

functions.question('先定位零点，再判断绝对值在哪一侧反转升降',
    '若函数 $y=|3^x−1|$ 在 $(−∞,k]$ 上单调递减，则 $k$ 的取值范围为 ______。',
    '''$3^x−1$ 递增，在 $x=0$ 时为零。左侧为负，右侧为正。
当 $x≤0$ 时，取绝对值后变为 $1−3^x$，所以从左到 $0$ 一直递减。
当 $x≥0$ 时，取绝对值后仍是 $3^x−1$，从 $0$ 往右严格递增。
因此区间最右端可以到 $0$。''',
    '$(−∞,0]$。', gaokao(5, '考点二 · 例 1（2）'))

functions.question('用底数小于 1 时的反向关系解指数不等式',
    '若 $({1/2})^[2a+1]<({1/2})^[3−2a]$，则实数 $a$ 的取值范围是（　）。',
    '''底数 ${1/2}$ 在 $0$ 和 $1$ 之间，函数严格递减。左边的函数值较小，所以左边的指数较大。
~$2a+1>3−2a$
~$4a>2$''',
    'B，$({1/2},+∞)$。', source(75, '课后巩固第 3 题'), gaokao(8, '角度二 · 同底指数不等式'),
    keys=('B',), options=tuple(zip('ABCD', map(expression, ('(1,+∞)', '({1/2},+∞)', '(−∞,1)', '(−∞,{1/2})')))),
    feedback='底数小于 $1$，所以 $2a+1>3−2a$。解得 $a>{1/2}$。')

functions.question('把根式底数和右边倒数化为同底之后去掉幂号',
    '解下列不等式。\n~$(√{2})^[2x−1]≤{1/8}$',
    '''想到 $√{2}=2^[{1/2}]$，而 ${1/8}=2^[−3]$。左式的指数变为 $(2x−1)·{1/2}=x−{1/2}$。
底数 $2>1$，指数的大小方向与幂的大小方向相同。
~$x−{1/2}≤−3$
等号成立时，两边的指数相等，因为 $2^x$ 是严格递增的。''',
    '$x≤−{5/2}$。', source(72, '例题 4（1）'), gaokao(8, '角度二 · 简单指数方程或不等式'))

functions.question('先从根式和分母找条件，再用指数函数的单调性',
    '函数 $y={1/√{2^x−1}}$ 的定义域为 ______。',
    '''根式在分母中，要求被开方数严格大于零。
~$2^x−1>0$
用 $1=2^0$ 对照，又因底数 $2>1$，所以 $2^x>2^0$ 等价于 $x>0$。''',
    '$(0,+∞)$。', source(72, '变式 4（2）'), gaokao(8, '角度二 · 用指数函数单调性解不等式'))

functions.question('先确定指数的取值范围，再找最大值与最小值',
    '函数 $y=2^[2x−1]$（$−1≤x≤2$）的最大值为 ______，最小值为 ______。',
    '''当 $x$ 从 $−1$ 增加到 $2$，指数 $2x−1$ 从 $−3$ 增加到 $3$。
底数 $2>1$，指数越大，函数值越大。
~$2^[−3]={1/8}$，$2^3=8$。''',
    '最大值 $8$，最小值 ${1/8}$。', source(73, '例题 5（1）'), gaokao(8, '指数型复合函数的值域'))

functions.question('指数有下界，外层递减把下界变成值域的上界',
    '函数 $y=({1/2})^[x^2+2x−1]$ 的值域是（　）。',
    '''先把指数配方，令 $t=x^2+2x−1=(x+1)^2−2$，则 $t$ 的取值范围是 $[−2,+∞)$。
$y=({1/2})^t$ 随 $t$ 增大而减小。因此最小的指数给最大函数值。
~$({1/2})^[−2]=4$
随着 $t$ 增大，函数值接近 $0$，始终为正。''',
    'C，$(0,4]$。', gaokao(9, '考法全练第 1 题'), source(73, '指数型函数的单调性和值域'),
    keys=('C',), options=tuple(zip('ABCD', map(expression, ('(−∞,4)', '(0,+∞)', '(0,4]', '[4,+∞)')))),
    feedback='指数最小为 $−2$。底数小于 $1$，这时函数值最大，为 $4$，且函数值始终大于 $0$。')

functions.question('内层和外层的升降方向相反',
    '函数 $f(x)=({1/2})^[−x^2+2x+1]$ 的单调递减区间为 ______。',
    '''外层底数是 ${1/2}$，随指数增大而递减。要找原函数的递减区间，先找指数增大的区间。
~$−x^2+2x+1=−(x−1)^2+2$
这条抛物线开口向下，顶点横坐标为 $1$，所以指数在 $(−∞,1]$ 上递增。''',
    '$(−∞,1]$。', gaokao(8, '角度三例题（1）'), source(73, '变式 5（1）的复合单调性'))

functions.question('看相反数输入时两项怎样交换，并分别看升降',
    '已知函数 $f(x)=2^x−2^[−x]$，讨论 $f(x)$ 的单调性和奇偶性。',
    '''$x$ 替换为 $−x$ 时，两个幂交换了位置。
~$f(−x)=2^[−x]−2^x=−f(x)$
两项的定义域都是 $ℝ$，所以 $f$ 是奇函数。
随 $x$ 增大，$2^x$ 严格增加，$2^[−x]=({1/2})^x$ 严格减少。减去后一项后，两个变化都让 $f(x)$ 增大。''',
    '在 $ℝ$ 上是增函数，也是奇函数。', source(74, '例题 6（2）'), gaokao(2, '正底数两类图像与互为倒数的底数'))
