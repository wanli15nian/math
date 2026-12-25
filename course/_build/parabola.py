"""第一册第三讲下。运行 build_inequalities.py 生成课件和全章目录。"""
from html import escape
from inequality_inputs import controls
from inequality_sources import PRECALCULUS, openstax, web_link
from inequality_nav import HEADER_CSS, header
from pathlib import Path
import re

slug = '04-quadratic-functions.html'
title = '二次函数'
description = '配方求根、从图像解二次不等式、判别式与最值'
slides, questions, units = [], [], []


def formula(source, *, condition=''):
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
    suffix = '<mspace width="0.75em"/>' + parse(f'({condition})') if condition else ''
    return '<math>' + parse(source) + suffix + '</math>'


def square_step(equation, note='', *, condition=''):
    arrow = formula('⇒') if note else ''
    requirement = f'<span class="square-condition">{formula(f"({condition})")}</span>' if condition else ''
    return (f'<div class="square-step"><span class="square-note">{note}</span>'
            f'<span class="square-arrow">{arrow}</span>'
            f'<div class="square-equation">{formula(equation)}{requirement}</div></div>')


def root_steps(*equations):
    steps = []
    for i, equation in enumerate(equations):
        arrow = formula('⇒') if i else '<span></span>'
        steps.append(f'<div class="root-step">{arrow}{formula(equation)}</div>')
    return '<div class="root-steps">' + ''.join(steps) + '</div>'


def page(kind, name, body, style='', english='', art=''):
    slides.append(dict(id=len(slides)+1, kind=kind, title=name, body=body,
                       style=style, english=english, art=art))


def plot(scene, label):
    return f'<svg viewBox="0 0 520 430" data-scene="{scene}" role="img" aria-label="{label}"></svg>'


def unit(name, explain):
    units.append((name, len(slides)+1, explain))


page('A1 数学　/　第 7 章　/　04','二次函数','', 'front', 'Quadratic functions',
     plot('title','二次函数的图像与一对等高点'))

page('复习','从平方求根',
     '<div class="root-layout"><div class="root-examples">'
     '<div><h2>最简单的二次方程</h2>' +
     root_steps('x²=9', 'x=±3') + '</div>' +
     '<div><h2>次简单的：</h2>' +
     root_steps('(x-2)²=9', 'x-2=±3', 'x=±3+2') + '</div></div>' +
     '<div class="key root-method"><h2>配方法</h2>'
     '<p>就是把一个二次方程化成一个平方等于一个常数的形式，后面就好推导了。</p>'
     '<p class="root-example-label">例如：</p>' +
     root_steps('x²-4x-5=0', 'x²-4x+4=9', '(x-2)²=9') + '</div></div>',
     'board roots','Square roots')

completed_square = 'a(x+{b/2a})²+{4ac-b²/4a}=0'
short_form = 'a(x-h)²+k=0'
shift = 'h=-{b/2a}'
constant = 'k={4ac-b²/4a}'
isolated_term = 'a(x+{b/2a})²={b²-4ac/4a}'
isolated_square = '(x+{b/2a})²={b²-4ac/4a²}'
square_root_step = 'x+{b/2a}=±{√{b²-4ac}/2a}'
expanded_roots = 'x={-b±√{b²-4ac}/2a}'
discriminant = 'Δ=b²-4ac'
quadratic_roots = 'x={-b±√{Δ}/2a}'
double_root = 'x=-{b/2a}'

page('复习','配方法',
     '<div class="square-chain">' +
     square_step('ax²+bx+c=0', condition='a≠0') +
     square_step('a(x²+{b/a}x)+c=0', '提出 '+formula('a')) +
     square_step('a[x²+{b/a}x+({b/2a})²]-{b²/4a}+c=0', '补成平方') +
     square_step(completed_square, '合并') + '</div>' +
     '<div class="key square-notation">'
     '<div><strong>简写为</strong>'+formula(short_form)+'</div>' +
     '<div><span>其中</span><div class="square-equation">'+formula(shift+',')+formula(constant)+'</div></div>' +
     '</div>', 'square-work complete-square','Completing the square')

