"""Chapter 1. Page order, teacher notes and item-level provenance."""
from html import escape
import re

BOOKS = {
    'A': '深国交A1入学数学/A1教材/textbook1.pdf',
    'B': 'pdf/01-集合与常用逻辑用语/第1讲　集合的概念与运算.pdf',
    'C': 'pdf/01-集合与常用逻辑用语/第1讲　高效演练分层突破.pdf',
    'D': 'pdf/01-集合与常用逻辑用语/第2讲　充分条件与必要条件、全称量词与存在量词.pdf',
    'E': 'pdf/01-集合与常用逻辑用语/第2讲　高效演练分层突破.pdf',
}
lessons = []


def lesson(slug, title, english, goal, prereq, *, show_answers=True):
    lessons.append(dict(slug=slug, title=title, en=english, goal=goal, prior=prereq,
                        show_answers=show_answers, groups=[], pages=[]))


def group(title, intro, method=None, *, break_before=True):
    deck = lessons[-1]
    if deck['groups'] and break_before:
        page('休息', '茶歇', '')
    deck['groups'].append(dict(title=title, intro=intro, method=method))


def page(kind, title, body, **info):
    deck = lessons[-1]
    deck['pages'].append(dict(kind=kind, title=title, body=body, group=len(deck['groups']), **info))


def fmt(s):
    s = escape(s)
    # Keep a short formula and its answer box together on narrow screens.
    s = re.sub(r'\[\[(.+?)\]\]', r'<span style="display:inline-block;white-space:nowrap">\1</span>', s)
    s = re.sub('C_([Uℝ])', r'∁<sub>\1</sub>', s)
    return s.replace('／', '/').replace('ℕ*', 'ℕ<sup>*</sup>').replace('｜x｜', '|x|').replace('___', '<span class="line"></span>')


def lines(s):
    """Separate sentences and author-marked rows. A tilde aligns short labels."""
    rows = []
    for part in re.split(r'\||(?<=。)(?![”’」]|\]\])|(?<=，)(?=第 \d+ 题)', s):
        part = part.strip()
        if not part:
            continue
        label, sep, description = part.partition('~')
        if sep:
            rows.append(f'<p class="paired"><span>{fmt(label)}</span> <span>{fmt(description.strip())}</span></p>')
        else:
            rows.append('<p>'+fmt(part)+'</p>')
    return ''.join(rows)


def teach(title, example, rule, en='', extra='', art='', kind='定义'):
    page(kind, title, lines(example)+art+'<div class="callout">'+lines(rule)+'</div>'+lines(extra), en=en)


def definition(term, english, first, second):
    return (f'<div class="callout" style="font-size:min(1em, max(20px, 2.9vh));padding-block:9px">'
            f'<div><strong>{term}</strong> <span lang="en">{english}</span></div>'
            f'<div style="margin:.25em 0">{lines(first)}</div>'
            f'<div style="border-top:1px solid #bbd5c3;padding-top:.25em">{lines(second)}</div></div>')


def q(src, prompt, answer, why, art='', use='', hard=False, *, paper=False):
    deck = lessons[-1]
    n = sum(p['kind']=='练习' for p in deck['pages'])+1
    # @数字 为数值空，@【类型:答案】为按数学含义判分的空。
    if not paper and prompt.startswith('判断正误。'):
        assert answer[0] in '对错'
        prompt += '|判断结果　@【'+answer[0]+'】（填“对”或“错”）'
    blank = re.compile(r'@(?:【([^】]+)】|(\d+|[A-Z][+*]?(?:,[A-Z][+*]?)*))')
    keys = [long or short for long, short in blank.findall(prompt)]
    assert prompt.count('@') == len(keys), src
    page('练习', f'第 {n} 题', lines(blank.sub('@', prompt))+art,
         answer=answer, why=why, src=src, keys=keys, n=n, use=use, hard=hard)


def table(rows):
    return '<table>'+''.join('<tr>'+''.join(f'<{tag}>{fmt(cell)}</{tag}>' for cell in row.split('/'))+'</tr>'
                             for i,row in enumerate(rows.split('|')) for tag in ['td' if i else 'th'])+'</table>'


def venn(mode='both', labels=('甲','乙','丙','丁'), universe='U'):
    # Four disjoint regions in the order A only, intersection, B only, outside.
    regions = {'both':[1], 'either':[0,1,2], 'other':[2,3], 'left':[0], 'one':[0,2], 'plain':[]}
    fill = ['#adddc4' if i in regions[mode] else '#fffefb' for i in range(4)]
    return f"""<figure><svg viewBox="0 0 510 202" role="img" aria-label="{universe} 内的集合 A 和 B，{dict(both='重叠处',either='两圆的并集',other='A 外',left='仅左侧',one='两侧不重叠处',plain='无')[mode]}着色">
    <g stroke="#35695e" stroke-width="2"><rect x="2" y="2" width="506" height="198" rx="7" fill="{fill[3]}"/>
    <circle cx="202" cy="103" r="84" fill="{fill[0]}"/><circle cx="308" cy="103" r="84" fill="{fill[2]}"/>
    <path d="M255 37.83 A84 84 0 0 1 255 168.17 A84 84 0 0 1 255 37.83Z" fill="{fill[1]}"/></g>
    <g text-anchor="middle" font-size="19"><text x="26" y="32">{universe}</text>
    <text x="179" y="55">A</text><text x="331" y="55">B</text>
    {''.join(f'<text x="{x}" y="113" font-size="22">{s}</text>' for x,s in zip([174,255,336,61 if labels[-1]=='①' else 449],labels))}</g></svg></figure>"""


def interval_example(left_closed, right_closed, *, as_set=False):
    name = {(True, True): '闭区间', (False, False): '开区间',
            (True, False): '左闭右开', (False, True): '左开右闭'}[left_closed, right_closed]
    left, right = 2, 4
    notation = ('[' if left_closed else '(') + f'{left}, {right}' + (']' if right_closed else ')')
    condition = fmt(f'{left} {"≤" if left_closed else "<"} x {"≤" if right_closed else "<"} {right}')
    if as_set:
        return (f'<div style="display:flex;align-items:baseline;flex-wrap:wrap;gap:.15em 1em">'
                f'<strong style="min-width:4.5em;color:var(--accent)">{name}</strong>'
                f'<span style="white-space:nowrap">{notation} = {{x ∈ ℝ ∣ {condition}}}</span></div>')
    dots = ''.join(f'<circle cx="{x}" cy="19" r="7.5" fill="{"#166f61" if closed else "#fffefb"}"/>'
                   for x, closed in [(95, left_closed), (305, right_closed)])
    return f"""<figure style="width:100%;max-width:420px;margin:0 auto">
    <figcaption style="display:flex;justify-content:center;align-items:baseline;gap:1em;font-size:inherit;color:inherit">
    <span style="font-size:.85em">{name}</span><strong style="color:var(--accent)">{notation}</strong><span>{condition}</span>
    </figcaption>
    <svg viewBox="0 0 400 60" style="display:block" role="img" aria-label="{name}，{condition}">
    <path d="M12 19H388l-10 -5m10 5l-10 5" stroke="#61796f" fill="none" stroke-width="2"/>
    <g stroke="#166f61" stroke-width="3"><path d="M95 19H305" stroke-width="6"/>{dots}</g>
    <g text-anchor="middle" fill="#193e39" font-size="21"><text x="95" y="51">{left}</text><text x="305" y="51">{right}</text></g>
    </svg></figure>"""


def dice():
    layouts = [(4,), (0, 8), (0, 4, 8), (0, 2, 6, 8), (0, 2, 4, 6, 8), (0, 2, 3, 5, 6, 8)]
    faces = []
    for i, dots in enumerate(layouts):
        face = ''.join(f'<circle cx="{13*(1+j%3)}" cy="{13*(1+j//3)}" r="4.4" fill="#12685d"/>' for j in dots)
        faces.append(f'<g transform="translate({60*i} 0)"><rect x="1" y="1" width="50" height="50" rx="9" fill="white" stroke="#8db2aa" stroke-width="1.5"/>{face}</g>')
    return '<svg viewBox="0 0 352 52" style="width:min(100%,352px);margin:16px 0" role="img" aria-label="骰子的六个面">' + ''.join(faces) + '</svg>'


def clubs(mode):
    # 画画组、合唱组。按方框、左圆、右圆、交集的顺序填色。
    regions = {'all': (), 'intersection': (3,), 'union': (1,2,3), 'complement': (0,2), 'difference': (1,)}
    bg, a, b, ab = ('#f7d691' if i in regions[mode] else '#fffefb' for i in range(4))
    pad = 18 if mode == 'all' else 0
    return f"""<figure><svg role="img" aria-label="画画组 A 与合唱组 B" viewBox="0 {-pad} 460 {188+2*pad}">
    <rect x="2" y="{2-pad}" width="456" height="{184+2*pad}" rx="10" fill="{bg}" stroke="#a6bbb1" stroke-width="2"/>
    <circle cx="168" cy="94" r="82" fill="{a}"/><circle cx="278" cy="94" r="82" fill="{b}"/>
    <path d="M223 33.18 A82 82 0 0 1 223 154.82 A82 82 0 0 1 223 33.18" fill="{ab}"/>
    <g fill="none" stroke-width="2.5"><circle cx="168" cy="94" r="82" stroke="#126b60"/>
    <circle cx="278" cy="94" r="82" stroke="#47598a"/></g>
    <g font-size="19" font-weight="600" text-anchor="middle" fill="#193c3b">
    <text x="24" y="{28-pad}">U</text><text x="149" y="47" fill="#126b60">A</text><text x="297" y="47" fill="#47598a">B</text>
    <text x="147" y="102">张三</text><text x="223" y="102">李四</text><text x="300" y="102">王五</text>
    <text x="407" y="102">赵六</text></g></svg></figure>"""


lesson('01-sets-and-elements', '集合与元素', 'Sets and Elements',
       '集合的含义、表示与特征，常见数集和区间。', '整数、平方、绝对值和坐标。', show_answers=False)
group('集合', '用班级和骰子的例子讲集合与元素、列举法和描述法、属于关系、有限集和无限集。用三个例子说明确定性、互异性和无序性。')
teach('集合与元素', '全班同学组成一个集合。|班里的每一位同学都是这个集合中的一个元素。',
      '把一些确定的对象看成一个整体，就得到一个集合。|集合里的每一个对象都叫作这个集合的元素。', 'Set · Element')
page('例子', '集合与元素举例',
     '<div style="display:grid;row-gap:.35em">'
     + ''.join(f'<p>{objects}组成一个集合，<span style="display:inline-block">{element}是其中的一个元素。</span></p>'
               for objects, element in [('我们班这学期的课程', '数学课'), ('26 个英文字母', 'A '),
                                        ('普通骰子的六种点数', '4 '), ('所有奇数', '7 ')])
     + '</div>')

page('定义', '集合的表示',
     lines('掷一枚普通骰子，所有可能的点数组成一个集合A。|有两种表示方法：')
     + definition('列举法', 'Roster notation', 'A = {1, 2, 3, 4, 5, 6}',
                  '把集合中的元素一个个写在花括号 { } 里，用逗号隔开。')
     + definition('描述法', 'Set-builder notation', 'A = {x ∣ x 是从 1 到 6 的整数}',
                  '用条件描述集合中的元素。|竖线 ∣ 左边的 x 代表元素，右边写 x 要满足的条件。'))
teach('元素与集合的关系', '掷一次普通骰子，所有可能的点数组成集合 A。',
      'a ∈ A 表示 a 属于 A。|a ∉ A 表示 a 不属于 A。', 'Membership',
      '能掷出 4 点，写作 4 ∈ A，读作“4 属于 A”。|掷不出 7 点，写作 7 ∉ A，读作“7 不属于 A”。', dice()+lines('A = {1, 2, 3, 4, 5, 6}'))
page('定义', '有限集和无限集',
     '<p style="display:flex;flex-wrap:wrap;column-gap:1em"><span style="min-width:min(12.5em,100%)">骰子点数集合只有 6 个元素</span>'
     '<span>{1, 2, 3, 4, 5, 6}</span></p>'
     '<p style="display:flex;flex-wrap:wrap;column-gap:1em"><span style="min-width:min(12.5em,100%)">自然数集合有无穷多个元素</span>'
     '<span>{0, 1, 2, 3, …}<small style="display:inline-block">（用省略号表示其余的数）</small></span></p>'
     '<div class="callout">'+lines('元素个数有限的集合叫有限集。|有无穷多个元素的集合叫无限集。')+'</div>',
     en='Finite and infinite sets')

page('性质', '集合元素的三个特征',
     ''.join(f'<div class="callout" style="font-size:min(1em, max(17px, 4.4vw), max(19px, 2.85vh));padding-block:8px">'
             f'<strong>{term}</strong> <span lang="en">{english}</span>{lines(example)}</div>'
             for term, english, example in [
                 ('确定性', 'Well-defined membership',
                  '“我们班个子高的同学”不能确定一个集合，因为没有明确的身高标准。'
                  '身高 1.75 米算高个子吗？|每个人的判断标准可能不同。'),
                 ('互异性', 'Distinct elements',
                  '集合中的元素不重复。'
                  '列举时，{1, 2, 2, 3} 应写成 {1, 2, 3}。'),
                 ('无序性', 'Order does not matter',
                  '上午的三节课调换了顺序，上的还是这三门课。'
                  '{语文, 数学, 音乐} = {音乐, 语文, 数学}'),
             ]))
