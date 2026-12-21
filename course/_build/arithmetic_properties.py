"""Formal statements for A1 textbook 3, lesson 6, pp. 53–54."""
import re

from sequences_data import L, O, PAIR_ASSUMPTIONS, PAIR_BODY, PAIR_FORMULAS, PAIR_TITLE

FORMAL_TITLE = '严谨的数学语言表达'


def math(expr):
    """Italic variables and upright digits, with the full index on one baseline."""
    expr = re.sub(r'[a-zA-Z]', r'<i>\g<0></i>', expr)
    expr = re.sub(r'_\[([^]]+)\]', r'<sub>\1</sub>', expr)
    return '<span class="symbol">' + expr.replace('＜', '&lt;').replace('²', '<sup>2</sup>') + '</span>'


def frac(a, b):
    return f'<span class="fraction"><span>{math(a)}</span><span>{math(b)}</span></span>'


def statement(label, premise, conclusion, kind='性质'):
    body = f'<div class="premise">{premise}</div><div class="callout">{conclusion}</div>'
    return dict(kind=kind, label=label, title=FORMAL_TITLE, body=body)


def formula(*terms):
    return '<div class="identity">' + ''.join(terms) + '</div>'


def sampling_diagram(extracted=False):
    step = 3 if extracted else 1
    indices = range(step, 13, step)
    delta = '+3d' if extracted else '+d'
    label = ('第 3、6、9、12 项，相邻两项相差 3d。' if extracted else
             '从第一项到第十二项，每一步加 d。标出第 3、6、9、12 项。')
    cells = []
    for i in indices:
        selected = ' class="selected"' if i % 3 == 0 else ''
        cells.append(f'<span{selected}>a<sub>{i}</sub></span>')
        if i < 12:
            cells.append(f'<span class="step">{delta}</span>')
    kind = 'extracted' if extracted else 'original'
    return f'<div class="sampling {kind} formula" role="img" aria-label="{label}">' + ''.join(cells) + '</div>'


def sampling_question():
    prompt = (sampling_diagram()
              + '<p>每 3 项抽取 1 项，抽出的项还成等差数列吗？</p>')
    solution = (sampling_diagram(extracted=True)
                + '<p>从 a₃ 到 a₆，连续加了 3 次 d。往后每次也都加 3d。</p>'
                  '<p>所以抽出的项仍成等差数列，公差为 <strong>3d</strong>。</p>')
    return O('每 3 项抽取 1 项', prompt, solution, '等间隔取项',
             short_answer='仍成等差数列，公差为 3d。')


def segment_question():
    def term(i):
        return f'<span class="place-{(i-1) % 3}">a<sub>{i}</sub></span>'

    groups = []
    for j, total in enumerate(('S₃', 'S₆ − S₃', 'S₉ − S₆', 'S₁₂ − S₉')):
        terms = ' + '.join(term(i) for i in range(3*j + 1, 3*j + 4))
        groups.append(f'<div><span>第 {j+1} 段</span><div class="formula">{terms}</div>'
                      f'<span class="formula">{total}</span></div>')
    prompt = ('<p>原等差数列的公差为 d。</p>'
              '<div class="segments">' + ''.join(groups) + '</div>'
              '<p>各段的和成等差数列吗？公差是多少？</p>')
    moves = ''.join(f'<div class="sampling formula">{term(i)}<span class="step">+3d</span>{term(i+3)}</div>'
                    for i in range(1, 4))
    solution = ('<p>从第一段到第二段，三项各加 3d。</p>'
                f'<div class="segment-moves">{moves}</div>'
                '<p>段和的变化量为 <strong>3d + 3d + 3d = 9d</strong>。</p>'
                '<p>所以各段的和成等差数列，公差为 <strong>9d</strong>。</p>')
    return O('每 3 项加在一起', prompt, solution, '等长分段的和',
             short_answer='各段的和成等差数列，公差为 9d。')


ap = f'设 {math("{a_[n]}")} 为等差数列'
with_d = f'{ap}，公差为 {math("d")}。'
with_sum = f'{ap}，前 {math("n")} 项和为 {math("S_[n]")}。'
both = f'{ap}，公差为 {math("d")}，前 {math("n")} 项和为 {math("S_[n]")}。'

