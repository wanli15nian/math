"""第 11 章 · 数学家是如何思考问题的。三个相互衔接的概念演示。"""
from types import SimpleNamespace

deck = SimpleNamespace(
    slug='03-how-mathematicians-think.html', title='数学家是如何思考问题的',
    description='从锐角到任意角，从实数到复数，再看黎曼曲面怎样记录转过的角度',
    styles=('inequalities.css', 'mathematical_thinking.css'),
    script=('inequalities.js', 'mathematical_thinking.js'),
    slides=[], questions=[], catalog_sections=[])
intro = '遇到旧定义的局限，数学家会先想清楚要保留哪些规律，再尝试扩展定义、检验边界。'


def page(title, en, body, note, kind='推导'):
    deck.slides.append(dict(id=len(deck.slides)+1, title=title, en=en, body=body,
                            note=note, kind=kind, group=len(deck.catalog_sections)))


def topic(name):
    if deck.catalog_sections:
        deck.slides.append(dict(id=len(deck.slides)+1, kind='休息', title='休息'))
    deck.catalog_sections.append(dict(name=name, start=len(deck.slides)+1))


def render(p):
    n = p['id']
    label = '第 11 章　/　数学技巧' if not p['group'] else (
        f'0{p["group"]}　/　{deck.catalog_sections[p["group"]-1]["name"]}')
    return f"""<section class="think" id="p{n}" hidden>
    <div class="tag">{label}　·　{p['kind']}</div>
    <h1>{p['title']} <span lang="en">{p['en']}</span></h1>{p['body']}</section>"""


def teacher(*_):
    notes = ''.join(f'<article id="n{p["id"]}"><small>第 {p["id"]} 页</small>'
                    f'<h3>{p["title"]}</h3><p>{p["note"]}</p>'
                    f'<div class="ref"><a href="{deck.slug}#p{p["id"]}">返回本页演示</a>'
                    f'<a href="#teacher">目录 ↑</a></div></article>'
                    for p in deck.slides if 'note' in p)
    nav = ''.join(f'<a href="#n{s["start"]}">{s["name"]}</a>' for s in deck.catalog_sections)
    return f"""<article id="teacher" hidden><a href="{deck.slug}">← 学生课件</a>
    <h1>{deck.title} · 教学提示</h1><nav>{nav}</nav>{notes}</article>"""


deck.render, deck.teacher = render, teacher
page(deck.title, '', f"""
<div class="duo front"><div><p class="lead">{intro}</p>
<nav aria-label="三个例子">
<a href="#p2"><b>01</b> 三角函数 <span>从锐角到任意角</span></a>
<a href="#p6"><b>02</b> 虚数 <i>i</i> <span>从一条数轴到一个平面</span></a>
<a href="#p10"><b>03</b> 幂函数与黎曼曲面 <span>把圈数记下来</span></a>
</nav></div>
<figure><svg id="hero" role="img" viewBox="0 0 440 410" aria-label="螺旋曲面上不同高度的点，投影在同一位置"></svg></figure></div>""",
'这是一种常见的数学思路。三个例子分别改变函数的定义域、数的运算对象、计算中保留的信息。按数学上的动机讲解，不把它当作发现史。', '专题')

topic('三角函数')
page('两个 60°，转出了锐角的范围', 'Unit circle', """
<div class="duo"><div>
<p>在直角三角形里，取斜边长为 1。</p>
<p>锐角的余弦等于邻边长，正弦等于对边长。</p>
<p class="gap">画一个半径为 1 的圆。从 (1, 0) 出发，先转 60°，再转 60°。留意哪个坐标变了号。</p>
<div class="box"><p>在单位圆上，用终点的坐标定义</p>
<p class="math"><b class="x">cos θ = x</b>　　 <b class="y">sin θ = y</b></p></div>
<p id="sign"></p></div>
<figure><svg id="circle" viewBox="0 0 420 320" role="img"></svg>
<div class="controls"><button data-angle="60">60°</button><button data-angle="120">120°</button>
<button data-angle="-60">−60°</button><button data-angle="420">420°</button></div>
<label class="slider">θ <input id="angle" type="range" min="-180" max="540" step="1" value="60"><output id="degrees" for="angle"></output></label>
<figcaption id="coords"></figcaption></figure></div>""",
'先在 60° 处看斜边为 1 的直角三角形。再切到 120°，强调长度始终非负，而横坐标可以为负。420° 与 60° 的终点相同，给第三个例子留一个线索。', '演示')