q('A2 变式 1 第 1 题①', '{x ∣ x 是 NBA 联盟中优秀的篮球运动员}|这个描述 @【不能】 确定一个集合（填“能”或“不能”）。',
  '不能。', '“优秀”没有明确的标准，无法确定哪些球员属于这个集合。', use='把第①句改写为描述法，考查确定性')
q('旧版 第 2 题', 'A = {x ∣ x 是 2、5、2、7、5 中出现过的数}|用列举法写出 A。|A = {@【集合:2,5,7】}',
  'A = {2, 5, 7}。', '2 和 5 各出现了两次，在集合中各写一次。', use='保留列举集合的设问，练习互异性')
q('旧版 第 3 题', 'A = {x ∣ x = 2 或 x = 4 或 x = 9}|B = {9, a, 2}|若 A 和 B 是同一个集合，[[则 a = @4]]。',
  'a = 4。', 'A 中的元素是 2、4、9，顺序可以调换。|B 中已有 9 和 2，还缺 4。', use='对照描述法与列举法，考查无序性')
q('旧版 第 1 题', 'B = {x ∣ x 是小于 10 的正奇数}|填 ∈ 或 ∉。|7 @【∈】 B，　11 @【∉】 B。',
  '7 ∈ B，11 ∉ B。', 'B = {1, 3, 5, 7, 9}。|7 在 B 中，11 大于 10，不在 B 中。', use='读懂描述法，填写属于或不属于')
q('旧版 第 5 题', '用整数补全下面的描述。|{3, 4, 5, 6} = {x ∣ x 是整数，[[且 2 < x < @7}]]',
  '7。', '比 2 大、比 7 小的整数恰好是 3、4、5、6。', use='对照列举法和描述法，补全取值条件')
q('A3 变式 2 第 2 题中的集合 M', 'M = {x ∣ x = 3k，k 是整数}|M 是 @【无限集】（填“有限集”或“无限集”）。',
  '无限集。', 'k 取 0、1、2、3、… 时，x 依次取 0、3、6、9、…。|每次把 k 加 1，就得到一个更大的 3 的倍数，所以 M 有无穷多个元素。',
  use='取教材中的 M，读懂 3k 的含义，判断元素个数是否有限')

group('常见数集', '认识常见数集的记号，区分自然数和正整数。先看变量所属的数集，再按条件列举或计数。')
page('记法', '常见的数学集合',
     table('记号/名称/集合|ℕ/自然数/{0, 1, 2, 3, …}|ℕ* 或 ℕ⁺/正整数/{1, 2, 3, …}|ℤ/整数/{…, −2, −1, 0, 1, 2, …}|ℚ/有理数/{a／b ∣ a, b ∈ ℤ，b ≠ 0}|ℝ/实数/{x ∣ x 是数轴上的数}')
     + '<div style="font-size:.86em;margin-top:.4em">'+fmt('注：本课约定 0 ∈ ℕ，0 ∉ ℕ*。')+'</div>'
     + '<div style="margin-top:.6em;line-height:1.4">例如：<br>'
     + '<br>'.join(map(fmt, ['−3 ∈ ℤ', '1/2 ∈ ℚ', '5 ∈ ℕ*', '√2 ∈ ℝ']))+'</div>',
     en='Number sets')
q('A1 知识点一 5', '写出下列常见数集的记号。|自然数集~ @N|正整数集~ @N*,N+|整数集~ @Z|有理数集~ @Q|实数集~ @R',
  '依次为 ℕ，ℕ*（或 ℕ⁺），ℤ，ℚ，ℝ。', '自然数含 0，|正整数从 1 开始。负整数也在 ℤ 中。分数属于 ℚ，无理数与有理数合起来构成 ℝ。')
q('A2 变式 1 第 1 题②', '填 ∈ 或 ∉。|0 @【∉】 ℕ*。',
  '0 ∉ ℕ*。', 'ℕ* 是正整数集，最小的正整数是 1。', use='将第②句改为归属填空，辨认正整数集')
page('例子', '数学集合举例',
     '<div style="font-size:min(1em,max(18px,2.9vh));line-height:1.5">'
     + '<hr style="border:0;border-top:1px solid var(--line);margin:.6em 0">'.join(
         f'<div><strong>{fmt(expression)}</strong><br>解释：{fmt(meaning)}</div>'
         for expression, meaning in [
             ('A = {x ∈ ℤ ∣ 1 ≤ x ≤ 6}', 'x 是 1 到 6 之间的整数，包括 1 和 6。'),
             ('B = {x ∈ ℝ ∣ 1 ≤ x ≤ 6}', 'x 是 1 到 6 之间的实数，包括 1 和 6，也可以取 1.5。'),
             ('C = {x ∈ ℕ ∣ x < 5}', 'x 是小于 5 的自然数，可以取 0、1、2、3、4。'),
             ('D = {x ∈ ℚ ∣ 0 < x < 1}', 'x 是大于 0、小于 1 的有理数，例如 1/2。'),
         ])
     + '</div>', en='Set notation')
q('旧版 第 4 题', 'A = {x ∈ ℤ ∣ −2 ≤ x ≤ 2}|用列举法写出 A。|A = {@【集合:-2,-1,0,1,2】}',
  'A = {−2, −1, 0, 1, 2}。', 'x ∈ ℤ，表示只取整数。|两边都有等号，所以 −2 和 2 都要列出。|0 也在这个范围内。',
  use='从描述法改写为列举法，兼顾整数范围、0 和两个端点')
q('B2 教材衍化 1', '若 P = {x ∈ ℕ ∣ x ≤ √2021}，|a = 2√2，|则 a @【∉】 P（填 ∈ 或 ∉）。', 'a ∉ P。', 'P 只收自然数。2 < 2√2 < 3，所以 a 不是自然数。即使满足大小条件，也不属于 P。',use='补充从范围判断归属')
q('B3 考点一 第 1 题', '设 A = {x ∈ ℤ ∣ ｜x｜ ≤ 2}，|B = {y ∣ y = x² + 1, x ∈ A}。|B 中有 @3 个元素。', '3 个。', 'A = {−2, −1, 0, 1, 2}。依次得到 5，2，1，2，5。只收集不同的 y，所以 B = {1, 2, 5}。', use='降低难度，先列数再去重')
q('A2 变式 1 第 2 题', '已知 A = {(x, y) ∣ x² + y² ≤ 3, x ∈ ℤ, y ∈ ℤ}。|A 中有 @9 个元素。', '9 个。', '两个平方都不超过 3，所以 x 和 y 各自只能取 −1，0，1。任选一对，平方和最多是 2，都合格。每个 x 都能配 3 个 y，共 3 × 3 = 9 对。')

group('区间', '用数轴说明端点的取舍，对照同一个实数集合的区间记号和描述法。先把集合写成区间，再根据区间补全描述法中的不等号。')
page('记法', '区间',
     '<p>区间是描述数轴上的<span style="white-space:nowrap">实数集合的一种方法。</span></p>'
     + '<div class="interval-examples">'
     + ''.join(interval_example(l, r) for l, r in [(True, True), (False, False), (True, False), (False, True)])
     + '</div><div class="callout" style="font-size:min(1em,max(17px,4.4vw));margin-bottom:0">'
     + lines('方括号 [ ]　取端点，画实心点。'
             '圆括号 ( )　不取端点，画空心点。')
     + '<p>无穷处用圆括号，<span style="white-space:nowrap">如 x ≥ 1 写作 [1, +∞)。</span></p>'
     + '</div>', en='Interval', css="""
.interval-examples{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:.8em 2em;margin:.6em 0}
@media(max-width:700px){
  .interval-examples{gap:.45em;margin:.35em 0;font-size:18px}
  .interval-examples svg{max-width:295px;margin:auto}
  .page .interval-examples+.callout{margin-top:.45em;padding:.35em .6em}
  .page .interval-examples+.callout p{margin:.12em 0}
}
""")
page('例子', '区间表示法与描述法',
     '<div style="display:grid;row-gap:1em;margin-top:1em;font-size:min(1em,max(16px,4.4vw))">'
     + ''.join(interval_example(l, r, as_set=True) for l, r in [(True, True), (False, False), (True, False), (False, True)])
     + '</div>', en='Interval and set-builder notation')
q('A1 知识点一 7 区间填空', '用区间表示下列集合。|{x ∈ ℝ ∣ 1 < x < 2} = @【区间:(1,2)】',
  '(1, 2)。', '1 和 2 都不取，两端都用圆括号。')
q('A6 变式 5 第 1 题中的集合 B', '用区间表示下列集合。|{x ∈ ℝ ∣ −2 ≤ x ≤ 5} = @【区间:[-2,5]】',
  '[−2, 5]。', '−2 和 5 都取，两端都用方括号。', use='沿用知识点一第 7 项的区间填空，练习闭区间')
q('A8 课后巩固 4 中的集合 A', '用区间表示下列集合。|{x ∈ ℝ ∣ 1 ≤ x < 5} = @【区间:[1,5)】',
  '[1, 5)。', '取 1，左端用方括号。|不取 5，右端用圆括号。', use='沿用知识点一第 7 项的区间填空，练习左闭右开区间')
q('C3 综合题组练 2 选项 B', '用区间表示下列集合。|{x ∈ ℝ ∣ 1 < x ≤ 2} = @【区间:(1,2]】',
  '(1, 2]。', '不取 1，左端用圆括号。|取 2，右端用方括号。', use='取选项 B 给出的集合，练习左开右闭区间')
q('C3 综合题组练 1 解析中的集合 M', '用区间表示下列集合。|{y ∈ ℝ ∣ y ≤ 0} = @【区间:(-∞,0]】',
  '(−∞, 0]。', '左边没有下界，−∞ 处用圆括号。|取 0，右端用方括号。', use='取解析中化简后的集合，练习无界区间')
q('C2 基础题组练 5 解析中的区间', '填 < 或 ≤，用描述法表示这个区间。|(−2, 1] = {x ∈ ℝ ∣ [[−2 @【<】 x @【≤】 1}]]',
  '(−2, 1] = {x ∈ ℝ ∣ −2 < x ≤ 1}。', '左端是圆括号，不取 −2，所以 −2 < x。|右端是方括号，取 1，所以 x ≤ 1。',
  use='取解析中的区间，按左右端点的取舍补全描述法')

lesson('02-subsets', '集合之间的关系', 'Subsets, the Universal Set and the Empty Set',
       '子集、真子集与相等，全集与空集，子集的个数。', '会读写 ∈、∉，能读懂列举法、描述法和区间。会用平方根和因式分解。')
group('子集与真子集', '从自然数和整数的关系说明包含与真包含，说明每个集合都是自己的子集。练习把文字写成符号，辨认描述法中竖线左边的数和有序数对。第 6 题要分别找出 x 和 y 能取的值，再比较两个集合。')
page('定义', '子集',
     lines('ℕ = {0, 1, 2, 3, …}，|ℤ = {…, −2, −1, 0, 1, 2, …}。|每个自然数都是整数，所以 ℕ 是 ℤ 的子集，记作 ℕ ⊆ ℤ。')
     + '<div class="callout">' + lines('A 里的每个元素都在 B 里，A 就是 B 的子集。|A ⊆ B~　读作“A 包含于 B”。|B ⊇ A~　读作“B 包含 A”。') + '</div>'
     + '<p><strong>注意：</strong></p>'
     + '<div class="callout" style="margin-block:.35em 0">' + lines('A ⊆ A|每个集合都是自己的子集。') + '</div>', en='Subset')
page('定义', '真子集与相等',
     '<div style="text-wrap:balance;font-size:min(1em, max(18px, 4.8vw))">'
     + definition('真子集', 'Proper subset',
                  '若 A 是 B 的子集，且 B 中至少有一个元素不属于 A，则 A 是 B 的真子集。|写作 A ⊊ B。',
                  '例：ℕ ⊆ ℤ，但负整数不在 ℕ 中，所以 ℕ ⊊ ℤ。')
     + definition('相等', 'Equality',
                  '若 A ⊆ B 且 B ⊆ A，则两个集合相等。|写作 A = B。',
                  '例：{1, 2} 和 {2, 1} 的元素完全相同，所以 {1, 2} = {2, 1}。')
     + '</div>')
q('B2 思考辨析（2）', '判断正误。若 a 在集合 A 中，则可用符号表示为 a ⊆ A。', '错。应写 a ∈ A。',
  'a 是 A 的元素，写作 [[a ∈ A]]。|{a} 是 A 的子集，写作 [[{a} ⊆ A]]。'
  '|2 ∈ ℤ~2 是整数。|{2} ⊆ ℤ~{2} 是整数集的子集。', use='补充属于和包含的辨认')
q('A3 知识点二 1', 'A 的每个元素都在 B 中。|填 ⊆ 或 ⊇，使式子一定成立。|B @【⊇】 A',
  'B ⊇ A。', 'A 是 B 的子集，写作 A ⊆ B。|把 B 写在左边，就读作“B 包含 A”。|B 可以有 A 中没有的元素，所以不能断定 [[B ⊆ A]]。',
  use='按原定义填写包含符号，练习把 B 写在左边')