LESSON = L('04-arithmetic-properties', '等差数列及前 n 项和的性质',
           '先看图理解规律，再用数学语言表述等差数列的性质与前 n 项和的最值。', '4.2',
           '等差数列的通项与前 n 项和', '', [
    dict(kind='讲解', label='下标和与项和', title=PAIR_TITLE, body=PAIR_BODY),
    dict(kind='性质', label='下标和与中间项的数学表达', title=FORMAL_TITLE,
         body=f'<div class="ap-formal"><p>{PAIR_ASSUMPTIONS}</p>{PAIR_FORMULAS}</div>'),
    sampling_question(),
    statement('等间隔取项',
              with_d + f'<p>设 {math("k, m")} 均为正整数。</p>',
              f'从第 {math("k")} 项起，下标每次增加 {math("m")} 所得的数列'
              + formula(math('a_[k],　a_[k+m],　a_[k+2m],　…'))
              + f'仍为等差数列，公差为 {math("md")}。'),
    segment_question(),
    statement('等长分段的和',
              both + f'<p>设 {math("m")} 为正整数。</p>',
              f'从首项起，每 {math("m")} 项分为一段。各段的和'
              + formula(math('S_[m],　S_[2m] − S_[m],　S_[3m] − S_[2m],　…'))
              + f'组成等差数列，公差为 {math("m²d")}。'),
    statement('前 2n−1 项的和',
              with_sum,
              f'对任意正整数 {math("n")}，有'
              + formula(math('S_[2n−1] = (2n − 1)a_[n]'))),
    statement('前 n 项的平均数',
              both,
              f'数列 <span class="means">{math("{")}{frac("S_[n]", "n")}{math("}")}</span>'
              f' 是首项为 {math("a_[1]")}、公差为 {frac("d", "2")} 的等差数列。'
              + formula(frac('S_[n]', 'n'), math(' = a_[1] + (n − 1) '), frac('d', '2'))),
    statement('两数列的项比与和比',
              f'设 {math("{a_[n]}")} 和 {math("{b_[n]}")} 都是等差数列，'
              f'<br>前 {math("n")} 项和分别为 {math("S_[n]")} 和 {math("T_[n]")}。',
              f'对任意正整数 {math("n")}，若 {math("b_[n] ≠ 0")}，则'
              + formula(frac('a_[n]', 'b_[n]'), ' = ', frac('S_[2n−1]', 'T_[2n−1]'))),
    statement('前 n 项和的最值',
              both.replace('为等差数列', '为无穷等差数列') + f'<p>其中 {math("n")} 取遍所有正整数。</p>',
              f'<p>若 {math("a_[1] > 0")}，{math("d ＜ 0")}，则 {math("S_[n]")} 存在<strong>最大值</strong>。</p>'
              f'<p>若 {math("a_[1] ＜ 0")}，{math("d > 0")}，则 {math("S_[n]")} 存在<strong>最小值</strong>。</p>'),
])
LESSON['first_page'] = 1


