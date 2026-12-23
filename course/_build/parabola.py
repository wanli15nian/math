"""第一册第三讲下。运行 build_inequalities.py 生成课件和全章目录。"""
from html import escape
from pathlib import Path
import re

slug = '03-quadratic-functions.html'
title = '二次函数'
description = '配方求根、顶点式与图像、区间最值'
slides, questions, units = [], [], []


def formula(source):
    """Short classroom expressions. Braces enclose a fraction or a radicand."""
    def parse(expr):
        result = []
        brackets = []
        # A fraction can have a square root in its numerator.
        for token in re.findall(r'√?\{(?:[^{}]|\{[^{}]*\})+\}|\d+|\S', expr):
            if '{' in token:
                inside = token.partition('{')[2][:-1]
                if '/' in inside:
                    n, d = inside.split('/')
                    part = f'<mfrac><mrow>{parse(n)}</mrow><mrow>{parse(d)}</mrow></mfrac>'
                else:
                    part = parse(inside)
                if token.startswith('√'):
                    part = f'<msqrt>{part}</msqrt>'
            elif token == '²':
                part = f'<msup>{result.pop()}<mn>2</mn></msup>'
            elif token.isdecimal():
                part = f'<mn>{token}</mn>'
            elif token.isalpha():
                part = f'<mi>{token}</mi>'
            else:
                part = '<mo>' + escape(token.replace('-', '−')) + '</mo>'
            if token == '(':
                brackets.append(len(result))
            result.append(part)
            if token == ')':
                start=brackets.pop()
                result[start:]=['<mrow>'+''.join(result[start:])+'</mrow>']
        return ''.join(result)
    return '<math>' + parse(source) + '</math>'


def row(expr, note='', box=False):
    return f'<div class="line{" key" if box else ""}"><span>{note}</span>{formula(expr)}</div>'


def page(kind, name, body, style='', english='', art=''):
    slides.append(dict(id=len(slides)+1, kind=kind, title=name, body=body,
                       style=style, english=english, art=art))


def plot(scene, label):
    return f'<svg viewBox="0 0 520 430" data-scene="{scene}" role="img" aria-label="{label}"></svg>'


def unit(name, explain):
    units.append((name, len(slides)+1, explain))


page('第一册 · 第 3 讲','二次函数','', 'front', 'Quadratic functions',
     plot('title','抛物线与一对等高点'))

page('复习','从平方求根',
     row('x²=9 ⇒ x=±3') +
     row('(x-2)²=9 ⇒ x-2=±3 ⇒ x=2±3') +
     '<div class="key">解一元二次方程的方法就是把方程整理成“一个平方等于一个常数”来求解，'
     '<br>这个方法叫“<strong>配方法</strong>”。</div>',
     'board roots','Square roots')

page('复习','配方法',
     row('ax²+bx+c=0') +
     row('a(x²+{b/a}x)+c=0', '提出 a') +
     row('a[x²+{b/a}x+({b/2a})²]-{b²/4a}+c=0','补成平方') +
     '<div class="key notation">' +
     row('a(x+{b/2a})²+{4ac-b²/4a}=0', '合并') +
     row('h=-{b/2a}, k={4ac-b²/4a}','记') +
     row('a(x-h)²+k=0','简写为') + '</div>',
     'board long compact','Completing the square')

page('复习','求解',
     row('a(x-h)²+k=0') +
     row('(x-h)²={-k/a}','移项，再除以 a') +
     row('x=h±√{-k/a}','右边非负时') +
     row('x={-b±√{b²-4ac}/2a}','代入 h、k',True), 'board compact')

discriminant_page = len(slides)+1
page('复习','判别式',
     row('ax²+bx+c=0, a≠0','一元二次方程') +
     row('Δ=b²-4ac','判别式',True) +
     row('x={-b±√{Δ}/2a}','求根公式') +
     '<div class="cases">'+
     ''.join(formula('Δ'+sign+'0 ⇒')+'<span>'+result+'</span>' for sign,result in [
         ('>','有两个不相等的实根'),
         ('=','有两个相等的实根（重根）'),
         ('<','没有实根')])+'</div>',
     'board compact discriminant','Discriminant')

