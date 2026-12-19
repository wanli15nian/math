"""Build standalone HTML from sequences_data.py using the existing offline course engine."""
from collections import Counter
from html import escape
from pathlib import Path
import json
import re
import shutil

from sequences_data import LESSONS


COURSE = Path(__file__).resolve().parents[1]
ROOT = COURSE.parent
OUT = COURSE / '04-sequences'
ENGINE = ROOT / 'courseware' / '_build'
CSS = (ENGINE / 'style.css').read_text(encoding='utf-8') + '''
.page .callout{padding:14px 22px;background:#edf5eb;border-left:4px solid #277966;}
.page .callout p:first-child{margin-top:0}.page .callout p:last-child{margin-bottom:0}
.pair{font-family:Cambria,"Microsoft YaHei",serif;background:#fffefb;border:1px solid var(--line);padding:12px 18px;margin:16px 0;overflow-wrap:anywhere}
.pair p{margin:.25em 0}.question{overflow-wrap:anywhere}.page .formula{line-height:1.6}
.tag[data-kind="课件"]{letter-spacing:0}.page .work-note{margin:10px 0}.guide .discussion{padding:16px 20px}
.guide .discussion p{margin:.6em 0}.guide .prompt{overflow-wrap:anywhere}.guide .q .answer{overflow-wrap:anywhere}
.explore-answer{margin-top:26px;border-top:1px solid var(--line);padding-top:12px}.explore-answer summary{font-size:18px;color:var(--accent);font-weight:600}
.derivation-boxes{align-items:start;gap:12px}.derivation-boxes .pair{margin:0;padding:12px 14px;font-size:clamp(18px,1.8vw,24px);line-height:1.4}
.explore-answer .callout:has(.derivation-boxes){margin:10px 0;padding:0;border:0;background:transparent}
.derivation-boxes .pair p{margin:.12em 0}.derivation-boxes .pair .sum-start{margin-top:1.4em}
.fraction{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.15;white-space:nowrap;margin:0 .12em;font-size:.9em}
.fraction>span:first-child{border-bottom:1px solid currentColor;padding:0 .15em .08em}.fraction>span:last-child{padding-top:.08em}
.section-divider{padding-top:clamp(46px,14vh,140px)}.section-divider h1{border-left:5px solid var(--accent);padding-left:20px}
.section-outline{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;list-style:none;padding:0;margin:16px 0}.section-outline button{width:100%;text-align:left;font-size:17px;padding:8px 12px}
.guide .knowledge-heading{margin-top:28px;border-left:4px solid var(--accent);background:var(--wash);padding:9px 12px}
@media (min-width:701px){.derivation-boxes{grid-template-columns:minmax(0,1fr) minmax(0,1.25fr)}}
@media (max-width:700px){.page .callout{padding:12px 14px}.pair{padding:10px 12px}.page .callout p{margin:.55em 0}.entry input.wide{max-width:72vw}.section-outline{grid-template-columns:1fr}}
'''
JS = (ENGINE / 'deck.js').read_text(encoding='utf-8')
# S is the conventional variable for a supplied sum. Preserve the existing
# exact algebra grader and normalize this one conventional uppercase symbol.
JS = JS.replace("s=norm(s).replace(/ln", "s=norm(s).replace(/S/g,'s').replace(/ln")
JS = JS.replace('区间示例：[0,1)；并集用 ∪ 或 U；无穷大用 inf，负无穷用 -inf。文字按题干要求填写。',
                '含 n 的表达式也可直接填写，例如 (n+1)/2 或 2^(n-1)。')
JS = JS.replace("return same(value,key.value??key)?'right':'wrong';",
                "return [key.value??key,...(key.alternatives||[])].some(k=>same(value,k))?'right':'wrong';")