CSS = """
.deck main{padding-block:clamp(24px,7vh,96px)}
.page{font-size:clamp(23px,min(2.3vw,3.8vh),34px);line-height:1.8}
.page h1{font-size:1.55em;margin:.25em 0 .86em}
.page .tag{font-size:clamp(16px,1.35vw,21px);margin:0;letter-spacing:.05em}
.page .premise{margin-bottom:1em;text-wrap:pretty}
.page p{margin:.28em 0}
.page .callout{padding:.8em 1.12em;margin:0;line-height:1.95;text-wrap:pretty}
.page .callout strong{color:#105d50}
.page .callout [lang=en]{font:normal .84em Cambria,serif}
.symbol,.identity,.means{font-family:Cambria,"Times New Roman",serif;white-space:nowrap}
.symbol{font-size:1.12em;line-height:1.2}
.symbol i{font-family:"Times New Roman",serif}
.identity{display:flex;align-items:center;justify-content:center;gap:.22em;
          line-height:1.4;margin:.5em 0;font-size:1.21em}
.identity:last-child{margin-bottom:.15em}
.identity>.symbol{font-size:1.07em}
.means{display:inline-flex;align-items:center;vertical-align:middle;line-height:1}
.means>.symbol{font-size:2.15em;font-weight:300}
.page .fraction{font-size:.95em}
.fraction .symbol{font-size:1em}
@media(max-width:800px){
 .page{font-size:clamp(17px,3.85vw,23px)}
 .page .callout{padding:.78em .75em}
 .page .identity{font-size:clamp(16px,4.6vw,26px);column-gap:.15em}
 .page .callout [lang=en]{white-space:nowrap}
 .deck main{padding:clamp(18px,5vh,48px) 16px;scrollbar-gutter:auto}
 .deck header{font-size:13px}
}
@media(max-width:520px){
 .page .identity:has(>.symbol:only-child){font-size:clamp(17px,5vw,25px)}
 .page .callout p{text-wrap:balance}
 .page .callout strong{white-space:nowrap}
 .page .premise{text-wrap:balance}
 .deck footer{justify-content:center}
 .deck .controls{justify-content:center}
 .deck select{max-width:70vw}
}
.deck main:has(.page:not([hidden]) :is(.ap-pairs,.ap-formal)){padding-block:clamp(16px,3vh,36px)}
.page:has(.ap-pairs,.ap-formal) h1{margin:.22em 0 .45em}
.page:has(.ap-pairs) .callout{padding:.35em .8em;margin-top:.3em;line-height:1.6}
.page .pair-mean{margin:.5em 0;font-size:1.15em}
.sampling{display:grid;align-items:center;gap:.28em;text-align:center;
          font-size:clamp(18px,2vw,27px);margin:1.3em 0 1em}
.sampling.original{grid-template-columns:repeat(11,auto 1fr) auto}
.sampling.extracted{grid-template-columns:repeat(3,auto 1fr) auto;max-width:26em;
                    margin:.65em 0;font-size:1.1em}
.sampling>span{white-space:nowrap}
.sampling .selected{background:#fbe7cd;color:#914318;font-weight:600;
                    padding:0 .15em;border-radius:.18em}
.sampling .step{position:relative;bottom:.52em;color:var(--accent);font-size:.77em;
                padding-bottom:.23em;line-height:1;border-bottom:2px solid currentColor}
.sampling .step::after{content:"";position:absolute;right:-1px;bottom:-1px;transform:translateY(50%);
                       border-left:.43em solid currentColor;border-block:.24em solid transparent}
.deck main:has(.sampling-page:not([hidden])){padding-block:clamp(14px,4vh,42px)}
.sampling-page h1{margin-bottom:.25em}
.sampling-page .explore-answer{margin-top:.8em;padding-top:.45em}
.sampling-page .callout{margin-top:.6em;padding:.25em .85em .4em;line-height:1.6}
.sampling-page .callout p{font-size:.92em}
.segments{display:grid;grid-template-columns:repeat(4,1fr);margin:.65em 0;text-align:center}
.segments>div+div{border-left:1px solid #c3d4cc}
.segments>div>span:first-child{color:var(--muted);font-size:.74em}
.segments>div>.formula{white-space:nowrap}
.segments>div>div{margin:.12em 0}
.segments>div>span.formula{font-size:.9em;color:var(--accent)}
.place-0,.place-1,.place-2{display:inline-block;line-height:1.5;padding:0 .18em;border-radius:.16em}
.place-0{color:#21598c;background:#e2eef9}
.place-1{color:#6c4283;background:#f0e6f6}
.place-2{color:#914318;background:#fbe7cd}
.segment-moves{display:flex;justify-content:space-between;gap:1.2em;margin:.65em 0}
.segment-moves .sampling{grid-template-columns:auto 1fr auto;margin:0;width:8em;font-size:1.05em}
.page:has(.segments){font-size:clamp(19px,min(2vw,3.3vh),31px)}
.page:has(.segments) .callout strong{white-space:nowrap}
.page:has(.segments) .explore-answer{margin-top:.4em;padding-top:.22em}
.page:has(.segments) .callout{margin-top:.28em}
.page:has(.segments) p{margin:.18em 0;line-height:1.48}
.page:has(.segments) .segments{margin:.38em 0;line-height:1.55}
@media(max-height:760px){
 .page:has(.segments) .segment-moves{margin:.4em 0}
 .page:has(.segments) .callout p{text-wrap:pretty}
}
.deck main:has(.page:not([hidden]) .segments){padding-block:clamp(12px,2.5vh,28px)}
@media(max-width:800px){
 .page:has(.segments){font-size:clamp(16px,4.55vw,21px)}
 .segments{gap:.32em;grid-template-columns:1fr}
 .segments>div{display:grid;grid-template-columns:20% 48% 32%;align-items:center}
 .segments>div+div{border-left:0}
 .segments>div>div{margin:0}
 .segment-moves{gap:.65em;font-size:clamp(13px,3.6vw,19px)}
 .segment-moves .sampling{gap:.18em}
}
@media(max-width:380px){
 .segment-moves{gap:.42em;font-size:12px}
 .segment-moves .sampling{gap:.1em}
}
.teacher-card .sampling.original{font-size:clamp(16px,1.6vw,21px)}
@media(max-width:800px){
 .sampling.original{grid-template-columns:repeat(6,auto 1fr);row-gap:1em;font-size:clamp(15px,4.4vw,22px)}
 .sampling.extracted{font-size:clamp(15px,4.4vw,22px)}
 .sampling-page .callout{padding-inline:.5em}
}
@media(max-width:380px){
 .sampling{column-gap:.15em}
 .teacher-card .sampling.original{font-size:14px}
}
.page .ap-formal .callout{padding-block:.35em;margin:.8em 0}
@media(min-width:701px) and (max-height:850px){
 .page:has(.ap-pairs,.ap-formal){font-size:clamp(20px,2vw,24px)}
 .page:has(.ap-pairs,.ap-formal) h1{font-size:34px}
 .page .ap-pairs{grid-template-rows:1.65em auto;line-height:1.25;margin:.2em 0}
}
@media(max-width:700px){
 .page:has(.ap-pairs,.ap-formal) h1{font-size:clamp(21px,6vw,30px)}
 .page .ap-identities{font-size:clamp(15px,5vw,23px)}
 .page .ap-formal .callout{padding-inline:.4em}
}
@media(max-height:600px){.deck main{padding-block:12px}.page h1{margin-bottom:.4em}}
@media print{
 .deck{display:block;height:auto}
 .deck main{overflow:visible;padding:0}
 .page,.page[hidden]{display:block!important;break-after:page}
 .page:last-child{break-after:auto}
}
"""

