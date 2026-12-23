"""考纲 7.2。数学图形在生成时写入 HTML，学生答案和教师答案共用同一张图。"""
from html import escape
from inequality_sources import openstax

slug, title = '05-linear-inequalities.html', '一次不等式与不等式组'
label, english = '考纲 7.2', 'Linear inequalities and systems'
description = '解一元一次不等式，在数轴和坐标平面上找公共部分'
groups, pages, questions = [], [], []
slides = [dict(kind='封面', id=1, title=title)]


def add(kind, title, **data):
    item = dict(kind=kind, group=len(groups), title=title, **data)
    pages.append(item)
    if kind != '组':
        slides.append(item)
        item['id'] = len(slides)
    return item


def group(name, principle, example, use, warning):
    if groups:
        add('休息', '休息')
    groups.append(name)
    add('组', name, guide=(principle, example, use, warning))


def lesson(title, en, body, graph=''):
    add('知识点', title, en=en, body=body, diagram='', layout='', illustration=graph)


def ask(section, n, target, prompt, keys, answer, proof, *, hard=False, plot=''):
    num = len(questions)+1
    assert prompt.count('?') == len(keys.split())
    questions.append(add('练习', f'第 {num:02} 题', num=num, source=f'练习 {n}',
                         web=openstax(section), level='难' if hard else '简单', target=target,
                         prompt=prompt, keys=keys.split(), choices=None, answer=answer, proof=proof,
                         illustration=plot, note='请在纸上作图，涂掉不满足条件的区域。'))


def toc():
    return ''.join(f'<a href="#p{p["id"]}"><small>{p["group"]:02}</small>{groups[p["group"]-1]}</a>'
                   for p in slides if p['kind']=='知识点' and slides[p['id']-2]['kind'] in ('休息','封面'))


def plane(desc, *bounds):
    """Draw a*x + b*y <= c (or < c if strict). Shade the excluded side."""
    corners = [(-6,-6),(6,-6),(6,6),(-6,6)]
    def pt(x,y):
        return f'{200+30*x:g},{200-30*y:g}'
    shade, edges = [], []
    for i,(a,b,c,strict) in enumerate(bounds):
        polygon, cross = [], []
        for (x,y),(u,v) in zip(corners, corners[1:]+corners[:1]):
            h,k = a*x+b*y-c, a*u+b*v-c
            if h >= 0:
                polygon.append(pt(x,y))
            if (h<0) != (k<0):
                point = pt(x+(u-x)*h/(h-k),y+(v-y)*h/(h-k))
                polygon.append(point)
                cross.append(point)
        shade.append(f'<polygon points="{" ".join(polygon)}" fill="#647883" opacity=".24"/>')
        color = ['#006950','#b34b21'][i]
        dash = 'stroke-dasharray="8 6"' if strict else ''
        edges.append(f'<polyline points="{" ".join(cross)}" stroke="{color}" stroke-width="3.3" {dash}/>')
    grid = ''.join(f'<path d="M20 {n}H380 M{n} 20V380"/>' for n in range(20,381,30))
    ticks = ''.join(f'<text x="{200+i*30}" y="219">{i}</text><text x="184" y="{205-i*30}">{i}</text>'
                    for i in (-4,-2,2,4))
    return f'''<figure class="region"><svg viewBox="0 0 400 400" role="img" aria-label="{escape(desc)}">
    <rect x="20" y="20" width="360" height="360" fill="white"/>
    <g stroke="#dee8e3">{grid}</g>{''.join(shade)}
    <path d="M14 200H390l-8 -4m8 4-8 4M200 385V9l-4 8m4-8 4 8" stroke="#354d4b" fill="none" stroke-width="1.6"/>
    {''.join(edges)}<g text-anchor="middle" fill="#153f3a" font-size="16" stroke="white" stroke-width="3" paint-order="stroke">
    {ticks}<text x="185" y="219">O</text><text x="389" y="219">x</text><text x="217" y="15">y</text>
    </g></svg><figcaption>每格 1 个单位，灰色部分已排除。</figcaption></figure>'''