JS = JS.replace(
    'pages.forEach((p,i)=>{const o=document.createElement(\'option\');o.value=i;o.textContent=`${i+1} · ${p.kind} · ${p.title}`;jump.append(o)});',
    '''let currentSection='', optionGroup=null;
pages.forEach((p,i)=>{
 const section=p.section||'';
 if(section&&section!==currentSection){
  optionGroup=document.createElement('optgroup');optionGroup.label=section;jump.append(optionGroup);currentSection=section;
 }
 const o=document.createElement('option');o.value=i;o.textContent=`${i+1} · ${p.label||p.kind} · ${p.title}`;(optionGroup||jump).append(o);
});''')
JS = JS.replace(
    'page.innerHTML=`<section class="page"><div class="tag" data-kind="${esc(p.kind)}">${esc(p.kind)}</div><h1>${esc(p.title)}</h1><div id="content"></div></section>`;',
    '''const label=p.label||p.kind;
 const tag=p.section&&p.kind!=='知识点'?p.section+' · '+label:label;
 page.innerHTML=`<section class="page${p.kind==='知识点'?' section-divider':''}"><div class="tag" data-kind="${esc(p.kind)}">${esc(tag)}</div><h1>${esc(p.title)}</h1><div id="content"></div></section>`;''')
JS = JS.replace(" $('#prev').disabled=index===0;", " page.querySelectorAll('[data-page-index]').forEach(button=>{button.onclick=()=>{index=Number(button.dataset.pageIndex);show()}});\n $('#prev').disabled=index===0;")
ALGEBRA = (ENGINE / 'nerdamer.js').read_text(encoding='utf-8')


def wrap(title, body, script='', deck=False):
    return ('<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)}</title><style>{CSS}</style></head>'
            f'<body{" class=deck" if deck else ""}>{body}'
            + (f'<script>{script}</script>' if script else '') + '</body></html>\n')


def write(path, title, body, script='', deck=False):
    path.write_text(wrap(title, body, script, deck), encoding='utf-8')


def math_text(text):
    """Escape literal less-than signs in teacher explanations without changing markup."""
    return re.sub(r'<(?!/?(?:p|span|b|strong|em|sub|sup|div|br)\b)', '&lt;', text)


def student_key(key):
    if re.search(r'[a-zA-Z]', key) and not key.isnumeric():
        result = {'type': 'expression', 'value': key}
        # For integer n the following sign shifts are exactly equivalent.
        # The general algebra library does not assume that n is an integer.
        parity_alternatives = {
            '(-1)^n': ['(-1)^(n+2)', '(-1)^(n-2)', '-(-1)^(n-1)', '-(-1)^(n+1)'],
            '(-1)^(n-1)*n/(n+2)': ['(-1)^(n+1)*n/(n+2)', '-(-1)^n*n/(n+2)'],
        }
        if key in parity_alternatives:
            result['alternatives'] = parity_alternatives[key]
        return result
    return key


def answer_text(key):
    return escape(key.replace('4*s', '4*S').replace('*', '×').replace('-', '−'))