page('把角度相加，就等于接着转', 'Angle addition', """
<div class="duo"><div>
<p>先转 60°，终点在右上方。</p>
<p class="math">P = (1/2, √3/2)</p>
<p class="gap">再转 60°，终点与 P 关于纵轴对称。<br>横坐标变号，纵坐标不变。</p>
<p class="math">Q = (−1/2, √3/2)</p>
<div class="box"><p class="math">cos 120° = −1/2</p><p class="math">sin 120° = √3/2</p></div>
</div>
<figure><svg id="twice" viewBox="0 0 420 320" role="img" aria-label="单位圆上六十度和一百二十度两点关于纵轴对称"></svg>
<figcaption>两次各转 60°，与一次转 120° 到达同一点。</figcaption></figure></div>""",
'先从对称关系得到结果，不用尚未推广的和角公式。若已学公式，可交叉验证 cos(60° + 60°) = (1/2)² − (√3/2)² = −1/2。')
page('为什么定义域可以取遍实数？', 'Extension', """
<div class="trio">
<div><small>逆时针</small><p class="big">+60°</p><p>沿正方向转。</p></div>
<div><small>顺时针</small><p class="big">−60°</p><p>沿相反方向转。</p></div>
<div><small>多转一圈</small><p class="big">420°</p><p>与 60° 的终点重合。</p></div>
</div>
<p>任意正角 θ 都能分成 n 份。只要 n 足够大，每份 θ/n 都是锐角。</p>
<p>把这些小角依次转完，就能确定终点。负角反向转，零角停在 (1, 0)。</p>
<div class="box">每个实数角都有唯一的终点，所以正弦、余弦都能定义在 ℝ 上。<br>多转一整圈，两个坐标都不变。</div>""",
'这里用度数表示角。改用弧度时一圈为 2π。单位圆给出了扩展的存在性。要求保持旋转的复合规律，就能用锐角的重复旋转和逆旋转确定所有新值。正切仍须排除余弦为零的角。')

topic('虚数 i')
page('实数中没有平方等于 −1 的数', 'Imaginary unit', """
<div class="duo"><div>
<p>正数乘正数、负数乘负数，结果都为正。零的平方是零。</p>
<p class="math gap">对一切实数 x，x² ≥ 0。</p>
<p>所以方程 x² = −1 在实数中无解。</p>
<div class="box"><p>试着加入一个新数 <i>i</i>，要求 <i>i</i>² = −1，同时保留原来的加法、乘法和分配律。</p></div>
<p>要证明这样做可行，可以用已有的实数把它构造出来。</p></div>
<figure><svg id="square" viewBox="0 0 420 320" role="img" aria-label="实数上抛物线 y 等于 x 的平方始终在直线 y 等于负一的上方"></svg>
<figcaption>两条图线没有交点。</figcaption></figure></div>""",
'把“在实数中无解”说完整。写下 i² = −1 只提出了要求。下一页用实数对给出具体模型来验证。', '提出问题')