SCRIPT = """
const pages = Array.from(document.querySelectorAll('.page'));
const jump = document.getElementById('jump');
const prev = document.getElementById('prev');
const next = document.getElementById('next');
let index;
function show(i) {
  index = Math.max(0, Math.min(pages.length - 1, Math.trunc(i)));
  pages.forEach((page, j) => page.hidden = j !== index);
  const teacher = document.getElementById('teacher-link');
  teacher.hash = teacher.dataset.slug + (pages[index].querySelector('details') ? '-p' + (index + 1) : '');
  jump.selectedIndex = index;
  prev.disabled = index === 0;
  next.disabled = index === pages.length - 1;
  document.getElementById('count').textContent = (index + 1) + ' / ' + pages.length;
  document.getElementById('page').scrollTop = 0;
  history.replaceState(null, '', '#page=' + (index + 1));
}
function fromHash() {
  show((Number(new URLSearchParams(location.hash.slice(1)).get('page')) || 1) - 1);
}
prev.onclick = () => show(index - 1);
next.onclick = () => show(index + 1);
jump.onchange = () => show(jump.selectedIndex);
document.addEventListener('keydown', e => {
  if (e.target === jump || e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.key === 'ArrowLeft') show(index - 1);
  if (e.key === 'ArrowRight') show(index + 1);
});
window.addEventListener('hashchange', fromHash);
fromHash();
"""


def render(lesson):
    sections, options = [], []
    for i, page in enumerate(lesson['pages'], 1):
        if page['kind'] == '思考题':
            label = page['title']
            tag = f'思考题 · {page["purpose"]}'
            body = (page['text'] + '<details class="explore-answer"><summary>查看答案</summary>'
                    f'<div class="callout">{page["solution"]}</div></details>')
            extra = ' sampling-page'
        else:
            label = page['label']
            tag = label
            body, extra = page['body'], ''
        hidden = ' hidden' if i > 1 else ''
        sections.append(f'<section class="page{extra}"{hidden}><div class="tag">{tag}</div>'
                        f'<h1>{page["title"]}</h1>{body}</section>')
        options.append(f'<option value="{i-1}">{i:02d} · {label}</option>')
    return (f'<header><strong>基础过关 · {lesson["title"]}</strong>'
            '<nav><a href="index.html">本章目录</a>'
            f'<a id="teacher-link" data-slug="{lesson["slug"]}" href="?answers=1" target="_blank" rel="noopener">老师入口 ↗</a></nav></header>'
            f'<main id="page" aria-live="polite">{"".join(sections)}</main>'
            '<footer><nav aria-label="翻页"><button id="prev">← 上一页</button>'
            '<button id="next">下一页 →</button></nav><div class="controls">'
            f'<select id="jump" aria-label="选择页面">{"".join(options)}</select>'
            '<span id="count"></span></div></footer>')