motivation_page = len(slides)+1
page('引入','为什么研究二次函数？',
     '<div class="question">'+formula('ax²+bx+c=0')+'　<small>a ≠ 0</small>'
     '<p>x 取什么值时，等式左边等于 0？</p></div>'
     '<div class="question key">'+formula('y=ax²+bx+c')+
     '<p>用 y 表示这个式子的值。</p>'
     '<p><strong>x 变化时，y 怎样变化？</strong></p></div>',
     'board why')

vertex_page = len(slides)+1
vertex_form = ('<div class="key coefficients">'+formula('y=a(x-h)²+k')+
               '<div>'+formula('h=-{b/2a}')+formula('k={4ac-b²/4a}')+'</div></div>')
page('图像','顶点式',
     formula('y=ax²+bx+c')+'　<small>a ≠ 0</small>'
     '<p>配方后</p>'+vertex_form+
     '<p>因为 '+formula('(x-h)²≥0')+'，</p>'
     '<p>所以 x = h 时，平方项最小，y = k。</p>'
     '<div class="features"><span><strong>顶点</strong>　(h, k)</span>'
     '<span><strong>对称轴</strong>　'+formula('x=h=-{b/2a}')+'</span></div>',
     'paired vertex','Vertex form',
     '<div class="still">'+plot('fixed','开口向上的抛物线，虚线经过顶点，是对称轴')+
     '<div class="coordinate">'+formula('(-{b/2a},{4ac-b²/4a})')+'</div></div>')

def slider(name, desc, start, end, value, step):
    return f"""<label class="slider"><i>{name}</i>
      <input type="range" name="{name}" min="{start}" max="{end}" step="{step}" value="{value}" aria-label="{desc}">
      <output>{value}</output></label>"""

explore_page = len(slides)+1
page('动手试一试','改变 a、h、k',
     vertex_form+
     slider('a','开口方向和宽窄',0,11,7,1)+'<p>a 的正负决定开口方向，|a| 越大，开口越窄。</p>'+
     slider('h','左右移动',-5,5,1,.5)+'<p>左右移动</p>'+
     slider('k','上下移动',-6,6,-4,.5)+'<p>上下移动</p>',
     'paired transform','',plot('move','改变 a、h、k，观察抛物线')+
     '<div class="caption" aria-live="polite"></div>')

page('性质','顶点与最值',
     '<div class="twin">'+''.join(
         '<div>'+plot(scene,desc)+'<div class="key"><h2>'+desc+'</h2><p>'+sign+
         '　x = h 时，'+extreme+'为 k。</p></div></div>'
         for scene,desc,sign,extreme in [('up','开口向上','a &gt; 0','最小值'),('down','开口向下','a &lt; 0','最大值')])+'</div>',
     'extrema','Maximum and minimum')

sign_page = len(slides)+1
page('性质','恒大于 0 与恒小于 0',
     formula('y=ax²+bx+c')+
     '<p>'+formula('Δ=b²-4ac<0')+'，图像与 x 轴没有交点。</p>'+
     '<div class="twin">'+''.join(
         '<div>'+plot(scene,desc+'，'+position)+
         '<div class="key"><h2>'+sign+'　'+desc+'</h2><p>'+position+'，所以 '+result+'。</p></div></div>'
         for scene,sign,desc,position,result in [
             ('positive','a &gt; 0','开口向上','最低点在 x 轴上方','y 恒大于 0'),
             ('negative','a &lt; 0','开口向下','最高点在 x 轴下方','y 恒小于 0')])+'</div>',
     'extrema signs')


def problem(source, printed, difficulty, focus, body, keys, answer, proof, model='', *, lesson=3, pdf_page=None):
    number = len(questions)+1
    label = f'第 {number:02} 题'
    assert keys and body.count('_') == len(keys)
    q = dict(id=len(slides)+1,num=number,title=label,source=source,lesson=lesson,
             printed=printed,pdf=pdf_page if pdf_page is not None else printed-1,
             level=difficulty,target=focus,prompt=body,keys=keys,answer=answer,
             proof=proof,group=len(units),supplement=False,model=model)
    questions.append(q)
    page('练习',label,'','practice')
    slides[-1]['question']=q