page('复习','求解',
     '<div class="root-solution-layout"><div class="square-chain">' +
     square_step(completed_square, condition='a≠0') +
     square_step(isolated_term, '移项') +
     square_step(isolated_square, '两边除以 '+formula('a')) +
     square_step(square_root_step, '开平方<span class="square-condition">'+formula('(b²-4ac≥0)')+'</span>') +
     square_step(expanded_roots, '移项') + '</div>' +
     '<div class="key root-cases">'
     '<div class="root-summary"><strong>判别式</strong>'+formula(discriminant) +
     '<strong>求根公式</strong>'+formula(quadratic_roots)+'</div><dl>' +
     '<div><dt>'+formula('Δ<0')+'</dt><dd>无实根</dd></div>' +
     '<div><dt>'+formula('Δ=0')+'</dt><dd>一个实根<span class="root-double">'+formula(double_root)+'（重根）</span></dd></div>' +
     '<div><dt>'+formula('Δ>0')+'</dt><dd>两个不同实根</dd></div>' +
     '</dl></div></div>', 'square-work root-solution')

motivation_page = len(slides)+1
page('引入','为什么研究二次函数？',
     '<h2>解方程</h2>'+formula('ax²+bx+c=0', condition='a≠0')+
     '<p>我们只关心哪些 x 能使 <span>'+formula('ax²+bx+c')+' 等于 0。</span></p>'
     '<h2>研究二次函数</h2>'+formula('y=ax²+bx+c')+
     '<p>用 y 表示 '+formula('ax²+bx+c')+' 的值。</p>'
     '<p>我们不仅关心 y 什么时候等于 0，<br>'
     '还关心 x 变化时，y 怎样随之变化。</p>',
     'board why')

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


vertex_page = len(slides)+1
vertex_form = ('<div class="key coefficients">'+formula('y=a(x-h)²+k')+
               '<div>'+formula('h=-{b/2a}')+formula('k={4ac-b²/4a}')+'</div></div>')
page('图像','顶点式',
     '<div class="vertex-lesson">'
     '<div class="vertex-general">'+formula('y=ax²+bx+c')+'<small>'+formula('(a≠0)')+'</small></div>' +
     '<div class="key vertex-form-box">'
     '<div><span class="vertex-note">配方后</span>'+formula('y=a(x-h)²+k')+'</div>' +
     '<div class="vertex-parameters">'+formula(shift)+formula(constant)+'</div></div>' +
     '<p class="vertex-reason"><span>平方项 '+formula('(x-h)²≥0')+'，</span><span>为 '+formula('0')+' 时得到顶点。</span></p>' +
     '<div class="key vertex-conclusion">'
     '<div><strong>顶点</strong>'+formula('(h,k)')+'</div>' +
     '<div><strong>对称轴</strong>'+formula('x=h')+'</div></div></div>',
     'paired vertex','Vertex form',
     '<div class="still">'+plot('fixed','开口向上的二次函数图像，对称轴 x = −b/(2a) 经过顶点')+
     '<div class="axis-label">'+formula('x=-{b/2a}')+'</div>'
     '<div class="coordinate">'+formula('(-{b/2a},{4ac-b²/4a})')+'</div></div>')

def slider(name, desc, start, end, value, step):
    return f"""<label class="slider"><i>{name}</i>
      <input type="range" name="{name}" min="{start}" max="{end}" step="{step}" value="{value}" aria-label="{desc}">
      <output>{value}</output></label>"""

def live_graph(scene, parameters):
    return ('<div class="graph-expression"></div>'+
            plot(scene, f'改变 {parameters}，观察函数图像的变化')+
            '<div class="caption" aria-live="polite"></div>')


opening = (slider('a','开口方向和宽窄',0,11,7,1)+
           '<p>a 的正负决定开口方向，|a| 越大，开口越窄。</p>')
explore_page = len(slides)+1
page('动手试一试','改变 a、h、k',
     vertex_form+opening+
     slider('h','左右移动',-5,5,1,.5)+'<p>左右移动</p>'+
     slider('k','上下移动',-6,6,-4,.5)+'<p>上下移动</p>',
     'paired transform','',live_graph('move','a、h、k'))

general_page = len(slides)+1
page('动手试一试','改变 a、b、c',
     '<div class="key coefficients">'+formula('y=ax²+bx+c')+
     '<div><span>对称轴</span>'+formula('x=-{b/2a}')+'</div></div>'+opening+
     slider('b','改变 b，观察对称轴',-4,4,-2,.5)+'<p>改变 b，对称轴左右移动，图像仍经过 (0, c)。</p>'+
     slider('c','改变 c，观察图像与 y 轴的交点',-4,4,-3,.5)+'<p>c 增大，图像上移。c 减小，图像下移。</p>',
     'paired transform','',live_graph('general','a、b、c'))

