"""Lesson 08. A1 notation, source-faithful exercises and offline demonstrations."""
from base64 import b64encode
from html import escape
from pathlib import Path


HERE = Path(__file__).parent
SLUG = '08-infinite-geometric-series'
TITLE = '无穷级数'
SUBTITLE = '从前 n 项和到无穷等比级数的和'
PEMBERTON = (
    'https://www.learnedguys.com/uploads/files/335/'
    'Cambridge%20International%20AS%20A%20Level%20Mathematics%20Pure%20Mathematics%201.pdf'
)
CAMBRIDGE = 'https://www.cambridgeinternational.org/Images/697427-2026-2027-syllabus.pdf#page=21'
OPENSTAX = 'https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series'
STUDENT = '../../reference/分类真题/深国交入学数学 A1真题 分类合集（2018-2026）学生版_第2版(1).docx'
TEACHER = '../../reference/分类真题/深国交A1数学历年真题合集_教师版（2018-2026） (1)(1).docx'
EXAM_2022 = '../../reference/真题/22年3月19日深国交A1入学数学真题.pdf'


def paragraphs(*lines):
    return ''.join(f'<p>{line}</p>' for line in lines)


def formula(content):
    return f'<p class="formula math-line">{content}</p>'


def frac(top, bottom):
    return f'<span class="fraction"><span>{top}</span><span>{bottom}</span></span>'


def lim(sub='n → ∞'):
    return f'<span class="limit"><span>lim</span><span>{sub}</span></span>'


def box(*lines):
    return f'<div class="callout">{paragraphs(*lines)}</div>'


def lesson(title, body, kind='讲解'):
    return dict(kind=kind, title=title, body=body)


def number_controls(maximum):
    return f'''<div class="series-controls">
      <button type="button" data-step="-1" aria-label="少取一项">−</button>
      <label>项数 <i>n</i> <input type="range" min="1" max="{maximum}" value="1" aria-label="前几项"></label>
      <button type="button" data-step="1" aria-label="多取一项">＋</button>
    </div>'''


def exam_figure():
    figures = []
    for n in (1, 2):
        image = (HERE / 'infinite_series_figures' / f'2022-q14-n{n}.jpg').read_bytes()
        data = b64encode(image).decode('ascii')
        figures.append(
            f'<figure><img src="data:image/jpeg;base64,{data}" alt="第 {n} 次嵌套的原卷三角形图">'
            f'<figcaption>n = {n}</figcaption></figure>'
        )
    return '<div class="exam-figures">' + ''.join(figures) + '</div>'


def book(page, item):
    return f'Pemberton（2018）· 第 {page} 页 · {item}', f'{PEMBERTON}#page={page+12}'


def question(prompt, keys, answer, solution, source, *, example=False, paper=False, choice=None, hard=False):
    assert prompt.count('___') == len(keys)
    return dict(kind='练习', text=prompt, keys=keys, answer_html=answer, solution_html=solution,
                source=source, level='难题' if hard else '简单题', purpose='无穷等比级数',
                series=dict(example=example, paper=paper, choice=choice))


A = 'a<sub>1</sub>'
AN = 'a<sub>n</sub>'
SN = 'S<sub>n</sub>'
SI = 'S<sub>∞</sub>'
QN = 'q<sup>n</sup>'
LIMIT = lim()
FIXED = frac(A, '1 − q')
REMAINDER = frac(f'{A}{QN}', '1 − q')

COVER = paragraphs(
    '上节课，我们把等比数列的前 n 项加起来。这一课，我们看 n 一直增大时，前 n 项和会不会靠近一个确定的数。',
    '先动手观察，再用有限求和推导。练习时请在纸上保留过程，能直接核对的结果可用回车或“检查本题”检查。',
) + '<p class="small">第 4 章 · 基础过关 · 14 题　｜　最后两题可选做</p>'