art = plane('两条直线之间的公共区域', (1,1,3,False),(1,-1,1,True))
group('一元一次不等式', '同乘或同除以负数时，不等号反向。',
      '数轴上的点取相反数，相当于绕原点翻转，左右顺序互换。\n例如第 02 题，−5p > −18 的两边同除以 −5，得 p < 18/5。',
      '01–02　对照正、负系数。\n03–04　分配括号外的系数，特别注意负号。\n05–06　未知项相消后判断剩下的命题。',
      '未知项消去时，不能再除以它的系数 0。')
lesson('不等号的方向', 'Linear inequalities', '''数轴上 2 在 5 的左边，取相反数后 −2 在 −5 的右边。
~2 < 5　⇒　−2 > −5
>同加或同减一个数，方向不变。|同乘或同除以正数，方向不变。|同乘或同除以负数，方向反转。
例如 7 − 2x ≤ 1，两边减 7，得 −2x ≤ −6。
~x ≥ 3，解集为 [3, +∞)。
>能取到的端点用方括号，不能取到的用圆括号。|无穷处始终用圆括号。''')


def single(n, target, expr, key, result, proof, hard=False):
    ask('2.6', n, target, '解不等式，用区间表示解集。\n~'+expr+'\n=解集　?', key, result, proof, hard=hard)


single(18, '同除以正数', '5u ≤ 8u − 21', '[7,inf)', '[7, +∞)',
       '两边减 5u，再加 21。\n~21 ≤ 3u\n两边除以正数 3，得 7 ≤ u。\nu = 7 时两边相等，保留 7。')
single(20, '同除以负数', '9p > 14p − 18', '(-inf,18/5)', '(−∞, 18/5)',
       '两边减 14p，得 −5p > −18。\n两边除以 −5，不等号反向，得 p < 18/5。\n原式是严格不等式，不取端点。')
single(22, '展开括号', '9y + 5(y + 3) < 4y − 35', '(-inf,-5)', '(−∞, −5)',
       '将 5 乘入括号，得 14y + 15 < 4y − 35。\n~10y < −50\n~y < −5')
single(24, '括号前的负号', '4k − (k − 2) ≥ 7k − 26', '(-inf,7]', '(−∞, 7]',
       '减去 k − 2，等于减 k 再加 2。\n~3k + 2 ≥ 7k − 26\n~28 ≥ 4k\n~k ≤ 7')
lesson('未知项相消', 'Identities and contradictions', '''两边相同的未知项可以同时减去。
~2x + 1 < 2x + 4　⇔　1 < 4
>剩下的关系成立，每个实数都是解。|解集是 ℝ。
~2x + 1 ≥ 2x + 4　⇔　1 ≥ 4
>剩下的关系不成立，没有解。|解集是 ∅。''')
single(26, '恒成立', '6n − 12(3 − n) ≤ 9(n − 4) + 9n', '(-inf,inf)', 'ℝ',
       '左边 = 6n − 36 + 12n = 18n − 36。\n右边 = 9n − 36 + 9n = 18n − 36。\n两边相等，满足 ≤，所以任意实数都可以。')
single(28, '矛盾与空集', '9u + 5(2u − 5) ≥ 12(u − 1) + 7u', 'empty', '∅',
       '展开并合并同类项。\n~19u − 25 ≥ 19u − 12\n两边减去 19u，得到 −25 ≥ −12。\n这个判断是错的，所以没有符合条件的 u。')

group('一元一次不等式组', '同时成立取交集', '同一个 x 必须满足每一条限制。\n第 09 题的下界是 −1，上界是 3/2，只有上界能取到。',
      '07–08　读端点、解连不等式。\n09–10　分别求界，辨别同向限制。\n11　比较上下界是否相容。',
      '上下界相同时，只有两边都允许取等才能保留这一个点。')