unit('一元二次不等式','求 y > 0，就是看哪些 x 对应的图像在横轴上方。\n第 01 题要同时看开口方向和判别式。')
problem('变式 1（1）',30,'简单','开口向上，没有零点',
        '解下列不等式\nx² + x + 2 > 0\nx ∈ _',
        ['(-inf,inf)'],'x ∈ ℝ。',
        'a = 1 > 0，抛物线开口向上。\nΔ = 1² − 4 × 1 × 2 = −7 < 0，图像与 x 轴没有交点。\n所以对任意实数 x，x² + x + 2 恒大于 0。',model='positive',lesson=4,pdf_page=28)

unit('区间上的最值','第 02、03 题都开口向上，顶点都在给定区间内。\n最低点给出最小值，再比较两个端点的函数值。')
problem('例题 2',21,'简单','区间内的最大值和最小值',
        '函数 y = x² − 2x + 5（0 ≤ x ≤ 4）的\n最大值为 _，　最小值为 _。',
        ['13','4'],'最大值 13，最小值 4。',
        'y = (x − 1)² + 4。\nx = 1 在区间内，最小值是 4。\n左右端点的函数值是 5 和 13，最大值是 13。')
problem('课后巩固 1',27,'简单','闭区间上的最值',
        '函数 y = x² + x + 2（−1 ≤ x ≤ 3）的\n最大值为 _，　最小值为 _。',
        ['14','7/4'],'最大值 14，最小值 7/4。',
        'y = (x + 1/2)² + 7/4。\nx = −1/2 在区间内，此时取最小值 7/4。\nf(−1) = 2，f(3) = 14，故最大值是 14。')

unit('恒成立与存在性','两题的左边都是 x² + x + a。\n第 04 题要求每个实数 x 都满足，看最低点。\n第 05 题只需区间内有一个 x 满足，看区间内的最高点。')
problem('例题 5（2）',24,'简单','由最小值求参数范围',
        '若不等式 x² + x + a ≥ 0 对一切实数 x 恒成立，\n求 a 的取值范围。\na ∈ _',
        ['[1/4,inf)'],'a ≥ 1/4。',
        'x² + x + a = (x + 1/2)² + a − 1/4。\nx = −1/2 时，最小值为 a − 1/4。\n要使不等式恒成立，只需 a − 1/4 ≥ 0。\n所以 a ≥ 1/4。')
problem('例题 6',26,'简单','存在一个非负函数值',
        '若存在 x ∈ [−2, 2]，使得不等式 x² + x + a ≥ 0 成立，\n求 a 的取值范围。\na ∈ _',
        ['[-6,inf)'],'[−6, +∞)',
        '令 f(x) = x² + x + a。开口向上，最大值在端点取得。\nf(−2) = a + 2，f(2) = a + 6。\n只需最大值 a + 6 ≥ 0，故 a ≥ −6。\na = −6 时，x = 2 满足要求。')

unit('区间上恒成立','两题都要求整段图像不高于横轴。抛物线开口向上，最大值在端点取得，因此两端都要检验。\n第 06 题的两个端点是 −1 和 1。第 07 题换成 −2 和 1，注意左端点的平方和一次项都变了。')
problem('课后巩固 3',27,'简单','区间上恒不大于零',
        '若不等式 x² + 2ax − 3 ≤ 0 对一切 x ∈ [−1, 1] 恒成立，\n求 a 的取值范围。\na ∈ _',
        ['[-1,1]'],'[−1, 1]',
        '令 f(x) = x² + 2ax − 3。开口向上，检验两个端点即可。\nf(−1) = −2 − 2a ≤ 0，得 a ≥ −1。\nf(1) = −2 + 2a ≤ 0，得 a ≤ 1。\n所以 −1 ≤ a ≤ 1。')
