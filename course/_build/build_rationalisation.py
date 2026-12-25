"""第 2 章第 7 讲幂函数备课材料。直接运行生成两页离线课件。"""
from pathlib import Path

from build_inequalities import link, write
from solving import NOTES, PPT, key, paragraphs, task_html

OUT = Path(__file__).resolve().parents[1] / '02-functions'
SLUG = '07-rationalisation.html'
TITLE = '用平方差去掉根号'

lesson = paragraphs('''√5 − 2 与 √5 + 2 只有中间的符号不同。
    ~(√5 − 2)(√5 + 2) = 5 − 4 = 1
    分子和分母同乘 √5 + 2，分数的值不变。
    ~{1/√5 − 2} = {√5 + 2/(√5 − 2)(√5 + 2)} = √5 + 2''') + key('''把这样的一对式子称为共轭式。
    ~(√a − √b)(√a + √b) = a − b
    a、b 非负，作分母的因子不能为零。''')

notes = paragraphs('''相乘后，两个含根号的交叉项抵消。
    ~{1/√5 − 2} = {√5 + 2/5 − 4} = √5 + 2
    若分母是两个根式的和，改乘它们的差之前还要确认差不为零。
    把待比较的两式写成相同的形式后，消去公共项。''')

exercise = dict(num=1, reference=NOTES, pdf=2, source='教材衍化 1',
                prompt='''比较 A 和 B 的大小。
                    ~A = {1/√2 − 1}
                    ~B = √3 + 1''', field='A　□　B', solution='<')
proof = paragraphs('''分子、分母同乘 √2 + 1。
    ~A = {√2 + 1/2 − 1} = √2 + 1
    因为 2 < 3，所以 √2 < √3。
    两边同加 1，得到 A < B。''')


def build():
    source = link(dict(reference=PPT, pdf=17, source='讲解依据'))
    answer = exercise['field'].replace('□', exercise['solution'])
    write(SLUG, TITLE, f'''<div id="deck">
    <header><strong>函数 · {TITLE}</strong><nav aria-label="课程导航">
    <a href="../index.html">课程目录</a><a href="#p1">讲解</a>
    <a hidden id="guide" href="?teacher#teacher" target="_blank" rel="noopener"></a></nav></header>
    <main><section id="p1" class="board" hidden><div><div class="type">分母有理化</div>
    <h1>{TITLE}<small lang="en">Rationalising the denominator</small></h1>{lesson}</div></section>
    <section id="p2" class="practice" data-num="1" hidden><div><div class="type">练习</div>
    <h1>第 01 题</h1>{task_html(exercise)}</div></section></main>
    <footer><select aria-label="跳转到页面"><option value="1">01　{TITLE}</option>
    <option value="2">02　第 01 题 · 第 1 讲 PDF 第 2 页 · 教材衍化 1</option></select>
    <span id="count"></span><button id="prev">上一页</button><button id="next">下一页</button></footer>
    <div class="progress"></div></div>
    <article id="teacher" hidden><a href="{SLUG}">← 学生课件</a>
    <h1>{TITLE} · 参考答案</h1><nav><a href="#n1">分母有理化</a><a href="#q1">第 01 题</a></nav>
    <div class="solution" id="n1"><h2>{TITLE} <small>课件第 1 页</small></h2>
    {notes}{source}<a href="{SLUG}#p1">返回讲解</a></div>
    <div class="solution" id="q1"><h2>第 01 题 <small>课件第 2 页</small></h2>
    {task_html(exercise, True)}<h3>答案</h3>{key("~"+answer)}<h3>解析</h3>{proof}
    {link(exercise)}<a href="{SLUG}#p2">返回本题</a><a href="#teacher">回到目录 ↑</a></div></article>''',
          'solving.js', ('parabola.css', 'solving.css'), out=OUT)


if __name__ == '__main__':
    build()