discriminant_page = len(slides)+1
page('图像','判别式',
     '<span class="delta-formula">'+formula('Δ=b²-4ac')+'</span>'
     '<div class="identities"><div class="key">'
     '<span>顶点式</span>'+formula('f(x)=a(x-h)²+k')+
     '<span>求根公式</span><div class="root-formula">'+formula('x={-b±√{Δ}/2a}')+' <small>（Δ ≥ 0）</small></div>'
     '</div><div class="key">'
     '<span>顶点横坐标</span>'+formula('h=-{b/2a}')+
     '<span>顶点纵坐标</span>'+formula('k=-{Δ/4a}')+
     '</div></div><div class="analysis-area"><div class="cases">'
     '<table aria-label="按判别式比较三种情况"><colgroup><col><col><col><col></colgroup>'
     '<thead><tr><th scope="row">开口方向</th>'+
     ''.join(f'<td><button type="button" data-a="{a}">{formula(expr)}</button></td>'
             for a,expr in [(1,'a>0'),(-1,'a<0')])+
     '<td></td></tr><tr><th scope="row">判别式</th>'+
     ''.join(f'<th scope="col"><button data-delta="{d}">{formula(expr)}</button></th>'
             for d,expr in [(1,'Δ>0'),(0,'Δ=0'),(-1,'Δ<0')])+
     '</tr></thead><tbody>'
     '<tr class="height-row"><th scope="row">'+formula('k')+'</th><td></td><td></td><td></td></tr>'
     '<tr class="vertex-row"><th scope="row">顶点位置</th><td></td><td></td><td></td></tr>'
     '<tr class="roots-row"><th scope="row"><button data-row="0">方程的根</button></th>'
     '<td>两个</td><td>一个</td><td>无</td></tr>'+
     ''.join(f'<tr><th scope="row"><button data-row="{i}"></button></th><td></td><td></td><td></td></tr>'
             for i in (1,2))+
     '<tr class="verdict"><th scope="row">函数值</th><td></td><td></td><td></td></tr>'
     '</tbody></table>'
     '<label class="include-equality"><input type="checkbox" checked>不等式包含等号</label></div>'
     '<figure aria-live="polite"><svg viewBox="0 0 420 340" role="img"></svg></figure>'
     '</div>', 'comparison')


def problem(source, printed, difficulty, focus, body, keys, answer, proof, model='', *, lesson=3, pdf_page=None, reference=None, web=None):
    number = len(questions)+1
    label = f'第 {number:02} 题'
    assert keys and body.count('_') == len(keys)
    q = dict(id=len(slides)+1,num=number,title=label,source=source,lesson=lesson,
             printed=printed,pdf=pdf_page if pdf_page is not None else (printed if reference or web else printed-1),
             level=difficulty,target=focus,prompt=body,keys=keys,answer=answer,
             proof=proof,group=len(units),supplement=False,model=model)
    if reference:
        q.update(reference=reference, supplement=True)
    if web:
        q['web']=web
    questions.append(q)
    page('练习',label,'','practice')
    slides[-1]['question']=q


notes_ref = '第2讲　一元二次不等式及其解法'
set_ref = '第2讲　高效演练分层突破'

unit('一元二次不等式','求 y > 0，就是看哪些 x 对应的图像在横轴上方。\n第 01 题要同时看开口方向和判别式。第 02、03 题对照两个零点之间和外侧。第 04 题没有实根。\n第 05 题把两条限制取交集。')
problem('变式 1（1）',30,'简单','开口向上，没有零点',
        '解下列不等式\nx² + x + 2 > 0\nx ∈ _',
        ['(-inf,inf)'],'x ∈ ℝ。',
        'a = 1 > 0，函数图像开口向上。\nΔ = 1² − 4 × 1 × 2 = −7 < 0，图像与 x 轴没有交点。\n所以对任意实数 x，x² + x + 2 恒大于 0。',model='positive',lesson=4,pdf_page=28)

problem('易错纠偏 1',2,'简单','开口向下，含两个零点',
        '解不等式。\n−x² − 2x + 3 ≥ 0\nx ∈ _',['[-3,1]'],'[−3, 1]',
        '−x² − 2x + 3 = −(x + 3)(x − 1)。\n零点是 −3 和 1，开口向下，两根之间的图像在横轴上方。\n题目允许等于 0，所以保留两个端点。',reference=notes_ref)
problem('易错纠偏 2',2,'简单','公因式不能直接约去',
        '解不等式。\n2x(x − 7) > 3(x − 7)\nx ∈ _',['(-inf,3/2)U(7,inf)'],'(−∞, 3/2) ∪ (7, +∞)',
        'x − 7 的符号未知，不能直接约去。\n把右边移到左边，再提取公因式。\n(x − 7)(2x − 3) > 0\n两个零点是 3/2 和 7。开口向上，在两根外侧取正值。\n严格大于 0，两个零点都不取。',reference=notes_ref)