problem('例题 5（1）',24,'难','非对称区间上恒不大于零',
        '若 −2 ≤ x ≤ 1 时，不等式 x² + 2ax − 3 ≤ 0 恒成立，\n求 a 的取值范围。\na ∈ _',
        ['[1/4,1]'],'1/4 ≤ a ≤ 1。',
        '令 f(x) = x² + 2ax − 3。开口向上，区间最大值在端点取得。\nf(−2) = 1 − 4a ≤ 0，得到 a ≥ 1/4。\nf(1) = 2a − 2 ≤ 0，得到 a ≤ 1。\n所以 1/4 ≤ a ≤ 1。')

unit('分离参数','第 08 题中 a 的系数是 x²，第 09 题中是 x² + 2x。在 [1, 2] 上，这两个系数都为正。\n把不等式化成 a ≥ g(x)。只要有一个 x 满足，就看 g(x) 能取到的最小值。')
problem('变式 6（1）',26,'难','除以 x² 求参数范围',
        '若存在 x ∈ [1, 2]，使得不等式 ax² + x + 1 ≥ 0 成立，\n求 a 的取值范围。\na ∈ _',
        ['[-2,inf)'],'a ≥ −2。',
        '因为 x² > 0，所以 a ≥ −1/x − 1/x²。\nx 从 1 增至 2 时，右边递增。\nx = 1 时，右边取最小值 −1 − 1 = −2。\n所以 a ≥ −2。')
problem('变式 6（2）',26,'难','提取 a 后求参数范围',
        '若存在 x ∈ [1, 2]，使得不等式 ax² + 2ax + 1 ≥ 0 成立，\n求 a 的取值范围。\na ∈ _',
        ['[-1/3,inf)'],'a ≥ −1/3。',
        '原不等式可写成 a(x² + 2x) ≥ −1。\n因为 x² + 2x > 0，所以 a ≥ −1/(x² + 2x)。\nx 从 1 增至 2 时，右边递增。\nx = 1 时，右边取最小值 −1/3。\n所以 a ≥ −1/3。')


def paragraphs(s):
    out=[]
    for line in s.splitlines():
        content=''.join('<span>'+escape(t)+'</span>' for t in line.split('　')) if line.count('_')>1 else escape(line)
        out.append('<p>'+content+'</p>')
    return ''.join(out)


def explanation(q):
    proof=paragraphs(q['proof'])
    if q['model']=='positive':
        return ('<div class="sign-proof"><div>'+proof+'</div>'+
                plot('positive','y = x² + x + 2 的最低点在 x 轴上方')+'</div>')
    return proof


def answer(q):
    return '<h3>答案</h3><div class="key">'+paragraphs(q['answer'])+'</div><h3>解析</h3>'+explanation(q)


def task(q, printing=False):
    keys=q['keys']
    it=iter(enumerate(keys,1))
    def field(_):
        order,key=next(it)
        wide=key[0] in '(['
        if printing:
            return '<span class="paperblank"></span>'
        return (f'<label class="slot"><input class="{"wide" if wide else "short"}" data-solution="{key}" '
                f'aria-label="第 {order} 空" autocomplete="off" spellcheck="false"><b></b></label>')
    body=re.sub('_',field,paragraphs(q['prompt']))
    if printing:
        return body
    helptext='填写数值，可用分数或小数。'
    if keys[0][0] in '([':
        helptext='用区间表示，例如 (1,3]。'
        if keys[0].startswith('('):
            helptext='用区间表示，无穷大可写 inf，全体实数可写 R。'
        elif any('inf' in v for v in keys):
            helptext+='正无穷可写 inf。'
    feedback=explanation(q) if q['model']=='positive' else ''
    return f'<form>{body}<div class="submit"><button>检查</button><span role="status">回车也可检查</span></div><small>{helptext}</small>{feedback}</form>'


