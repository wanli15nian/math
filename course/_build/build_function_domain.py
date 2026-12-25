"""生成第 2 章基础课件及索引。"""
from build_inequalities import COURSE, build_catalog, build_deck, build_index, link, source_rows, write
from html import escape
import functions_basics as basics
import functions_properties as properties

OUT = COURSE / '02-functions'


def build():
    OUT.mkdir(exist_ok=True)
    decks = [basics, properties]
    for deck in decks:
        build_deck(deck, out=OUT)
    build_catalog(decks, OUT, 2, '函数', 'Functions',
                  '2.1–2.5　函数的概念、定义域和值域，映射、复合函数、奇偶性与单调性')
    questions = ''.join(f'''<div class="row"><a href="{properties.slug}#p{p['id']}">{p['title']}</a>
            <span>{escape(p['target'])}</span>{link(p)}</div>''' for p in properties.questions)
    lecture_sources = ''.join(f'''<div class="row"><a href="{properties.slug}#p{page['id']}">第 {page['id']} 页</a>
            <span>{escape(page['title'])}</span>{reference}</div>'''
                              for page, reference in properties.lecture_sources(link))
    write('sources.html', '函数题源索引', f"""<article class="catalog">
    <a href="index.html">← 函数</a>
    <h1>函数 · 题源索引</h1><p>共 {len(basics.questions)+len(properties.questions)} 题。</p>
    <h2>{basics.slug[:2]}　函数 · 基础</h2>{basics.CREDIT}{source_rows(basics)}
    <h2>{properties.slug[:2]}　{properties.title} · 基础</h2>{questions}{lecture_sources}</article>""",
          out=OUT)
    build_index()


if __name__ == '__main__':
    build()
