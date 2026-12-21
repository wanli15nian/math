"""第三册第 6 讲设计稿。按书内页码、题型、原题号编辑。独立小题各占一页。"""
import re

from sequences_data import blank_page

PAGES, METHODS = [], []
EXAMPLES = '典例精讲　掌握要点·学以致用'
HOMEWORK = '课后巩固　勤看笔记·独立完成'


def group(title, statement, explanation):
    if PAGES:
        PAGES.append(blank_page())
    METHODS.append(dict(purpose=title, name=title, statement=statement, explanation=explanation))


def typeset(text):
    """Stack the book's simple fractions, leaving HTML and the plain answer key intact."""
    def fraction(match):
        top, bottom = (s.strip('()') for s in match.groups())
        return (f'<span class="fraction" aria-label="{top} 除以 {bottom}">'
                f'<span>{top}</span><span>{bottom}</span></span>')
    term = r'(\([a-zA-Z₀-₉ₙ0-9＋−]+\)|[a-zA-Z₀-₉ₙ0-9]+)'
    return re.sub(term + '/' + term, fraction, text.replace('N*', 'N<sup>*</sup>'))


def fill_key(value):
    """Accept both orders for a pair of indices, without revealing how many are needed."""
    if match := re.fullmatch(r'(\d+) 或 (\d+)', value):
        a, b = match.groups()
        accepted = [x + sep + y for x, y in ((a, b), (b, a)) for sep in (',', '、', '或', '和', '与')]
        accepted.extend('{' + s + '}' for s in accepted.copy())
        return dict(type='text', value=value, accept=accepted)
    if value == '最小值':
        return dict(type='text', value=value, accept=['最小值', '最小'])


def question(page, label, stars, text, answer, reason, options=()):
    title = METHODS[-1]['purpose']
    text = typeset(text)
    # Retain original options in the editable source for comparison only.
    note = '（单选转填空）' if options else ''
    label = label + '　' + '★' * stars
    PAGES.append(dict(kind='练习', purpose=title, level=label, text=text,
                      keys=answer if isinstance(answer, list) else [answer], reason=reason,
                      book_page=page,
                      source=f'主3:{page}:第 6 讲 第 {page} 页 {label.split("　")[0]}{note}'))


group('题型一　通项公式及前 n 项和的运算',
      '已知两项时，先用项值的差除以相隔的步数求公差。遇到前 n 项和，代入 Sₙ＝na₁＋n(n−1)d/2。',
      '<p>从第 5 项走到第 12 项要加 7 次公差。例题 1（1）中，d＝(31−10)/7＝3。已知一项和公差，就能向前、向后推到任一项。</p>'
      '<p>（2）把和与项都写成首项、公差的式子。（3）把两列对应项相加，观察新公差。变式 1 用两个前项和的差表示一段和。注意从 m 到 m＋k 有 k＋1 项。</p>')

question(54, '例题 1（1）', 1, '在等差数列 {aₙ} 中，已知 a₅＝10，a₁₂＝31，则 S₂₀＝___。', '530',
         'd＝(31−10)/(12−5)＝3，a₁＝10−4×3＝−2，a₂₀＝31＋8×3＝55，所以 S₂₀＝10(−2＋55)＝530。')
question(54, '例题 1（2）', 1, '设 Sₙ 为等差数列 {aₙ} 的前 n 项和，S₈＝4a₃，a₇＝−2，则 a₉＝___。', '-6',
         '8a₁＋28d＝4(a₁＋2d)，得 a₁＝−5d。于是 a₇＝d＝−2，a₉＝a₇＋2d＝−6。',
         ('−6', '−4', '−2', '2'))
question(54, '例题 1（3）', 1, '设数列 {aₙ}，{bₙ} 都是等差数列，且 a₁＝25，b₁＝75，a₂＋b₂＝100，则 a₃₇＋b₃₇＝___。', '100',
         '两列对应项之和仍成等差数列，公差等于原来两个公差的和。前两项都是 100，故公差为 0，第 37 项也是 100。',
         ('0', '37', '100', '−37'))