def render(p):
    art=p['art']
    body=p['body']
    if p['style']=='front':
        links=[(2,'配方解方程'),(motivation_page,'从方程到函数'),(vertex_page,'顶点式'),(explore_page,'改变 a、h、k'),
               (units[0][1],'基础练习'),(units[2][1],'含参练习')]
        body='<nav>'+''.join(f'<a href="#p{i}"><small>{idx:02}</small>{label}</a>' for idx,(i,label) in enumerate(links,1))+'</nav>'
    if 'question' in p:
        body=task(p['question'])
    headline=f'<div class="type">{p["kind"]}</div><h1>{p["title"]}<small lang="en">{p["english"]}</small></h1>'
    number=p.get('question',{}).get('num','')
    return (f'<section id="p{p["id"]}" class="{p["style"]}" data-q="{number}" hidden><div>{headline}{body}</div>'+
            ('<figure>'+art+'</figure>' if art else '')+'</section>')


def teacher(book):
    links=''.join(f'<a href="#g{i}">{name}</a>' for i,(name,_,_) in enumerate(units,1))
    out=[f'<article id="teacher" hidden><a href="{slug}#p1">返回课件</a><h1>二次函数 · 参考答案</h1><nav>'+links+'</nav>',
         '<h2>从配方到图像</h2><p>先用 h、k 简写配方结果。讲完求根公式，再说明为什么要研究二次式的值随 x 的变化。</p>',
         f'<p>第 {discriminant_page} 页看根号里的 Δ。Δ &gt; 0 时，加、减得到两个不同的数。Δ = 0 时，加零和减零得到同一个数。Δ &lt; 0 时，负数在实数范围内不能开平方。</p>',
         f'<p>第 {vertex_page} 页对照顶点式和静态图。平方项在 x = h 时最小。若 a &gt; 0，函数在此取最小值 k。若 a &lt; 0，函数在此取最大值 k。</p>',
         f'<p>第 {explore_page} 页让学生每次只调一个参数，观察开口和顶点。</p>',
         f'<p>第 {sign_page} 页对照两幅图。Δ &lt; 0 时，抛物线与 x 轴没有交点。开口向上时，最小值大于 0。开口向下时，最大值小于 0。</p>',
         '<p>Δ = 0 时，顶点就在 x 轴上，函数值能取到 0。</p>']
    for i,(name,_,guide) in enumerate(units,1):
        out.append(f'<h2 id="g{i}">{name}</h2><div class="key">{paragraphs(guide)}</div>')
        for q in questions:
            if q['group']!=i:
                continue
            out.append(f"""<div id="q{q['num']}" class="solution">
            <h2>{q['title']} <small>课件第 {q['id']} 页</small></h2>
            {task(q,True)}{answer(q)}
            <a href="{book}#page={q['pdf']}" target="_blank" rel="noopener">第一册 · 第 {q['lesson']} 讲 · 第 {q['printed']} 页 · {q['source']} ↗</a>
            <a href="#teacher">回到目录</a></div>""")
    return ''.join(out)+'</article>'


def write(dest,book):
    here=Path(__file__).resolve().parent
    css=(here/'parabola.css').read_text('utf-8-sig')
    js=(here/'parabola.js').read_text('utf-8-sig')
    def option(p):
        label=f'{p["id"]:02}　{p["title"]}'
        if q := p.get('question'):
            label+=f' · 教材第 {q["printed"]} 页 {q["source"]}'
        return f'<option value="{p["id"]}">{label}</option>'
    choices=''.join(map(option,slides))
    html=f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>二次函数 · A1 数学</title><style>{css}</style></head><body>
<div id="deck">
<header><a href="index.html">← 不等式</a><strong>第 3 讲　 二次函数</strong><a id="guide" href="?teacher" target="_blank" rel="noopener">老师入口 ↗</a></header>
<main>{''.join(render(p) for p in slides)}</main>
<footer><a href="#p1">封面</a><select aria-label="跳转到页面">{choices}</select>
<span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer><div id="progress"></div>
</div>{teacher(book)}<script>{js}</script></body></html>"""
    (dest/slug).write_text(html,encoding='utf8')
    print(title,len(slides),'pages,',len(questions),'questions')
