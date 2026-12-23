"""生成第 6 章平面解析几何的课件、目录与题源索引。"""
from build_inequalities import COURSE, build_catalog, build_deck, build_index, source_rows, write
from linear_regions import deck

OUT = COURSE / '06-analytic-geometry'


def build():
    OUT.mkdir(exist_ok=True)
    build_deck(deck, out=OUT)
    build_catalog([deck], OUT, 6, '平面解析几何', 'Analytic geometry in the plane',
                  '用直线划分平面，把不等式组的解画在坐标系中。')
    write('sources.html', '平面解析几何题源索引', f"""<article class="catalog">
    <a href="index.html">← 平面解析几何</a>
    <h1>平面解析几何 · 题源索引</h1><p>共 {len(deck.questions)} 题。点击题号打开课件，点击出处查看原题。</p>
    <p>OpenStax《Intermediate Algebra》第一版 §4.8，经 LibreTexts 发布
    （<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>）。<br>
    题目译为中文，按考纲 6.12 涂去不需要的区域。图和解析另制，原题链接需联网。</p>
    <h2>{deck.slug[:2]}　{deck.title}</h2>{source_rows(deck)}</article>""", out=OUT)
    build_index()


if __name__ == '__main__':
    build()