question(54, '变式 1', 2, '已知等差数列 {aₙ} 的公差 d＞0。设 {aₙ} 的前 n 项和为 Sₙ，a₁＝1，S₂·S₃＝36。'
         '<p>（1）d＝___，Sₙ＝___。</p><p>（2）若 m，k ∈ N*，且</p>'
         '<div class="equation">aₘ＋a<sub>m＋1</sub>＋a<sub>m＋2</sub>＋…＋a<sub>m＋k</sub>＝65，</div>'
         '<p>则 m＝___，k＝___。</p>', ['2', 'n²', '5', '4'],
         '（1）(2＋d)(3＋3d)＝36，即 (d−2)(d＋5)＝0。取正根 d＝2，故 Sₙ＝n＋n(n−1)＝n²。<br>'
         '（2）令 S₀＝0。S<sub>m＋k</sub>−S<sub>m−1</sub>＝(k＋1)(2m＋k−1)＝65。后一个因数不小于前一个，且 k＋1≥2，故只能取 5 和 13。解得 k＝4，m＝5。')

group('题型二　等差数列的性质',
      '等差数列中，两项的下标和相同，项和就相同。连续奇数项的平均数等于正中间那一项。相邻等长段的和也成等差数列。',
      '<p>一项向后移一步，另一项向前移一步，加上和减去的公差抵消。例题 2（1）中，7＋9＝4＋12，所以 a₄＋a₁₂＝16。</p>'
      '<p>例题 2（2）（3）和变式 2（1）找中项。（4）及变式 2（4）把相同长度的段看作一项，每项后移 h 步，整段和增加 h²d。（5）及变式 2（2）将首尾两段反向配对。变式 2（3）反推下标前要考虑 d＝0。</p>'
      '<p>例题 3（1）（2）和变式 3（1）用 S₂ₖ₋₁＝(2k−1)aₖ 换算项比与和比。例题 3（3）与变式 3（2）分别比较奇偶位的差和平均数。变式 3（3）把 Sₙ/n 看成 n 的一次式。</p>')

question(55, '例题 2（1）', 2, '已知等差数列 {aₙ} 中，a₇＋a₉＝16，a₄＝1，则 a₁₂＝___。', '15',
         '4＋12＝7＋9，故 a₄＋a₁₂＝a₇＋a₉＝16，a₁₂＝16−1＝15。')
question(55, '例题 2（2）', 2, '已知等差数列 {aₙ} 中，a₃＋a₄＋a₅＋a₆＋a₇＝450，则 S₉＝___。', '810',
         '这五项与前九项的中间项都是 a₅，所以 a₅＝450/5＝90，S₉＝9a₅＝810。')
question(55, '例题 2（3）', 2, '已知等差数列 {aₙ}，且 a₂＋a₆＋a₁₀＋a₁₄＝56，则 a₈＝___。', '14',
         'a₂＋a₁₄＝a₆＋a₁₀＝2a₈，所以 4a₈＝56，a₈＝14。')
question(55, '例题 2（4）', 2, '已知等差数列 {aₙ} 的前 n 项和为 Sₙ，且 S₅＝10、S₂₀＝100，则 S₂₅＝___。', '150',
         '每五项分一段，段和的首项为 10，设段和的公差为 D。前四段合计 40＋6D＝100，得 D＝10。第五段和为 10＋4D＝50，故 S₂₅＝100＋50＝150。')
question(55, '例题 2（5）', 2, '若一个等差数列前 5 项的和为 25，最后 5 项的和为 135，且所有项的和为 256，则它的项数为 ___。', '16',
         '首尾两段反向配对，每对的和为 (25＋135)/5＝32。全列平均数是 16，项数为 256/16＝16。')
question(55, '变式 2（1）', 2, '已知等差数列 {aₙ} 中，a₁＋3a₈＋a₁₅＝120，则 2a₉−a₁₀＝___。', '24',
         'a₁＋a₁₅＝2a₈，所以 5a₈＝120。又 a₈＋a₁₀＝2a₉，所求为 a₈＝24。')
