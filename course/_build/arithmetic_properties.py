"""Formal statements for A1 textbook 3, lesson 6, pp. 53–54."""
import re

from sequences_data import L, O, PAIR_ASSUMPTIONS, PAIR_BODY, PAIR_FORMULAS, PAIR_TITLE, blank_page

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

    groups, identities = [], []
    for j, total in enumerate(('S₃', 'S₆ − S₃', 'S₉ − S₆', 'S₁₂ − S₉')):
        terms = ' + '.join(term(i) for i in range(3*j + 1, 3*j + 4))
        groups.append(f'<div><span>第 {j+1} 段</span><div class="formula">{terms}</div></div>')
        identities.append(f'<span>{terms}</span><span>=</span><span>{total}</span>')
    prompt = (sampling_diagram()
              + '<p>各段的和成等差数列吗？公差是多少？</p>'
              '<div class="segments">' + ''.join(groups) + '</div>')
    moves = ''.join(f'<div class="sampling formula">{term(i)}<span class="step">+3d</span>{term(i+3)}</div>'
                    for i in range(1, 4))
    solution = ('<div class="segment-answer"><div><p>从第一段到第二段，三项各加 3d。</p>'
                f'<div class="segment-moves">{moves}</div>'
                '<p>段和的变化量为 <strong>3 × 3d = 9d</strong>。</p>'
                '<p>所以各段的和成等差数列，公差为 <strong>9d</strong>。</p></div>'
                '<div><p>用前 n 项和表示各段的和</p>'
                '<div class="segment-identities formula">' + ''.join(identities) + '</div></div></div>')
    return O('每 3 项加在一起', prompt, solution, '等长分段的和',
             short_answer='各段的和成等差数列，公差为 9d。')


def middle_term_question():
    diagram = (
        '<div class="odd-terms" role="img" aria-label="等差数列的前 2n−1 项首尾配对，第 n 项为中间项，左右各有 n−1 项。">'
        '<span class="outer-pair"></span><span class="inner-pair"></span>'
        '<span>a<sub>1</sub></span><span>…</span><span>a<sub>n−1</sub></span>'
        '<span class="middle-term">a<sub>n</sub></span>'
        '<span>a<sub>n+1</sub></span><span>…</span><span>a<sub>2n−1</sub></span>'
        '<span class="side-count">n − 1 项</span><span class="middle-label">中间项</span>'
        '<span class="side-count">n − 1 项</span></div>')
    prompt = (diagram + '<p>在等差数列中，已知 <span class="formula">a<sub>n</sub></span>，'
              '<span class="formula">S<sub>2n−1</sub> = ?</span></p>')
    solution = ('<p><strong>a<sub>n</sub> 就是这 2n−1 项的平均数。</strong></p>'
                '<p>首尾配对，每一对的平均数都是 a<sub>n</sub>，剩下的中间项也正好是 a<sub>n</sub>。</p>'
                '<div class="odd-result formula">S<sub>2n−1</sub> = 项数 × 平均数 = (2n − 1) × a<sub>n</sub></div>')
    return O('只知道中间项，能求出总和吗？', prompt, solution, '前 2n−1 项的和',
             short_answer='S₂ₙ₋₁＝(2n−1)aₙ。')


def ratio_question():
    prompt = ('<p class="ratio-question">两个等差数列的第 4 项分别是 3 和 5。</p>'
              '<p>它们的前 7 项和之比是多少？</p>')
    factor = f'<span class="common-factor">{math("(2n − 1)")}</span>'
    expanded = (f'<span class="fraction"><span>{factor}{math("a_[n]")}</span>'
                f'<span>{factor}{math("b_[n]")}</span></span>')
    solution = ('<p>第 4 项就是前 7 项的平均数。</p>'
                '<div class="ratio-example formula">(<span class="common-factor">7</span> × 3) ∶ '
                '(<span class="common-factor">7</span> × 5) = <strong>3 ∶ 5</strong></div>'
                f'<p>同样，各取前 {math("2n−1")} 项，中间项分别为 {math("a_[n]")} 和 {math("b_[n]")}。</p>'
                f'<p>把这两组数的和分别记作 {math("S_[2n−1]")} 和 {math("T_[2n−1]")}。当 {math("b_[n] ≠ 0")} 时，</p>'
                + formula(frac('S_[2n−1]', 'T_[2n−1]'), ' = ', expanded, ' = ', frac('a_[n]', 'b_[n]'))
                + '<p>约去相同的项数，就得到中间项的比。</p>')
    return O('从中间项的比到和的比', prompt, solution, '两数列的项比与和比',
             short_answer='前 7 项和之比为 3 ∶ 5。')