page('用两个实数构造一个复数', 'Complex numbers', """
<p>用 (a, b) 表示 a + b<i>i</i>。原来的实数 a 写成 (a, 0)，新数 <i>i</i> 写成 (0, 1)。</p>
<div class="pair">
<div><h3>保留分配律，乘法就得这样算</h3>
<p class="math">(a + b<i>i</i>)(c + d<i>i</i>)</p>
<p class="math">= ac + (ad + bc)<i>i</i> + bd<i>i</i>²</p>
<p class="math">= (ac − bd) + (ad + bc)<i>i</i></p></div>
<div><h3>把它用作实数对的乘法定义</h3>
<p class="math">(a, b) · (c, d)</p><p class="math">= (ac − bd, ad + bc)</p>
<p>加法只需把对应的坐标相加。</p></div></div>
<div class="box"><p>检验原来的数　 (a, 0) · (c, 0) = (ac, 0)</p>
<p>检验新加入的数　 (0, 1) · (0, 1) = (−1, 0)，正好就是 −1。</p></div>""",
'左边是假定所需性质后推导候选规则，右边才是独立的定义。用实数的运算律展开可以验证结合律和分配律。非零数 (a,b) 的乘法逆元是 (a,−b)/(a²+b²)。也可指出 (0,−1) 的平方同样是 (−1,0)。', '构造')

page('乘一次 i，逆时针转 90°', 'Quarter turn', """
<div class="duo"><div>
<p>由刚才的乘法定义，</p>
<p class="math">(a, b) · (0, 1) = (−b, a)。</p>
<p>这正是把平面上的点绕原点逆时针转 90° 的坐标变化。</p>
<p class="gap">从 1 出发，连续乘两次 <i>i</i>。</p>
<p class="big">1　→　<i>i</i>　→　−1</p>
<div class="box">两次转 90°，合起来转 180°。<br>代数上，同一个事实写成 <i>i</i>² = −1。</div></div>
<figure><svg id="quarter" viewBox="0 0 420 320" role="img"></svg>
<figcaption id="product" aria-live="polite"></figcaption>
<div class="controls"><button id="restart">回到 1</button><button id="multiply">再乘一次 i</button></div></figure></div>""",
'从 1 开始按四次。到 −1 时强调两次乘法的合成，到 1 时强调四次旋转回到原点右侧的起点。新数系保留了域运算，却不可能有和这些运算相容的全序，因为有序域中的平方都非负。', '演示')

topic('幂函数与黎曼曲面')
page('指数约分，定义域会变吗？', 'Rational powers', """
<p>考察幂函数 <i>f</i>(x) = x<sup>2/6</sup>。因为 2/6 与 1/3 是同一个数，约分本身不能改变定义域。</p>
<p>容易混淆的是下面三个式子。取 x = −8，逐个按实数根式计算。</p>
<div class="trio roots">
<div><small>先开六次方，再平方</small><p class="big"><math><msup><mrow><mo>(</mo><mroot><mi>x</mi><mn>6</mn></mroot><mo>)</mo></mrow><mn>2</mn></msup></math></p><p>x ≥ 0</p><strong>没有实数值</strong></div>
<div><small>先平方，再取非负六次根</small><p class="big"><math><mroot><msup><mi>x</mi><mn>2</mn></msup><mn>6</mn></mroot></math></p><p>x ∈ ℝ</p><strong><math><mroot><mn>64</mn><mn>6</mn></mroot><mo>=</mo><mn>2</mn></math></strong></div>
<div><small>直接取实立方根</small><p class="big"><math><mroot><mi>x</mi><mn>3</mn></mroot></math></p><p>x ∈ ℝ</p><strong><math><mroot><mrow><mo>−</mo><mn>8</mn></mrow><mn>3</mn></mroot><mo>=</mo><mo>−</mo><mn>2</mn></math></strong></div>
</div>
<div class="box">按最简分数的实根约定，x<sup>2/6</sup> = x<sup>1/3</sup> = <math><mroot><mi>x</mi><mn>3</mn></mroot></math>。<br>若原式是 <math><msup><mrow><mo>(</mo><mroot><mi>x</mi><mn>6</mn></mroot><mo>)</mo></mrow><mn>2</mn></msup></math>，化简成 <math><mroot><mi>x</mi><mn>3</mn></mroot></math> 时仍须保留 x ≥ 0。</div>""",
'先让学生说清原式究竟是有理数幂，还是明确写了先后次序的根式。最简分数约定对负底数只允许奇分母。若教材只在正底数上讨论幂运算法则，约分也不能擅自扩大教材所设的范围。', '辨析')