question(55, '变式 2（2）', 2, '若一个等差数列前 3 项的和为 34，最后 3 项的和为 146，且所有项的和为 390，则这个数列的项数为 ___。', '13',
         '首尾两段倒序配对，每对和为 (34＋146)/3＝60。全列平均数为 30，故共有 390/30＝13 项。', ('13', '12', '11', '10'))
question(55, '变式 2（3）', 2, '已知等差数列 {aₙ} 中，a₁＋aₖ＝10，a₂＋a₅＋a₈＋a<sub>k−2</sub>＝20，则 k 的所有可能取值为 ___。',
         '所有不小于 3 的整数。若另外要求 d≠0，则只有 k＝11。',
         '把第二式减去第一式的两倍，按通项展开，得 (11−k)d＝0。若 d≠0，则 k＝11。原题未排除常数列，若每项都是 5，只需 k−2≥1。')
question(55, '变式 2（4）', 2, '已知等差数列的前 n 项和为 Sₙ，且 S₁₀＝10，S₂₀＝30，则 S₃₀＝___。', '60',
         '每十项分一段，前两段和为 10、30−10＝20。段和成等差数列，第三段和为 30，故 S₃₀＝30＋30＝60。')

question(56, '例题 3（1）', 2, '数列 {aₙ} 和 {bₙ} 都是等差数列，它们的前 n 项和分别是 Sₙ 和 Tₙ。'
         '<p>如果 Sₙ/Tₙ＝(3n＋2)/(2n−1)，那么 a₆/b₆＝___。</p>', '5/3',
         '第 6 项是前 11 项的中间项，所以 a₆/b₆＝S₁₁/T₁₁＝35/21＝5/3。')
question(56, '例题 3（2）', 2, '已知两个等差数列 {aₙ}，{bₙ}，它们的前 n 项和分别是 Sₙ，Tₙ。'
         '<p>若 aₙ/bₙ＝(2n＋3)/(3n−1)，则 S₉/T₉＝___。</p>', '13/14',
         '前九项的平均数分别为 a₅ 和 b₅。故 S₉/T₉＝a₅/b₅＝(10＋3)/(15−1)＝13/14。')
question(56, '例题 3（3）', 2, '已知等差数列共有 10 项，其中奇数项之和为 15，偶数项之和为 30，则其公差是 ___。', '3',
         '每个偶数位的项减去前一项，差都是 d。五对差相加得 5d＝30−15，故 d＝3。')
question(56, '变式 3（1）', 2, '两等差数列 {aₙ}，{bₙ}，前 n 项和分别为 Sₙ、Tₙ，且 Sₙ/Tₙ＝(7n＋2)/(n＋3)，'
         '<p>则 (a₂＋a₂₀)/(b₇＋b₁₅)＝___。</p>', '149/24',
         '两对下标之和都是 22，所以原式＝2a₁₁/(2b₁₁)＝S₂₁/T₂₁＝(7×21＋2)/(21＋3)＝149/24。')
question(56, '变式 3（2）', 2, '一个等差数列共有奇数项，其奇数项的和为 72，其偶数项的和为 64。则这个数列的项数为 ___。', '17',
         '设共 2m＋1 项。奇数位和偶数位的平均数都是第 m＋1 项，奇数位多一项，故平均数为 72−64＝8。共有 (72＋64)/8＝17 项。')
question(56, '变式 3（3）', 2, '在等差数列 {aₙ} 中，Sₙ＝m，Sₘ＝n，其中 m≠n，m，n ∈ R⁺，则 S<sub>m＋n</sub>＝___。', '−(m＋n)',
         '原题写 R⁺，作为项数时 m、n 应取正整数。设 Sₖ＝Ak²＋Bk。由 An＋B＝m/n 和 Am＋B＝n/m 相减得 A＝−(m＋n)/(mn)。故 S<sub>m＋n</sub>＝Sₘ＋Sₙ＋2Amn＝−(m＋n)。')