def mean_question():
    prompt = (f'<p class="mean-question">{both}</p>'
              f'<p>平均数数列 {mean_sequence} 是等差数列吗？<span class="mean-followup">通项公式是？</span></p>')
    derivation = (formula(math('S_[n] = na_[1] + '), frac('n(n − 1)', '2'), math('d'))
                  + f'<p>两边同除以 {math("n")}，得</p>'
                  + formula(frac('S_[n]', 'n'), math(' = a_[1] + (n − 1) '), frac('d', '2'))
                  + f'<p>成等差数列，首项为 {math("a_[1]")}，公差为 {frac("d", "2")}。</p>')
    example = ('<p>以 2，4，6，8，10，… 为例。</p>'
               '<p>平均数就在首项和末项的正中间。</p>'
               '<div class="mean-lines" role="img" aria-label="前四项从 2 到 8，平均数是 5。前五项从 2 到 10，平均数是 6。">'
               '<span>前 4 项</span><div><span>2</span><b>5</b><span>8</span></div>'
               '<span>前 5 项</span><div><span>2</span><b>6</b><span>10</span></div></div>'
               '<p>首项不动，末项增加 2，平均数就增加 <strong>1</strong>。</p>')
    solution = f'<div class="mean-answer"><div>{derivation}</div><div>{example}</div></div>'
    return O('前 n 项的平均数', prompt, solution, '前 n 项的平均数',
             short_answer='是。Sₙ/n = a₁ + (n − 1)d/2。')


def maximum_question():
    terms = (5, 3, 1, -1, -3, -5)
    steps = ['<div style="--sum:0"><span>0</span></div>']
    row = ['<span>a<sub>n</sub></span>']
    total = 0
    for i, term in enumerate(terms, 1):
        total += term
        direction = 'up' if term > 0 else 'down'
        steps.append(f'<div class="{direction}" style="--sum:{total};--size:{abs(term)}">'
                     f'<span>S<sub>{i}</sub> = {total}</span><b></b></div>')
        row.append(f'<span class="{direction}">{str(term).replace("-", "−")}</span>')
    prompt = (f'<p>已知等差数列的 {math("a_[1] = 5")}，{math("d = −2")}。</p>'
              f'<p>问 {math("S_[n]")} 的最大值是多少？</p>'
              '<div class="sum-stairs" role="img" aria-label="下方各项依次为 5、3、1、负 1、负 3、负 5，'
              '对应的前 n 项和依次为 5、8、9、8、5、0。">'
              + ''.join(steps) + '<div class="sum-terms">' + ''.join(row) + '<span>…</span></div></div>')
    solution = ('<p>前三项都是正数，和越来越大。</p>'
                '<p>从第 4 项起都是负数，和越来越小。</p>'
                '<p>所以最大值是 <strong>S₃ = 5 + 3 + 1 = 9</strong>。</p>')
    return O('前 n 项和的最大值', prompt, solution, '前 n 项和的最大值',
             short_answer='最大值为 9，在 n = 3 时取得。')


ap = f'设 {math("{a_[n]}")} 为等差数列'
with_d = f'{ap}，公差为 {math("d")}。'
with_sum = f'{ap}，前 {math("n")} 项和为 {math("S_[n]")}。'
both = f'{ap}，公差为 {math("d")}，前 {math("n")} 项和为 {math("S_[n]")}。'
mean_sequence = f'<span class="means">{math("{")}{frac("S_[n]", "n")}{math("}")}</span>'