q('B2 思考辨析（3）', '判断正误。若 A ⊊ B，则 A ⊆ B 且 A ≠ B。', '对。', '真子集要求 A 中元素全在 B 中，而且 B 至少多一个元素。', use='补充真子集符号的展开')
q('B2 思考辨析（4）', '判断正误。ℕ* ⊊ ℕ ⊊ ℤ。', '对。', '每个正整数都是自然数，而 0 是自然数且不是正整数。每个自然数都是整数，而 −1 是整数且不是自然数。', use='补充连续包含关系')
q('A2 变式 1 第 1 题③', '判断正误。|A = {y ∣ y = x² − 1}|B = {(x, y) ∣ y = x² − 1}|A 和 B 是同一个集合。',
  '错。', '竖线左边写的是集合的元素。|取 x = 0，得到 y = −1。'
  'A 里写的是数 −1。|B 里写的是有序数对 [[(0, −1)]]。'
  '元素不同，所以 A ≠ B。', use='辨认相同条件下的数集和点集')
q('A3 例题 2 第 1 题', 'P = {x ∣ y = √(x + 1)}|Q = {y ∣ y = √(x − 1)}'
  '|用 ⊊ 或 = 写出 P 和 Q 的关系。|@【关系:Q⊊P】',
  'Q ⊊ P。', 'P 收集的是 x 的值。根号内要满足 [[x + 1 ≥ 0]]。'
  'P = {x ∣ x ≥ −1}。|Q 收集的是 y 的值。由根号的意义，y ≥ 0。'
  '任取 y ≥ 0，令 x = y² + 1，就能得到这个 y。'
  'Q = {y ∣ y ≥ 0}。|Q 中的每个数都在 P 中，但 −1 只在 P 中。', hard=True,
  use='从描述法中分清 x 的取值和 y 的取值')

group('全集与空集', '用骰子点数说明全集和空集。对照 U ⊆ U 与反向包含，区分 {0} 和 ∅，用 ∅ 检验“任何集合”。第 12 题要发现左端点大于右端点时，空集仍满足包含条件。')
page('定义', '全集',
     lines('普通骰子有六种点数。') + dice()
     + '<div style="display:grid;grid-template-columns:max-content 1fr;gap:.3em 1em;font-size:min(1em,5vw)">'
     + '<span>所有点数</span><span>U = {1, 2, 3, 4, 5, 6}</span>'
     + '<span>偶数点数</span><span>A = {2, 4, 6}</span>'
     + '<span>大于 4 的点数</span><span>B = {5, 6}</span></div>'
     + '<div class="callout">' + lines('全部元素组成全集，[[记作 U]]。')
     + '<div style="margin-top:1.5em">' + lines('A ⊆ U|B ⊆ U') + '</div></div>', en='Universal set')
q('指定 全集与自身', '设 U 为全集。|用 ⊆ 或 ⊊ 填空。|U @【⊆】 U',
  'U ⊆ U。', '每个集合都是自己的子集。|全集 U 也是自己的子集。'
  '真子集要求右边至少多一个元素。|两边都是 U，不能填 ⊊。', use='区分全集的子集与真子集')
q('指定 全集与子集', '判断正误。全集是它的每一个子集的子集。',
  '错。', 'U = {1, 2, 3, 4, 5, 6}|A = {2, 4, 6}|A 是 U 的子集。'
  '1 属于 U，却不属于 A，所以 U 不是 A 的子集。'
  '已知 A ⊆ U，只有当 A = U 时，才有 U ⊆ A。', use='判断包含关系能否反过来写')
page('定义', '空集',
     '<div style="font-size:clamp(17px,2.8vh,min(1em,4.7vw))">'
     + lines('以掷骰子的点数集合为例：|全集 [[U = {1, 2, 3, 4, 5, 6}]]')
     + ''.join(f'<p style="display:flex;flex-wrap:wrap;column-gap:0.65em"><span>点数大于 {n} 的集合</span><span>{result}</span></p>'
               for n, result in [(2, '{3, 4, 5, 6}'), (5, '{6}')])
     + lines('点数大于 6 的集合是空集{}，[[记作 ∅]]。')
     + '<div class="callout" style="margin:0.5em 0;padding-block:0.3em;text-wrap:balance">'
     + lines('没有元素的集合，叫做空集，[[记作 ∅]]。')
     + '</div></div>', en='Empty set')
page('命题', '空集的性质',
     '<p><strong>注意：</strong></p>'
     + ''.join('<div class="callout" style="text-wrap:balance">' + lines(prop) + '</div>' for prop in (
         '∅ ⊆ A~空集是任意集合的子集。',
         '∅ ⊊ A~A 非空时，空集是它的真子集。',
         '∅ ⊆ ∅~空集的子集只有它自己。')),
     en='Properties of the empty set')
q('旧版02 第 2 题', '填“是”或“不是”。|A 是只有一个元素 0 的集合，[[它（@【不是】）空集]]。|B 是没有元素的集合，[[它（@【是】）空集]]。',
  'A 不是空集。|B 是空集。', 'A = {0}，有一个元素 0。|B 没有元素，所以 B = ∅。', use='按课堂要求改为判断 A、B 是否为空集')
q('A2 变式 1 第 1 题④', '判断正误。空集是任何集合的真子集。',
  '错。', '“任何集合”也包括空集。|取 A = ∅，这时 ∅ = A。'
  '空集是自己的子集，但不是自己的真子集。|只有 A 非空时，才有 ∅ ⊊ A。', use='检验“任何集合”是否漏掉空集')
q('A2 例题 1 第 1 题', '下列四个命题中，正确的有 @1 个。|① 0 = {0}。|② 空集没有子集。|③ 任何一个集合必须有两个或两个以上的子集。|④ 空集是任何一个集合的子集。',
  '1 个。①错，|②错，|③错，|④对。', '① 数 0 和装有它的集合不同。② ∅ ⊆ ∅。③ 空集只有它自己这一个子集。④ 找不到属于空集却在另一个集合外的元素。')
q('A6 变式 5 第 1 题', 'A = {x ∣ a + 1 ≤ x ≤ 2a − 1}|B = {x ∣ −2 ≤ x ≤ 5}'
  '|已知 A ⊆ B。|用区间表示 a 的取值范围。|a ∈ @【区间:(-∞,3]】',
  'a ∈ (−∞, 3]。', '当 a < 2 时，a + 1 > 2a − 1。'
  '例如 a = 1 时，条件变成 [[2 ≤ x ≤ 1]]。'
  '左端点大于右端点，找不到这样的 x。|此时 A = ∅，仍有 A ⊆ B。'
  '当 a ≥ 2 时，A 非空。'
  '左端点 a + 1 ≥ 3，已在 −2 的右边。'
  '右端点不能超过 5。|2a − 1 ≤ 5，所以 a ≤ 3。'
  '两种情形合起来，a ≤ 3。|用区间表示为 (−∞, 3]。', hard=True, use='用区间作答，检验是否遗漏空集')

group('子集的个数', '列出 {a, b} 的所有子集，区分子集、真子集和非空真子集。先读出描述法中的取值限制，再练习必选与可选。第 18 题要从新定义列出所有不同的差，重复的差只算一个元素。')
page('结论', '子集的个数',
     lines('集合 {a, b} 有 4 个子集：')
     + '<div style="margin:.75em 0 .75em 1em">' + lines('∅|{a}|{b}|{a, b}') + '</div>'
     + lines('每个元素都可以选或不选，[[合起来有 2 × 2 种选法]]。')
     + '<div class="callout" style="font-size:min(1em,max(17px,5vw))">' + lines('有 n 个元素的集合有 2ⁿ 个子集。') + '</div>', en='Counting subsets')
page('结论', '真子集与非空真子集',
     lines('集合 {a, b} 有 3 个真子集：|∅，{a}，{b}。')
     + '<div class="callout">' + lines('去掉集合本身，[[有 2ⁿ − 1 个真子集]]。') + '</div>'
     + lines('其中有 2 个非空真子集：|{a}，{b}。')
     + '<div class="callout">' + lines('当 n ≥ 1 时，再去掉空集，[[有 2ⁿ − 2 个非空真子集]]。') + '</div>',
     en='Counting proper subsets')
q('A4 例题 3 第 1 题', '已知 A = {1, 2, 3}，则 A 的子集有 @8 个。', '8 个。', '每个元素都有选与不选两种可能，共 2 × 2 × 2 = 8 种。包括空集和 A 本身。')
q('B5 考点二 考法全练 2', 'A = {x ∈ ℕ* ∣ x² − 2x − 3 ≤ 0}|A 的真子集有 @7 个。',
  '7 个。', 'x² − 2x − 3 = (x + 1)(x − 3)。'
  '因为 x 是正整数，x + 1 > 0，所以只需 x − 3 ≤ 0。'
  'A = {1, 2, 3}。|去掉 A 本身，保留空集。|2³ − 1 = 7。', use='补充从描述法读出正整数限制，再数真子集')
q('A8 课后巩固 3', '已知集合 M 满足 {1, 2} ⊆ M ⊆ {1, 2, 3, 4}，则 M 有 @4 种。', '4 种。', '1 和 2 必须选。3 和 4 可以自由选择，得到 {1, 2}、{1, 2, 3}、{1, 2, 4}、{1, 2, 3, 4}。')
q('A4 变式 3 第 1 题', '满足 {a} ⊆ M ⊊ {a, b, c, d} 的集合 M 共有 @7 个。', '7 个。', 'a 必选，b、c、d 各有两种选择。右边要求真包含，去掉全选的一种，得到 2³ − 1 = 7。')
q('A4 例题 3 第 2 题', '已知 A ⊊ {2, 3, 7}，且 A 中至多有 1 个奇数，则这样的集合共有 @6 个。', '6 个。', '“至多 1 个”允许没有奇数，也可以只选 3 或只选 7。三种情况都能决定是否加入 2，共 3 × 2 = 6 种。没有一种会选满。')
q('A7 例题 6 第 1 题', 'P = {4, 5, 6}|Q = {1, 2, 3}|定义|P ⊕ Q = {x ∣ x = p − q，[[p ∈ P，q ∈ Q}]]。'
  '|P ⊕ Q 的非空真子集有 [[@30 个]]。', '30 个。',
  '每个 p 都依次减去 1、2、3。|p = 4~得到 3、2、1。|p = 5~得到 4、3、2。|p = 6~得到 5、4、3。'
  '|相同的差只写一次。|P ⊕ Q = {1, 2, 3, 4, 5}。'
  '去掉空集和集合本身。|2⁵ − 2 = 30。', hard=True, use='把新定义读成选数求差，去重后数非空真子集')

def interval_row(name, left, right, left_closed, right_closed):
    """Align both given intervals on a common scale."""
    x, z = 16 + 56 * left, 16 + 56 * right
    interval = ('[' if left_closed else '(') + f'{left}, {right}' + (']' if right_closed else ')')
    return f"""<div class="interval-row">
    <span>{name} = {interval}</span>
    <svg viewBox="0 0 368 48" aria-hidden="true">
      <path d="M4 15H364l-8 -4m8 4l-8 4" fill="none" stroke="#859b92" stroke-width="1.5"/>
      <g stroke="currentColor" stroke-width="2.5">
        <path d="M{x} 15H{z}" fill="none" stroke-width="4.5"/>
        <circle cx="{x}" cy="15" r="5.5" fill="{'currentColor' if left_closed else '#fffefb'}"/>
        <circle cx="{z}" cy="15" r="5.5" fill="{'currentColor' if right_closed else '#fffefb'}"/>
      </g>
      <g text-anchor="middle" font-size="19"><text x="{x}" y="43">{left}</text><text x="{z}" y="43">{right}</text></g>
    </svg></div>"""


lesson('03-set-operations', '韦恩图与集合运算', 'Venn Diagrams and Set Operations',
       '用韦恩图理解交集、并集、补集和差集，计算并集的元素个数，用数轴判断区间端点的取舍。',
       '会列举集合、计算子集个数，能读懂区间、整数条件和绝对值，会用因式分解判断乘积的正负。', show_answers=False)