group('题型三　等差数列判定与证明',
      '要证明数列等差，可以证明相邻两项的差恒定，也可以证明通项能写成 An＋B。',
      '<p>若相邻差恒为 A，从第一项走 n−1 步就得到 An＋B。反过来，代入 n＋1 与 n 再相减，差就是 A。</p>'
      '<p>例题 4 将 aₙ 写成相邻前项和之差，除以两和的乘积就会出现倒数之差。先证明分母非零。变式 4 反过来设 bₙ＝An＋B，乘回分母后比较系数，再代回验证。</p>')

question(57, '例题 4', 3, '若数列 {aₙ} 的前 n 项和为 Sₙ，且满足'
         '<div class="equation">aₙ＋2SₙS<sub>n−1</sub>＝0（n≥2），a₁＝1/2。</div>'
         '<p>（1）证明 {1/Sₙ} 是等差数列，并填出它的公差 ___。</p>'
         '<p>（2）数列 {aₙ} 的通项公式为 aₙ＝___。</p>',
         ['2', 'n＝1 时为 1/2，n≥2 时为 −1/[2n(n−1)]'],
         '（1）由 aₙ＝Sₙ−S<sub>n−1</sub> 得 Sₙ(1＋2S<sub>n−1</sub>)＝S<sub>n−1</sub>。S₁＝1/2＞0，若上一项和为正，则下一项和也为正。两边同除以 SₙS<sub>n−1</sub>，得 1/Sₙ−1/S<sub>n−1</sub>＝2。<br>'
         '（2）1/Sₙ＝2＋2(n−1)＝2n。n≥2 时，aₙ＝1/(2n)−1/[2(n−1)]＝−1/[2n(n−1)]。首项单列。')
question(57, '变式 4', 3, '已知公差大于零的等差数列 {aₙ} 的前 n 项和为 Sₙ，且满足 a₃·a₄＝117，a₂＋a₅＝22。'
         '<p>（1）数列 {aₙ} 的通项公式为 aₙ＝___。</p>'
         '<p>（2）若 bₙ＝Sₙ/(n＋c)，使 {bₙ} 为等差数列的非零实数 c 为 ___。若不存在，填“不存在”并说明理由。</p>',
         ['4n−3', '存在，c＝−1/2'],
         '（1）a₃＋a₄＝22，a₃a₄＝117，且 a₃＜a₄，故 a₃＝9，a₄＝13。于是 d＝4，a₁＝1，aₙ＝4n−3。<br>'
         '（2）Sₙ＝n(2n−1)。若 bₙ＝An＋B，则 (n＋c)(An＋B)＝2n²−n 对所有正整数恒成立。比较系数得 A＝2，B＋2c＝−1，Bc＝0。由 c≠0 得 B＝0，c＝−1/2。此时分母不为零，bₙ＝2n，确实等差。')

group('题型四　等差数列前 n 项和的性质',
      'Sₙ 比上一次多了 aₙ。递减的等差数列由正转负时，前项和先增后减。若有零项，相邻两个和并列最大。',
      '<p>例题 5 中 a₆＝2，a₇＝−1，所以加完第六项就应停下。变式 5 和变式 6（1）用两个相等的和找零项。</p>'
      '<p>例题 6 和变式 6（2）还要判断和的正负。将首尾配对，得 S₂ₖ₋₁＝(2k−1)aₖ，S₂ₖ＝k(aₖ＋aₖ₊₁)。例题 6 中，第 5 项后和已开始减小，到第 10 项和才变负。</p>')

question(58, '例题 5', 2, '等差数列 {aₙ} 的前 n 项和为 Sₙ，已知 a₅＋a₇＝4，a₆＋a₈＝−2，则 Sₙ 的最大值是 ___。', '57',
         'a₆＝2，a₇＝−1，所以 d＝−3，a₁＝17。前六项为正，此后各项为负，故最大值为 S₆＝3(17＋2)＝57。')