def make_deck(lesson):
    title, slug = lesson['title'], lesson['slug']
    exercises = [p for p in lesson['pages'] if p['kind'] == '练习']
    thinking_count = sum(p['kind'] == '思考题' for p in lesson['pages'])
    knowledge_points = [(i, p['title']) for i, p in enumerate(lesson['pages'], 1) if p['kind'] == '知识点']
    outline = ''
    if knowledge_points:
        outline = '<ol class="section-outline">' + ''.join(
            f'<li><button type="button" data-page-index="{i}">{number}. {escape(name)}</button></li>'
            for number, (i, name) in enumerate(knowledge_points, 1)) + '</ol>'
    exercise_summary = f'本课共 {len(exercises)} 道填空练习'
    if thinking_count:
        exercise_summary += f'、{thinking_count} 道思考题'
    cover = dict(kind='课件', title=title, body=(
        f'<p class="subtitle">{lesson["sub"]}</p>'
        f'<p class="small">第4章 · Sequences · 考纲 {lesson["ids"]}</p>'
        + outline +
        f'<div class="callout"><p>{exercise_summary}。请在纸上保留简要演算，答题框只填最终答案。</p>'
        '<p>按回车或点击“检查本题”查看每空的对错。翻页时保留作答，可以修改后重新检查。</p></div>'
        '<p class="small">左右方向键、下方按钮与页面目录均可用来翻页。</p>'))
    pages, qnum = [cover], 0
    section, section_number = '', 0
    conclusion_taught = False
    for original in lesson['pages']:
        kind = original['kind']
        if kind == '知识点':
            section_number += 1
            section = f'{section_number}. {original["title"]}'
            conclusion_taught = False
            original['label'] = f'知识点 {section_number} / {len(knowledge_points)}'
        elif section and kind == '练习':
            original['label'] = '公式运用题' if conclusion_taught else '探索题'
        elif section and kind == '思考题':
            original['label'] = '探索题'
        if section:
            original['section'] = section
        if kind in ('定义', '定理', '命题'):
            conclusion_taught = True
        if original['kind'] == '练习':
            qnum += 1
            original['qnum'] = qnum
            assert original['text'].count('___') == len(original['keys']), (slug, qnum)
            pages.append(dict(kind='练习', title=f'第 {qnum:02d} 题', qnum=qnum,
                              text=math_text(original['text']), keys=[student_key(k) for k in original['keys']]))
        elif original['kind'] == '思考题':
            body = math_text(original['text']) + '<details class="explore-answer"><summary>查看答案</summary>'
            body += f'<div class="callout">{math_text(original["solution"])}</div></details>'
            pages.append(dict(kind='思考题', title=original['title'], body=body))
        else:
            pages.append(original.copy())
        for key in ('section', 'label'):
            if key in original:
                pages[-1][key] = original[key]
    data = dict(slug=slug, title=title, teacher='teacher-guide.html', pages=pages)
    encoded = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    body = (f'<header><strong>第 4 章 · {title}</strong>'
            '<nav aria-label="课程导航"><a href="index.html">本章目录</a>'
            '<button id="cover">封面</button>'
            f'<a id="teacher-link" href="teacher-guide.html#{slug}" target="_blank" rel="noopener">老师入口 ↗</a></nav></header>'
            '<main id="page" tabindex="-1" aria-label="当前页面"></main>'
            '<footer><nav aria-label="翻页"><button id="prev">← 上一页</button><button id="next">下一页 →</button></nav>'
            '<div class="controls"><select id="jump" aria-label="选择页面"></select><span id="count" aria-live="polite"></span></div></footer>'
            '<noscript>请启用浏览器 JavaScript 以使用翻页和逐题检查。</noscript>')
    script = ALGEBRA + '\nconst DATA=' + encoded + ';\n' + JS
    write(OUT / (slug + '.html'), '第4章 · ' + title, body, script, deck=True)
    return data


def teacher_guide():
    nav = ''.join(f'<a href="#{l["slug"]}">{i:02d} {l["title"]}</a>' for i, l in enumerate(LESSONS, 1))
    openings = [
        '写出 4，7，10，13 与 4，10，7，13，让学生说明两列有什么不同，并读出各自的第3项。',
        '从课前思考题开始，先让学生观察三列数，再说出共同规律。讨论后可由学生点击查看答案，再给出正式定义。',
        '把 2，6，18，54 和 8，−4，2，−1 并排写出，检查学生能否找出固定的相邻项比。',
        '从第1题直接开始，请学生在纸上标明第1排与第12排之间的增加次数。',
        '用前4项的平方和说明求和符号，再请学生展开一个含两个组成部分的短和式。',
        '从第1题回顾固定增量，把第2题的相邻差逐次写在项之间，让学生观察差怎样累计。',
        '写出回到同一个数后再次使用相同规则的例子，引导学生区分单个值重现和连续两个值重现。',
    ]
    sections = []
    for i, lesson in enumerate(LESSONS, 1):
        slug = lesson['slug']
        sections.append(f'<section id="{slug}"><h2>{i:02d} · {lesson["title"]}</h2>'
                        f'<p><a href="{slug}.html">打开学生课件</a></p>'
                        f'<p><strong>前置知识</strong>　{lesson["pre"]}</p>'
                        f'<p><strong>目标与完成标准</strong>　{lesson["goal"]}</p>'
                        f'<p><strong>教学起点</strong>　{openings[i-1]}</p>'
                        '<div class="callout discussion"><strong>题组后讨论与追问</strong>'
                        + ''.join(f'<p><strong>{group}</strong>　{math_text(note)}</p>' for group, note in lesson['discussion'])
                        + '</div><p>课后请学生任选一个结论，改变题目中的一项条件，再独立说明结论何时成立以及理由。</p>')
        for q in lesson['pages']:
            if q['kind'] == '知识点':
                sections.append(f'<h3 class="knowledge-heading">{escape(q["section"])}</h3>')
                continue
            if q['kind'] == '思考题':
                sections.append(f'<article class="q"><h3>思考题 · {escape(q["title"])}</h3>'
                                f'<div class="prompt">{math_text(q["text"])}</div><p class="small">{q.get("label", q["level"])} · {escape(q["purpose"])}</p>'
                                f'<details><summary>参考答案</summary>{math_text(q["solution"])}</details>'
                                f'<p class="small"><strong>来源</strong>　{escape(q["source"])}</p></article>')
                continue
            if q['kind'] != '练习':
                continue
            number = q['qnum']
            prompt = math_text(q['text']).replace('___', '<span class="blank-print">　</span>')
            keys = '　'.join(f'第{j+1}空 <strong>{answer_text(k)}</strong>' for j, k in enumerate(q['keys']))
            sections.append(f'<article class="q" id="{slug}-q{number}"><h3>第 {number:02d} 题</h3>'
                            f'<div class="prompt">{prompt}</div><p class="small">{q.get("label", q["level"])} · {escape(q["purpose"])}</p>'
                            f'<details><summary>一级提示 · 关注条件</summary><p>{math_text(q["hints"][0])}</p></details>'
                            f'<details><summary>二级提示 · 推进一步</summary><p>{math_text(q["hints"][1])}</p></details>'
                            f'<details><summary>参考答案与解析</summary><p class="answer">{keys}</p>'
                            f'<p>{math_text(q["solution"])}</p><p><strong>常见误区</strong>　{math_text(q["mistake"])}</p></details>'
                            f'<p class="small"><strong>来源及改编</strong>　{escape(q["source"])}。'
                            '<a href="sources.html#references">资料索引</a></p></article>')
        sections.append('</section>')
    body = ('<main class="catalog guide"><a class="back" href="index.html">← 本章目录</a>'
            '<h1>第 4 章 · 老师教学指导</h1><p>先让学生独立作答并说明思路，再根据需要逐级给出提示。'
            '答案和解法在相应题目的详情中展开。课堂讨论关注学生如何发现、验证关系。</p>'
            f'<nav class="teacher-nav" aria-label="老师指导目录">{nav}</nav>' + ''.join(sections) + '</main>')
    write(OUT / 'teacher-guide.html', '数列 · 老师教学指导', body)