PAGES = [
    lesson('第 n 项与前 n 项和',
        paragraphs('上一课，我们用 n 表示项的位置。还是看每次乘同一个数的数列。',
                   f'等比数列 2，1，{frac(1,2)}，{frac(1,4)}，… 的公比是 {frac(1,2)}。')
        + '<div class="series-pair">'
        + box(f'<strong>第 n 项 {AN}</strong>只取一个数。', f'第 3 项 a<sub>3</sub> ＝ {frac(1,2)}。')
        + box(f'<strong>前 n 项和 {SN}</strong>把从第 1 项到第 n 项都加起来，也叫部分和（partial sum）。',
              f'S<sub>3</sub> ＝ 2 ＋ 1 ＋ {frac(1,2)} ＝ 3.5。')
        + '</div>'
        + paragraphs(f'等比数列的各项用加号连起来，一直加下去，就是<strong>无穷等比级数</strong>（infinite geometric series）。'
                     f'接下来追踪的是 {SN}。')),
    lesson('每多加一项，剩下的长度减半',
        paragraphs('还是从 2 开始，每次加入上一段一半的长度。把已经加过的长度涂在一条长 4 的纸带上。',
                   '把 n 从 1 调到 4，再试 8。对照每次新加的长度、已经加了多少、还差多少。')
        + f'''<section class="series-demo" data-series-demo="strip">
          {number_controls(12)}
          <div class="strip-endpoints" aria-hidden="true"><span>0</span><span>4</span></div>
          <div class="series-strip" aria-hidden="true"></div>
          <dl class="series-readout" aria-live="polite"></dl>
        </section>'''
        + paragraphs(f'第一段填了 2，剩下 2。以后每次都填掉剩余长度的一半。第 n 步还差 {frac(4,"2<sup>n</sup>")}。',
                     '例如第 8 步还差 1/64。再多取几项，这个差还会继续缩小。')),
    lesson('怎样读极限符号 lim',
        paragraphs('在纸带上，前 n 项和逐渐靠近 4。下面用式子把这整句话写出来。')
        + box(f'<span class="limit-statement">{LIMIT} {SN} ＝ 4</span>',
              '<strong>读作</strong>「当 n 趋向无穷大时，前 n 项和的极限等于 4。」')
        + '<dl class="limit-parts">'
        + '<dt>lim</dt><dd>取极限（limit），看一个量最终靠近哪个数。</dd>'
        + '<dt>n → ∞</dt><dd>写在 lim 下方，说明让项数 n 一直增大。∞ 表示可以一直增大，不能把它当成数代进去。</dd>'
        + f'<dt>{SN}</dt><dd>写在 lim 右边，是要观察的量。这里观察前 n 项和。</dd>'
        + '<dt>＝ 4</dt><dd>说明这些和最终靠近的数是 4。</dd></dl>'),
    lesson('从某一项起，后面的和都足够近',
        paragraphs('看纸带上的差 4 − S<sub>n</sub>。如果希望差小于 0.1，第 6 步已经够了，此后每一步都够。',
                   '如果希望差小于 0.01，第 9 步已经够了。要求更严格时，可以再把 n 取得更大。')
        + box(f'写 {LIMIT} {SN} ＝ L，表示无论要求多接近 L，只要项数足够大，'
              '从那时起<strong>所有</strong>后续的部分和都保持在这个距离以内。')
        + paragraphs(f'每一次纸带都还留一点空白，{SN} 可以始终小于 4。只要差能一直缩小到所需程度，极限就是 4。',
                     f'若部分和有这样的定值 L，就说级数<strong>收敛</strong>（converges），无穷和记作 {SI}＝L。')),
    lesson('也可以从两边靠近',
        paragraphs('纸带每次都加正数。把首项固定为 2，把公比从 1/2 换成 −1/2，再看部分和。',
                   '滑到 n＝6。圆点代表部分和，粗圈是当前值，虚线标出目标值。比较负公比时奇数步和偶数步的位置。')
        + f'''<section class="series-demo" data-series-demo="plot">
          <label class="ratio-control">公比 <i>q</i>
            <select aria-label="选择公比">
              <option value="0.5">1/2</option><option value="-0.5">−1/2</option>
              <option value="1">1</option><option value="-1">−1</option>
              <option value="2">2</option><option value="-2">−2</option>
            </select>
          </label>
          {number_controls(10)}
          <svg class="series-plot" viewBox="0 0 520 160" role="img" aria-label="部分和随项数变化的图"></svg>
          <dl class="series-readout" aria-live="polite"></dl>
        </section>'''
        + paragraphs('公比是 −1/2 时，部分和先是 2、1、1.5、1.25，轮流在 4/3 两侧，距离仍越来越小。'
                     '再切到 −1，对照两组点是否会靠向同一处。')),
    lesson('只加有限项，再错位相减',
        paragraphs(f'纸带只说明了一种情形。想知道一般等比级数的和，先把前 n 项和 {SN} 写出来。',
                   f'沿用上节课的记号。首项 {A} ≠ 0，公比 q ≠ 0。先看 q ≠ 1 的情形。')
        + f'<div class="pair series-align">'
        f'<span>{SN} ＝</span><span>{A}＋</span><span class="matching">{A}q＋⋯＋{A}q<sup>n−1</sup></span><span></span>'
        f'<span>q{SN} ＝</span><span></span><span class="matching">{A}q＋⋯＋{A}q<sup>n−1</sup></span><span>＋{A}{QN}</span>'
        '</div>'
        + paragraphs(f'第二行是第一行的每一项乘 q。相减后，中间的项抵消，只留下第一行的 {A} 和第二行末尾的 {A}{QN}。')
        + formula(f'(1 − q){SN} ＝ {A} − {A}{QN}')
        + formula(f'{SN} ＝ {frac(f"{A}(1 − {QN})", "1 − q")}　（q ≠ 1）')),
    lesson('拆开有限和，看哪一部分在变',
        paragraphs(f'把刚求出的 {SN} 拆为两部分。一部分是固定的，另一部分会随 n 变。')
        + '<div class="series-split formula">'
        + f'<span>{SN} ＝</span><div>{FIXED}<small>固定的数</small></div>'
        + f'<span>−</span><div>{REMAINDER}<small>随 n 变化</small></div></div>'
        + paragraphs('当 0 ＜ |q| ＜ 1，|q<sup>n</sup>| 每一步都再乘 |q|。'
                     '像反复对半折一样，一直缩下去就能缩得任意小。',
                     'q 为负时，误差的正负交替，离 0 的距离照样缩小。')
        + box(f'所以对首项 {A} ≠ 0 的等比数列，若 |q| ＜ 1，则',
              f'<span class="limit-statement">{SI} ＝ {LIMIT} {SN} ＝ {FIXED}</span>')
        + '<details class="series-note"><summary>为什么总能缩得足够小？</summary>'
        + paragraphs('设 u ＝ 1/|q| ＝ 1＋t，其中 t ＞ 0。每乘一次 1＋t，结果至少增加 t，因为被乘的数已经不小于 1。',
                     f'乘 n 次就有 u<sup>n</sup> ≥ 1＋nt，所以 |q|<sup>n</sup> ＝ 1/u<sup>n</sup> ≤ {frac(1,"1＋nt")}。'
                     '最后这个分数的分母可以任意大，因此原来的误差也能任意小。')
        + '</details>'),
    question(paragraphs('一个等比数列的前四项是 5，4，3.2 和 2.56。',
                        '（a）写出公比。 ___', '（b）求无穷和。 ___'),
        ['4/5', '25'], paragraphs('（a）4/5', '（b）25'),
        paragraphs('（a）首项是 5。由第 2 项除以第 1 项，得 q ＝ 4/5。',
                   f'（b）|4/5| ＜ 1，可以求无穷和。{SI} ＝ {frac(5,"1 − 4/5")} ＝ 25。'),
        book(177, 'Worked Example 6.21'), example=True),
    question(paragraphs('求下列等比级数的无穷和。')
        + formula(f'2 ＋ {frac(2,3)} ＋ {frac(2,9)} ＋ {frac(2,27)} ＋ ⋯ ＝ ___'),
        ['3'], '3',
        paragraphs('首项为 2，后一项除以前一项得 q ＝ 1/3。因为 |q| ＜ 1，可以求无穷和。')
        + formula(f'{SI} ＝ {frac(2,"1 − 1/3")} ＝ 3。'),
        book(178, 'Exercise 6E 1(a)')),
    question(paragraphs('求下列等比级数的无穷和。') + formula('40 − 20 ＋ 10 − 5 ＋ ⋯ ＝ ___'),
        ['80/3'], frac(80,3),
        paragraphs('相加的各项依次是 40、−20、10、−5，首项为 40，公比 q ＝ −20/40 ＝ −1/2。',
                   f'|−1/2| ＜ 1，{SI} ＝ {frac(40,"1 − (−1/2)")} ＝ {frac(80,3)}。'),
        book(178, 'Exercise 6E 1(c)')),
    question(paragraphs('求下列等比级数的无穷和。') + formula('−64 ＋ 48 − 36 ＋ 27 − ⋯ ＝ ___'),
        ['-256/7'], f'−{frac(256,7)}',
        paragraphs(f'首项为 −64，公比为 48÷(−64) ＝ −3/4。|−3/4| ＜ 1。')
        + formula(f'{SI} ＝ {frac("−64","1 − (−3/4)")} ＝ −{frac(256,7)}。'),
        book(178, 'Exercise 6E 1(d)')),
    lesson('哪些公比没有无穷和',
        paragraphs('刚才用 |q| ＜ 1 让误差缩小。把公比换成边界上的数，或换成绝对值更大的数，看前 n 项和会怎样。')
        + '<dl class="limit-parts">'
        + f'<dt>q ＝ 1</dt><dd>每次都加 {A}。{SN} ＝ n{A}，越走越远，因为 {A} ≠ 0。</dd>'
        + f'<dt>q ＝ −1</dt><dd>{SN} 在 {A} 和 0 之间往返，两者不同。</dd>'
        + f'<dt>|q| ＞ 1</dt><dd>{QN} 的绝对值越来越大。有限和中随 n 变化的那部分也越来越大，'
        + '所以部分和无法保持在某个定值附近。</dd></dl>'
        + box(f'在本课的等比数列里（{A} ≠ 0，q ≠ 0），级数收敛的条件是 <strong>|q| ＜ 1</strong>。'
              '其余情形叫作<strong>发散</strong>（diverges）。')
        + paragraphs('按 A1 教材的定义，公比是相邻项的商，q 不能为 0。若只看数的相加，a₁＋0＋0＋⋯ 的部分和恒为 a₁。全为 0 时，部分和恒为 0。')),
    question(paragraphs('判断下列无穷等比级数是否收敛。可以用电子表格辅助计算。如果收敛，写出它的无穷和。',
                        '首项是 3/5，公比是 −2。'),
        [], '发散',
        paragraphs('公比 −2 的绝对值是 2，大于 1。各项正负交替，且绝对值每次加倍，部分和不会靠近同一个数。'),
        book(176, 'Explore 6.5 1(a)'),
        choice=dict(answer='发散', reason='|−2| ＝ 2 ＞ 1。随 n 变化的那一部分越变越大，因此部分和没有固定的极限。')),
    question(paragraphs('判断下列无穷等比级数是否收敛。可以用电子表格辅助计算。如果收敛，写出它的无穷和。',
                        '首项是 3，公比是 −1/5。'),
        [], f'收敛，{SI} ＝ 5/2',
        paragraphs(f'|−1/5| ＝ 1/5 ＜ 1，部分和收敛。{SI} ＝ {frac(3,"1 − (−1/5)")} ＝ {frac(5,2)}。'),
        book(176, 'Explore 6.5 1(b)'),
        choice=dict(answer='收敛', sum='5/2', reason='|−1/5| ＝ 1/5 ＜ 1。随着 n 增大，部分和中随 n 变化的那一项趋向 0，因此收敛。')),
    question(paragraphs('（真题：2018 Q1）', '当 n 趋近于无穷大时，')
        + formula(f'1 ＋ {frac(1,2)} ＋ {frac(1,"2²")} ＋ ⋯ ＋ {frac(1,"2<sup>n</sup>")} ＝ ___'),
        ['2'], '2',
        paragraphs('从指数 0 加到 n，一共是 n＋1 项。首项为 1，公比 q ＝ 1/2。',
                   '先算这 n＋1 项的和，把会随 n 变化的一部分单独写出来。')
        + formula(f'S<sub>n+1</sub> ＝ 2 − {frac(1,"2<sup>n</sup>")}')
        + paragraphs(f'因为 {frac(1,"2<sup>n</sup>")} → 0，{LIMIT} S<sub>n+1</sub> ＝ 2。'),
        ('分类合集学生版 · 数列·等比数列；教师版 · 2018 Q1', STUDENT), example=True),
    dict(kind='空白页', title=''),
    question(paragraphs('一个等比数列的首项是 8，第二项是 6。', '求无穷和。 ___'),
        ['32'], '32',
        paragraphs(f'q ＝ 6/8 ＝ 3/4。因为 |q| ＜ 1，{SI} ＝ {frac(8,"1 − 3/4")} ＝ 32。'),
        book(178, 'Exercise 6E 3')),
    question(paragraphs('一个等比数列的首项是 150，无穷和是 200。',
                        '求公比 ___ 和前四项的和 ___。'),
        ['1/4', '6375/32'], paragraphs('公比 1/4', '前四项和 199.21875'),
        paragraphs(f'有无穷和，先写 200 ＝ {frac(150,"1 − q")}。由 1 − q ＝ 150/200 ＝ 3/4，得 q ＝ 1/4。',
                   '前四项和是有限和，保留四项对应的幂。')
        + formula(f'S<sub>4</sub> ＝ 200[1 − (1/4)<sup>4</sup>] ＝ 199.21875。'),
        book(178, 'Exercise 6E 6')),
    question(paragraphs('一个等比数列的公比为 −2/3，前 3 项和为 63。',
                        '（a）求首项。 ___', '（b）求无穷和。 ___'),
        ['81', '243/5'], paragraphs('（a）81', '（b）243/5'),
        paragraphs('（a）先把前三项用首项表示。后一项是前一项的 −2/3 倍。')
        + formula(f'{A} ＋ (−2/3){A} ＋ (4/9){A} ＝ 63')
        + formula(f'(7/9){A} ＝ 63，所以 {A} ＝ 81。')
        + paragraphs(f'（b）|−2/3| ＜ 1，因此 {SI} ＝ {frac(81,"1 − (−2/3)")} ＝ {frac(243,5)}。'),
        book(177, 'Worked Example 6.22（解析续第 178 页）'), example=True),
    dict(kind='空白页', title=''),
    lesson('循环小数里，每组数字向右移',
        paragraphs('熟悉的循环小数也能写成无穷级数。先按位值拆开 0.333…，每个 3 各占一个小数位。')
        + formula(f'0.333… ＝ {frac(3,10)} ＋ {frac(3,100)} ＋ {frac(3,1000)} ＋ ⋯')
        + paragraphs('每次向右移一位，数值变成原来的 1/10。这样就看到了首项 3/10 和公比 1/10。')
        + formula(f'0.333… ＝ {frac("3/10","1 − 1/10")} ＝ {frac(1,3)}。')
        + paragraphs('后面的练习改成每两位重复一次，先在纸上按位值把前几组分别写出来。')),
    question(paragraphs('（a）把循环小数 0.5̇7̇ 写成一个等比数列各项的和。',
                        '（b）利用（a）的结果，证明 0.5̇7̇ 可以写成 19/33。'),
        [], paragraphs('（a）57/100 ＋ 57/10 000 ＋ 57/1 000 000 ＋ ⋯', '（b）19/33'),
        paragraphs('（a）0.5̇7̇＝0.575757…。“57”每重复一次就往右移两位。')
        + formula(f'0.575757… ＝ {frac(57,100)} ＋ {frac(57,"10 000")} ＋ {frac(57,"1 000 000")} ＋ ⋯')
        + paragraphs('（b）公比是 1/100，绝对值小于 1。')
        + formula(f'{SI} ＝ {frac("57/100","1 − 1/100")} ＝ {frac(57,99)} ＝ {frac(19,33)}。'),
        book(178, 'Exercise 6E 5'), example=True, paper=True),
    question(paragraphs('把循环小数 0.315151515… 写成一个分数。 ___'),
        ['52/165'], frac(52,165),
        paragraphs('开头的 3 只出现一次，把 3/10 单独留出。第一组重复的 15 占小数点后第 2、3 位。')
        + formula(f'0.315151515… ＝ {frac(3,10)} ＋ ({frac(15,1000)} ＋ {frac(15,"100 000")} ＋ ⋯)')
        + paragraphs(f'括号中 q ＝ 1/100，符合 |q| ＜ 1。总值为 {frac(3,10)} ＋ {frac("15/1000","1 − 1/100")} ＝ {frac(52,165)}。'),
        book(178, 'Exercise 6E 8')),
    dict(kind='空白页', title=''),
    lesson('每项趋向 0，部分和还要另看',
        paragraphs(f'等比级数里，|q| ＜ 1 时，单独的 {AN} 会趋向 0，部分和 {SN} 也会有极限。',
                   '换成另一列数 1，1/2，1/3，1/4，…，每一项也越来越小。现在看它们加起来怎样。')
        + formula(f'1 ＋ {frac(1,2)} ＋ ({frac(1,3)}＋{frac(1,4)})'
                  f' ＋ ({frac(1,5)}＋⋯＋{frac(1,8)}) ＋ ⋯')
        + paragraphs('第一个括号有两项，每项至少 1/4，所以和至少是 1/2。',
                     '第二个括号有四项，每项至少 1/8，所以和也至少是 1/2。',
                     '照这个办法，每组项数加倍，仍然至少能再加上 1/2。组数可以一直增加，部分和就会一直长大。')
        + box(f'如果部分和收敛，相邻两次的和都靠近同一个数，差 {AN} ＝ {SN} − S<sub>n−1</sub> 会趋向 0。',
              f'看到 {AN} → 0，还要另看 {SN} 有没有极限。')),
    lesson('有限和找极限，也能用于其他级数',
        paragraphs('前面先求有限和，再看会变的一部分能否消失。现在把同样的做法试在一列分数上。')
        + formula(f'{SN} ＝ {frac(1,"1×2")} ＋ {frac(1,"2×3")} ＋ ⋯ ＋ {frac(1,"n(n＋1)")}')
        + paragraphs(f'每一项可写成相邻两个倒数的差，例如 {frac(1,"2×3")} ＝ {frac(1,2)} − {frac(1,3)}。'
                     '把 n 项全这样写，中间的倒数正好一加一减。')
        + formula(f'{SN} ＝ (1 − {frac(1,2)}) ＋ ({frac(1,2)} − {frac(1,3)}) ＋ ⋯ ＋ ({frac(1,"n")} − {frac(1,"n＋1")})')
        + formula(f'{SN} ＝ 1 − {frac(1,"n＋1")}')
        + paragraphs(f'固定的一部分是 1。随 n 增大，分母 n＋1 越来越大，后一部分趋向 0。于是 {LIMIT} {SN} ＝ 1。')
        + box(f'遇到新的无穷和，先只加有限项。求出 {SN} 后，把固定部分和随 n 变化的部分拆开看。'
              '说明后者会不会趋向 0，再写极限。')
        + f'<p class="small">例子出处 <a href="{OPENSTAX}" target="_blank" rel="noopener">OpenStax §5.2</a></p>'),
    lesson('相似图形的面积怎样变',
        paragraphs('在线段纸带上，我们加的是长度。到了图形里，要先看需要加的是哪种量。',
                   '两块相似图形如果每条边都缩成 1/2，底和高就都缩成 1/2。')
        + '''<div class="scale-pair">
          <div><span class="scale-square"></span><span>边长 2，面积 4</span></div>
          <div><span class="scale-square half"></span><span>边长 1，面积 1</span></div>
        </div>'''
        + box('面积缩成 (1/2)²＝1/4。相似三角形的面积也按边长比的平方变化。')
        + paragraphs('如果图中有几块分开的阴影，先辨认每次增加的是哪些块，再考虑把各次增加的面积加起来。')),
    question(paragraphs('（真题：2022年3月 Q14）') + exam_figure()
        + formula(f'{lim("n → ∞<sup>+</sup>")} {frac("S<sub>阴影</sub>","S<sub>全部</sub>")} ＝ ___。'),
        ['1/5'], frac(1,5),
        paragraphs('先把最外面倒三角形的面积当成 1。观察 n＝1，连外部三角形三边的中点，得到里面第一个正三角形，边长是外部的 1/2。',
                   '这个正三角形再被中位线分成四个小三角形，三个角上的小三角形涂了阴影。每一块阴影的边长是外部的 1/4，面积是 1/16。三块共占 3/16。',
                   '观察 n＝2，新增的三块都画在第一轮留下的中央倒三角形中。这个倒三角形的边长是最外面三角形的 1/4。',
                   '以后每轮都在这个更小的倒三角形重复同样画法。因此，相邻两轮新增阴影的面积比为 (1/4)²＝1/16。')
        + formula(f'总占比 ＝ {frac("3/16","1 − 1/16")} ＝ {frac(1,5)}。')
        + paragraphs('原卷写 n→∞ 的上标“＋”。这里 n 是绘制轮数，按 n＝1，2，3，… 逐次增大来读。'),
        ('2022 年 3 月 19 日真题 PDF 第 6 页（卷面第 5 页）', EXAM_2022 + '#page=6'), hard=True),
    question(paragraphs('（真题：2019 Q10）',
                        '已知 C<sub>n</sub> ＝ Pa<sup>n</sup> ＋ qb<sup>n</sup>（n ∈ N，q ＞ 0），',
                        'C<sub>0</sub> ＝ 0，C<sub>1</sub> ＝ 1，C<sub>2</sub> ＝ 1，C<sub>3</sub> ＝ 2，')
        + formula(f'求 {LIMIT} <span class="series-sigma" role="math" aria-label="从 n 等于零到无穷求和">'
                  f'<span>∞</span><span>∑</span><span>n = 0</span></span>'
                  f' {frac("C<sub>n</sub>","2<sup>n＋1</sup>")} ＝ ___。'),
        ['1'], '1',
        paragraphs('汇编同时写了外层极限和上限为 ∞ 的求和符号。先取从第 0 项到第 m 项的有限和，再令 m 趋向无穷。',
                   '先把 C₀＝0、C₁＝1 用上。P＋q＝0，所以 C<sub>n</sub>＝P(a<sup>n</sup>−b<sup>n</sup>)，且 P(a−b)＝1。'
                   '这里 q 是题目里的系数。',
                   'C₂＝P(a−b)(a＋b)＝1，得到 a＋b＝1。',
                   'C₃＝P(a−b)(a²＋ab＋b²)＝2。因此 (a＋b)²−ab＝2，得到 ab＝−1。',
                   '所以 a 和 b 是 t²−t−1＝0 的两根，即 (1±√5)/2。由 √5＜3，两根的绝对值都小于 2。',
                   '把第 n 项除以 2<sup>n＋1</sup>，就分成两列可分别求和的项。')
        + formula(f'{frac("C<sub>n</sub>","2<sup>n＋1</sup>")} ＝ '
                  f'{frac("P",2)}(a/2)<sup>n</sup> − {frac("P",2)}(b/2)<sup>n</sup>')
        + paragraphs('两列公比分别为 a/2 和 b/2，绝对值均小于 1。对有限和拆开，再让两列误差各自趋向 0。')
        + formula(f'原和 ＝ {frac("P",2)}'
                  f'({frac(1,"1 − a/2")} − {frac(1,"1 − b/2")})')
        + formula(f'＝ {frac("P(a − b)","4 − 2(a＋b) ＋ ab")} ＝ {frac(1,"4 − 2 − 1")} ＝ 1。'),
        ('分类合集学生版 · 数列·循环数列、平方数列、裂项相消；教师版 · 2019 Q10', STUDENT),
        hard=True),
]


