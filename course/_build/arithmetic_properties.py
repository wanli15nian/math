"""Formal statements for A1 textbook 3, lesson 6, pp. 53–54."""
import re

from sequences_data import L, PAIR_ASSUMPTIONS, PAIR_BODY, PAIR_FORMULAS, PAIR_TITLE


def math(expr):
    """Italic variables and upright digits, with the full index on one baseline."""
    expr = re.sub(r'[a-zA-Z]', r'<i>\g<0></i>', expr)
    expr = re.sub(r'_\[([^]]+)\]', r'<sub>\1</sub>', expr)
    return '<span class="symbol">' + expr.replace('＜', '&lt;').replace('²', '<sup>2</sup>') + '</span>'


def frac(a, b):
    return f'<span class="fraction"><span>{math(a)}</span><span>{math(b)}</span></span>'


def statement(label, premise, conclusion, kind='性质'):
    body = f'<div class="premise">{premise}</div><div class="callout">{conclusion}</div>'
    return dict(kind=kind, label=label, title='数学语言表达', body=body)


def formula(*terms):
    return '<div class="identity">' + ''.join(terms) + '</div>'


ap = f'设 {math("{a_[n]}")} 为等差数列'
with_d = f'{ap}，公差为 {math("d")}。'
with_sum = f'{ap}，前 {math("n")} 项和为 {math("S_[n]")}。'
both = f'{ap}，公差为 {math("d")}，前 {math("n")} 项和为 {math("S_[n]")}。'

LESSON = L('04-arithmetic-properties', '等差数列及前 n 项和的性质',
           '数学语言表达 · 等差数列的七条性质与前 n 项和的最值', '4.2',
           '等差数列的通项与前 n 项和', '', [
    dict(kind='性质', label='下标和与项和', title=PAIR_TITLE, body=PAIR_BODY),
    dict(kind='性质', label='下标和与中间项的数学表达', title='严格的数学语言表达：',
         body=f'<div class="ap-formal"><p>{PAIR_ASSUMPTIONS}</p>{PAIR_FORMULAS}</div>'),
    statement('等间隔取项',
              with_d + f'<p>设 {math("k, m")} 均为正整数。</p>',
              f'从第 {math("k")} 项起，下标每次增加 {math("m")} 所得的数列'
              + formula(math('a_[k],　a_[k+m],　a_[k+2m],　…'))
              + f'仍为等差数列，公差为 {math("md")}。'),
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
        label = f'{i:02d} · {page["label"]}'
        hidden = ' hidden' if i > 1 else ''
        sections.append(f'<section class="page"{hidden}><div class="tag">{page["kind"]} {label}</div>'
                        f'<h1>{page["title"]}</h1>{page["body"]}</section>')
        options.append(f'<option value="{i-1}">{label}</option>')
    return (f'<header><strong>基础过关 · {lesson["title"]}</strong>'
            '<a href="index.html">本章目录</a></header>'
            f'<main id="page" aria-live="polite">{"".join(sections)}</main>'
            '<footer><nav aria-label="翻页"><button id="prev">← 上一页</button>'
            '<button id="next">下一页 →</button></nav><div class="controls">'
            f'<select id="jump" aria-label="选择性质">{"".join(options)}</select>'
            '<span id="count"></span></div></footer>')