question(58, '变式 5', 2, '设数列 {aₙ} 是公差 d＜0 的等差数列，Sₙ 为前 n 项和，若 S₆＝5a₁＋10d，则 Sₙ 取最大值时，n＝___。', '5 或 6',
         '5a₁＋10d＝S₅，故 a₆＝S₆−S₅＝0。公差为负，前五项为正，第七项起为负，所以 S₅＝S₆ 最大。', ('5', '6', '5 或 6', '11'))
question(58, '例题 6', 2, '等差数列 {aₙ} 中，已知 a₅＞0，a₄＋a₇＜0，{aₙ} 的前 n 项和为 Sₙ，则'
         '<p>（1）当 Sₙ 取最大值时，n＝___。</p>'
         '<p>（2）使 Sₙ＞0 的最大正整数 n 为 ___。</p>', ['5', '9'],
         '（1）a₅＋a₆＝a₄＋a₇＜0，故 a₆＜0。数列递减，S₅ 最大。<br>（2）S₉＝9a₅＞0，S₁₀＝5(a₄＋a₇)＜0。此后和继续减小，故最大正整数为 9。')
question(58, '变式 6（1）', 2, '等差数列 {aₙ} 的首项 a₁＞0，设其前 n 项和为 Sₙ，且 S₅＝S₁₂，则当 Sₙ 最大时，n＝___。', '8 或 9',
         'S₁₂−S₅＝a₆＋…＋a₁₂＝7a₉＝0。由 a₁＞0 知 d＜0，第 9 项为零，故 S₈＝S₉ 最大。')
question(58, '变式 6（2）', 2, '若 {aₙ} 是等差数列，首项 a₁＜0，a₂₀₁₅＋a₂₀₁₆＞0，a₂₀₁₅a₂₀₁₆＜0，则使前 n 项和 Sₙ＜0 成立的最大正整数 n 是 ___。', '4029',
         '两项异号，且首项为负，故 d＞0，a₂₀₁₅＜0＜a₂₀₁₆。S₄₀₂₉＝4029a₂₀₁₅＜0，S₄₀₃₀＝2015(a₂₀₁₅＋a₂₀₁₆)＞0。此后和递增，故所求为 4029。')

group(HOMEWORK,
      '先区分题目要求的是某一项、前 n 项的平均数，还是前 n 项的和。平均数 Sₙ/n＝a₁＋(n−1)d/2，每次增加 d/2。',
      '<p>首尾配对得 Sₙ/n＝(a₁＋aₙ)/2。第 1 题中，平均数增加 1，故公差为 2。第 2、3 题用对称项，第 6 题用奇数项的平均数，第 9 题用平均数的通项证明等差。</p>'
      '<p>第 4、5 题看单项变号的位置，第 7 题在变号处拆开绝对值，第 8 题比较单项和前项和。注意零项造成的并列最值，以及严格不等式的端点。</p>')

question(59, '课后巩固 1', 1, '记 Sₙ 为等差数列 {aₙ} 的前 n 项和，若 S₃/3−S₂/2＝1，则其公差 d＝___。', '2',
         'S₃/3＝a₁＋d，S₂/2＝a₁＋d/2。两式相减得 d/2＝1，所以 d＝2。', ('1/2', '2', '3', '4'))
question(59, '课后巩固 2', 2, '已知等差数列 {aₙ}，且 3(a₃＋a₅)＋2(a₇＋a₁₀＋a₁₃)＝48，则数列 {aₙ} 的前 13 项之和为 ___。', '52',
         '左边等于 6a₄＋6a₁₀＝12a₇，故 a₇＝4，S₁₃＝13a₇＝52。', ('24', '39', '104', '52'))