LESSON = dict(
    slug=SLUG, title=TITLE, sub=SUBTITLE, ids='4.3、4.4',
    cover=COVER, pages=PAGES,
)


def source_index():
    items = []
    for page, q in enumerate(PAGES, 2):
        if q['kind'] == '练习':
            label, href = q['source']
            items.append(f'<li><a href="{SLUG}.html#page={page}">第 {len(items)+1:02d} 题</a> · '
                         f'<a href="{escape(href, quote=True)}">{escape(label)}</a></li>')
    return (
        f'<details id="sources-08"><summary>08 {TITLE} · 4.3、4.4 补充 · {len(items)} 题</summary>'
        f'<p>A1 记号据 <a href="../../reference/A1教材/textbook3.pdf#page=54">A1 教材第三册第 7 讲第 61 页</a>。'
        f'讲解范围参照 <a href="{PEMBERTON}#page=187">Pemberton（2018）§6.5，第 175–179 页</a>、'
        f'<a href="{CAMBRIDGE}">Cambridge 9709 考纲 §1.6</a>。'
        f'非等比示例与调和级数反例见 <a href="{OPENSTAX}">OpenStax §5.2</a>。</p>'
        f'<p>2018 与 2019 年题干双对照分类学生版及<a href="{TEACHER}">教师版</a>。'
        f'2022 年 3 月 Q14 的两幅图直接内嵌<a href="{EXAM_2022}#page=6">原卷图</a>，'
        f'答案对照<a href="{EXAM_2022}#page=8">原卷答案页</a>。</p>'
        f'<ul>{"".join(items)}</ul></details>'
    )