# Reserve two lines for the section and English term on small screens.
lessons[-1]['css'] = """
@media(max-width:520px){
  .deck main{padding-block:14px}
  .page:not(.cover)>.tag{display:block;line-height:1.4;min-height:2.8em}
  .page:not(.cover)>.tag [lang=en]{display:block}
  .venn-inputs~.palette:has(button:nth-child(9)){display:grid;grid-template-columns:repeat(9,1fr);gap:4px}
  .venn-inputs~.palette button{min-width:0;padding-inline:0}
}
@media(max-width:360px) and (max-height:750px){
  .page{font-size:18px}
  .page form p{margin-block:.22em}
  .page .callout{padding:8px 10px}
  .page .callout p{line-height:1.4}
  .page form .palette,.page form .marking{margin-block:8px}
  .page form .note{margin-block:6px}
}
"""
group('韦恩图、交集与并集', '用画画组和合唱组的名单依次讲交集和并集，再集中练习第 1—3 题。用容斥原理解释重复计数。第 4 题要从并集反推缺少的元素。对照韦恩图理解包含关系的三种写法，第 6 题要想到方程可能无解，空集也是子集。')
page('定义', '韦恩图',
     '<div class="venn-intro"><dl>'
     '<dt>全班<strong>U</strong></dt><dd>张三、李四、王五、赵六</dd>'
     '<dt>画画组<strong>A</strong></dt><dd>张三、李四</dd>'
     '<dt>合唱组<strong>B</strong></dt><dd>李四、王五</dd>'
     '</dl>' + clubs('all') + '</div>'
     '<div class="callout"><p>韦恩图用方框表示全集 U，<span>用圈表示集合。</span></p></div>',
     en='Venn diagram', css="""
.venn-intro{
  display:grid;grid-template-columns:44fr 51fr;align-items:center;gap:5%;
  margin:clamp(16px,3vh,36px) 0 clamp(32px,6vh,68px)
}
.venn-intro dl{
  display:grid;grid-template-columns:max-content 1fr;margin:0;
  font-size:min(1em,2.42vw,26px);line-height:1.5
}
.venn-intro dt,.venn-intro dd{margin:0;padding-block:.65em}
.venn-intro dt{display:flex;align-items:baseline;justify-content:space-between;gap:.65em}
.venn-intro dd{padding-left:1em}
.venn-intro dt~dt,.venn-intro dd~dd{border-top:1px solid var(--line)}
.venn-intro strong{width:.8em;text-align:center}
.venn-intro dt:nth-of-type(2) strong{color:#126b60}
.venn-intro dt:nth-of-type(3) strong{color:#47598a}
.venn-intro figure{width:100%;max-width:530px;margin:0 auto}
.venn-intro+.callout{margin:0;padding:.7em 1em}
.venn-intro+.callout span{display:inline-block}
.guide .venn-intro{margin:1em 0 1.6em}
@media(max-width:900px){
  .venn-intro{grid-template-columns:1fr;gap:1.2em;margin:.35em auto 1.5em;width:min(100%,490px)}
  .venn-intro dl{font-size:min(1em,5vw)}
  .venn-intro+.callout{width:min(100%,490px);margin-inline:auto}
  .venn-intro dt,.venn-intro dd{padding-block:.48em}
  .guide .venn-intro{margin-inline:auto}
  .guide .venn-intro dl{font-size:min(1em,4.4vw)}
}
@media(max-width:370px){
  .venn-intro+.callout{font-size:5.35vw;padding:.65em .8em}
  .page .venn-intro{gap:.8em;margin-block:0 1em}
}
""")
teach('交集', '只有李四同时参加了两个组。',
      '同时属于 A 和 B 的所有元素组成 A 与 B 的交集。|A ∩ B = {x ∣ x ∈ A 且 x ∈ B}', 'Intersection',
      art=clubs('intersection') + lines('A ∩ B = {李四}'))
teach('并集', '张三、李四、王五都至少参加了一个组。李四在两组名单中各出现一次，合并后只写一次。',
      '属于 A 或属于 B 的所有元素组成 A 与 B 的并集。|A ∪ B = {x ∣ x ∈ A 或 x ∈ B}', 'Union',
      art=clubs('union') + lines('A ∪ B = {张三, 李四, 王五}'))
q('B2 教材衍化 2', '设 A = {x ∣ −2 ≤ x ≤ 2}，|ℤ 为整数集。|A ∩ ℤ 中有 @5 个元素。',
  '5 个。', '取交集，保留区间 [−2, 2] 中的整数。两个端点都能取到。|A ∩ ℤ = {−2, −1, 0, 1, 2}', use='降低难度，用整数筛选区间')
q('C1 基础题组练 3', '已知 A = {1, 2, 3, 4}，|B = {y ∣ y = 2x − 3, x ∈ A}。|A ∩ B 的子集有 @4 个。',
  '4 个。', '把 1、2、3、4 依次代入 y = 2x − 3。|B = {−1, 1, 3, 5}|A ∩ B = {1, 3}|交集有 2 个元素，每个元素都可以选或不选。子集个数为 2² = 4。', use='补充先求交集再数子集')
q('C1 基础题组练 1', '设 A = {−1, 1, 2, 3, 5}，|B = {2, 3, 4}，|C = {x ∈ ℝ ∣ 1 ≤ x < 3}。|(A ∩ C) ∪ B = [[{@【集合:1,2,3,4】}]]',
  '{1, 2, 3, 4}。', '先找出 A 中满足 1 ≤ x < 3 的数。|A ∩ C = {1, 2}|再与 B 合并，重复的 2 只写一次。|(A ∩ C) ∪ B = {1, 2, 3, 4}', use='补充先交后并')
page('结论', '容斥原理',
     '<div class="union-count">'
     '<div class="callout"><p>∣A∣ 表示有限集合 A 的元素个数。</p></div>'
     '<dl>'
     '<dt>参加画画组的人数</dt><dd>∣A∣ = 2</dd>'
     '<dt>参加合唱组的人数</dt><dd>∣B∣ = 2</dd>'
     '<dt>两个组都参加的人数</dt><dd>∣A ∩ B∣ = 1</dd>'
     '<dt>至少参加一个组的人数</dt><dd>∣A ∪ B∣ = 2 + 2 − 1 = 3</dd>'
     '</dl>'
     '<div class="callout"><p>先相加，再减去重复计算的部分。</p>'
     '<p>对任意两个有限集合 A 和 B，</p>'
     '<p>∣A∪B∣ = ∣A∣ + ∣B∣ − ∣A∩B∣</p></div>'
     '</div>', en='Inclusion–exclusion principle', css="""
.union-count dl{
  display:grid;grid-template-columns:max-content 1fr;row-gap:.52em;
  align-items:baseline;margin:1.2em .85em;line-height:1.45
}
.union-count dd{margin:0;padding-left:1.8em;white-space:nowrap}
.union-count .callout{margin:0;padding:.6em .85em}
.union-count .callout:last-child p:last-child{font-weight:600;color:var(--accent)}
@media(max-width:700px){
  .union-count{font-size:min(1em,4.9vw)}
  .union-count dl{grid-template-columns:1fr;gap:.12em;margin:1.2em .65em}
  .union-count dt{font-size:.9em;color:var(--muted)}
  .union-count dt~dt{margin-top:.75em}
  .union-count dd{padding-left:0}
  .guide .union-count{font-size:min(1em,4.25vw)}
}
@media(max-width:360px){
  .union-count .callout{padding:.55em .48em}
  .union-count dl{margin-block:.7em}
  .union-count dt~dt{margin-top:.45em}
}
""")
q('B6 考点三 角度二 例 3（2）', '已知 A = {0, 2, a}，|B = {1, a²}。|若 A ∪ B = {0, 1, 2, 4, 16}，|则 a = @4。',
  'a = 4。', '∣A∣ ≤ 3，∣B∣ ≤ 2，而 ∣A ∪ B∣ = 5。|由容斥原理，5 = ∣A∣ + ∣B∣ − ∣A ∩ B∣。|所以 ∣A∣ = 3，∣B∣ = 2，∣A ∩ B∣ = 0。|'
  '已知的数是 0、1、2，剩下的 4 和 16 必须由 a 和 a² 给出。'
  '|4² = 16，而 16² 不等于 4。|所以 a = 4。', hard=True, use='补充从并集反推元素，检查重复和遗漏')
page('思考', '包含关系的三种写法', """
<div class="set-equivalence">
  <div class="callout">
    <svg viewBox="0 0 280 168" role="img" aria-label="集合 A 在集合 B 内，重叠部分是 A，合起来是 B">
      <ellipse cx="140" cy="84" rx="134" ry="78" fill="#e3e9f4" stroke="#47598a" stroke-width="2.5"/>
      <ellipse cx="105" cy="84" rx="73" ry="52" fill="#c1e5d5" stroke="#126b60" stroke-width="2.5"/>
      <g text-anchor="middle" font-size="26" font-weight="600">
        <text x="105" y="93" fill="#126b60">A</text>
        <text x="224" y="93" fill="#47598a">B</text>
      </g>
    </svg>
    <div class="relations">
      <span>A ⊆ B</span><span aria-label="等价于">⇕</span>
      <span>A ∩ B = A</span><span aria-label="等价于">⇕</span>
      <span>A ∪ B = B</span>
    </div>
  </div>
  <strong>想一想，为什么从任意一条都能推出另外两条？</strong>
  <p>如果 A ⊆ B，<span>那么一定有 A ∩ B = A，</span><span>也一定有 A ∪ B = B。</span></p>
  <p>如果 A ∩ B = A，那么……</p>
  <p>如果 A ∪ B = B，那么……</p>
</div>""", en='Equivalence',
     answer='如果 [[A ⊆ B]]，那么 [[A ∩ B = A]]，也有 [[A ∪ B = B]]。|如果 [[A ∩ B = A]]，那么 [[A ⊆ B]]，也有 [[A ∪ B = B]]。|如果 [[A ∪ B = B]]，那么 [[A ⊆ B]]，也有 [[A ∩ B = A]]。',
     why='① 若 [[A ⊆ B]]，A 的每个元素都在 B 中。取交集时，A 的元素全部保留。取并集时，B 中没有增加新元素。'
         '|② 若 [[A ∩ B = A]]，A 的每个元素都在交集中，所以也都在 B 中。由此得到 [[A ⊆ B]]，再由①得到 [[A ∪ B = B]]。'
         '|③ 若 [[A ∪ B = B]]，加入 A 后没有增加新元素，所以 A 的每个元素原来就在 B 中。由此得到 [[A ⊆ B]]，再由①得到 [[A ∩ B = A]]。'
         '|图中的两个圈也可以重合，此时 [[A = B]]，三条关系仍然成立。',
     css="""
.set-equivalence .callout{
  display:flex;align-items:center;justify-content:center;gap:clamp(2em,9vw,5em);
  padding:.75em;margin:0 0 1.1em
}
.set-equivalence svg{width:40%;max-width:13em}
.set-equivalence .relations{display:grid;justify-items:center;line-height:1.35;white-space:nowrap;font-size:1.12em}
.set-equivalence .relations span:nth-child(even){color:var(--accent);line-height:1.1;font-size:.8em}
.set-equivalence strong{display:block;margin-bottom:.55em;color:var(--accent)}
.set-equivalence p span{display:inline-block}
@media(max-width:700px){
  .set-equivalence .callout{gap:5%;padding:.75em .35em}
  .set-equivalence svg{width:47%}
  .set-equivalence .relations{font-size:min(1em,5vw)}
  .set-equivalence p span{display:block}
  .set-equivalence{font-size:min(1em,5.3vw)}
  .page:has(>.set-equivalence) h1{font-size:min(28px,7.7vw)}
}
""")
q('B2 思考辨析（5）', '判断正误。若 A ∩ B = A ∩ C，则 B = C。', '错。',
  '取 A = {1}，|B = {1, 2}，|C = {1, 3}。|A ∩ B = A ∩ C = {1}|2 属于 B，却不属于 C，所以 B ≠ C。取交集只能看出 B 和 C 在 A 内的部分相同。',
  use='补充交集相同与集合相同的区别')
q('A6 例题 5 第 1 题', '已知 A = {x ∣ x² − 3x + 2 = 0}，|B = {x ∣ ax − 2 = 0}。|若 A ∩ B = B，|则所有可能的实数 a 组成的集合为 [[{@【集合:0,1,2】}]]。',
  '{0, 1, 2}。', '由 (x − 1)(x − 2) = 0 得 A = {1, 2}。|A ∩ B = B 表示 B ⊆ A。'
  '|当 a = 0 时，方程变成 −2 = 0，无解。|此时 B = ∅，满足 B ⊆ A。'
  '|当 a ≠ 0 时，B 只有一个元素 2/a。|若 2/a = 1，则 a = 2。|若 2/a = 2，则 a = 1。'
  '|所以 a 可以是 0、1、2。', hard=True, use='把交集等式读成包含关系，不能漏掉空集')

group('补集与差集', '以全班同学为全集 U，参加画画组的同学组成集合 A，没有参加画画组的同学组成补集 Aᶜ。先用描述法写出补集的两个条件，再区分没参加画画组和只参加画画组。第 10—12 题分别练习读式、写式和按阴影筛选元素。')
teach('补集', '全班同学组成全集 U。画画组的同学组成集合 A。',
      '没有参加画画组的同学，也就是不在 A 里的同学，组成 A 的补集。|Aᶜ = {王五, 赵六}', 'Complement',
      art=clubs('complement'))
q('A5 知识点三 3', '已知全集 U，A ⊆ U。|填 ∈ 或 ∉，用描述法表示 A 的补集。|Aᶜ = {x ∣ [[x @【∈】 U]] 且 [[x @【∉】 A}]]',
  'Aᶜ = {x ∣ x ∈ U 且 x ∉ A}。', 'x ∈ U 限定讨论范围。x ∉ A 排除 A 中的元素。两个条件必须同时满足。', use='教材补集定义填空，区分讨论范围和排除条件')
q('C2 基础题组练 9', '已知全集 U = {1, 2, 3, 4, 5}，|A = {1, 3, 4}，|B = {3, 5}。|A ∩ B = [[{@【集合:3】}]]|Aᶜ = [[{@【集合:2,5】}]]',
  'A ∩ B = {3}|Aᶜ = {2, 5}', 'A 和 B 中只有 3 是共同元素。从全集 U 中去掉 A 中的 1、3、4，剩下 2 和 5。', use='降低难度，分辨交集和补集')
q('B2 易错纠偏 1', '已知全集 U = {−1, 0, 1}，|A = {x ∣ x = m², m ∈ U}。|Aᶜ = [[{@【集合:-1】}]]',
  '{−1}。', '把 −1、0、1 分别平方，得到 1、0、1。重复的 1 只写一次。|A = {0, 1}|从 U 中去掉 0 和 1，只剩下 −1。', use='补充先列举再取补集')