question(59, '课后巩固 3', 2, '设 Sₙ 是等差数列 {aₙ} 的前 n 项和，公差 d≠0，若 S₁₁＝132，a₃＋aₖ＝24，则正整数 k＝___。', '9',
         'a₆＝132/11＝12，故 a₃＋a₉＝2a₆＝24。由于 d≠0，项值互异，aₖ＝a₉ 说明 k＝9。', ('9', '10', '11', '12'))
question(59, '课后巩固 4', 1, '已知数列 {aₙ} 满足 a<sub>n＋1</sub>＝aₙ−5/7，且 a₁＝5，设 {aₙ} 的前 n 项和为 Sₙ，则 Sₙ 取得最大值时，n＝___。', '7 或 8',
         'a₈＝5−7×5/7＝0。前七项为正，第九项起为负，故 S₇＝S₈ 最大。', ('7', '8', '7 或 8', '8 或 9'))
question(59, '课后巩固 5', 2, '设 Sₙ 为等差数列 {aₙ} 的前 n 项和，(n＋1)Sₙ＜nS<sub>n＋1</sub>（n ∈ N*）。'
         '<p>若 a₈/a₇＜−1，则 Sₙ 在 n＝___ 时取得 ___（填“最大值”或“最小值”）。</p>', ['7', '最小值'],
         '两边除以 n(n＋1)，可知前项平均数递增，故 d＞0。又 a₈/a₇＜0，故 a₇＜0＜a₈。前七项为负，此后为正，S₇ 最小。',
         ('Sₙ 的最大值是 S₈', 'Sₙ 的最小值是 S₈', 'Sₙ 的最大值是 S₇', 'Sₙ 的最小值是 S₇'))
question(59, '课后巩固 6', 1, '等差数列 {aₙ}，{bₙ} 的前 n 项和分别为 Sₙ，Tₙ，若 Sₙ/Tₙ＝2n/(3n＋1)，则 aₙ/bₙ＝___。', '(2n−1)/(3n−1)',
         '第 n 项是前 2n−1 项的中间项，故 aₙ/bₙ＝S₂ₙ₋₁/T₂ₙ₋₁＝(4n−2)/(6n−2)＝(2n−1)/(3n−1)。',
         ('2/3', '(2n−1)/(3n−1)', '(2n＋1)/(3n＋1)', '(2n−1)/(3n＋4)'))
question(59, '课后巩固 7', 3, '已知 {aₙ} 为等差数列，aₙ＝10−3n，则 |a₁|＋|a₂|＋⋯＋|aₙ|＝___。',
         '1≤n≤3 时为 n(17−3n)/2，n≥4 时为 24−n(17−3n)/2。',
         '前三项为 7、4、1，第四项起为负。Sₙ＝n(17−3n)/2。n≤3 时原式为 Sₙ，n≥4 时原式为 S₃−(Sₙ−S₃)＝24−Sₙ。')
question(60, '课后巩固 8', 2, '设等差数列 {aₙ} 的前 n 项和为 Sₙ，若 a₁＜0，S₂₀₁₅＝0。'
         '<p>（1）Sₙ 的最小值为 ___，此时 n＝___。</p><p>（2）使 aₙ＞Sₙ 成立的 n 的取值集合为 ___。</p>',
         ['504a₁', '1007 或 1008', '{2，3，…，2015}'],
         '（1）S₂₀₁₅＝2015a₁₀₀₈＝0，故 a₁₀₀₈＝0。因 a₁＜0，所以 d＞0，最小值为 S₁₀₀₇＝S₁₀₀₈＝1008(a₁＋0)/2＝504a₁。<br>'
         '（2）取 S₀＝0，aₙ＞Sₙ 等价于 S<sub>n−1</sub>＜0。和先下降后上升，到第 2015 项回到零，故 1≤n−1≤2014。')
