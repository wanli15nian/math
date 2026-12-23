"""第一册第三讲下。运行 build_inequalities.py 生成课件和全章目录。"""
from html import escape
from inequality_nav import HEADER_CSS, header
from pathlib import Path
import re

slug = '03-quadratic-functions.html'
title = '二次函数'
description = '配方求根、从图像解二次不等式、判别式与最值'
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
     plot('title','二次函数的图像与一对等高点'))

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

motivation_page = len(slides)+1
page('引入','为什么研究二次函数？',
     '<h2>解方程</h2>'+formula('ax²+bx+c=0')+'　<small>a ≠ 0</small>'
     '<p>我们只关心哪些 x 能使 <span>'+formula('ax²+bx+c')+' 等于 0。</span></p>'
     '<h2>研究二次函数</h2>'+formula('y=ax²+bx+c')+
     '<p>用 y 表示 '+formula('ax²+bx+c')+' 的值。</p>'
     '<p>我们不仅关心 y 什么时候等于 0，<br>'
     '还关心 x 变化时，y 怎样随之变化。</p>',
     'board why')

vertex_page = len(slides)+1
vertex_form = ('<div class="key coefficients">'+formula('y=a(x-h)²+k')+
               '<div>'+formula('h=-{b/2a}')+formula('k={4ac-b²/4a}')+'</div></div>')
page('图像','顶点式',
     formula('y=ax²+bx+c')+'　<small>a ≠ 0</small>'
     '<p>配方后</p>'+vertex_form+
     '<p>因为 '+formula('(x-h)²≥0')+'，</p>'
     '<p>所以 '+formula('x=-{b/2a}')+' 时，平方项为 0，<span>y = k。</span></p>'
     '<div class="features"><span><strong>顶点</strong>　(h, k)</span>'
     '<span><strong>对称轴</strong>　'+formula('x=-{b/2a}')+'</span></div>',
     'paired vertex','Vertex form',
     '<div class="still">'+plot('fixed','开口向上的二次函数图像，对称轴 x = −b/(2a) 经过顶点')+
     '<div class="axis-label">'+formula('x=-{b/2a}')+'</div>'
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
     'paired transform','',plot('move','改变 a、h、k，观察函数图像的变化')+
     '<div class="caption" aria-live="polite"></div>')

reading_page = len(slides)+1
page('图像','二次函数、方程与不等式',
     '<div class="quadratic">二次函数　'+formula('f(x)=ax²+bx+c')+'　<small>a ≠ 0</small></div>'
     '<div class="read-options" role="group" aria-label="选择方程或不等式">'+
     ''.join(f'<button type="button" data-relation="{escape(op)}" aria-controls="read-graph">'
             f'<span class="statement"><strong>{name}</strong>{formula("ax²+bx+c"+op+"0")}'
             f'<span>即 {formula("f(x)"+op+"0")}</span></span>'
             f'<span class="meaning">{meaning}</span></button>'
             for op,name,meaning in [
                 ('=','解方程','就是求 f(x) 的图像与 x 轴交点的横坐标。'),
                 ('>','解不等式','就是求 f(x) 的图像在 x 轴上方时 x 的取值范围。'),
                 ('<','解不等式','就是求 f(x) 的图像在 x 轴下方时 x 的取值范围。')])+
     '</div>', 'paired reading','',
     '<div id="read-graph"><div class="graph-expression">y = x² − x − 6</div>'
     '<svg viewBox="0 0 420 360" role="img"></svg>'
     '<div class="caption" aria-live="polite">'+
     ''.join(f'<div hidden><span>例　x² − x − 6 {escape(op)} 0</span><span>{escape(answer)}</span></div>'
             for op,answer in [('=','x = −2 或 x = 3'),('>','x < −2 或 x > 3'),('<','−2 < x < 3')])+
     '</div></div>')


discriminant_page = len(slides)+1
page('图像','顶点与 x 轴的位置',
     '<button class="flip"></button><p class="orientation">'+formula('f(x)=a(x-h)²+k')+'<span></span></p>'
     '<div class="views" role="group" aria-label="顶点的位置">'+
     ''.join(f'<button data-view="{i}">{label}</button>' for i,label in
             [(0,'在轴下方'),(1,'在轴上'),(2,'在轴上方'),(-1,'三图对照')])+
     '</div><div class="focus"><svg viewBox="0 0 340 220" role="img"></svg>'
     '<div class="lesson" aria-live="polite"><h2></h2><div class="explain"></div>'
     '<div class="key"></div></div></div>'
     '<div class="overview" hidden>'
     '<table><thead><tr><th scope="col">图像</th>'+
     ''.join(f'<th scope="col"><button class="diagram" data-view="{i}"><span></span>'
             '<svg viewBox="0 0 340 190" role="img"></svg></button></th>' for i in range(3))+
     '</tr></thead><tbody><tr class="delta"><th scope="row">判别式</th>'+
     ''.join(f'<td>{formula("Δ"+op+"0")}</td>' for op in '>=<')+
     '</tr>'+''.join('<tr><th scope="row"><button data-row="'+str(i)+'"></button></th><td></td><td></td><td></td></tr>'
                    for i in range(3))+
     '<tr class="verdict"><th scope="row">函数值</th><td></td><td></td><td></td></tr></tbody></table>'
     '<label><input type="checkbox"> 不等式包含等号</label></div>'
     '<details class="derivation"><summary>用判别式判断顶点的位置</summary>'
     '<div class="key"><p>对于 '+formula('f(x)=ax²+bx+c')+'，判别式 <small lang="en">discriminant</small> 为 '+formula('Δ=b²-4ac')+'。</p>'
     '<p>配方得到顶点的纵坐标　'+formula('k={4ac-b²/4a}=-{Δ/4a}')+'。</p>'
     '<p class="connection"></p></div></details>', 'comparison')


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
        'a = 1 > 0，函数图像开口向上。\nΔ = 1² − 4 × 1 × 2 = −7 < 0，图像与 x 轴没有交点。\n所以对任意实数 x，x² + x + 2 恒大于 0。',model='positive',lesson=4,pdf_page=28)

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