problem('练习 9',None,'简单','开口向下，没有零点',
        '分别解下列不等式。\n① −x² + 2x − 4 ≤ 0，解集为 _\n② −x² + 2x − 4 ≥ 0，解集为 _',
        ['(-inf,inf)','empty'],'① ℝ\n② ∅',
        '−x² + 2x − 4 = −(x − 1)² − 3。\n最大的函数值只有 −3，在 x = 1 时取得。\n① 图像始终低于横轴，所有实数都符合。\n② 图像上没有一点达到横轴，所以无解。',web=openstax('9.9'))
problem('考点一 · 考法全练 1',4,'难','两个二次不等式取交集',
        '解不等式。\n0 < x² − x − 2 ≤ 4\nx ∈ _',['[-2,-1)U(2,3]'],'[−2, −1) ∪ (2, 3]',
        '① 大于 0，要求 (x + 1)(x − 2) > 0。\n得到 x < −1 或 x > 2。\n② 不超过 4，要求 x² − x − 6 ≤ 0。\n即 (x + 2)(x − 3) ≤ 0，得到 −2 ≤ x ≤ 3。\n只保留①在 [−2, 3] 中的部分。\n−1 和 2 使原式中间一项为 0，必须排除。',reference=notes_ref)


unit('区间上的最值','第 06、07 题都开口向上，顶点都在给定区间内。\n顶点给出最小值。\n顶点式中 (x − h)² 随离轴距离增大而增大。\n离轴最远的点在端点，所以比较两个端点就能得到最大值。')
problem('例题 2',21,'简单','区间内的最大值和最小值',
        '函数 y = x² − 2x + 5（0 ≤ x ≤ 4）的\n最大值为 _，　最小值为 _。',
        ['13','4'],'最大值 13，最小值 4。',
        'y = (x − 1)² + 4。\nx = 1 在区间内，最小值是 4。\n左右端点的函数值是 5 和 13，最大值是 13。')
problem('课后巩固 1',27,'简单','闭区间上的最值',
        '函数 y = x² + x + 2（−1 ≤ x ≤ 3）的\n最大值为 _，　最小值为 _。',
        ['14','7/4'],'最大值 14，最小值 7/4。',
        'y = (x + 1/2)² + 7/4。\nx = −1/2 在区间内，此时取最小值 7/4。\nf(−1) = 2，f(3) = 14，故最大值是 14。')

unit('恒成立与存在性','两题的左边都是 x² + x + a。\n第 08 题要求每个实数 x 都满足，看最低点。\n第 09 题只需区间内有一个 x 满足，看区间内的最高点。')
problem('例题 5（2）',24,'简单','由最小值求参数范围',
        '若不等式 x² + x + a ≥ 0 对一切实数 x 恒成立，\n求 a 的取值范围。\na ∈ _',
        ['[1/4,inf)'],'a ≥ 1/4。',
        'x² + x + a = (x + 1/2)² + a − 1/4。\nx = −1/2 时，最小值为 a − 1/4。\n要使不等式恒成立，最低点也必须在横轴上或上方。\n反过来，最低点符合条件，其余各点就都符合。\n因此 a − 1/4 ≥ 0。\n所以 a ≥ 1/4。')
problem('例题 6',26,'简单','存在一个非负函数值',
        '若存在 x ∈ [−2, 2]，使得不等式 x² + x + a ≥ 0 成立，\n求 a 的取值范围。\na ∈ _',
        ['[-6,inf)'],'[−6, +∞)',
        '令 f(x) = x² + x + a。开口向上，最大值在端点取得。\nf(−2) = a + 2，f(2) = a + 6。\n若最大值为负，所有函数值都为负。\n若最大值非负，取 x = 2 就满足题意。\n因此 a + 6 ≥ 0，得 a ≥ −6。\na = −6 时，x = 2 满足要求。')

unit('区间上恒成立','两题都要求整段图像不高于横轴。函数图像开口向上，最大值在端点取得，因此两端都要检验。\n第 10 题的两个端点是 −1 和 1。第 11 题换成 −2 和 1，注意左端点的平方和一次项都变了。')
problem('课后巩固 3',27,'简单','区间上恒不大于零',
        '若不等式 x² + 2ax − 3 ≤ 0 对一切 x ∈ [−1, 1] 恒成立，\n求 a 的取值范围。\na ∈ _',
        ['[-1,1]'],'[−1, 1]',
        '令 f(x) = x² + 2ax − 3。开口向上，检验两个端点即可。\nf(−1) = −2 − 2a ≤ 0，得 a ≥ −1。\nf(1) = −2 + 2a ≤ 0，得 a ≤ 1。\n所以 −1 ≤ a ≤ 1。')