question(60, '课后巩固 9', 2, '已知等差数列的前三项依次为 a，4，3a，前 n 项和为 Sₙ，且 Sₖ＝110。'
         '<p>（1）a＝___，k＝___。</p>'
         '<p>（2）设数列 {bₙ} 的通项 bₙ＝Sₙ/n。证明 {bₙ} 是等差数列，并填出其前 n 项和 Tₙ＝___。</p>',
         ['2', '10', 'n(n＋3)/2'],
         '（1）a＋3a＝2×4，得 a＝2，公差为 2。故 Sₙ＝n(n＋1)，由 k(k＋1)＝110 取正根 k＝10。<br>'
         '（2）bₙ＝n＋1，相邻两项之差恒为 1，故为等差数列。Tₙ＝n(2＋n＋1)/2＝n(n＋3)/2。')


def cover():
    rows = []
    for m in METHODS:
        name = m['name']
        first, *rest = [i for i, p in enumerate(PAGES, 1) if p.get('purpose') == name]
        pages = sorted({p['book_page'] for p in PAGES if p.get('purpose') == name})
        section, detail = name.split('　')
        span = str(pages[0]) + (f'–{pages[-1]}' if len(pages) > 1 else '')
        rows.append(f'<button data-page="{first}"><b>{section}</b><span>{detail}</span>'
                    f'<small>第 {span} 页　·　{len(rest)+1} 题</small></button>')
    return (f'<div class="book-menu"><h2>{EXAMPLES}</h2>{"".join(rows)}</div>'
            '<p class="small">填好答题框后按回车检查。多个答案用逗号隔开。横线处的答案和证明写在纸上，点击“查看答案”核对。</p>')


LESSON = dict(slug='05-textbook-arithmetic-progressions', title='第 6 讲　等差数列',
              sub='A1 教材第三册 · 填空题设计稿。按原书顺序保留四个题型和课后巩固。', ids='4.2',
              section='分类题型', pages=PAGES, methods=METHODS, cover=cover())

CSS = """
.book-menu{max-width:880px;margin:0 0 22px}
.book-menu h2{font-size:20px;color:var(--accent);margin:0 0 10px}
.book-menu button{width:100%;display:grid;grid-template-columns:5em 1fr auto;align-items:center;
 text-align:left;font-size:clamp(17px,2vw,22px);margin:7px 0;padding:10px 18px;border-color:var(--line)}
.book-menu button:last-child{margin-top:16px;background:var(--wash)}
.book-menu button:hover{border-color:var(--accent)}
.book-menu b{color:var(--accent)}
.book-menu small,.book-meta{font-size:15px;color:var(--muted)}
.book-meta{margin-left:auto;letter-spacing:0;font-weight:400}
.tag{display:flex;align-items:baseline;gap:6px;flex-wrap:wrap;letter-spacing:.02em}
.page h1{font-size:clamp(26px,3vw,41px);margin-bottom:.6em}
.stars{color:#b16b26;letter-spacing:.12em;font-size:.6em;vertical-align:.18em}
.entry input.long-index{width:8.5em}
.equation{margin:.45em 0;padding-left:1.4em}
.page .explore-answer .callout{font-size:clamp(19px,1.8vw,24px)}
.page .work-note,.page .format-help{display:none}
@media(max-width:700px){
 .book-menu button{grid-template-columns:4.7em 1fr;padding:8px}
 .book-menu small{grid-column:2;font-size:13px}
 .book-meta{margin-left:0;width:100%}
 .equation{padding-left:0}
 .deck main{padding:16px 4vw}
}
"""

# Run inside show(), after the shared inputs and answer disclosure are rendered.
BOOK_JS = """
  const tag=page.querySelector('.tag');
  tag.textContent=p.group;
  const meta=document.createElement('span');
  meta.className='book-meta';
  meta.textContent='教材第 '+p.book_page+' 页　·　第 '+p.qnum+' 题';
  tag.append(meta);
  const heading=page.querySelector('h1');
  const [label,stars]=p.title.split('　');
  heading.innerHTML=esc(label)+' <span class="stars">'+esc(stars)+'</span>';
  const details=content.querySelector('.explore-answer');
  content.append(details);
  for(const field of inputs){
    if(p.keys[field.dataset.j].value?.length>6)field.classList.add('long-index');
  }
"""
