"""生成第 2 章基础课件及索引。"""
from html import escape

from build_inequalities import COURSE, build_catalog, build_deck, build_index, link, source_rows, write
import functions_basics as basics
import functions_properties as properties
import power_functions as powers

OUT = COURSE / '02-functions'


def lesson_sources(deck):
    questions = ''.join(f'''<div class="row"><a href="{deck.slug}#p{p['id']}">{p['title']}</a>
            <span>{escape(p['target'])}</span>{link(p)}</div>''' for p in deck.questions)
    lectures = ''.join(f'''<div class="row"><a href="{deck.slug}#p{page['id']}">第 {page['id']} 页</a>
            <span>{escape(page['title'])}</span>{reference}</div>'''
                       for page, reference in deck.lecture_sources(link))
    return f'<h2>{deck.slug[:2]}　{deck.title} · 基础</h2>{questions}{lectures}'


def build():
    OUT.mkdir(exist_ok=True)
    decks = [basics, properties, powers]
    for deck in decks:
        build_deck(deck, out=OUT)
    build_catalog(decks, OUT, 2, '函数', 'Functions',
                  '2.1–2.8　从函数的定义域和值域，到单调性、奇偶性、图像与幂函数')
    total = sum(len(deck.questions) for deck in decks)
    write('sources.html', '函数题源索引', f"""<article class="catalog">
    <a href="index.html">← 函数</a>
    <h1>函数 · 题源索引</h1><p>共 {total} 题。</p>
    <h2>{basics.slug[:2]}　函数 · 基础</h2>{basics.CREDIT}{source_rows(basics)}
    {lesson_sources(properties)}{lesson_sources(powers)}</article>""",
          out=OUT)
    build_index()


if __name__ == '__main__':
    build()