problem('例题 5（1）',24,'难','非对称区间上恒不大于零',
        '若 −2 ≤ x ≤ 1 时，不等式 x² + 2ax − 3 ≤ 0 恒成立，\n求 a 的取值范围。\na ∈ _',
        ['[1/4,1]'],'1/4 ≤ a ≤ 1。',
        '令 f(x) = x² + 2ax − 3。开口向上，区间最大值在端点取得。\nf(−2) = 1 − 4a ≤ 0，得到 a ≥ 1/4。\nf(1) = 2a − 2 ≤ 0，得到 a ≤ 1。\n所以 1/4 ≤ a ≤ 1。')

unit('分离参数','第 12 题中 a 的系数是 x²，第 13 题中是 x² + 2x。在 [1, 2] 上，这两个系数都为正。\n把不等式化成 a ≥ g(x)。只要有一个 x 满足，就看 g(x) 能取到的最小值。')
problem('变式 6（1）',26,'难','除以 x² 求参数范围',
        '若存在 x ∈ [1, 2]，使得不等式 ax² + x + 1 ≥ 0 成立，\n求 a 的取值范围。\na ∈ _',
        ['[-2,inf)'],'a ≥ −2。',
        '因为 x² > 0，所以 a ≥ −1/x − 1/x²。\nx 从 1 增至 2 时，1/x 和 1/x² 都减小，取相反数后两项都增大。\nx = 1 时，右边取最小值 −1 − 1 = −2。\n若 a < −2，区间内没有满足条件的 x。\n若 a ≥ −2，取 x = 1 即可。')
problem('变式 6（2）',26,'难','提取 a 后求参数范围',
        '若存在 x ∈ [1, 2]，使得不等式 ax² + 2ax + 1 ≥ 0 成立，\n求 a 的取值范围。\na ∈ _',
        ['[-1/3,inf)'],'a ≥ −1/3。',
        '原不等式可写成 a(x² + 2x) ≥ −1。\n因为 x² + 2x > 0，所以 a ≥ −1/(x² + 2x)。\nx 从 1 增至 2 时，正分母增大，倒数减小，取相反数后右边增大。\nx = 1 时，右边取最小值 −1/3。\n若 a < −1/3，区间内没有满足条件的 x。\n若 a ≥ −1/3，取 x = 1 即可。')



unit('零点与解集','第 14 题从解集的端点反推系数。')
problem('基础题组练 9',2,'难','由解集反推系数',
        '已知 ax² + 5x − 2 > 0 的解集是 (1/2, 2)。\n① a = _\n② ax² − 5x + a² − 1 > 0 的解集为 _',
        ['-2','(-3,1/2)'],'① a = −2\n② (−3, 1/2)',
        '① 正值区间两端是零点。代入 x = 2，得 4a + 10 − 2 = 0。\na = −2 时，原式左边为 −(2x − 1)(x − 2)，正值区间确为 (1/2, 2)。\n② 代入 a = −2，得 −2x² − 5x + 3 > 0。\n两边乘 −1，不等号反向。\n(2x − 1)(x + 3) < 0\n两根之间为负，故 −3 < x < 1/2。',reference=set_ref)
unit('恒成立与退化情形','第 15、16 题先看二次项系数能否为零。')
problem('变式 5（1）',25,'难','非严格恒成立与二次项消失',
        '若 ax² + 2ax − 3 ≤ 0 对所有实数 x 恒成立，\n求 a 的取值范围。\na ∈ _',['[-3,0]'],'[−3, 0]',
        '先配方，左边为 a(x + 1)² − a − 3。\n当 a = 0 时，左边恒为 −3，符合要求。\n当 a > 0 时，取足够大的 x，左边会大于 0。\n当 a < 0 时，在 x = −1 处取得最大值 −a − 3。\n最大值不超过 0，等价于 a ≥ −3。\n合并可得 −3 ≤ a ≤ 0。')