page('换成复数，能让开方总是撤销平方吗？', 'Counterexample', """
<p>要求每个数只选一个平方根，同时希望对所有 z 都有 (z²)<sup>1/2</sup> = z。</p>
<div class="pair">
<div><h3>从 1 出发</h3><p class="big">1² = 1</p><p>要回到起点，就得选 <b class="x">1</b>。</p></div>
<div><h3>从 −1 出发</h3><p class="big">(−1)² = 1</p><p>要回到起点，就得选 <b class="y">−1</b>。</p></div>
</div>
<p>两次开方拿到的输入都是 1。单看 1，无法判断平方前用的是哪个数。</p>
<div class="box">平方把两个不同的输入变成了同一个结果。即使允许复数，也没有单值函数能把这两次平方都倒回去。</div>""",
'同一个输入必须有唯一的函数值。这里排除了在整个复平面上为平方构造左逆的可能性。实数上的算术平方根满足 √(x²) = |x|。', '反例')

page('终点相同，角度除以二以后呢？', 'Argument', """
<div class="duo"><div>
<p>复数到原点的距离叫模长，从正实轴转过的角度叫辐角。</p>
<p>乘以 <i>i</i> 会转 90°。一般地，乘以单位圆上辐角为 θ 的数，就会转 θ。</p>
<p>所以平方时角度加倍，求平方根时角度减半。</p>
<div class="box"><p class="x">60° ÷ 2 = 30°</p><p class="y">420° ÷ 2 = 210°</p></div>
<p>少记一圈，开平方后就差了半圈。</p>
<details><summary>为什么乘以单位圆上的数会旋转？</summary>
<div class="work"><p>设 z 在单位圆上，辐角为 θ。乘以 z，把 1 变成 z，把 <i>i</i> 变成 <i>i</i>z。</p>
<p>由上节可知，<i>i</i>z 就是 z 再转 90°。所以两根单位轴向量都转了 θ，长度仍为 1。</p>
<p>由分配律，(a + b<i>i</i>)z = az + b(<i>i</i>z)。沿这两个新方向仍分别走 a 和 b，整个点也就转了 θ。</p></div></details></div>
<figure><svg id="halves" viewBox="0 0 420 320" role="img" aria-label="六十度和四百二十度终点相同。角度减半后三十度和二百一十度是对径点"></svg>
<figcaption>两个对径点平方后，都会到达同一个点。</figcaption></figure></div>""",
'复数的模长是到原点的距离。把 (cos θ, sin θ) 与自身相乘，得 (cos²θ − sin²θ, 2 sin θ cos θ)，由倍角公式即为 (cos 2θ, sin 2θ)。相差 360° 的角度除以 n 后相差 360°/n。')

page('在黎曼曲面上，转一圈就上升一层', 'Riemann surface', """
<div class="duo"><div>
<p>把许多张去掉原点的复平面沿正实轴剪开。每张的末边接到下一张的起边。</p>
<p>在这个<b>对数黎曼曲面</b>上，用 (r, θ) 记录到原点的距离和累计角度。角度不再对 360° 取余。</p>
<p class="gap">固定 r = 1，试着多转一圈。对照曲面上的点和下方的投影。</p>
<div class="box" id="liftReadout" aria-live="polite"></div>
</div>
<figure><svg id="helix" viewBox="0 0 440 410" role="img"></svg>
<div class="controls"><button id="down">−360°</button><button id="up">+360°</button></div>
<figcaption>高度表示累计角度。图中只画出有限的几层。</figcaption></figure></div>""",
'图是对数黎曼曲面局部的示意。曲面上下无限延伸，中心轴不在曲面上。图中用角度制便于阅读，数学上常用弧度。上一例的 (a,b) 是直角坐标，这里的 (r,θ) 是带累计角度的极坐标。各层之间连续相接。', '演示')