axis = '''<figure><svg viewBox="0 0 400 205" role="img" aria-label="大于零与不大于三的公共部分为左开右闭区间">
<path d="M20 39H382M20 98H382M20 157H382" stroke="#68837b" stroke-width="1.6"/>
<path d="M125 20V168M275 20V168" stroke="#68837b" stroke-dasharray="4 4"/>
<path d="M125 39H380M20 98H275" stroke="#b34b21" stroke-width="6"/>
<path d="M125 157H275" stroke="#006950" stroke-width="7"/>
<g stroke-width="3"><circle cx="125" cy="39" r="7" stroke="#b34b21" fill="white"/>
<circle cx="125" cy="157" r="7" stroke="#006950" fill="white"/></g>
<circle cx="275" cy="98" r="7" fill="#b34b21"/><circle cx="275" cy="157" r="7" fill="#006950"/>
<g font-size="19" fill="#163d36"><text x="24" y="28">x &gt; 0</text><text x="24" y="87">x ≤ 3</text>
<text x="24" y="146">交集</text><text x="119" y="192">0</text><text x="269" y="192">3</text></g></svg></figure>'''
lesson('公共部分', 'Intersection', '''例如 x > 0 且 x ≤ 3。
在两条数轴上分别标出解集。
空心点不取，实心点取。
>重合的一段就是不等式组的解集。|0 < x ≤ 3，即 (0, 3]。
若两段没有公共点，解集为 ∅。''', axis)


def system(n, target, expr, key, result, proof, hard=False):
    ask('2.7', n, target, '求同时满足下列条件的 x 的取值范围。\n~'+expr+'\n=解集　?', key, result, proof, hard=hard)


system(2, '从两条限制读区间', 'x ≤ 4　且　x > −2', '(-2,4]', '(−2, 4]', 'x 要在 −2 右侧，且不能超过 4。\n~−2 < x ≤ 4\n左端点不取，右端点取。')
system(22, '连不等式', '−3 < 2x − 5 ≤ 1', '(1,3]', '(1, 3]', '三边同加 5，得 2 < 2x ≤ 6。\n三边同除以 2，得 1 < x ≤ 3。')
system(8, '一个下界、一个上界', '4x − 2 ≤ 4\n~7x − 1 > −8', '(-1,3/2]', '(−1, 3/2]', '①　4x ≤ 6，得 x ≤ 3/2。\n②　7x > −7，得 x > −1。\n取交集，得 −1 < x ≤ 3/2。')
system(14, '两个下界', '−3(x + 4) < 0\n~−1(3x − 1) ≤ 7', '[-2,inf)', '[−2, +∞)', '①　除以 −3，得 x + 4 > 0，即 x > −4。\n②　除以 −1，得 3x − 1 ≥ −7，即 x ≥ −2。\n满足第二条的数一定满足第一条，取 x ≥ −2。',True)
system(17, '上下界矛盾', '5x − 2 ≤ 3x + 4\n~3x − 4 ≥ 2x + 1', 'empty', '∅', '①　2x ≤ 6，即 x ≤ 3。\n②　x ≥ 5。\n不可能同时不超过 3 又至少为 5，所以交集为空。')

group('二元一次不等式组', '解是同时满足每个条件的点 (x, y)。',
      '边界直线把平面分成两个半平面。\n同侧的点代入后，左边减右边的符号相同。\n例如第 15 题，两条边界交于 (3, −4)。第一条是严格不等式，所以交点不取。',
      '12–13　代入坐标，逐条核对。\n14–15　选取两个半平面的公共部分。\n16–18　整理式子，判断交点、边界或空集。',
      '检验点要避开正在判断的边界。\n按考纲约定涂掉不需要的区域，保留公共部分。')
lesson('检验一个点', 'Testing a point', '''点 (x, y) 同时给出了两个数。
例如判断点 (1, 2) 是否满足 x + y ≤ 3 且 y > x。
~①　1 + 2 = 3 ≤ 3
~②　2 > 1
>两条都成立，点 (1, 2) 是这个不等式组的解。|只要有一条不成立，这个点就不在解集里。''')
ask('4.8',1,'逐个代入坐标','下列各点是否为不等式组的解？\n~3x + y > 5\n~2x − y ≤ 10\n=① (3, −3)　?|② (7, 1)　?', '是 否',
    '① 是。\n② 否。','①　3 × 3 − 3 = 6 > 5。\n2 × 3 − (−3) = 9 ≤ 10，两条都成立。\n②　3 × 7 + 1 = 22 > 5。\n2 × 7 − 1 = 13 > 10，第二条不成立。')