problem('易错纠偏 3',2,'难','严格恒负与端点取舍',
        '若 mx² + mx − 1 < 0 对所有实数 x 恒成立，\n求 m 的取值范围。\nm ∈ _',['(-4,0]'],'(−4, 0]',
        'm = 0 时，左边恒等于 −1，满足条件。\nm > 0 时，开口向上，不可能恒负。\nm < 0 时，开口向下，必须与横轴没有交点。\nΔ = m² + 4m = m(m + 4) < 0\n所以 −4 < m < 0。\nm = −4 时，左边为 −(2x + 1)²，可取 0，必须排除。\n再并入 m = 0，得到 (−4, 0]。',reference=notes_ref)
unit('高次式的正负','第 17 题有一个恒正的二次因子。\n第 18 题中的平方因子可能等于零，不能直接约去。\n第 19 题先求 x² 的范围，再分别考虑 x 的正负。')
problem('变式 1（3）',30,'难','利用恒正的二次因子判号',
        '解不等式。\nx³ + 2x² + 2x + 1 < 0\nx ∈ _',['(-inf,-1)'],'(−∞, −1)',
        '把左边写成 (x³ + 1) + 2x(x + 1)。\n用立方和公式分解 x³ + 1，再提取 x + 1。\n左边 = (x + 1)(x² + x + 1)。\nx² + x + 1 = (x + 1/2)² + 3/4 > 0。\n除以这个恒正的因子，方向不变。\nx + 1 < 0，即 x < −1。',lesson=4,pdf_page=28)



problem('练习 2（10）',None,'难','平方因子为零时不能约去',
        '解不等式。\n−x³ − 4x < −4x²\nx ∈ _',['(0,2)U(2,inf)'],'(0, 2) ∪ (2, +∞)',
        '两边同时乘 −1，不等号反向。\nx³ + 4x > 4x²\n移项，提出公因式 x。\nx(x² − 4x + 4) > 0\nx(x − 2)² > 0\n当 x = 2 时，乘积为 0，不符合要求。\n当 x ≠ 2 时，平方因子为正，乘积与 x 同号。\n所以在 x > 0 的范围内去掉 2。',web=PRECALCULUS)
problem('练习 2（11）',None,'难','用平方换元解四次不等式',
        '解不等式。\nx⁴ − 10x² + 9 ≤ 0\nx ∈ _',['[-3,-1]U[1,3]'],'[−3, −1] ∪ [1, 3]',
        '令 t = x²，则 t ≥ 0。\nt² − 10t + 9 ≤ 0\n(t − 1)(t − 9) ≤ 0\n所以 1 ≤ t ≤ 9，即 1 ≤ x² ≤ 9。\n开平方得到的是 1 ≤ |x| ≤ 3。\n正数部分为 1 ≤ x ≤ 3。\n负数部分为 −3 ≤ x ≤ −1。\n四个端点都使原式等于 0，全部保留。',web=PRECALCULUS)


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
        wide=key[0] in '([' or key=='empty'
        if printing:
            return '<span class="paperblank"></span>'
        return (f'<label class="slot"><input class="{"wide" if wide else "short"}" data-solution="{escape(key)}" '
                f'aria-label="第 {order} 空" autocomplete="off" spellcheck="false"><b></b></label>')
    body=re.sub('_',field,paragraphs(q['prompt']))
    if printing:
        return body
    feedback=explanation(q) if q['model']=='positive' else ''
    return f'<form>{body}{controls(keys)}{feedback}</form>'


def render(p):
    if p['kind']=='休息':
        return f'''<section class="tea" id="p{p['id']}" hidden><svg viewBox="0 0 122 120" width="112" role="img" aria-label="休息">
        <g fill="none" stroke="#719586" stroke-width="3" stroke-linecap="round">
        <path d="M18 48H94V66Q94 94 66 94H46Q18 94 18 66Z M94 55C121 48 121 82 92 79 M10 102H107"/>
        <path d="M41 37C51 27 30 23 42 12 M57 37C68 24 45 20 58 5 M73 37C83 27 62 23 74 12"/></g></svg></section>'''
    art=p['art']
    body=p['body']
    if p['style']=='front':
        links=[(2,'配方解方程'),(motivation_page,'从方程到函数'),(reading_page,'从图像读解集'),
               (vertex_page,'顶点式'),(explore_page,'动手试一试'),(discriminant_page,'判别式')]
        body='<nav>'+''.join(f'<a href="#p{i}"><small>{idx:02}</small>{label}</a>' for idx,(i,label) in enumerate(links,1))+'</nav>'
    if 'question' in p:
        body=task(p['question'])
    headline=f'<div class="type">{p["kind"]}</div><h1>{p["title"]}<small lang="en">{p["english"]}</small></h1>'
    number=p.get('question',{}).get('num','')
    return (f'<section id="p{p["id"]}" class="{p["style"]}" data-q="{number}" hidden><div>{headline}{body}</div>'+
            ('<figure>'+art+'</figure>' if art else '')+'</section>')