page('保留累计角度，再算一次', 'Powers on the surface', """
<p>把曲面上的点记为 Z = (r, θ)，其中 r &gt; 0。对实数 a，规定 Z<sup>a</sup> = (r<sup>a</sup>, aθ)。</p>
<p>选 Z = (8, 540°)，它在复平面上的投影是 −8。比较两种算法。</p>
<div class="pair">
<div><h3>先平方，再开六次方</h3>
<p class="math">Z² = (64, <b class="y">1080°</b>)</p>
<p class="math">(Z²)<sup>1/6</sup> = (2, 180°)</p></div>
<div><h3>直接把指数约成 1/3</h3>
<p class="math">Z<sup>1/3</sup> = (8<sup>1/3</sup>, 540° ÷ 3)</p>
<p class="math">　　 = (2, 180°)</p></div></div>
<div class="box">两条路线都投影到 −2。如果中途把 1080° 换成 0°，再除以 6 就只剩 0°，投影变成了 +2。</div>""",
'选 540° 是为了得到熟悉的实立方根。两条路径的起点必须是曲面上的同一个点。对任意实数 a,b，(Zᵃ)ᵇ = ((rᵃ)ᵇ,b(aθ)) = (rᵃᵇ,abθ)，因为 r 始终为正。中间不能先投影再任意选层。', '推导')

page('为什么刚才特意选了 540°？', 'Choosing a lift', """
<p>同一个 −8，对应曲面上许多不同的起点。每多记一整圈，开立方后就多转 120°。</p>
<div class="duo"><div>
<div class="controls pick"><button data-start="-180">−180°</button><button data-start="180">180°</button><button data-start="540">540°</button></div>
<div id="branch" class="box" aria-live="polite"></div>
<p>选 540° 时，角度除以 3 后正好是 180°，终点落在负实轴上。</p>
<p>给定曲面上的起点，结果唯一。只给复数 −8，就有三个不同的复立方根。</p></div>
<figure><svg id="cube" viewBox="0 0 420 320" role="img"></svg>
<figcaption>三个立方根的模长都是 2。</figcaption></figure></div>""",
'三个根分别是 1 − √3 i、1 + √3 i 和 −2。相差 1080° 的两个起始角除以 3 后恰好相差 360°，所以不会有第四个不同的投影。引入曲面没有给普通复平面上的幂指定唯一的分支。', '演示')

page('三个例子，同一种追问', 'What stays the same?', """
<div class="compare">
<div><strong>原来的限制</strong><strong>要保留的规律</strong><strong>怎样扩展</strong></div>
<div><b>三角函数</b><span>两个锐角的和可能超出锐角范围。</span><span>先后转两次，等于一次转过两角之和。</span><span>用单位圆的坐标定义任意角的正弦、余弦。</span></div>
<div><b>虚数 <i>i</i></b><span>实数的平方不可能为负。</span><span>实数的加法、乘法和分配律仍然成立。</span><span>用实数对构造复数，让乘以 <i>i</i> 表示转 90°。</span></div>
<div><b>幂函数</b><span>只看平方后的终点，无法恢复起点。</span><span>先平方再开平方，能回到原来的点。</span><span>对非零复数，在对数黎曼曲面上保留累计角度。</span></div>
</div>
<div class="box">觉得一条例外“不够美”，可以从这里开始追问。最后还要用构造说明什么做得到，用反例说明什么做不到。</div>""",
'三种限制性质不同。锐角函数的原定义有范围限制，实数域缺少某些方程的根，平方映射则丢失了信息。不要把它们都说成逻辑矛盾，也不要把“完备性”当成这些问题的统一术语。', '回顾')
deck.slides[-1]['group'] = 0
