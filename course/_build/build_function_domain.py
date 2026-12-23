"""生成第 2 章《函数》基础过关、定义域分类练习及索引。"""
from build_inequalities import COURSE, build_catalog, build_deck, build_index, source_rows, write
from linear_practice import LinearDeck, number_line
import functions_basics as basics

OUT = COURSE / '02-functions'

deck = LinearDeck('05-function-domain.html', '求函数的定义域',
                  'Domain of a function', '从根式、分母和复合函数的输入范围确定定义域', number_line('D = (1, 6]'))
deck.chapter = 2
deck.group('从根式和分母列条件', '偶次根号内的式子非负，分母不能为零。',
             '实数的平方不可能为负，除法的除数不能为零。\n当平方根在分母中时，这两条要求合在一起，根号内的式子必须大于零。\n第 02 题中，√(2 − x) 在分母上，要求 2 − x > 0。',
             '01　两个平方根分别限制上界和下界。\n02　分清普通根式、分母上的根式及单独的分母。',
             '化简前先记录原式的限制。\n排除区间内部的一点后，须写出左右两段。')
deck.ask('课后巩固 1', '两个根式同时有意义',
           '求下列函数的定义域，用区间表示。\n~{式}\n=定义域　?', '[0,1]', '[0, 1]',
           '两个根式都要有意义。\n~1 − x ≥ 0，得 x ≤ 1。\n~x ≥ 0\n在 x = 0 和 x = 1 时，都只有一个根式为零，原式仍有意义。\n~0 ≤ x ≤ 1',
           formula='<math><mi>y</mi><mo>=</mo><msqrt><mn>1</mn><mo>−</mo><mi>x</mi></msqrt><mo>+</mo><msqrt><mi>x</mi></msqrt></math>',
           lesson=5, printed=44, pdf=41, supplement=False)
deck.ask('例题 1（2）', '分母上的根式与区间内的排除点',
           '求下列函数的定义域，用区间表示。\n~{式}\n=定义域　?', '[-3/2,0)U(0,2)', '[−3/2, 0) ∪ (0, 2)',
           '第一个根号内的式子允许为零。\n~2x + 3 ≥ 0，得 x ≥ −3/2。\n第二个根式在分母中，不能为零。\n~2 − x > 0，得 x < 2。\n最后一项的分母要求 x ≠ 0。\n从 [−3/2, 2) 中去掉 0，得到两段区间。',
           formula=('<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo>'
                    '<msqrt><mn>2</mn><mi>x</mi><mo>+</mo><mn>3</mn></msqrt><mo>−</mo>'
                    '<mfrac><mn>1</mn><msqrt><mn>2</mn><mo>−</mo><mi>x</mi></msqrt></mfrac>'
                    '<mo>+</mo><mfrac><mn>1</mn><mi>x</mi></mfrac></math>'),
           lesson=5, printed=38, pdf=35, supplement=False, hard=True)
deck.group('把函数的输入写进定义域', '已知 f 的定义域为 D，写出 f(u) 就要求 u ∈ D。',
             'f 只对 D 中的数给出函数值。\n第 03 题的两个输入分别是 2x 和 x + 2/3，都要在 [0, 1] 内。\n若 f 在 D 上严格递增，只有先保证 u、v 都在 D 内，才能将 f(u) ≤ f(v) 化为 u ≤ v。',
             '03　分别写出两条双边限制。\n04　先保证两个输入都为正，再用单调性比较大小。',
             '不能只限制 x 而忽略另一个输入。\n例如对数函数的底数合法时，每个真数都必须为正。')
deck.ask('课后巩固 2', '同一函数的两个输入',
           '已知函数 f(x) 的定义域为 [0, 1]。\n求下列函数的定义域，用区间表示。\n~{式}\n=定义域　?',
           '[0,1/3]', '[0, 1/3]',
           '第一项要求 0 ≤ 2x ≤ 1。\n~0 ≤ x ≤ 1/2\n第二项要求 0 ≤ x + 2/3 ≤ 1。\n~−2/3 ≤ x ≤ 1/3\n同时满足两条限制，得到 0 ≤ x ≤ 1/3。',
           formula=('<math><mi>y</mi><mo>=</mo><mi>f</mi><mo>(</mo><mn>2</mn><mi>x</mi><mo>)</mo>'
                    '<mo>+</mo><mi>f</mi><mo>(</mo><mi>x</mi><mo>+</mo><mfrac><mn>2</mn><mn>3</mn></mfrac><mo>)</mo></math>'),
           lesson=5, printed=44, pdf=41, supplement=False)
deck.ask('例题 2（2）', '定义域与单调性',
           '函数 f(x) 的定义域为 (0, +∞)。\nf(x) 在定义域上严格递增。\n解不等式，用区间表示解集。\n~{式}\n=解集　?',
           '(0,1/4]', '(0, 1/4]',
           '两个输入都必须为正。\n~x > 0，−x + 1/2 > 0\n~0 < x < 1/2\n原式等价于 f(x) ≤ f(−x + 1/2)。\n由严格递增可知\n~x ≤ −x + 1/2\n~x ≤ 1/4\n结合输入范围，得到 0 < x ≤ 1/4。',
           formula=('<math><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>−</mo><mi>f</mi><mo>(</mo>'
                    '<mo>−</mo><mi>x</mi><mo>+</mo><mfrac><mn>1</mn><mn>2</mn></mfrac><mo>)</mo><mo>≤</mo><mn>0</mn></math>'),
           lesson=6, printed=48, pdf=44, supplement=False, hard=True)


def build():
    OUT.mkdir(exist_ok=True)
    build_deck(basics, out=OUT)
    build_deck(deck, out=OUT)
    examples = sum(q['kind'] == '例题' for q in basics.questions)
    build_catalog([basics, deck], OUT, 2, '函数', 'Functions',
                  '2.1–2.3　函数的概念、定义域和值域，映射与复合函数')
    write('sources.html', '函数题源索引', f"""<article class="catalog">
    <a href="index.html">← 函数</a>
    <h1>函数 · 题源索引</h1><p>基础过关 {examples} 道例题、{len(basics.questions)-examples} 道练习，分类题型 {len(deck.questions)} 道练习。点击题号打开课件，点击出处查看原题。</p>
    <h2>05　函数 · 基础过关</h2>{basics.CREDIT}{source_rows(basics)}
    <h2>{deck.slug[:2]}　{deck.title} · 分类题型</h2>{source_rows(deck)}</article>""",
          out=OUT)
    build_index()


if __name__ == '__main__':
    build()