LESSON = L('04-arithmetic-properties', '等差数列性质',
           '先看图理解规律，再用数学语言表述等差数列的性质与前 n 项和的最值。', '4.2',
           '等差数列的通项与前 n 项和', '', [
    dict(kind='讲解', label='下标和与项和', title=PAIR_TITLE, body=PAIR_BODY),
    dict(kind='性质', label='下标和与中间项的数学表达', title=FORMAL_TITLE,
         body=f'<div class="ap-formal"><p>{PAIR_ASSUMPTIONS}</p>{PAIR_FORMULAS}</div>'),
    blank_page(),
    sampling_question(),
    statement('等间隔取项',
              with_d + f'<p>设 {math("k, m")} 均为正整数。</p>',
              f'从第 {math("k")} 项起，下标每次增加 {math("m")} 所得的数列'
              + formula(math('a_[k],　a_[k+m],　a_[k+2m],　…'))
              + f'仍为等差数列，公差为 {math("md")}。'),
    blank_page(),
    segment_question(),
    statement('等长分段的和',
              both + f'<p>设 {math("m")} 为正整数。</p>',
              f'从首项起，每 {math("m")} 项分为一段。各段的和'
              + formula(math('S_[m],　S_[2m] − S_[m],　S_[3m] − S_[2m],　…'))
              + f'组成等差数列，公差为 {math("m²d")}。'),
    blank_page(),
    middle_term_question(),
    statement('前 2n−1 项的和',
              with_sum,
              f'对任意正整数 {math("n")}，有'
              + formula(math('S_[2n−1] = (2n − 1)a_[n]'))),
    blank_page(),
    ratio_question(),
    statement('两数列的项比与和比',
              f'设 {math("{a_[n]}")} 和 {math("{b_[n]}")} 都是等差数列，'
              f'<br>前 {math("n")} 项和分别为 {math("S_[n]")} 和 {math("T_[n]")}。',
              f'对任意正整数 {math("n")}，若 {math("b_[n] ≠ 0")}，则'
              + formula(frac('a_[n]', 'b_[n]'), ' = ', frac('S_[2n−1]', 'T_[2n−1]'))),
    blank_page(),
    mean_question(),
    statement('前 n 项的平均数',
              both,
              f'数列 {mean_sequence}'
              f' 是首项为 {math("a_[1]")}、公差为 {frac("d", "2")} 的等差数列。'
              + formula(frac('S_[n]', 'n'), math(' = a_[1] + (n − 1) '), frac('d', '2'))),
    blank_page(),
    maximum_question(),
    statement('前 n 项和的最值',
              both.replace('为等差数列', '为无穷等差数列') + f'<p>其中 {math("n")} 取遍所有正整数。</p>',
              f'<p>若 {math("a_[1] > 0")}，{math("d ＜ 0")}，则 {math("S_[n]")} 存在<strong>最大值</strong>。</p>'
              f'<p>若 {math("a_[1] ＜ 0")}，{math("d > 0")}，则 {math("S_[n]")} 存在<strong>最小值</strong>。</p>'),
])
LESSON['first_page'] = 1