ask('4.8',2,'代入负坐标','下列各点是否为不等式组的解？\n~4x − y < 10\n~−2x + 2y > −8\n=① (5, −2)　?|② (−1, 3)　?', '否 是',
    '① 否。\n② 是。','①　4 × 5 − (−2) = 22 > 10，第一条已不成立。\n②　4 × (−1) − 3 = −7 < 10。\n−2 × (−1) + 2 × 3 = 8 > −8，两条都成立。')
lesson('边界与公共区域', 'Boundary and solution region', '''例如 x + y ≤ 3 且 x − y < 1。
>等号能成立，画实线。|严格不等式，画虚线。
绿色实线是 y = 3 − x。
橙色虚线是 y = x − 1。
原点满足两式，保留含原点的一侧。
>涂掉不满足任一条件的部分。|留下的白色区域以及符合条件的实线部分就是解集。''', art)


def draw(n, target, expr, result, proof, bounds, hard=False):
    ask('4.8', n, target, '在坐标平面上画出下列不等式组的解集。\n~'+expr, '', result, proof,
        plot=plane(result,*bounds), hard=hard)


draw(28,'水平和竖直边界','x ≤ −1\n~y ≥ 3','直线 x = −1 左侧与 y = 3 上方的公共部分，含两条边界上满足条件的点。',
     '① 画竖直实线 x = −1，涂掉右侧。\n② 画水平实线 y = 3，涂掉下方。\n两式都含等号，交点 (−1, 3) 保留。',[(1,0,-1,False),(0,-1,-3,False)])
draw(8,'一条虚线与一条实线','y < −2x + 2\n~y ≥ −x − 1','−x − 1 ≤ y < −2x + 2。\n只在 x < 3 时有解。',
     '① 虚线过 (0, 2)、(1, 0)，涂掉上方。\n② 实线过 (0, −1)、(−1, 0)，涂掉下方。\n要有公共部分，下界必须小于上界。\n~−x − 1 < −2x + 2　⇔　x < 3\n两线交于 (3, −4)，虚线上任何点都不取。',[ (2,1,2,True),(-1,-1,1,False)])
draw(12,'同时低于两条直线','x + 2y < 4\n~y < x − 2','同时在两条虚线下方，不含边界。',
     '① 第一条整理为 y < 2 − x/2，边界过 (0, 2)、(4, 0)。\n② 第二条边界过 (0, −2)、(2, 0)。\n两条边界均画虚线，各自上方涂灰。\n例如 (0, −3) 同时满足两式，位于白色区域。',[(1,2,4,True),(-1,1,-2,True)])
draw(14,'上下界相遇时保留交点','x + 4y ≥ 8\n~y ≤ 3x/4','2 − x/4 ≤ y ≤ 3x/4。\n只在 x ≥ 2 时有解。',
     '① 第一条化为 y ≥ 2 − x/4，边界过 (0, 2)、(4, 1)，涂掉下方。\n② 第二条边界过 (0, 0)、(4, 3)，涂掉上方。\n两条直线都画实线。\n~2 − x/4 ≤ 3x/4　⇔　x ≥ 2\n交点 (2, 3/2) 同时满足两式，保留。',[(-1,-4,-8,False),(-3,4,0,False)],True)
draw(30,'平行边界与空集','x − 3y ≥ 6\n~y > x/3 + 1','∅，没有公共区域。',
     '① 两边减 x，再除以 −3，不等号反向。\n~y ≤ x/3 − 2\n实线过 (0, −2)、(3, −1)，涂掉上方。\n② 虚线过 (0, 1)、(3, 2)，涂掉下方。\n两线平行，下界比上界大 3，不存在同时满足两式的点。',[(-1,3,-6,False),(1,-3,-3,True)],True)
