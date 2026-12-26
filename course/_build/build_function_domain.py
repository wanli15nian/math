"""生成第 2 章基础课件及索引。"""
from argparse import ArgumentParser
from html import escape

from build_inequalities import COURSE, build_catalog, build_deck, build_index, link, source_rows, write
import functions_basics as basics
import functions_properties as properties
import power_functions as powers
from exponential_lessons import functions as exponential_functions, operations as exponent_operations

OUT = COURSE / '02-functions'


def lesson_sources(deck):
    def references(page):
        if 'references' in page:
            return '<div class="exp-refs">' + ''.join(map(link, page['references'])) + '</div>'
        return link(page)

    questions = ''.join(f'''<div class="row"><a href="{deck.slug}#p{p['id']}">{p['title']}</a>
            <span>{escape(p['target'])}</span>{references(p)}</div>''' for p in deck.questions)
    lectures = ''.join(f'''<div class="row"><a href="{deck.slug}#p{page['id']}">第 {page['id']} 页</a>
            <span>{escape(page['title'])}</span>{reference}</div>'''
                       for page, reference in deck.lecture_sources(link))
    return f'<h2>{deck.slug[:2]}　{deck.title} · 基础</h2>{questions}{lectures}'


def build(*, exponents_only=False):
    OUT.mkdir(exist_ok=True)
    decks = [basics, properties, powers]
    if not exponents_only:
        for deck in decks:
            build_deck(deck, out=OUT)
    new_decks = [exponent_operations, exponential_functions]
    for deck in new_decks:
        deck.build(OUT, link)
    decks.extend(new_decks)
    build_catalog(decks, OUT, 2, '函数', 'Functions',
                  '2.1–2.10　从函数的定义域和值域，到幂函数、指数运算和指数函数')
    total = sum(len(deck.questions) for deck in decks)
    sources = ''.join(lesson_sources(deck) for deck in decks[1:])
    write('sources.html', '函数题源索引', f"""<article class="catalog">
    <a href="index.html">← 函数</a>
    <h1>函数 · 题源索引</h1><p>共 {total} 题。</p>
    <h2>{basics.slug[:2]}　函数 · 基础</h2>{basics.CREDIT}{source_rows(basics)}
    {sources}</article>""", styles=('inequalities.css', 'exponential_lessons.css'), out=OUT)
    build_index()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--exponents-only', action='store_true', help='仅生成指数两课并同步索引')
    build(exponents_only=parser.parse_args().exponents_only)
