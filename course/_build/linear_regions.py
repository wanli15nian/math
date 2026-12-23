"""第 6 章平面解析几何。SVG 中阴影表示排除的区域。"""
from html import escape
from inequality_sources import openstax
from linear_practice import LinearDeck


def plane(desc, *bounds, caption=True, equality=False):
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
        if not equality:
            shade.append(f'<polygon points="{" ".join(polygon)}" fill="#647883" opacity=".24"/>')
        color = ['#006950','#b34b21'][i]
        dash = 'stroke-dasharray="8 6"' if strict else ''
        edges.append(f'<polyline points="{" ".join(cross)}" stroke="{color}" stroke-width="3.3" {dash}/>')
    grid = ''.join(f'<path d="M20 {n}H380 M{n} 20V380"/>' for n in range(20,381,30))
    ticks = ''.join(f'<text x="{200+i*30}" y="219">{i}</text><text x="184" y="{205-i*30}">{i}</text>'
                    for i in (-4,-2,2,4))
    note = '<figcaption>每格 1 个单位，灰色部分已排除。</figcaption>' if caption else ''
    return f'''<figure class="region"><svg viewBox="0 0 400 400" role="img" aria-label="{escape(desc)}">
    <rect x="20" y="20" width="360" height="360" fill="white"/>
    <g stroke="#dee8e3">{grid}</g>{''.join(shade)}
    <path d="M14 200H390l-8 -4m8 4-8 4M200 385V9l-4 8m4-8 4 8" stroke="#354d4b" fill="none" stroke-width="1.6"/>
    {''.join(edges)}<g text-anchor="middle" fill="#153f3a" font-size="16" stroke="white" stroke-width="3" paint-order="stroke">
    {ticks}<text x="185" y="219">O</text><text x="389" y="219">x</text><text x="217" y="15">y</text>
    </g></svg>{note}</figure>'''


art = plane('两条直线之间的公共区域', (1,1,3,False),(1,-1,1,True),caption=False)


deck = LinearDeck('01-linear-regions.html', '二元一次不等式与平面区域',
                  'Linear inequalities in two variables',
                  '比较直线两侧的纵坐标，画出二元一次不等式组的解集', art)
deck.chapter = 6
deck.cover_title = '二元一次不等式<br>与平面区域'
deck.category = '基础过关'
deck.script = ('inequalities.js', 'linear.js')
deck.contents = [(2, '直线的上方与下方'), (3, '边界与公共区域'), (4, '第 01–05 题')]

deck.group('直线与平面区域', '固定横坐标，比较纵坐标和直线的高度。',
      '第 02 题中，y 至少为 −x − 1，同时要小于 −2x + 2。\n两条直线交于 (3, −4)，此处的下界等于上界，无法满足严格限制。',
      '01　画水平边界和竖直边界。\n02　对照虚线和实线。\n03　保留同时低于两条直线的部分。\n04　判断两条实线的交点能否取到。\n05　比较两条平行直线给出的上下界。',
      '实线上只有满足其余条件的点才能保留。')
half_planes = [
    ('=', '直线上的点', ()),
    ('>', '直线上方，不含边界', ((2,-1,-1,True),)),
    ('<', '直线下方，不含边界', ((-2,1,1,True),)),
    ('≥', '直线上方，包含边界', ((2,-1,-1,False),)),
    ('≤', '直线下方，包含边界', ((-2,1,1,False),)),
]
buttons = ''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}">y {escape(op)} 2x + 1</button>'
                  for i,(op,_,_) in enumerate(half_planes))
frames = []
for op, desc, bounds in half_planes:
    shape = plane(desc,*(bounds or [(2,-1,-1,False)]),caption=False,equality=not bounds)
    frames.append(f'<div{"" if not bounds else " hidden"}>{shape}<p>{desc}</p></div>')
deck.lesson('直线的上方与下方', 'Half-planes', """固定 x，直线上对应的纵坐标是 2x + 1。
例如，直线经过点 (1, 3)。
>当 x = 1 时，|y > 3 的点在直线上方。|y < 3 的点在直线下方。
对任意 x，比较 y 和 2x + 1 就能确定位置。
切换图中的关系，灰色表示排除的区域。""",
       f'<div class="half"><div class="relations">{buttons}</div>{"".join(frames)}</div>')
deck.lesson('边界与公共区域', 'Boundary and solution region', '''例如 x + y ≤ 3 且 x − y < 1。
>等号能成立，画实线。|严格不等式，画虚线。
绿色实线是 y = 3 − x。
橙色虚线是 y = x − 1。
原点满足两式，保留含原点的一侧。
>涂掉不满足任一条件的部分。|留下的白色区域以及符合条件的实线部分就是解集。''', plane('解集在实线下方和虚线上方', (1,1,3,False),(1,-1,1,True)))


def draw(n, target, expr, result, proof, bounds, hard=False):
    deck.ask(f'练习 {n}', target, '在坐标平面上画出下列不等式组的解集。\n~'+expr, '', result, proof,
        illustration=plane(result,*bounds), hard=hard, web=openstax('4.8'),
        note='请在纸上作图，涂掉不满足条件的区域。')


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
