"""Assemble the two rounds of each topic and the separate review sets."""
from pathlib import Path

from sequences_data import F, L, P, blank_page
import training_06
import training_07
import training_09
import training_10
import training_11
import training_12
import training_13


TRAINING = [
    ('06-arithmetic-sums', '等差数列中的配对、分段与最值', '哪些项能配对？前 n 项和在哪里改变增减方向？', '4.2', training_06.GROUPS),
    ('07-geometric-sums', '等比数列中的反推、等积性质与无穷和', '判断公比的符号，比较有限和与无穷和。', '4.3', training_07.TOPICS),
    ('09-grouping-and-pairing', '变换与分组求和', '比较两列数的关系，选择合适的分组。', '4.1、4.5', training_09.TOPICS),
    ('10-telescoping', '裂项求和与连乘约分', '看清中间消去了什么，首尾还剩什么。', '4.5', training_10.TOPICS),
    ('11-recurrences', '由递推关系求通项', '把一步的关系写成从首项到第 n 项的关系。', '4.1、4.5', training_11.TOPICS),
    ('12-periods-and-sums', '周期中的远项与求和', '确认重复从哪里开始，再计算远处的项与整段的和。', '4.5', training_12.TOPICS),
]

RECALL = {
    'T14': P('换底公式 · change of base',
             '当 a＞0，a≠1，b＞0 时，log<sub>a</sub> b＝lg b / lg a。',
             '<p>lg 表示以 10 为底的对数。设 x＝log<sub>a</sub> b，则 a<sup>x</sup>＝b。'
             '两边取常用对数得到 x lg a＝lg b。因 a≠1，lg a 不为零。</p>', kind='回顾'),
    'T18': P('从函数里读出一列数',
             '若 f(x＋T)＝f(x)，从任意一点 x 出发，每次移动 T，读到的函数值就相同。',
             '<p>若正整数 T 满足对每个正整数 n 都有 a<sub>n＋T</sub>＝aₙ，就称 T 为这个数列的周期。</p><p>例如，当函数的周期 T 是正整数时，f(1)，f(2)，f(3)，… 每隔 T 项重复一次。'
             '也可以从其他位置开始，每次向右走一个单位。</p>', kind='回顾'),
}

BOUNDARY = P('哪些等比数列没有无穷和？',
             '<p>若部分和趋于一个定值，相邻两个部分和的差 aₙ 就必须趋于 0。'
             '等比数列首项非零，|q|≥1 时，各项的绝对值不会变小，所以不存在有限的无穷和。</p>',
             '<p>q＝−1 时，部分和在 a₁ 和 0 之间来回跳。q＝1 时，Sₙ＝na₁。</p>'
             '<p>若 |q|＜1，算到第 n 项后，剩下的和为 S−Sₙ＝a<sub>n＋1</sub>/(1−q)。'
             '剩下的第一项决定从哪里接着加。</p>', kind='方法')


def add_set(pages, items, group, stage):
    for source, prompt, keys, reason in items:
        keys = [key.replace('−', '-').replace('－', '-') for key in keys]
        page = F(prompt, keys, group, source, level=stage, reason=reason)
        pages.append(page)


def make_training():
    lessons = []
    for slug, title, subtitle, ids, topics in TRAINING:
        pages = []
        if isinstance(topics, list):
            # Grouped lessons: one method per group, no method pages or rounds.
            for topic, name, items in topics:
                if pages:
                    pages.append(blank_page())
                add_set(pages, items, f'{topic} {name}', '')
            lesson = L(slug, title, subtitle, ids, '', '', pages)
            lessons.append(dict(lesson, section='分类题型'))
            continue
        for topic, (first, method, second, last) in topics.items():
            if pages:
                pages.append(blank_page())
            if topic in RECALL:
                pages.append(RECALL[topic])
            add_set(pages, first, topic, '第一轮')
            pages.append(P(*method, kind='方法'))
            if topic == 'T08':
                pages.append(BOUNDARY)
            add_set(pages, second, topic, '第二轮')
            add_set(pages, last, topic, '挑战')
        lesson = L(slug, title, subtitle, ids, '', '', pages)
        lessons.append(dict(lesson, section='分类题型'))
    return lessons


def make_review():
    pages = []
    for i, items in enumerate(training_13.SETS, 1):
        if pages:
            pages.append(blank_page())
        add_set(pages, items, f'第 {i} 组', '综合题')
    lesson = L('13-mixed-review', '数列综合题', '全部课程学完后再做。分三次完成，每次一组。', '4.1 至 4.5', '', '', pages)
    return dict(lesson, section='习题集（综合题）')


SUBJECTS = {'函': ('03', '函数'), '三': ('05', '三角'), '向': ('06', '向量'), '计': ('10', '计数')}
REFERENCE = Path(__file__).resolve().parents[2] / 'reference'


def citation(source):
    code, number, item = source.split(':', 2)
    page = int(number)
    if code.startswith('主'):
        book = code[1:]
        path = REFERENCE / f'深国交A1入学数学/A1教材/textbook{book}.pdf'
        # Books 3 and 4 use the printed page, book 1 uses the PDF viewer's page.
        if book in ('3', '4'):
            page -= 7
        label = f'A1 教材第 {book} 册'
    elif code == '技巧':
        path, = REFERENCE.glob('pdf/07*/阅读*技巧.pdf')
        label = '解决数列问题的七大常用技巧'
    else:
        chapter, subject = SUBJECTS.get(code[0], ('07', '数列'))
        kind, lecture = code[-2:]
        name = '高效演练分层突破' if kind == '配' else '*'
        candidates = REFERENCE.glob(f'pdf/{chapter}-*/第{lecture}讲　{name}.pdf')
        path, = [p for p in candidates if '课件' not in p.name and ('高效演练' in p.name) == (kind == '配')]
        label = f'{subject}{"配套" if kind == "配" else "讲义"} {lecture}'
    if not path.is_file() or page < 1:
        raise ValueError(source)
    return f'{label} · PDF 第 {page} 页 · {item}', f'../../reference/{path.relative_to(REFERENCE).as_posix()}#page={page}'