CSS = """
.page[hidden]{display:none}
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
.mean-followup{white-space:nowrap}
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
.odd-terms{display:grid;grid-template-columns:repeat(14,minmax(0,1fr));grid-template-rows:1.7em auto auto;
           align-items:center;text-align:center;max-width:29em;margin:.8em 0;
           font:1.22em/1.55 Cambria,"Microsoft YaHei",serif}
.odd-terms>span{grid-column:span 2;white-space:nowrap}
.odd-terms .outer-pair,.odd-terms .inner-pair{grid-area:1/2/2/14;border:2px solid var(--accent);
            border-bottom:none;border-radius:.35em .35em 0 0;align-self:end;height:100%}
.odd-terms .inner-pair{grid-column:6/10;height:45%}
.odd-terms .middle-term{background:#fbe7cd;border-radius:.2em;color:#914318;justify-self:center;
                        padding:0 .55em;font-weight:600}
.odd-terms .middle-label,.odd-terms .side-count{font-size:.7em;margin-top:.4em}
.odd-terms .middle-label{color:#914318;font-weight:600}
.odd-terms .side-count{grid-column:span 6;border-top:2px solid #83a99c;color:var(--accent)}
.odd-result{font-size:1.06em;margin:.2em 0}
.page:has(.odd-terms,.ratio-question,.mean-question){font-size:clamp(17px,min(2.25vw,3.25vh),32px)}
.deck main:has(.page:not([hidden]) :is(.ratio-question,.mean-question)){padding-block:clamp(10px,1.8vh,22px)}
.page:has(.ratio-question,.mean-question){line-height:1.55}
.page:has(.ratio-question,.mean-question) .explore-answer{margin-top:.5em;padding-top:.25em}
.ratio-example{text-align:center;font-size:1.18em}
.common-factor{color:#914318;background:#fbe7cd;border-radius:.15em;padding:0 .08em}
.common-factor .symbol{font-size:1em}
.mean-answer{display:grid;grid-template-columns:1fr 1.15fr;gap:1.6em;margin:.65em 0;line-height:1.55}
.page .mean-answer{font-size:clamp(15px,min(.78em,1.82vw),20px)}
.page .mean-answer p{font-size:1em;margin:0}
.mean-answer>div{display:grid;grid-template-rows:auto auto 1fr auto;align-items:center;gap:.65em}
.mean-answer .identity,.page .mean-answer .identity{justify-content:flex-start;font-size:1.12em;margin:0}
.mean-answer>div+div{border-left:1px solid #b2cabe;padding-left:1.6em}
.mean-answer>div>p:last-child{align-content:center;min-height:2.3em;text-wrap:pretty}
.mean-lines{display:grid;grid-template-columns:max-content 1fr;align-items:center;
            gap:.65em 1.4em;margin:.35em 1em .35em 0}
.mean-lines>div{display:grid;grid-template-columns:0 1fr 0 1fr 0;align-items:center;line-height:1.35}
.mean-lines>div:first-of-type{width:75%}
.mean-lines>div::before,.mean-lines>div::after{content:"";border-top:2px solid #83a99c;margin:0 .86em}
.mean-lines>div::after{order:2}
.mean-lines>div>*{width:1.5em;justify-self:center;text-align:center}
.mean-lines>div>span:first-child{order:-1}
.mean-lines>div>span:last-child{order:3}
.mean-lines b{order:1;color:#914318;background:#fbe7cd;border-radius:.2em}
@media(max-width:740px){
 .mean-answer{grid-template-columns:1fr;gap:.6em;margin:.3em 0}
 .mean-answer>div{gap:.4em}
 .mean-answer>div>p:last-child{min-height:0}
 .mean-answer>div+div{border-left:0;border-top:1px solid #b2cabe;padding:.6em 0 0}
 .mean-lines{margin-block:.2em;gap:.38em 1.4em}
 .page:has(.mean-question)>p{margin:.15em 0}
 .mean-answer>div>p:last-child{text-wrap:balance}
}
@media(max-width:470px){.mean-followup{display:block}}
.deck main:has(.page:not([hidden]) .sum-stairs){padding-block:clamp(12px,2.5vh,32px)}
.page:has(.sum-stairs){line-height:1.5;font-size:clamp(17px,min(2.1vw,2.94vh),31px)}
.page:has(.sum-stairs) h1{font-size:1.35em;margin:.1em 0}
.page:has(.sum-stairs)>p{margin:.1em 0}
.page:has(.sum-stairs) .explore-answer{margin-top:.35em;padding-top:.28em}
.page:has(.sum-stairs) .callout p{margin:.16em 0}
.sum-stairs{display:grid;--cols:.66fr repeat(6,1fr) .38fr;grid-template-columns:var(--cols);
            --unit:.84em;grid-template-rows:calc(9 * var(--unit) + 2em) auto;
            margin:.45em 0 .25em;max-width:42em;font:1em/1.2 Cambria,serif;text-align:center}
.sum-stairs>div:not(.sum-terms){position:relative;align-self:end;bottom:calc(var(--sum) * var(--unit));
                border-top:2px solid #426965}
.sum-stairs>div:not(.sum-terms)>span{position:absolute;inset:auto 0 .32em;white-space:nowrap}
.sum-stairs .up{--color:#087664}
.sum-stairs .down{--color:#ae4917}
.sum-stairs b{position:absolute;left:-1px;width:2px;height:calc(var(--size) * var(--unit));
              background:currentColor;color:var(--color)}
.sum-stairs .up b{top:-2px}
.sum-stairs .down b{bottom:0}
.sum-stairs b::after{content:"";position:absolute;left:50%;transform:translateX(-50%);
                     border-inline:.24em solid transparent}
.sum-stairs .up b::after{top:0;border-bottom:.4em solid}
.sum-stairs .down b::after{bottom:0;border-top:.4em solid}
.sum-terms{display:grid;grid-column:1/-1;grid-template-columns:var(--cols);margin-top:.7em}
.sum-terms span{color:var(--color);font-size:1.13em;font-weight:600}
.sum-terms span:first-child{font-style:italic;font-weight:400}
@media(max-width:680px){
 .sum-stairs{font-size:clamp(12px,3.7vw,19px);--unit:1.1em}
 .sum-stairs span{word-spacing:-.13em}
 .deck main:has(.page:not([hidden]) .sum-stairs){padding-block:12px}
 .page:has(.sum-stairs) .callout{line-height:1.45;padding-block:.25em}
}
.page:has(.odd-terms)>p .formula{font-size:1.15em;white-space:nowrap}
@media(max-width:550px){
 .page:has(.ratio-question,.mean-question) .callout{padding:.28em .68em;line-height:1.45}
 .page:has(.ratio-question)>p{text-wrap:balance}
 .odd-terms{font-size:clamp(15px,4.7vw,21px)}
 .odd-terms .middle-label,.odd-terms .side-count{font-size:.8em}
 .odd-result{font-size:clamp(13px,4vw,19px)}
 .page:has(.odd-terms,.mean-question) h1{font-size:clamp(20px,6vw,30px)}
}
@media(max-width:370px) and (max-height:740px){
 .deck main:has(.page:not([hidden]) .mean-question){padding-block:6px}
 .page:has(.mean-question){font-size:16px;line-height:1.35}
 .page:has(.mean-question) .explore-answer{margin-top:.35em;padding-top:.14em}
 .page:has(.mean-question) .callout{margin-top:.25em;line-height:1.35}
 .mean-answer{margin:0;gap:.35em;line-height:1.35}
 .page .mean-answer{font-size:14px}
 .mean-answer>div:last-child p:last-child{letter-spacing:-.02em;word-spacing:-.18em}
 .mean-answer>div{gap:.28em}
 .mean-answer>div+div{padding-top:.35em}
}
.segments{display:grid;grid-template-columns:repeat(4,1fr);margin:.65em 0;text-align:center}
.segments>div+div{border-left:1px solid #c3d4cc}
.segments>div>span:first-child{color:var(--muted);font-size:.74em}
.segments>div>.formula{white-space:nowrap}
.segments>div>div{margin:.12em 0}
.segment-answer{display:grid;grid-template-columns:1.35fr 1fr;gap:1em;padding:.35em 0}
.segment-answer>div+div{border-left:1px solid #c3d4cc;padding-left:1em}
.segment-identities{display:grid;grid-template-columns:max-content auto 1fr;align-items:center;
                    white-space:nowrap;gap:.2em .45em;margin-top:.28em;line-height:1.38}
.segment-identities>span:nth-child(3n+1){text-align:right}
.segment-identities>span:nth-child(3n){color:var(--accent)}
.segment-identities [class^="place-"]{background:none;padding:0;line-height:inherit}
.place-0,.place-1,.place-2{display:inline-block;line-height:1.5;padding:0 .18em;border-radius:.16em}
.place-0{color:#21598c;background:#e2eef9}
.place-1{color:#6c4283;background:#f0e6f6}
.place-2{color:#914318;background:#fbe7cd}
.segment-moves{display:flex;justify-content:space-between;gap:.8em;margin:.65em 0}
.segment-moves .sampling{grid-template-columns:auto 1fr auto;margin:0;width:7em;font-size:1em}
.page:has(.segments) .original{margin:.85em 0 .55em}
.page:has(.segments){font-size:clamp(19px,min(2vw,3.3vh),31px)}
.page:has(.segments) .callout strong{white-space:nowrap}
.page:has(.segments) .explore-answer{margin-top:.4em;padding-top:.22em}
.page:has(.segments) .callout{margin-top:.28em}
.page:has(.segments) p{margin:.18em 0;line-height:1.48}
.page:has(.segments) .segments{margin:.38em 0;line-height:1.55}
.page:has(.segments) .original+p{margin:.65em 0}
@media(min-width:801px){
 .deck main:has(.page:not([hidden]) .segments){padding-inline:4vw}
 .page:has(.segments){max-width:1240px}
 .page:has(.segments) .callout{padding-inline:1em}
 .segment-moves .sampling{width:31%}
 .page:has(.segments):not(:has(details[open])) .original+p{margin:1em 0}
}
@media(max-height:760px){
 .page:has(.segments) .original+p{margin:.46em 0}
}
@media(max-height:760px){
 .page:has(.segments) .segment-answer{padding:.15em 0}
 .page:has(.segments) .original{margin:.6em 0 .4em}
 .page:has(.segments) .segment-moves{margin:.4em 0}
 .page:has(.segments) .callout p{text-wrap:pretty}
}
.deck main:has(.page:not([hidden]) .segments){padding-block:clamp(12px,2.5vh,28px)}
@media(max-width:800px){
 .page:has(.segments){font-size:clamp(16px,4.55vw,21px)}
 .segments{row-gap:.4em;grid-template-columns:1fr 1fr}
 .segments>div:nth-child(odd){border-left:0}
 .segments>div>div{margin:0}
 .segment-moves{gap:.65em;font-size:clamp(13px,3.6vw,19px)}
 .segment-moves .sampling{gap:.18em}
}
@media(max-width:760px){
 .segment-answer{grid-template-columns:1fr;gap:.2em;padding:.12em 0}
 .page:has(.segments) .segment-moves{margin:.35em 0}
 .page:has(.segments) .original{row-gap:.55em}
 .segment-answer>div+div{border-left:0;border-top:1px solid #c3d4cc;padding:.35em 0 0}
 .segment-identities{gap:.16em .45em;margin-top:.25em}
}
@media(max-width:380px) and (max-height:740px){
 .deck main:has(.page:not([hidden]) .segments){padding-block:6px}
 .page:has(.segments) .segments{row-gap:.35em;line-height:1.3;font-size:14px}
 .segments>div{display:flex;align-items:center;justify-content:center;gap:.22em}
 .page:has(.segments) h1{margin:.1em 0}
 .page:has(.segments) .original{row-gap:.28em}
 .page:has(.segments) .explore-answer{margin-top:.15em;padding-top:0}
 .page:has(.segments) .segment-answer p{line-height:1.32}
 .segment-identities{row-gap:.07em;line-height:1.25}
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
        hidden = ' hidden' if i > 1 else ''
        if page['kind'] == '空白页':
            sections.append(f'<section class="page divider-page" aria-label="休息页"{hidden}>'
                            '<div class="divider-art" aria-hidden="true"><span class="rest-steam"></span>'
                            '<span class="rest-cup"></span></div></section>')
            options.append(f'<option value="{i-1}">{i:02d}</option>')
            continue
        if page['kind'] == '思考题':
            label = page['title']
            tag = '思考题' if label == page['purpose'] else f'思考题 · {page["purpose"]}'
            body = (page['text'] + '<details class="explore-answer"><summary>查看答案</summary>'
                    f'<div class="callout">{page["solution"]}</div></details>')
            extra = ' sampling-page'
        else:
            label = page['label']
            tag = label
            body, extra = page['body'], ''
        sections.append(f'<section class="page{extra}"{hidden}><div class="tag">{tag}</div>'
                        f'<h1>{page["title"]}</h1>{body}</section>')
        options.append(f'<option value="{i-1}">{i:02d} · {label}</option>')
    return (f'<header><strong>基础过关 · {lesson["title"]}</strong>'
            '<nav><a href="index.html">本章目录</a>'
            f'<a hidden id="teacher-link" data-slug="{lesson["slug"]}" href="?answers=1" target="_blank" rel="noopener"></a></nav></header>'
            f'<main id="page" aria-live="polite">{"".join(sections)}</main>'
            '<footer><nav aria-label="翻页"><button id="prev">← 上一页</button>'
            '<button id="next">下一页 →</button></nav><div class="controls">'
            f'<select id="jump" aria-label="选择页面">{"".join(options)}</select>'
            '<span id="count"></span></div></footer>')