teach('差集', '张三参加了画画组，没参加合唱组。',
      '属于 A 且不属于 B 的所有元素组成 A 与 B 的差集。|A ∖ B = {x ∈ A ∣ x ∉ B}|A ∖ B = A ∩ Bᶜ', 'Set difference',
      art=clubs('difference') + lines('A ∖ B = {张三}'))
q('B5-6 考点三 角度一 例 2（1）', '已知全集 U = {1, 2, 3, 4, 5, 6, 7}，|A = {2, 3, 4, 5}，|B = {2, 3, 6, 7}。|B ∩ Aᶜ = [[{@【集合:6,7】}]]',
  '{6, 7}。', '先从 U 中去掉 A 的元素。|Aᶜ = {1, 6, 7}|再保留其中也在 B 中的元素。|B ∩ Aᶜ = {6, 7}', use='补充有限集先取补集再求交集')
q('A5 知识点三 5', '用集合符号分别表示图中的区域①、②、③。|① @【区域:(A∪B)ᶜ】|② @【区域:A∩Bᶜ】|③ @【区域:A∩B】',
  '① (A ∪ B)ᶜ|② A ∖ B = A ∩ Bᶜ|③ A ∩ B',
  '① 两圈外的部分是并集在 U 中的补集。② 在 A 内、B 外，取 A 与 B 的差集。③ 两圈重叠的部分是 A 与 B 的交集。',
  venn('plain',('②','③','④','①')), use='把圈外、只在左圈和交叠处分别写成集合表达式')
q('B7 考点三 考法全练 2', '已知 A = {−1, 0, 1, 2}，|B = {x ∣ x² − 1 ≥ 0}。|图中阴影部分表示的集合是 [[{@【集合:0】}]]。',
  '{0}。', '阴影在 A 内、B 外，表示 A ∖ B。|−1、1、2 都满足 x² − 1 ≥ 0，属于 B。|0² − 1 = −1 < 0，只有 0 不属于 B。', venn('left',('','','',''),'ℝ'), '补充从阴影读出差集')

group('区间的运算', '看数轴，用区间分别表示交集、并集和并集的补集。第 13 题用描述法写交集，第 14、15 题对照有空隙和有重叠的两组区间。第 16、17 题比较端点相等时交集是否为空、包含关系是否成立。第 18 题排除重叠部分，逐个检验内侧端点。')
page('思考', '数轴上的集合运算',
     '<div class="interval-question">'
     + lines('已知全集 U = ℝ。下面三个集合分别怎样用区间表示？')
     + '<div class="interval-targets"><span>① A ∩ B</span><span>② A ∪ B</span><span>③ (A ∪ B)ᶜ</span></div>'
     + interval_row('A', 1, 4, True, False)
     + interval_row('B', 2, 5, False, True)
     + '</div>', en='Set operations on the number line',
     answer='① A ∩ B = (2, 4)|② A ∪ B = [1, 5]|③ (A ∪ B)ᶜ = [[(−∞, 1) ∪ (5, +∞)]]',
     why='① 两段重叠的部分满足 2 < x < 4。2 不在 B 中，4 不在 A 中。'
         '|② 两段合起来从 1 到 5，中间没有空隙。1 在 A 中，5 在 B 中。'
         '|③ 从 ℝ 中去掉 [1, 5]，剩下 x < 1 或 x > 5 的部分。',
     css="""
.interval-targets{display:flex;flex-wrap:wrap;gap:.45em 2em;margin:.8em 0 1.4em;font-weight:600}
.interval-targets span{white-space:nowrap}
.interval-row{display:grid;grid-template-columns:6.2em minmax(0,1fr);align-items:baseline;max-width:34em}
.interval-row span{font-weight:600;padding-top:.5em}
.interval-row svg{align-self:center}
.interval-row{color:#126b60}
.interval-row+.interval-row{margin-top:.7em;color:#47598a}
@media(max-width:640px){
  .interval-targets{gap:.45em 1em;font-size:min(1em,4.7vw)}
  .interval-row{display:block}
  .interval-row svg{margin-top:.3em}
  .guide .interval-targets{font-size:min(1em,4.1vw)}
}
""")
q('C1 基础题组练 2', '已知 A = {x ∣ x² − 5x + 6 > 0}，|B = {x ∣ x − 1 < 0}。|用描述法表示 A ∩ B。|A ∩ B = {x ∈ ℝ ∣ [[x @【<】 @1}]]',
  'A ∩ B = {x ∈ ℝ ∣ x < 1}。', 'x − 1 < 0 表示 x < 1。|当 x < 1 时，x − 2 和 x − 3 都是负数。'
  '|x² − 5x + 6 = (x − 2)(x − 3) > 0|所以 B 中的每个数都属于 A。|A ∩ B = B = (−∞, 1)', use='补充用描述法写交集，辨认一段完全包含在另一集合中的情形')
q('C2 基础题组练 10', '已知全集 U = ℝ，|A = {x ∣ x ≤ 0}，|B = {x ∣ x ≥ 1}。|(A ∪ B)ᶜ = @【区间:(0,1)】',
  '(0, 1)。', '先合并两段区间。|A ∪ B = (−∞, 0] ∪ [1, +∞)|0 和 1 已经在并集中，补集不取这两个端点。|剩下的实数满足 0 < x < 1。|(A ∪ B)ᶜ = (0, 1)', use='补充数轴上取补集')
q('B6 考点三 角度一 例 2（2）', '已知全集 U = ℝ，|A = {x ∣ −3 < x < 1}，|B = {x ∣ x + 1 ≥ 0}。|(A ∪ B)ᶜ = @【区间:(-∞,-3]】',
  '(−∞, −3]。', '由 x + 1 ≥ 0 得 x ≥ −1。|A = (−3, 1)|B = [−1, +∞)|两段有重叠，合起来覆盖所有大于 −3 的实数。|A ∪ B = (−3, +∞)|−3 不在并集中，取补集时要保留。|(A ∪ B)ᶜ = (−∞, −3]', use='补充区间先求并集再取补集')
q('B6 考点三 角度二 例 3（1）', '已知 A = {x ∣ −1 ≤ x < 2}，|B = {x ∣ x < a}。|若 A ∩ B ≠ ∅，用区间表示 a 的取值范围。|a ∈ @【区间:(-1,+∞)】',
  'a ∈ (−1, +∞)。', 'A 中最小的数是 −1。|若 a ≤ −1，B 中的数都小于 −1，交集为空。|若 a > −1，−1 就是两个集合的公共元素。|所以 a > −1。', use='由交集非空反推端点位置，注意 a = −1 时 B 不含 −1')
q('A6 例题 5 第 2 题', '已知 A = {x ∣ 1 < x < 3}，|B = {x ∣ 2m < x < 1 − m}，|其中 m < 1/3。|用区间表示下列结果。|（1）当 m = −1 时，A ∪ B = @【区间:(-2,3)】|（2）若 A ⊆ B，则 m ∈ @【区间:(-∞,-2]】',
  '（1）A ∪ B = (−2, 3)|（2）m ∈ (−∞, −2]', '（1）当 m = −1 时，A = (1, 3)，B = (−2, 2)。|两段在 (1, 2) 上重叠，合并得 (−2, 3)。'
  '|（2）B 必须覆盖整个 (1, 3)。|左端点满足 2m ≤ 1，即 m ≤ 1/2。'
  '|右端点满足 1 − m ≥ 3，即 m ≤ −2。|同时满足这两个条件和 m < 1/3，得到 m ≤ −2。'
  '|当 m = −2 时，B = (−4, 3)。|A 本身也不含 3，所以 m = −2 可以取到。', hard=True, use='先求并集，再由包含关系反推端点限制，分清区间开端点和参数等号')
q('C1-2 基础题组练 5', '已知全集 U = ℝ，|A = {x ∣ x(x + 2) < 0}，|B = {x ∣ ｜x｜ ≤ 1}。|用区间表示图中的阴影部分。|@【区间:(-2,-1)∪[0,1]】',
  '(−2, −1) ∪ [0, 1]。', '阴影在两个圈的并集内，但不包括重叠处。|x(x + 2) < 0 要求两因数异号，只有 −2 < x < 0 时成立。|所以 A = (−2, 0)。|由 ｜x｜ ≤ 1 得 −1 ≤ x ≤ 1，所以 B = [−1, 1]。|A ∩ B = [−1, 0)|A ∪ B = (−2, 1]|从并集中去掉交集。'
  '−1 在两个集合中，要去掉。|0 只在 B 中，要保留。|结果是 (−2, −1) ∪ [0, 1]。',
  venn('one', ('','','','')), hard=True, use='补充从两侧阴影读出只属于一个集合，检查 −1 和 0')


lesson('04-logical-connectives', '命题与逻辑联结词', 'Propositions and Logical Connectives',
       '判断命题的真假，用“且、或、非”表达条件，写出含量词的命题及其否定。',
       '会用交集、并集和补集，知道实数的平方非负，会求一次函数与横轴的交点和配方。', show_answers=False)
lessons[-1]['css'] = """
.guide .callout{border-color:#77b696}
.page table :is(th,td),.guide table :is(th,td){text-align:center}
.page table,.guide table{margin-block:.8em}
.page table :is(th,td){padding-block:.36em}
.page .paired,.guide .paired{grid-template-columns:7.6em minmax(0,1fr);column-gap:.5em}
.quantifier{margin-block:1em 1.25em}
.quantifier strong{color:var(--accent);font-weight:600}
dl.quantifier{display:grid;grid-template-columns:max-content 1fr;gap:.65em 1.3em;align-items:baseline}
.quantifier dt{font-size:.82em;color:var(--muted)}
.quantifier dd{margin:0}
.quantifier dd:last-child{font-size:1.17em;white-space:nowrap}
.quantifier-pair{display:grid;grid-template-columns:7.25em 1fr;gap:.35em .25em;align-items:baseline;margin:1em 0}
.quantifier-pair dt{color:var(--muted);font-size:.9em;white-space:nowrap}
.quantifier-pair dd{margin:0;white-space:nowrap}
.quantifier-pair strong{color:var(--accent)}
@media(max-width:420px){
 .quantifier-pair,.quantifier-pair+.callout{font-size:min(19px,4.6vw)}
}
@media(max-width:650px){
 dl.quantifier{grid-template-columns:1fr;gap:.15em}
 .quantifier dd+dt{margin-top:.85em}
 .quantifier dd:first-of-type{font-size:min(1em,4.55vw)}
 .guide .q:has(dl.quantifier){padding-inline:10px}
}
@media(max-width:420px){
 .quantifier{font-size:min(20px,5.6vw)}
 .quantifier+.callout{font-size:clamp(16px,4.8vw,19px)}
}
.examples .paired{grid-template-columns:10em 1fr;margin-block:.6em}
.negation+.negation{margin-top:1.2em}
.negation p,.guide .q .negation p{margin:.15em 0}
.page .callout+.callout,.guide .callout+.callout{margin-top:1em}
.awards p:has(input){display:flex;flex-wrap:wrap;align-items:center;gap:.3em}
.awards .entry{margin-left:0}
.awards .entry input.wide{width:16em}
@media(min-width:701px){
 .awards p:has(input){display:grid;grid-template-columns:10em 1fr;justify-items:start}
 .page:has(table) .callout{padding-block:8px}
}
@media(min-width:701px) and (max-height:800px){
 .page table :is(th,td){padding-block:.16em}
 .page table{margin-block:.5em}
}
@media(max-width:700px){
 .page .paired,.guide .paired{display:block}
 .paired>span{display:block}
 .paired>span+span{padding-left:.75em}
 .examples{container-type:inline-size}
 .examples .paired{display:grid;grid-template-columns:8.3em 1fr;font-size:clamp(12px,4.3cqi,20px)}
 .guide .q:has(.examples){padding-inline:10px}
 .examples .paired>span+span{padding-left:0}
 .awards .entry{flex-basis:100%}
 .awards .entry input.wide{max-width:100%}
 .guide table :is(th,td){padding:6px 3px}
 .guide .callout{padding:10px}
}
@media(max-width:360px){
 .counterexample{font-size:17px}
 .page dl.quantifier+.callout{padding-inline:8px}
 .examples{margin-inline:-8px}
 .page:has(.examples) .callout{font-size:16px}
}
"""
group('命题与逻辑联结词', '用陈述句和问句辨认命题，用下雨和分数说明否定。用两人到校的例子引入“且”“或”和复合命题。真值表单独一页，对照四种情况下“且”和“或”的真假。第 1—2 题辨认命题、反推真假，第 3—4 题读写并集和交集的条件。讲完“且”“或”的否定后，第 5 题区分“不都”和“都不”，第 6 题区分“至少一人”和“恰好一人”。')
page('定义', '命题',
     '<div class="callout">'+lines('能判断真假的陈述句叫作命题。')+'</div>'
     + '<div class="examples">'+lines('例如：|一星期有七天~可以判断为真，所以是命题。|一星期有八天~可以判断为假，所以是命题。'
                                      '|今天是星期几？~判断不了真假，所以不是命题。'
                                      '|3 > 2~可以判断为真，所以是命题。|x > 2（未给定 x）~判断不了真假，所以不是命题。')+'</div>',
     en='Proposition')
