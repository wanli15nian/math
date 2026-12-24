"""生成第 2 章《函数》基础过关及索引。"""
from build_inequalities import COURSE, build_catalog, build_deck, build_index, source_rows, write
import functions_basics as basics

OUT = COURSE / '02-functions'


def build():
    OUT.mkdir(exist_ok=True)
    build_deck(basics, out=OUT)
    build_catalog([basics], OUT, 2, '函数', 'Functions',
                  '2.1–2.3　函数的概念、定义域和值域，映射与复合函数')
    write('sources.html', '函数题源索引', f"""<article class="catalog">
    <a href="index.html">← 函数</a>
    <h1>函数 · 题源索引</h1><p>共 {len(basics.questions)} 题。点击题号打开课件，点击出处查看原题。</p>
    <h2>{basics.slug[:2]}　函数 · 基础过关</h2>{basics.CREDIT}{source_rows(basics)}</article>""",
          out=OUT)
    build_index()


if __name__ == '__main__':
    build()