unit('区间上恒成立','两题都要求整段图像不高于横轴。函数图像开口向上，最大值在端点取得，因此两端都要检验。\n第 06 题的两个端点是 −1 和 1。第 07 题换成 −2 和 1，注意左端点的平方和一次项都变了。')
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
               (reading_page,'从图像读解集'),(discriminant_page,'顶点与判别式'),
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
         '<h2>从配方到图像</h2><p>先用 h、k 简写配方结果，再推导求根公式。</p>',
         f'<p>第 {motivation_page} 页　解方程只需找出使 ax² + bx + c 等于 0 的 x。<br>'
         '把同一个式子的值记作 y。<br>研究二次函数时，除了看 y 什么时候等于 0，还要看 x 变化时这个式子的值怎样变化。</p>',
         f'<p>第 {vertex_page} 页对照顶点式和静态图。<br>在 x = −b/(2a) 时，平方项为 0。<br>若 a &gt; 0，函数在此取最小值 k。<br>若 a &lt; 0，函数在此取最大值 k。</p>',
         f'<p>第 {explore_page} 页让学生每次只调一个参数，观察开口和顶点。</p>',
         '<h2>从图像读解集</h2>',
         f'<p>第 {reading_page} 页　先写出 f(x) = ax² + bx + c（a ≠ 0）。<br>依次点击三个方块，对照图像看 f(x) 等于零、大于零和小于零时，x 可以取哪些值。<br>图中以 f(x) = x² − x − 6 = (x + 2)(x − 3) 为例。<br>当纵坐标等于 0 时，点就在 x 轴上。两个交点的横坐标 −2 和 3 就是方程的解。<br>'
         '切换到大于零或小于零时，先看图中标出的部分，再看 x 轴上同色的范围。<br>'
         '虚线连接图上的点和它的横坐标。<br>两个交点处的函数值都是 0，所以解严格不等式时两端都用空心点。<br>'
         '图像在两根之间低于横轴，所以 f(x) &lt; 0 的解集是 (−2, 3)。<br>'
         '两根外侧的图像高于横轴，所以 f(x) &gt; 0 的解集是 (−∞, −2) ∪ (3, +∞)。</p>',
         f'<h2>第 {discriminant_page} 页　顶点与 x 轴的位置</h2>'
         '<p>先固定 a &gt; 0。因为 (x − h)² ≥ 0，所以 f(x) ≥ k，且 x = h 时取到最小值 k。<br>'
         '依次切换顶点在 x 轴下方、在轴上、在轴上方三种情形。<br>'
         '随着最低点上移，两根之间的负值区间逐渐缩小，直到两根重合。<br>'
         '选“三图对照”，点 f(x) &lt; 0，再勾选“不等式包含等号”。<br>看中间一列，解集由空集变为只含重根的集合。</p>'
         '<p>展开“用判别式判断顶点的位置”。<br>由 k = (4ac − b²)/(4a) 得到 Δ = b² − 4ac = −4ak。<br>'
         '再看求根公式 x = (−b ± √Δ)/(2a)。<br>'
         'Δ &gt; 0 时，加、减得到两个不同的实根，记为 x₁ &lt; x₂。<br>'
         'Δ = 0 时，两个根重合在 x₀ = −b/(2a)，图像与横轴相切。<br>'
         'Δ &lt; 0 时，负数在实数范围内不能开平方，图像与横轴没有交点。</p>'
         '<p>把 &gt; 换成 ≥，观察哪些端点由空心变为实心。<br>'
         '再把 f(x) 换成 −f(x)，三个系数同时变号，零点不变，正负区间互换。</p>',
         '<p>不等式在 ℝ 上恒成立，等价于解集为 ℝ。<br>严格恒正、恒负要求图像与横轴没有交点。<br>'
         '允许取等时，还要包括相切的情形。此时只有 x = −b/(2a) 能取等。<br>'
         '例如 (x − 1)² 的最小值是 0，在 x = 1 时取得，所以它恒非负。</p>',
         '<p>在 ℝ 上，a &gt; 0 且 Δ ≤ 0 等价于恒非负，a &lt; 0 且 Δ ≤ 0 等价于恒非正。<br>'
         '全体实数上，开口向上看最小值 k，开口向下看最大值 k。<br>'
         '在 [3, 5] 上，x² − 4 的最小值是 3² − 4 = 5，两个零点都在区间外。</p>']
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
<title>二次函数 · A1 数学</title><style>{css}{HEADER_CSS}</style></head><body>
<div id="deck">
{header('第 3 讲', title)}
<main>{''.join(render(p) for p in slides)}</main>
<footer><select aria-label="跳转到页面">{choices}</select>
<span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer><div id="progress"></div>
</div>{teacher(book)}<script>{js}</script></body></html>"""
    (dest/slug).write_text(html,encoding='utf8')
    print(title,len(slides),'pages,',len(questions),'questions')