q('A11 例题 1（1）①', '填“是”或“不是”。|“请叫我数学王子！”[[@【不是】 命题。]]',
  '不是命题。', '这句话提出了一个请求，无法判断真假，所以不是命题。', use='区分提出请求和陈述事实')
page('定义', '非',
     '<div class="callout">'+lines('命题 p 的否定记作 ¬p，读作“非 p”。|p 和 ¬p 总是一真一假。')+'</div>'
     + lines('例如：')
     + '<div class="negation">'+lines('命题 p 是“今天下雨了”。|¬p 是“今天没下雨”。')+'</div>'
     + '<div class="negation">'+lines('命题 p 是“分数超过 80”。|¬p 是“分数不超过 80”。')+'</div>',
     en='Negation')
arrival = '命题 p 是“小明到了”。|命题 q 是“小红到了”。'
teach('且', '',
      'p ∧ q 读作“p 且 q”。|p 和 q 都为真，p ∧ q 才为真。', 'Conjunction',
      '例如：|'+arrival+'|p ∧ q 表示“小明和小红都到了”。'
      '|只有小明到了，p ∧ q 为假。|两人都到了，p ∧ q 才为真。')
teach('或', '',
      'p ∨ q 读作“p 或 q”。|p 和 q 中至少一个为真，p ∨ q 就为真。', 'Disjunction',
      '例如：|'+arrival+'|p ∨ q 表示“两人中至少有一人到了”。'
      '|只有小明到了，p ∨ q 为真。|两人都到了，p ∨ q 也为真。')

arrival_statements = 'p~小明到了。|q~小红到了。'
arrival_combinations = 'p ∧ q~小明和小红都到了。|p ∨ q~两人中至少有一人到了。'
connective_css = """
.page .logic-rows .paired,.guide .logic-rows .paired{display:grid;grid-template-columns:5em minmax(0,1fr);gap:.4em}
.logic-rows .paired>span:first-child{font-weight:600;color:var(--accent)}
.logic-rows .paired>span+span{padding-left:0}
.logic-rows+.logic-rows{margin-top:.85em}
@media(max-width:700px){
 .page:has(.logic-rows),.guide .q:has(.logic-rows) .body{font-size:18px}
 .guide .q:has(.logic-rows) h3{font-size:18px;text-wrap:balance}
 :is(.page,.q):has(.logic-rows) .callout p{text-wrap:balance}
 .page .logic-rows .paired,.guide .logic-rows .paired{grid-template-columns:3.9em minmax(0,1fr)}
 .logic-rows .paired>span+span{text-wrap:balance}
}
"""
page('定义', '用联结词组成新命题',
     '<div class="logic-rows">' + lines(arrival_statements)
     + '</div><div class="logic-rows">' + lines(arrival_combinations+'|¬p~小明没到。')
     + '</div><div class="callout">'
     + lines('“且”和“或”能连接两个命题。'
             '|“非”能否定一个命题。')
     + '<p>这样得到的新命题叫作<strong>复合命题</strong>。</p></div>',
     en='Compound proposition', css=connective_css)
page('例子', '真值表',
     table('p/q/p ∧ q/p ∨ q|真/真/真/真|真/假/假/真|假/真/假/真|假/假/假/假'),
     en='Truth table',
     teacher_note='“且”“或”“非”都是逻辑联结词（logical connectives）。'
                  '|设 A、B 是全集 U 的子集，x ∈ U。|x ∈ A ∩ B~等价于 x ∈ A 且 x ∈ B。'
                  '|x ∈ A ∪ B~等价于 x ∈ A 或 x ∈ B。|x ∈ Aᶜ~等价于 x ∉ A。')
q('A12 知识点二 第 4 项真值表', '已知 p ∨ q 为真，¬p 也为真。|p 为 @【假】，q 为 @【真】。|p ∧ q 为 @【假】。',
  'p 为假，q 为真，p ∧ q 为假。', '¬p 为真，所以 p 为假。|要使 p ∨ q 为真，q 就必须为真。|p 和 q 只有一个为真，所以 p ∧ q 为假。',
  use='从真值表的一行反推两个命题的真假')
q('A12 知识点二 第 1、2 项', '填“且”或“或”。|A ∪ B = {x ∣ x ∈ A @【或】 x ∈ B}|A ∩ B = {x ∣ x ∈ A @【且】 x ∈ B}',
  'A ∪ B = {x ∣ x ∈ A 或 x ∈ B}|A ∩ B = {x ∣ x ∈ A 且 x ∈ B}',
  '属于并集，只需满足两个条件中的至少一个。|两个条件都满足时，x 既属于交集，也属于并集。',
  use='用描述法对照并集和交集，理解“或”包含两者都满足')
q('A2 例题 1 第 2 题', 'A = {(x, y) ∣ x² + y² = 1}|B = {(x, y) ∣ y = x}|A ∩ B 中有 @2 个元素。',
  '2 个。', '同一个点要同时满足 x² + y² = 1 和 y = x。|代入 y = x，得 2x² = 1，所以 x = ±√2/2。'
  '|每个 x 只能配上与它相等的 y，因此只有 (√2/2, √2/2) 和 (−√2/2, −√2/2) 两个点。',
  use='读出集合的元素是有序数对，两个条件要由同一个点同时满足')
teach('“且”的否定', '',
      '否定“p 且 q”时，分别否定 p 和 q，再用“或”连接。|¬(p ∧ q) 等价于 ¬p ∨ ¬q。', 'Negating “and”',
      '例如：|“小明和小红都到了”的否定是“小明没到或者小红没到”。', kind='结论')
teach('“或”的否定', '',
      '否定“p 或 q”时，分别否定 p 和 q，再用“且”连接。|¬(p ∨ q) 等价于 ¬p ∧ ¬q。', 'Negating “or”',
      '例如：|“小明到了或者小红到了”的否定是“小明和小红都没到”。', kind='结论')
q('B2 常用结论（3）补集的性质', '全集为 U，A 和 B 都是 U 的子集。|填“且”或“或”。'
  '|(A ∩ B)ᶜ = [[{x ∈ U ∣ x ∉ A]] [[@【或】 x ∉ B}]]|(A ∪ B)ᶜ = [[{x ∈ U ∣ x ∉ A]] [[@【且】 x ∉ B}]]',
  '(A ∩ B)ᶜ = {x ∈ U ∣ x ∉ A 或 x ∉ B}|(A ∪ B)ᶜ = {x ∈ U ∣ x ∉ A 且 x ∉ B}',
  '只要有一个集合不含 x，交集就不含 x。|只有两个集合都不含 x，并集才不含 x。'
  '|例如，若 x 只属于 A，它就在交集的补集中，却不在并集的补集中。',
  use='把补集公式改写成描述法，区分“不同时属于”和“都不属于”')
q('A13 例题 2（1）', '甲、乙参加一次竞赛。|设 p 表示“甲获奖”，q 表示“乙获奖”。|用 p、q 和“或、且、非”表示下列说法。'
  '|① 两人都获奖　@【逻辑:p∧q】|② 两人都未获奖　@【逻辑:¬p∧¬q】|③ 至少有一人获奖　@【逻辑:p∨q】|④ 恰有一人获奖　@【逻辑:(p∧¬q)∨(¬p∧q)】',
  '① p ∧ q|② ¬p ∧ ¬q|③ p ∨ q|④ (p ∧ ¬q) ∨ (¬p ∧ q)',
  '① 两人都获奖，要求 p 和 q 同时为真。|② 甲没有获奖，乙也没有获奖，两个否定用“且”连接。'
  '|也可以写成 ¬(p ∨ q)。|③ “至少一人”包括两人都获奖的情况。|④ “恰有一人”只包括甲单独获奖、乙单独获奖两种情况。'
  '|把这两种情况用“或”连接，也可以写成 (p ∨ q) ∧ ¬(p ∧ q)。', use='用逻辑联结词区分两人都未获奖、至少一人获奖和恰有一人获奖')

group('全称量词与存在量词', '用整数的平方分别引入 ∀ 和 ∃，每页对照自然语言和数学语言。紧接着讲反例。0 能推翻“每个整数的平方都大于 0”，4 不是质数却推不翻“存在偶质数”，因为 2 是质数。第 7—8 题从集合中找反例、用整数对构造反例，第 9—10 题用量词表达日常用语和集合关系，第 11—13 题区分“有时成立”和“恒成立”。第 14 题要发现 1 与 5、2 与 4 必须成对选，3 可以单独选。例子参考 [Book of Proof 第 151 页](https://math.colorado.edu/~stade/Discrete2024/BookOfProof.pdf#page=163)。')


def quantifier_page(title, english, words, sentence, symbol, formula, definition, note):
    page('定义', title,
         f'<dl class="quantifier"><dt>自然语言</dt><dd><strong>{words}</strong>{sentence}</dd>'
         f'<dt>数学语言</dt><dd><strong>{symbol}</strong>{formula}</dd></dl>'
         + '<div class="callout">'+lines(definition)+'</div>',
         en=english, teacher_note=note)


quantifier_page('全称量词', 'Universal quantifier',
                '每个（任意一个）', '整数的平方都非负。', '∀', 'x ∈ ℤ，x² ≥ 0',
                '∀ 读作“任意”，即每一个。|这是全称命题。',
                '∀x ∈ ℤ 表示任取一个整数 x。|给定范围内的每个对象都满足条件，全称命题才为真。')
quantifier_page('存在量词', 'Existential quantifier',
                '至少有一个（存在）', '整数的平方等于 4。', '∃', 'x ∈ ℤ，x² = 4',
                '∃ 读作“存在”，即至少有一个。|这是存在命题，也叫特称命题。',
                '∃x ∈ ℤ 表示至少有一个整数 x。|找到 2 就能说明这个命题为真。|−2 也符合条件。')
page('结论', '反例',
     '<div class="counterexample"><div class="callout">'+lines('一个反例就能推翻全称命题。')+'</div>'
     + lines('命题　每个整数的平方都大于 0。|反例　0 是整数，但 0² = 0，所以命题不成立。')
     + '<div class="callout">'+lines('一个反例不能推翻存在命题。')+'</div>'
     + lines('命题　存在一个偶数，它是质数。|例子　偶数 4 不是质数，但偶数 2 是质数，否定不了命题。')+'</div>',
     en='Counterexample')
q('A17 课后巩固 4 选项 C', 'A = {x ∈ ℝ ∣ x² = x}。|命题　∀x ∈ A，x = 1。|写出一个反例。|x = @0',
  'x = 0。', '0² = 0，所以 0 ∈ A。|但 0 ≠ 1，所以这个命题不成立。',
  use='从指定集合中找一个满足集合条件、却不满足结论的元素')
q('E2 基础题组练 7 选项 A', '命题　对任意实数 a、b，[[若 a² > b²，则 a > b。]]|写出一组整数作为反例。|[[(a, b) = (@【反例:平方比较】)]]',
  '例如，(a, b) = (−5, 1)。', '因为 (−5)² = 25 > 1²，但 −5 < 1，所以这个命题不成立。'
  '|只要 a² > b² 且 a < b，这组整数就是反例。', use='找一组整数使平方的大小顺序与原数相反')
q('A10 知识点一 第 3、4 项', '在空格中填入 ∀ 或 ∃。|① “有些”用符号 @【∃】 表示。|② “所有”用符号 @【∀】 表示。',
  '① ∃|② ∀', '① “有些”表示至少有一个，用存在量词 ∃。|② “所有”表示每一个，用全称量词 ∀。',
  use='教材知识点填空，辨认“有些”和“所有”对应的量词符号')
q('A3 知识点二 第 1、2 项', '用 ∀、∃、∈、∉ 补全下面的条件。'
  '|A ⊆ B 表示 [[@【∀】 x ∈ A，]][[x @【∈】 B。]]'
  '|A ⊊ B 表示 A ⊆ B，且 [[@【∃】 x ∈ B，]][[x @【∉】 A。]]',
  'A ⊆ B 表示 ∀x ∈ A，x ∈ B。|A ⊊ B 还要求 ∃x ∈ B，x ∉ A。',
  'A 中的每个元素都属于 B，A 就是 B 的子集。|如果 B 中还能找到至少一个不属于 A 的元素，A 就是 B 的真子集。',
  use='用量词写出子集和真子集的条件，分清从哪个集合中取元素')
q('A11 变式 1-2 ①', '命题　不等式 [[x² − 4x − 5 ≤ 0]] 恒成立。|用 ∀ 或 ∃ 补全命题，再判断真假。|@【∀】 x ∈ ℝ，x² − 4x − 5 ≤ 0。|这个命题为 @【假】。',
  '∀x ∈ ℝ，x² − 4x − 5 ≤ 0。|假命题。', '“恒成立”要求每一个实数都满足不等式。|取 x = 6，左边等于 36 − 24 − 5 = 7 > 0，所以命题为假。',
  use='识别“恒成立”隐含的全称量词，用一个反例判断真假')
q('A11 变式 1-1', '下列命题中，真命题的序号是 @【序号:12】。|① 所有的一次函数都和 x 轴有交点。'
  '|② ∀x ∈ ℝ，x² ≥ 0。|③ ∃x₁ ∈ ℝ，x₁² < 0。|④ 存在实数 x 使得 [[x² + 3x + 4 ≤ 0]] 成立。',
  '①②。', '① 真。|一次函数 y = kx + b 中，k ≠ 0。|取 x = −b/k，就有 y = 0。'
  '|② 真。|每个实数的平方都非负。|③ 假。|不存在平方为负的实数。'
  '|④ 假。|对任意实数 x，配方得|x² + 3x + 4 = (x + 3/2)² + 7/4 ≥ 7/4 > 0。', use='判断全称命题和存在命题的真假，区分平方非负与严格为负')