def catalog_and_sources():
    counts = []
    for lesson in LESSONS:
        counts.append(Counter(p['level'] for p in lesson['pages'] if p['kind'] in ('练习', '思考题')))
    total = sum((c for c in counts), Counter())
    question_count = sum(total.values())
    cards = ''.join(f'<a class="card" href="{l["slug"]}.html"><small>{i:02d} · 考纲 {l["ids"]} · {sum(c.values())} 题</small>'
                    f'<h2>{l["title"]}</h2><p>{l["sub"]}</p></a>' for i, (l, c) in enumerate(zip(LESSONS, counts), 1))
    chapter = ('<main class="catalog"><a class="back" href="../index.html">← 新课程总入口</a><header>'
               '<small>深国交 A1 数学 · 第 4 章</small><h1>数列</h1><p class="lead" lang="en">Sequences</p>'
               f'<p>{len(LESSONS)} 课 · {question_count} 道课堂练习</p></header>'
               f'<nav class="grid" aria-label="选择课件">{cards}</nav><h2 class="section-title">老师资料</h2>'
               '<div class="site-links"><a href="teacher-guide.html">教学指导、答案与分级提示</a>'
               '<a href="sources.html">考纲覆盖与教材来源</a></div><footer>每个课件均可独立离线打开。'
               '用方向键或按钮翻页，填写后按回车检查本题。</footer></main>')
    write(OUT / 'index.html', '第4章 · 数列', chapter)
    write(COURSE / 'index.html', '深国交 A1 数学 · 新课程',
          '<main class="catalog"><header><small>深国交 A1 · 数学课程</small><h1>课程目录</h1></header>'
          '<nav class="grid"><a class="card" href="04-sequences/index.html"><small>第 4 章 · Sequences</small>'
          f'<h2>数列</h2><p>{len(LESSONS)} 个课件 · {question_count} 道课堂练习</p></a></nav></main>')
    rows = ''.join(f'<tr><td><a href="{l["slug"]}.html">{i:02d} {l["title"]}</a></td><td>{l["ids"]}</td>'
                   f'<td>{l["goal"]}</td><td>{c["简单题"]} / {c["难题"]} / {c["复杂题"]}</td></tr>'
                   for i, (l, c) in enumerate(zip(LESSONS, counts), 1))
    refs = '../../reference/深国交A1入学数学/'
    body = ('<main class="catalog guide"><a class="back" href="index.html">← 本章目录</a>'
            '<h1>课次规划与资料说明</h1><p>依据 <a href="../../course-prompts/math-course-prompt.md">数学课程生成提示词</a> 与 '
            '<a href="../../course-prompts/scie-a1-math-syllabus.md">深国交 A1 数学考纲</a>，使用新教材规划第4章数列。</p>'
            '<h2>课程与完成标准</h2><div class="table-scroll"><table><thead><tr><th>课次</th><th>考纲</th><th>完成标准</th>'
            f'<th>简单 / 难 / 复杂</th></tr></thead><tbody>{rows}<tr><td>合计</td><td>4.1–4.5</td><td>{question_count} 道课堂题</td>'
            f'<td>{total["简单题"]} / {total["难题"]} / {total["复杂题"]}</td></tr></tbody></table></div>'
            '<h2>逐项覆盖</h2><ul><li>4.1 Find the nth term of a sequence：第1、6课。</li>'
            '<li>4.2 Arithmetic progressions：第2课。</li><li>4.3 Geometric progressions：第3课。</li>'
            '<li>4.4 Problems involving arithmetic or geometric progressions：第4课。</li>'
            '<li>4.5 Sequences not limited to AP and GP：第5、6、7课。</li></ul>'
            '<h2 id="references">资料索引</h2><ul>'
            f'<li><a href="{refs}A1教材/textbook3.md">教材3 Markdown</a> 与 <a href="{refs}A1教材/textbook3.pdf">教材3 PDF 原件</a>。'
            '第6–9讲，纸质页码53–85（PDF页46–78）：等差、等比、求和与递推，逐页阅读知识点、例题、变式及课后巩固。'
            '重点公式、符号及题目以原书图像校核。第6讲关于前项和最大值的公差条件为印刷错误，按 d&lt;0 修正。</li>'
            '<li><a href="../../reference/pdf/07-数列/第1讲　数列的概念及简单表示法.pdf">旧教材第1讲 数列的概念及简单表示法</a>：'
            '补充数列的基本概念、通项与递推表示、前项和的关系。</li>'
            '<li><a href="../../reference/pdf/07-数列/">旧版数列讲义及配套练习</a>。已参考原课件的'
            '<a href="../../courseware/04-sequences/sources.html">资料通读记录</a>并核对相关讲义的内容与考纲。'
            '实际增长、累计等教学引入题按考纲独立设计。</li></ul>'
            '<p>另检查教材1、2、4目录，基础训练题集和相关模拟题的数列内容。旧讲义与模拟题用于内容定位和补充对照，'
            '本次没有把所有交叉章节和整套模考试卷记作逐页通读。</p>'
            '<h2>选题与边界</h2><p>深国交历年真题及其直接改编题全部保留给后续模拟测验。课堂练习选自教材或独立设计，'
            '真题资料仅用于考纲和考试特点的对照。题目在老师指导逐题注明原题、改编题或新增题。一般递推选取累加、累乘、平移与倒数变换，'
            '教材第9讲的高阶特征方程、复杂系数递推和非线性变换留作后续选学。无穷等比级数纳入课程，依据历年题考查。'
            '单项和与期初期末的区别着重练习。</p><p>学生页的输入检查使用现有 Nerdamer 代数引擎，'
            '<a href="THIRD-PARTY-LICENSE.txt">第三方许可证</a>。自动检查最终答案，教师根据演算核对推理。</p></main>')
    write(OUT / 'sources.html', '数列 · 课次规划与资料说明', body)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for lesson in LESSONS:
        make_deck(lesson)
    teacher_guide()
    catalog_and_sources()
    shutil.copyfile(ENGINE / 'THIRD-PARTY-LICENSE.txt', OUT / 'THIRD-PARTY-LICENSE.txt')
    question_count = sum(p['kind'] in ('练习', '思考题') for lesson in LESSONS for p in lesson['pages'])
    print(f'Built {len(LESSONS)} lessons, {question_count} exercises and teacher guide: {OUT}')


if __name__ == '__main__':
    main()