def reference_link(q, book):
    if 'web' in q:
        return web_link(q)
    if 'reference' in q:
        book = f'../../reference/高考教材/02-不等式/{q["reference"]}.pdf'
        ref = f'{q["reference"]} · PDF 第 {q["pdf"]} 页'
    else:
        ref = f'第一册 · 第 {q["lesson"]} 讲 · 第 {q["printed"]} 页'
    return f'<a href="{book}#page={q["pdf"]}" target="_blank" rel="noopener">{ref} · {q["source"]} ↗</a>'


def teacher(book):
    links=''.join(f'<a href="#g{i}">{name}</a>' for i,(name,_,_) in enumerate(units,1))
    out=[f'<article id="teacher" hidden><a href="{slug}#p1">返回课件</a><h1>二次函数 · 参考答案</h1><nav>'+links+'</nav>',
         '<h2>从配方到图像</h2><p>第 2 页　x² = 9 时，x = ±3。<br>(x − 2)² = 9 时，把 x − 2 看成一个数，得到 x − 2 = ±3。<br>两边加 2，得到 x = ±3 + 2，即 x = −1 或 5。</p>'
         '<p>由 x² − 4x − 5 = 0 移项得到 x² − 4x = 5。<br>两边加 4，得到 x² − 4x + 4 = 9，即 (x − 2)² = 9。</p>',
         '<p class="square-teacher">第 3 页　'+formula('a≠0')+' 时，先提出 '+formula('a')+'，再在括号内加上 '+formula('({b/2a})²')+'。<br>'
         '外面同时减去 '+formula('a({b/2a})²')+'，保持总值不变。<br>合并得到 '+formula(completed_square)+'。<br>'
         '简写为 '+formula(short_form)+'，其中 '+formula(shift)+'，'+formula(constant)+'。</p>',
         '<p class="square-teacher">第 4 页　从 '+formula(completed_square)+' 出发，其中 '+formula('a≠0')+'。<br>'
         '移项，得到 '+formula(isolated_term)+'。<br>'
         '两边除以 '+formula('a')+'，得到 '+formula(isolated_square)+'。<br>'
         '当 '+formula('b²-4ac≥0')+' 时，两边开平方。因为 '+formula('√{4a²}=2|a|')+'，两支的分母起初是 '+formula('2|a|')+'。<br>'
         '用 '+formula('±')+' 合写两支时，分母可写成 '+formula('2a')+'。'+formula('a<0')+' 时两支只是互换，得到的解相同。于是 '+formula(square_root_step)+'。<br>'
         '再移项得到 '+formula(expanded_roots)+'。判别式是 '+formula(discriminant)+'，求根公式写成 '+formula(quadratic_roots)+'。<br>' +
         formula('Δ<0')+' 时无实根。<br>'+formula('Δ=0')+' 时有一个实根 '+formula(double_root)+'（重根）。<br>' +
         formula('Δ>0')+' 时有两个不同实根。</p>',
         f'<p>第 {motivation_page} 页　解方程 ax² + bx + c = 0（a ≠ 0），只需找出满足方程的 x。<br>'
         '把同一个式子的值记作 y。<br>研究二次函数时，除了看 y 什么时候等于 0，还要看 x 变化时这个式子的值怎样变化。</p>',
         '<h2>从图像读解集</h2>',
         f'<p>第 {reading_page} 页　先写出 f(x) = ax² + bx + c（a ≠ 0）。<br>依次点击三个方块，对照图像看 f(x) 等于零、大于零和小于零时，x 可以取哪些值。<br>图中以 f(x) = x² − x − 6 = (x + 2)(x − 3) 为例。<br>当纵坐标等于 0 时，点就在 x 轴上。两个交点的横坐标 −2 和 3 就是方程的解。<br>'
         '切换到大于零或小于零时，先看图中标出的部分，再看 x 轴上同色的范围。<br>'
         '虚线连接图上的点和它的横坐标。<br>两个交点处的函数值都是 0，所以解严格不等式时两端都用空心点。<br>'
         '图像在两根之间低于横轴，所以 f(x) &lt; 0 的解集是 (−2, 3)。<br>'
         '两根外侧的图像高于横轴，所以 f(x) &gt; 0 的解集是 (−∞, −2) ∪ (3, +∞)。</p>',
         '<h2>顶点式与参数</h2>',
         f'<p>第 {vertex_page} 页对照顶点式和图像。<br>平方项 (x − h)² ≥ 0，为 0 时得到顶点。<br>顶点　　(h, k)<br>对称轴　x = −b/(2a)<br>若 a &gt; 0，函数在此取最小值 k。<br>若 a &lt; 0，函数在此取最大值 k。</p>',
         f'<p>第 {explore_page} 页让学生每次只调一个参数，观察开口和顶点。</p>',
         f'<p>第 {general_page} 页的初始图像与上一页相同，(x − 1)² − 4 = x² − 2x − 3。<br>'
         '固定 a、c，改变 b，观察对称轴怎样移动。令 x = 0，可知图像始终经过 (0, c)。<br>'
         '固定 a、b，改变 c，图像上下移动，对称轴不变。</p>',
         f'<h2>第 {discriminant_page} 页　判别式</h2>'
         '<p>判别式（discriminant）Δ = b² − 4ac 是求根公式中根号内的式子。<br>'
         '当 Δ ≥ 0 时，方程 f(x) = 0 的实根为 '+formula('x={-b±√{Δ}/2a}')+'。<br>'
         '由顶点式可知，h = −b/(2a)，k = (4ac − b²)/(4a) = −Δ/(4a)。<br>'
         '先选 a &gt; 0，再按顺序点击判别式的三列。</p>'
         '<p>Δ &gt; 0 时，k &lt; 0，顶点在 x 轴下方。<br>'
         '方程有两个不同实根 x₁ &lt; x₂。<br>'
         'f(x) ≥ 0 的解为 x ≤ x₁ 或 x ≥ x₂。<br>'
         'f(x) ≤ 0 的解为 x₁ ≤ x ≤ x₂。</p>'
         '<p>Δ = 0 时，k = 0，顶点在 x 轴上。<br>'
         '两个根重合在 x₀ = h。<br>f(x) ≥ 0 的解集为 ℝ，f(x) ≤ 0 的解集为 {x₀}。</p>'
         '<p>Δ &lt; 0 时，k &gt; 0，顶点在 x 轴上方。<br>'
         '方程没有实根，函数恒正。</p>'
         '<p>改选 a &lt; 0，按同样的顺序看三列。<br>'
         'Δ &gt; 0 时，f(x) ≥ 0 的解为 x₁ ≤ x ≤ x₂。<br>'
         'f(x) ≤ 0 的解为 x ≤ x₁ 或 x ≥ x₂。<br>'
         'Δ = 0 时，函数恒非正。<br>Δ &lt; 0 时，函数恒负。</p>'
         '<p>点击两个不等式的行标题，在右图中读出解集。<br>'
         '勾选“不等式包含等号”时，零点同时满足 f(x) ≥ 0 和 f(x) ≤ 0，用实心点表示。<br>'
         '取消勾选后，零点不满足严格不等式，用空心点表示。<br>'
         '例如 a &gt; 0 且 Δ = 0 时，f(x) ≤ 0 的解集是 {x₀}，f(x) &lt; 0 的解集是 ∅。</p>',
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
            {reference_link(q,book)}
            <a href="#teacher">回到目录</a></div>""")
    return ''.join(out)+'</article>'


def write(dest,book):
    here=Path(__file__).resolve().parent
    css=(here/'parabola.css').read_text('utf-8-sig')
    js=(here/'parabola.js').read_text('utf-8-sig')
    css += (here/'inequality_inputs.css').read_text('utf8')
    js += '\n' + (here/'inequality_inputs.js').read_text('utf8')
    js += '\n' + (here/'teacher_shortcut.js').read_text('utf8')
    def option(p):
        label=f'{p["id"]:02}　{p["title"]}'
        if q := p.get('question'):
            ref = q['web'][0] if 'web' in q else f'配套第 {q["pdf"]} 页' if q['supplement'] else f'教材第 {q["printed"]} 页'
            label+=f' · {ref} {q["source"]}'
        return f'<option value="{p["id"]}">{label}</option>'
    choices=''.join(map(option,slides))
    html=f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>二次函数 · A1 数学</title><style>{css}{HEADER_CSS}</style></head><body>
<div id="deck">
{header(slug[:2], title)}
<main>{''.join(render(p) for p in slides)}</main>
<footer><select aria-label="跳转到页面">{choices}</select>
<span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer><div id="progress"></div>
</div>{teacher(book)}<script>{js}</script></body></html>"""
    (dest/slug).write_text(html,encoding='utf8')
    print(title,len(slides),'pages,',len(questions),'questions')