q('A3 例题 2 第 3 题', 'A = {2k ∣ k ∈ ℤ}|B = {2k + 1 ∣ k ∈ ℤ}|C = {4k + 1 ∣ k ∈ ℤ}'
  '|设 a ∈ A，b ∈ B，判断下列命题的真假。|① 存在 a、b，使 [[a + b ∈ C。]] @【真】'
  '|② 任取 a、b，都有 [[a + b ∈ C。]] @【假】',
  '① 真。|② 假。|仅凭 a ∈ A、b ∈ B，无法确定 a + b 是否属于 C。',
  '① 取 a = 0，b = 1，和为 1 = 4 × 0 + 1，所以 1 ∈ C。'
  '|② 取 a = 2，b = 1，和为 3。|若 4k + 1 = 3，则 k = 1/2，不是整数，所以 3 ∉ C。'
  '|两个和都是奇数，但只有第一个属于 C。', use='用存在和全称两句话判断和的归属，区分有时成立与一定成立')
q('A4 变式 3 第 2 题', 'S 是 {1, 2, 3, 4, 5} 的非空子集。|∀a ∈ S，6 − a ∈ S。|满足条件的 S 共有 @7 个。',
  '7 个。', '选了 1 就要选 5，选了 5 也要选 1。|同理，2 和 4 必须一起选或一起不选。'
  '|6 − 3 = 3，所以 3 可以单独选。|把 {1, 5}、{2, 4}、{3} 看成三组，每组都可以选或不选。'
  '|去掉一组都不选的情况，共有 2³ − 1 = 7 个非空子集。', hard=True, use='把全称条件用到每个元素上，发现配对关系和可以单独选的 3')

group('含量词的否定', '把两个整数平方命题和各自的否定放在一起对照。取值范围不变，量词互换，条件取反。第 15—17 题否定不等式和“方程有实根”，第 18 题辨认互为否定的命题，第 19 题由否定还原原命题。第 20 题要把“存在命题为假”转化为“不等式恒成立”，用最小值确定参数范围并检验端点。')
page('结论', '含量词的否定',
     '<dl class="quantifier-pair">'
     '<dt>全称命题 p：</dt><dd><strong>∀</strong>x ∈ ℤ，x² <strong>≥</strong> 0</dd>'
     '<dt>其否定命题 ¬p：</dt><dd><strong>∃</strong>x ∈ ℤ，x² <strong>&lt;</strong> 0</dd></dl>'
     '<dl class="quantifier-pair">'
     '<dt>存在命题 q：</dt><dd><strong>∃</strong>x ∈ ℤ，x² <strong>=</strong> 4</dd>'
     '<dt>其否定命题 ¬q：</dt><dd><strong>∀</strong>x ∈ ℤ，x² <strong>≠</strong> 4</dd></dl>'
     '<div class="callout"><p>否定命题的量词互换，条件取反。</p></div>',
     en='Negating a quantifier')
q('A17 课后巩固 2', '写出下列命题的否定。|对任意的 x ∈ ℝ，[[x³ − x² + 1 ≤ 0]]。|[[@【∃】 x ∈ ℝ，]][[x³ − x² + 1 @【>】 0。]]',
  '∃x ∈ ℝ，x³ − x² + 1 > 0。', '范围仍是 ℝ，把“任意”改为“存在”。|“≤ 0”包括等于 0，否定后只剩“> 0”。'
  '|例如 x = 0 时，左边等于 1。', use='保留实数范围，注意否定不等式时等号的取舍')
q('A13 变式 2-2 ①', '写出下列命题的否定。|∀x ∈ ℝ，sin x ≤ 1。|[[@【∃】 x ∈ ℝ，]][[sin x @【>】 1。]]',
  '∃x ∈ ℝ，sin x > 1。',
  '把 ∀ 改成 ∃，把“≤ 1”改成“> 1”。|这里只需否定不等式，无需计算正弦值。', use='用符号写出全称命题的否定')
q('A13 例题 2（2）', '写出下列命题的否定。|① p 为“∀m ∈ ℝ，方程 [[x² + x + m = 0]] 有实根”。'
  '|¬p　[[@【∃】 m ∈ ℝ，]]方程 [[x² + x + m = 0]] [[@【没有】 实根。]]'
  '|② q 为“∃x ∈ ℝ，使得 [[x² + x + 1 ≤ 0]]”。|¬q　[[@【∀】 x ∈ ℝ，]][[x² + x + 1 @【>】 0。]]',
  '① ∃m ∈ ℝ，方程 x² + x + m = 0 没有实根。|② ∀x ∈ ℝ，x² + x + 1 > 0。',
  '① 量词限定的是参数 m，x 是方程的未知数。|只要有一个实数 m 使方程没有实根，就能推翻原命题。'
  '|② 原命题声称至少有一个实数 x 使左边小于或等于 0。|否定后，对每个实数 x，左边都必须大于 0。', use='分清量词限定的参数和方程的未知数，再否定有实根这一条件')
q('D2 思考辨析（4）', '判断正误。|下列两个命题的真假性相反。|① ∃x₀ ∈ M，p(x₀)。|② ∀x ∈ M，¬p(x)。', '对。',
  '① M 中至少有一个对象满足 p。|② M 中每个对象都不满足 p。|两句互为否定，必定一真一假。|变量写作 x₀ 或 x 不改变命题的意思。', use='补充从符号辨认互为否定的命题')
q('E3 基础题组练 9', '已知命题 p 的否定是|∀x ∈ (0, +∞)，√x > x + 1。|则 p 可写为|[[@【∃】 x ∈ (0, +∞)，]][[√x @【≤】 x + 1。]]',
  '∃x ∈ (0, +∞)，√x ≤ x + 1。', '把 ¬p 再否定一次就得到 p。|x 仍取正实数。'
  '|把 ∀ 改为 ∃，把“>”改为“≤”。', use='补充从否定还原原命题，保留正实数范围')
q('D3 考点一 第 4 题', '已知命题 p 为假。|p：∃t ∈ ℝ，t² − 2t − a < 0。'
  '|¬p：[[@【∀】 t ∈ ℝ，]][[t² − 2t − a @【≥】 0。]]|用区间表示 a 的取值范围。|a ∈ @【区间:(-∞,-1]】',
  '¬p：∀t ∈ ℝ，t² − 2t − a ≥ 0。|a ∈ (−∞, −1]。',
  'p 为假，所以 ¬p 为真。|对每个实数 t，都有 (t − 1)² − 1 − a ≥ 0。'
  '|当 t = 1 时，左边取最小值 −1 − a。|只要 −1 − a ≥ 0，不等式就对所有实数 t 成立，所以 a ≤ −1。'
  '|当 a = −1 时，左边为 (t − 1)²，最小值为 0，符合条件。', hard=True, use='由存在命题为假得到恒成立条件，检查参数范围的端点')

lesson('05-implication', '充分条件与必要条件', 'Sufficient and Necessary Conditions',
       '从推出的方向判断充分与必要，用解集和反例检验推理。', '会否定命题，能读集合包含关系，知道奇偶性和因式分解。', show_answers=False)
lessons[-1]['css'] = """
.paired{grid-template-columns:6em minmax(0,1fr)}
.guide .q .callout{border-color:#77b696}
.guide .q table{line-height:1.5}
.page form p:has(.condition){text-wrap:pretty}
.page p.paired+ p:not(.paired){margin-top:.6em}
.page form.dense p.implication+ p:not(.implication){margin-top:.6em}
@media(min-width:951px) and (max-height:780px){
 .page:has(form.dense) h1{margin-bottom:.25em}
 form.dense .palette,form.dense .marking{margin-block:7px}
 .page form.dense p{margin:.15em 0}
}
@media(max-width:700px){
 .page form .entry input.condition{width:9.5em;max-width:54vw}
 .page p:has(input[data-key="或"]){font-size:min(1em,4.8vw)}
}
.page form p.implication{display:grid;grid-template-columns:5em max-content max-content;align-items:center}
.page form p.implication span{white-space:nowrap}
@media(max-width:950px){
 .page form p.implication{grid-template-columns:5em 1fr}
 .page form p.implication span{grid-column:2}
}
@media(max-width:540px){
 .page form p.implication{display:block}
 .page form.dense p.implication{margin-block:.3em}
 .page form p.implication span{display:block}
 .guide .q td,.guide .q th,.page td,.page th{padding:5px;font-size:15px}
 td:first-child{white-space:nowrap}
 .paired{grid-template-columns:5.5em minmax(0,1fr)}
 .guide .q .callout{padding:10px}
}
"""
group('推出与条件', '用 x = 2 与 x² = 4 说明推出，用 x = −2 推翻反向推理。对照“只要……就……”和“只有……才……”，从同一个箭头读出充分条件与必要条件。')
teach('推出与反例',
      '设 x 是实数。|当 x = 2 时，x² 一定等于 4。|x = 2 ⇒ x² = 4'
      '|反过来，x = −2 时，[[x² = 4]] 成立，[[x = 2]] 却不成立。|x² = 4 ⇏ x = 2',
      'p ⇒ q~读作“p 推出 q”。|　~只要 p 成立，q 就一定成立。|p ⇏ q~读作“p 不能推出 q”。|　~存在使 p 成立、q 不成立的反例。',
      'Implication · Counterexample')
page('定义', '充分条件与必要条件',
     lines('x = 2 ⇒ x² = 4')
     + definition('充分条件', 'Sufficient condition',
                  '只要 x = 2，就有 x² = 4。|“x = 2”是“x² = 4”的充分条件。',
                  'p ⇒ q 时，p 是 q 的充分条件。')
     + definition('必要条件', 'Necessary condition',
                  '只有 x² = 4，x 才可能等于 2。|“x² = 4”是“x = 2”的必要条件。',
                  'p ⇒ q 时，q 是 p 的必要条件。'))
q('D2 思考辨析（1）', '判断正误。当 q 是 p 的必要条件时，p 是 q 的充分条件。', '对。',
  'q 是 p 的必要条件，说明只有 q 成立，p 才能成立。|p ⇒ q|因此只要 p 成立，q 就成立，p 是 q 的充分条件。', use='补充同一推理的两种说法')
q('D2 思考辨析（2）', '判断正误。q 不是 p 的必要条件时，p ⇏ q 成立。', '对。',
  'q 不是 p 的必要条件，说明 q 不成立时，p 仍有可能成立。|这就给出了 p 成立而 q 不成立的反例，所以 [[p ⇏ q]]。', use='补充不能推出的读法')

group('充要条件与集合', '用偶数与整除说明充要条件，改变 x 的取值范围，观察反例是否还存在。对照两个方向的判断结果，再用解集的包含或相等解释四种关系。')
teach('充要条件',
      '整数 n 是偶数，就能被 2 整除。|反过来，整数 n 能被 2 整除，就是偶数。',
      '若 p ⇒ q 且 q ⇒ p，则 p 与 q 互为充要条件。|p ⇔ q　读作“p 当且仅当 q”。',
      'Necessary and sufficient condition',
      '把 x 的范围限制为非负实数，x = −2 就不再是反例。|此时 x² = 4 只有一个解 x = 2。|在 x ≥ 0 的范围内，x = 2 ⇔ x² = 4。')
teach('四种条件关系',
      '2 是偶数，却不是 3 的倍数。|3 是 3 的倍数，却不是偶数。|所以“是偶数”和“是 3 的倍数”互相都不能推出。',
      '判断 p 是 q 的什么条件，要分别检验两个方向。',
      'Sufficiency and necessity',
      art=table('p ⇒ q/q ⇒ p/p 是 q 的什么条件'
                '|成立/成立/充要条件|成立/不成立/充分不必要条件|不成立/成立/必要不充分条件|不成立/不成立/既不充分也不必要条件'), kind='结论')
teach('条件与集合',
      '设 x 是实数。|p　x = 2~解集 P = {2}|q　x² = 4~解集 Q = {−2, 2}'
      '|P 中的数都在 Q 中，所以 [[p ⇒ q]]。|−2 只在 Q 中，所以 [[q ⇏ p]]。'
      '|P ⊊ Q，p 是 q 的充分不必要条件。',
      '在同一范围内，设 p、q 的解集分别为 P、Q。|p ⇒ q~等价于 P ⊆ Q。|p ⇔ q~等价于 P = Q。',
      'Implication and inclusion', kind='命题')
q('D2 教材衍化 1', '“(x − 1)(x + 2) = 0”是“x = 1”的 [[@【必要不充分】 条件]]。',
  '必要不充分。', '乘积为零时，至少有一个因数为零。|前者的解集为 {−2, 1}。|后者的解集为 {1}。'
  '|x = 1 能推出乘积为零。|取 x = −2，乘积也为零，反向推理不成立。', use='补充离散解集的比较')
q('A16 例题 4', '（1）已知 p 为 a > 2，q 为 a > 3。|p 是 q 的 [[@【必要不充分】 条件]]。'
  '|（2）设 m、n 是整数。|“m、n 均为偶数”是“m + n 是偶数”的 [[@【充分不必要】 条件]]。',
  '（1）必要不充分。|（2）充分不必要。',
  '（1）若 a > 3，则 a > 2，所以 [[q ⇒ p]]。|取 a = 3，p 成立而 q 不成立，所以 [[p ⇏ q]]。'
  '|（2）若 m、n 均为偶数，可写成 m = 2r，n = 2s，其中 r、s 为整数。|m + n = 2(r + s)，所以和为偶数。'
  '|取 m = 1，n = 3，和为偶数，但两数都是奇数。')
q('A17 课后巩固 6', '设 x, y ∈ ℝ。|“x ≥ 2 且 y ≥ 2”是“x² + y² ≥ 4”的 [[@【充分不必要】 条件]]。',
  '充分不必要。', '若 x ≥ 2 且 y ≥ 2，则 x² ≥ 4 且 y² ≥ 4。|x² + y² ≥ 4 + 4 = 8 > 4'
  '|反过来，取 x = 2，y = 0。|此时 x² + y² = 4，但 y < 2。')
q('D4 考点二 例 1（2）', '已知 p 为 x = 2，|q 为 x − 2 = √(2 − x)。|p 是 q 的 [[@【充要】 条件]]。',
  '充要。', 'p ⇒ q~代入 x = 2，等式两边都等于 0。'
  '|q ⇒ p~由 2 − x ≥ 0 得 x ≤ 2。|　~等式右边非负，所以 [[x − 2 ≥ 0]]。|　~因此 [[x ≥ 2]]。|　~所以 x = 2。', use='补充两个方向都成立的情形')

group('逆命题、否命题与逆否命题', '对照同一命题的四种形式，用反例说明哪两种形式同真同假。区分否命题与对整个命题的否定。')
teach('命题的四种形式', '设 x 是实数，原命题为“若 x = 2，则 x² = 4”。',
      '逆命题~交换条件与结论。|否命题~分别否定条件和结论。|逆否命题~交换条件与结论，再分别否定。', 'Converse · Inverse · Contrapositive',
      art=table('名称/形式/例子|原命题/若 p，则 q/若 x = 2，则 x² = 4|逆命题/若 q，则 p/若 x² = 4，则 x = 2'
                '|否命题/若 ¬p，则 ¬q/若 x ≠ 2，则 x² ≠ 4|逆否命题/若 ¬q，则 ¬p/若 x² ≠ 4，则 x ≠ 2'))
teach('原命题与逆否命题',
      '原命题~若 p，则 q。|逆否命题~若 ¬q，则 ¬p。'
      '|原命题的反例满足 p 成立、q 不成立。|逆否命题的反例满足 ¬q 成立、¬p 不成立。|两种说法都要求 p 为真、q 为假。',
      '原命题与逆否命题同真同假。|逆命题与否命题互为逆否命题，也同真同假。', 'Contraposition',
      '以“若 [[x = 2]]，则 [[x² = 4]]”为例。|否命题~若 x ≠ 2，则 x² ≠ 4。|命题的否定~存在实数 x，使 x = 2 且 x² ≠ 4。', kind='结论')
q('A17 课后巩固 1', '写出命题“若 [[x² < 1]]，则 [[−1 < x < 1]]”的逆否命题。|若 [[x @【≤】 −1]] @【或】 [[x @【≥】 1，]]|则 [[x² @【≥】 1]]。',
  '若 x ≤ −1 或 x ≥ 1，则 x² ≥ 1。', '原结论要求 x > −1 且 x < 1。|否定后，只要有一边不满足即可，两个端点也要包括在内。'
  '|x ≤ −1 或 x ≥ 1|原条件 x² < 1 的否定是 x² ≥ 1。|把原结论的否定写在“若”后，原条件的否定写在“则”后。')
q('A15 变式 3-1', '已知原命题“若 ab = 0，则 a、b 中至少有一个为零”。|写出它的逆命题、否命题、逆否命题。'
  '|逆命题　　若 @【式:a=0或b=0】，则 @【式:ab=0】。|否命题　　若 @【式:ab≠0】，则 @【式:a≠0且b≠0】。|逆否命题　若 @【式:a≠0且b≠0】，则 @【式:ab≠0】。',
  '逆命题~若 a = 0 或 b = 0，则 ab = 0。|否命题~若 ab ≠ 0，则 a ≠ 0 且 b ≠ 0。|逆否命题~若 a ≠ 0 且 b ≠ 0，则 ab ≠ 0。',
  '“至少有一个为零”写成 a = 0 或 b = 0。|否定时要同时排除两种可能，得到 a ≠ 0 且 b ≠ 0。'
  '|原条件 ab = 0 的否定是 ab ≠ 0。|只交换两端得到逆命题，只否定两端得到否命题。|再交换否命题的两端，就得到逆否命题。')
q('A15 例题 3', '（1）已知原命题“若 [[a + b + c = 3]]，则 [[a² + b² + c² ≥ 3]]”。|写出它的逆命题、否命题、逆否命题。'
  '|逆命题　　若 @【式:a²+b²+c²≥3】，则 @【式:a+b+c=3】。|否命题　　若 @【式:a+b+c≠3】，则 @【式:a²+b²+c²<3】。|逆否命题　若 @【式:a²+b²+c²<3】，则 @【式:a+b+c≠3】。'
  '|（2）已知原命题“若 a + b ≥ 2，则 a、b 中至少有一个不小于 1”。|判断原命题和逆命题的真假。|原命题　@【真】|逆命题　@【假】',
  '（1）|逆命题~若 a² + b² + c² ≥ 3，则 a + b + c = 3。|否命题~若 a + b + c ≠ 3，则 a² + b² + c² < 3。|逆否命题~若 a² + b² + c² < 3，则 a + b + c ≠ 3。'
  '|（2）|原命题~真。|逆命题~假。',
  '（1）交换条件和结论得到逆命题。|将“=”改为“≠”，将“≥”改为“<”，得到否命题。|交换否命题的两端得到逆否命题。'
  '|（2）“至少有一个不小于 1”的否定是“两数都小于 1”。|若 a < 1 且 b < 1，则 a + b < 2。|逆否命题为真，所以原命题为真。'
  '|逆命题是“若 a、b 中至少有一个不小于 1，则 a + b ≥ 2”。|取 a = 1，b = 0，满足 a ≥ 1，但 a + b = 1 < 2。|所以逆命题为假。')

lesson('06-language-practice', '练习', 'Practice',
       '集合运算、包含关系和充分必要条件。', '前五课，简单因式分解和绝对值。')
group('读出集合中的对象', '先列出满足条件的对象，再把交、并、差译成筛选要求。', (
    '先看收集什么，再看保留什么', '遇到定义、括号或分区时，先确定元素类型和全集。运算决定哪些对象留下。每个对象的去留只由它是否满足条件决定。',
    '第 1 题中，M − N 留下属于 M、又不属于 N 的数。去掉奇数后只有 2 和 4，再数它们的子集。',
    '第 1 题按定义筛选，第 2 题按区间端点筛选，第 3 题把全集分成四块，从已知三块补出剩余部分。',
    '集合的元素个数与子集个数不同。写补集时先看全集，分区时不要把公共部分遗漏。'))
q('A7 例题 6 第 2 题', '定义 A − B = {x ∣ x ∈ A 且 x ∉ B}。|若 M = {1, 2, 3, 4, 5}，|N = {x ∣ x = 2k − 1, k ∈ ℤ}，|则 M − N 的子集有 @4 个。', '4 个。', 'N 是所有奇数组成的集合。M − N = {2, 4}，子集为 ∅、{2}、{4}、{2, 4}。')
q('B2-3 易错纠偏 2', '已知全集 U = ℝ，|A = {x ∣ (x − 1)(x − 3) < 0}，|B = {x ∣ 2 < x < 4}。|A ∩ B = @【区间:(2,3)】|A ∪ B = @【区间:(1,4)】|Aᶜ ∪ B = @【区间:(-∞,1]∪(2,+∞)】', '(2, 3)，|(1, 4)，|(−∞, 1] ∪ (2, +∞)。', '乘积为负时两因子异号，故 A = (1, 3)。与 B 重叠在 (2, 3)，合起来覆盖 (1, 4)。A 在实数集中的补集为 (−∞, 1] ∪ [3, +∞)，再并入 (2, 4)，右边成为 (2, +∞)。',use='补充同一组条件的三种运算')
q('A5 变式 4 第 2 题', '已知全集 U = {不大于 30 的质数}，M, N 是 U 的两个子集，且|M ∩ Nᶜ = {3, 5}，|N ∩ Mᶜ = {7, 19}，|(M ∪ N)ᶜ = {2, 17}。|M = {@【集合:3,5,11,13,23,29】}|N = {@【集合:7,11,13,19,23,29】}', 'M = {3, 5, 11, 13, 23, 29}，|N = {7, 11, 13, 19, 23, 29}。', 'U = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29}。已知三块依次为仅 M、仅 N、两者都不属于。余下的 11、13、23、29 同时属于两者。分别加上各自独有的两个质数。',hard=True)
group('把运算结果读成一句话', '把非空、交后不变和并后不变分别读成存在与包含。', (
    '先把等式翻译成成员条件', '交集非空意味着能找到一个共同元素。A ∩ B = A 或 A ∪ B = B 都等价于 A ⊆ B，因为取交时 A 中一个也没丢，取并时 B 外一个也没添。',
    '第 4 题问能否碰到 1、2、3 中至少一个。先看最小的 1，若连 1 都达不到，更大的两个也不可能达到。',
    '第 4 题找一个共同元素，第 5 题要求每个元素都在另一集合内，第 6 题检查单元素集合是否带来新元素。',
    '“有一个”和“每一个”要求不同。遇到严格不等号时，把临界值代回原条件。'))
q('C3 基础题组练 12', '已知 A = {x ∣ x − a ≤ 0}，|B = {1, 2, 3}。|若 A ∩ B ≠ ∅，则 a 的取值范围为 @【范围:a≥1】。','a ≥ 1。','A 收下所有不大于 a 的实数。只要 a ≥ 1，1 就在两个集合中。若 a < 1，三个数都不在 A 中。',use='补充“至少存在一个”')
q('B5 考点二 考法全练 3', '设 A = {x ∣ 1 < x < 2}，|B = {x ∣ x < a}。|若 A ∩ B = A，则 a 的取值范围为 @【范围:a≥2】。','a ≥ 2。','交集保留全部 A，故 A ⊆ B。a = 2 时 A 中每个数都小于 a，增大 a 也成立。若 a ≤ 1，则 A 整段都在 B 外。若 1 < a < 2，取 x = a 就能找到 A 中不属于 B 的数。',use='补充“每个元素都在”')
q('B7 考点三 考法全练 3', '已知 A = {x ∣ x² ≥ 4}，|B = {m}。|若 A ∪ B = A，则 m 的取值范围为 @【范围:m≤-2或m≥2】。','m ≤ −2 或 m ≥ 2。','并入 {m} 后没有增加新元素，说明 m 已经属于 A。于是 m² ≥ 4，即 ∣m∣ ≥ 2。',use='补充从并集反读属于')
group('检验两个推理方向', '比较解集，再用一组具体数检验反向推理。', (
    '分别问“够不够”和“少了行不行”', '在同一范围内，p 充分要求每个满足 p 的对象也满足 q，|p 必要要求每个满足 q 的对象也满足 p。推翻一个方向只需一个反例。',
    '第 7 题先取 x < −1，平方必大于 1。再取 x = 2，它满足平方条件却不小于 −1，反向不成立。',
    '第 7 题用一个数推翻反向，第 8 题比较半直线和闭区间，第 9 题比较两个开区间，第 10 题用一对数验证反例。',
    '每次都确认题目问的是谁对谁。反例必须满足出发条件，同时违反目标条件。'))
q('A17 课后巩固 5', '“x < −1”是“x² − 1 > 0”的 @【充分不必要】 条件。','充分不必要。','x < −1 时 ∣x∣ > 1，所以平方大于 1。反过来，x = 2 也使平方大于 1，却不满足 x < −1。')
q('D2 易错纠偏 2', '设 x ∈ ℝ，则“2 − x ≥ 0”是“(x − 1)² ≤ 1”的 @【必要不充分】 条件。','必要不充分。','前者为 x ≤ 2，|后者为 −1 ≤ x − 1 ≤ 1，即 0 ≤ x ≤ 2。后者能推出前者，反向取 x = −1 不成立。',use='补充闭区间与半直线的比较')
q('D4 考点二 考法全练 1', '设 x ∈ ℝ，则“x² − 5x < 0”是“∣x − 1∣ < 1”的 @【必要不充分】 条件。','必要不充分。','x(x − 5) < 0 给出 0 < x < 5。∣x − 1∣ < 1 给出 0 < x < 2。后者能推出前者，而 x = 3 说明反向不成立。',use='补充两种写法的开区间')
q('A16 变式 4-1', '（1）“∣x∣ < 2”是“x² − x − 6 < 0”的 @【充分不必要】 条件。|（2）条件 p 为 x > 1，y > 1。条件 q 为 x + y > 2，xy > 1。则 p 是 q 的 @【充分不必要】 条件。',
  '（1）充分不必要。|（2）充分不必要。','（1）前者等价于 −2 < x < 2。后者由 (x + 2)(x − 3) < 0 得 −2 < x < 3。前者能推出后者，取 x = 2 推翻反向。|（2）两数都大于 1，和必大于 2，积必大于 1。反过来取 x = 1，y = 2，和为 3、积为 2，但 x 没有大于 1。')
