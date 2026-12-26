"""Build standalone HTML from sequences_data.py using the existing offline course engine."""
from collections import Counter
from html import escape
from pathlib import Path
import json
import re
from build_index import build_index

import arithmetic_properties
import infinite_series
import textbook3_lesson6
from sequences_data import LESSONS as INTRO_LESSONS
from sequence_training import citation, make_review, make_training


BASIC_LESSONS = [*INTRO_LESSONS, infinite_series.LESSON]
LESSONS = [*BASIC_LESSONS, arithmetic_properties.LESSON]
PRACTICE = [textbook3_lesson6.LESSON, *make_training()]
REVIEW = make_review()
ALL_LESSONS = [*LESSONS, *PRACTICE, REVIEW]


COURSE = Path(__file__).resolve().parents[1]
ROOT = COURSE.parent
OUT = COURSE / '04-sequences'
ENGINE = ROOT / 'courseware' / '_build'
CSS = (ENGINE / 'style.css').read_text(encoding='utf-8') + '''
.page .callout{padding:14px 22px;background:#edf5eb;border-left:4px solid #277966;}
.page .callout p:first-child{margin-top:0}.page .callout p:last-child{margin-bottom:0}
.pair{font-family:Cambria,"Microsoft YaHei",serif;background:#fffefb;border:1px solid var(--line);padding:12px 18px;margin:16px 0;overflow-wrap:anywhere}
.pair p{margin:.25em 0}.question,.page .formula,.page p{overflow-wrap:anywhere}
.question table{width:min(100%,26em);font-size:.92em;background:var(--white)}
.question table th,.question table td{text-align:center;border:1px solid var(--line);padding:.38em .48em}
.question table th{background:var(--wash);width:32%}
.cycles{display:flex;align-items:center;gap:.42em;flex-wrap:wrap;font-variant-numeric:tabular-nums}
.cycles span{padding:.16em .5em;background:var(--wash);border-bottom:2px solid var(--accent);white-space:nowrap}
@media(max-width:520px){.cycles{font-size:16px;gap:.28em}.cycles span{padding:.2em .32em}}
.page .formula{line-height:1.6}
.tag[data-kind="课件"]{letter-spacing:0}.page .work-note{margin:10px 0}.guide .discussion{padding:16px 20px}
.guide .discussion p{margin:.6em 0}.guide .prompt{overflow-wrap:anywhere}.guide .q .answer{overflow-wrap:anywhere}
.explore-answer{margin-top:26px;border-top:1px solid var(--line);padding-top:12px}.explore-answer summary{font-size:18px;color:var(--accent);font-weight:600}
.derivation-boxes{align-items:start;gap:12px}.derivation-boxes .pair{margin:0;padding:12px 14px;font-size:clamp(18px,1.8vw,24px);line-height:1.4}
.explore-answer .callout:has(.derivation-boxes){margin:10px 0;padding:0;border:0;background:transparent}
.derivation-boxes .pair p{margin:.12em 0}.derivation-boxes .pair .sum-start{margin-top:1.4em}
.fraction{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.15;white-space:nowrap;margin:0 .12em;font-size:.9em}
.fraction>span:first-child{border-bottom:1px solid currentColor;padding:0 .15em .08em}.fraction>span:last-child{padding-top:.08em}
.divider-page{min-height:100%;display:grid;place-items:center}
.divider-art{position:relative;width:116px;height:112px;color:#789487}
.rest-cup{position:absolute;left:16px;top:43px;width:76px;height:49px;border:2px solid currentColor;border-radius:3px 3px 24px 24px}
.rest-cup::after{content:"";position:absolute;left:100%;top:7px;width:18px;height:25px;border:2px solid currentColor;border-left:0;border-radius:0 12px 12px 0}
.divider-art::after{content:"";position:absolute;left:7px;right:7px;top:100px;height:2px;background:currentColor;border-radius:2px}
.rest-steam::before,.rest-steam::after{content:"";position:absolute;top:15px;width:11px;height:19px;border-left:2px solid currentColor;border-radius:50%;transform:rotate(14deg)}
.rest-steam::before{left:44px}.rest-steam::after{left:62px;top:8px}
@media (min-width:701px){.derivation-boxes{grid-template-columns:minmax(0,1fr) minmax(0,1.25fr)}}
@media (min-width:701px) and (max-height:850px){
 .page:has(.explore-answer[open]) #content>p{margin:.25em 0;line-height:1.5}
 .question:has(+.explore-answer[open]) p{margin:.25em 0;line-height:1.55}
 .explore-answer[open]~.marking{margin-top:10px}
 .explore-answer[open]~.work-note{padding-top:0}
 .explore-answer{margin-top:14px;padding-top:8px}
 .explore-answer .callout{margin:10px 0}
 .explore-answer .callout p+p{margin-top:.35em}
}
@media (max-width:700px){.page .callout{padding:12px 14px}.pair{padding:10px 12px}.page .callout p{margin:.55em 0}.entry input.wide{max-width:72vw}}
@media (max-width:360px){.question .entry input{width:3.7em;padding-inline:4px}}
'''
EXERCISE_CSS = '''
.question .paper-blank{display:inline-block;width:4.5em;max-width:38vw;
                       border-bottom:1px solid currentColor;margin:0 .15em;vertical-align:baseline}
.explore-answer .blank-label{font-size:.8em;color:var(--muted);margin-right:.8em}
.explore-answer .key{font-family:Cambria,Georgia,"Microsoft YaHei",serif}
.explore-answer .answer-list{display:flex;flex-wrap:wrap;gap:.35em 1.2em;margin:0}
.explore-answer .answer-list p,.explore-answer .answer-list p+p{margin:0}
.explore-answer .reason{font-size:.85em;line-height:1.5;margin-top:.4em}
.marking button:hover:not(:disabled){background:var(--ink)}
@media(min-width:701px) and (max-height:850px){
 .deck main{padding-top:16px;padding-bottom:16px}
 .page{font-size:clamp(20px,2vw,24px)}
 .page h1{font-size:34px;margin-bottom:.45em}
 .page p{margin:.38em 0;line-height:1.5}
 .page .callout{padding:10px 16px;margin:12px 0}
 .page .work-note{padding-top:0;margin:8px 0}
 .page .format-help{margin-top:6px}
 .page .marking{margin-top:12px}
 .page .pair{padding:10px 12px;margin:8px 0}
 .page .derivation-boxes .pair{margin:0;font-size:20px}
 .page .derivation-boxes .pair p{margin:.1em 0}
 .page .derivation-boxes .pair .sum-start{margin-top:.65em}
 .page .explore-answer .callout{margin-bottom:6px}
}
'''

PROGRESSION_CSS = '''
.seq-diagram{display:grid;grid-template-columns:repeat(14,minmax(0,1fr));max-width:30em;
             text-align:center;font-size:clamp(16px,5vw,1.15em);margin:.3em 0}
.seq-diagram>span{grid-column:span 2;white-space:nowrap}
.seq-term{position:relative}
.seq-step{position:absolute;left:100%;top:54%;transform:translate(-50%,-100%);
          width:60%;padding-bottom:.25em;border-bottom:2px solid currentColor;
          color:var(--accent);font-size:.7em;line-height:1}
.seq-step::after{content:"";position:absolute;right:-1px;bottom:-1px;transform:translateY(50%);
                 border-left:.43em solid currentColor;border-block:.24em solid transparent}
.seq-term:has(sub) .seq-step{width:43%}
.seq-intro{margin:.8em 0 .45em}
@media(max-width:700px){
 .page:has(.seq-intro){font-size:clamp(16px,4.6vw,20px)}
 .page:has(.seq-intro) h1{font-size:clamp(23px,6.6vw,30px)}
 .page:has(.seq-intro) p{margin:.48em 0}
 .seq-diagram{font-size:clamp(15px,4.6vw,23px)}
 .seq-step{font-size:.79em;width:50%}
 .ap-pairs:has(sub){padding-bottom:1.15em}
 .ap-pairs:has(sub) .seq-step{top:90%;transform:translateX(-50%);width:68%}
}
'''

GEOMETRIC_CSS = '''
.gp-term-range{max-width:35em;margin:1em 0}
.gp-term-range .seq-intro{margin-bottom:.25em}
.gp-term-range .seq-term:is(:first-child,:last-child) {color:var(--accent);font-weight:bold}
.gp-term-range .seq-step{font-weight:normal}
.gp-distance{font-size:.85em;color:var(--accent);text-align:center}
@media(max-width:700px){
 .gp-term-range .seq-diagram{grid-template-columns:repeat(10,minmax(0,1fr))}
 .gp-term-range .seq-term:is(:nth-child(3),:nth-child(5)),
 .gp-term-range .seq-term:nth-child(2) .seq-step{display:none}
}
.gp-products{font-size:1.13em}
.gp-products:has(+details[open]){display:none}
.gp-products+.explore-answer[open]{margin-top:0;padding-top:.2em}
.gp-products+.explore-answer .callout{background:none;padding:0;border:0;margin:.35em 0 0}
.gp-work>p{font-size:.9em}
.gp-product{display:grid;grid-template-columns:43% 41% 16%;max-width:34em;align-items:center;
            padding:.4em 0;line-height:1.45;white-space:nowrap}
.gp-product+.gp-product{border-top:1px solid var(--line)}
.gp-expand{display:grid;grid-template-columns:repeat(4,max-content);column-gap:.27em;align-items:baseline}
.gp-expand>span:first-child{grid-row:1/3;align-self:center}
.gp-product>span:last-child{color:var(--accent)}
@media(min-width:701px){
 .page .gp-work{font-size:clamp(18px,min(2.3vw,3.25vh),28px)}
 .page:has(.gp-products+details[open]) h1{margin-bottom:.25em}
}
@media(max-width:700px){
 .page:has(.gp-products) h1{font-size:clamp(21px,6vw,28px)}
 .page .gp-products{font-size:clamp(16px,4.8vw,23px)}
 .gp-work{font-size:clamp(15px,4.3vw,20px)}
 .gp-product{grid-template-columns:1fr auto;row-gap:.12em}
 .gp-product>span:first-child{grid-column:1/-1}
}
.gp-common{color:#b12424}
.gp-answer>.formula{margin:.6em 0}
.page .gp-proof p{margin:.35em 0}
.page .gp-answer .callout,.page .gp-proof~.callout{margin:.5em 0;padding-block:.4em}
@media(max-width:700px){
 .page:has(.gp-answer) h1{font-size:clamp(21px,6vw,30px)}
 .page:has(.gp-answer),.page:has(.gp-proof){font-size:clamp(16px,4.5vw,21px)}
}
'''

PAIR_CSS = '''.ap-pairs{grid-template-rows:2.1em auto}
.ap-pairs .ap-link{grid-area:1/2/2/14;align-self:end;height:100%;border:2px solid var(--accent);
                   border-bottom:0;border-radius:.4em .4em 0 0}
.ap-pairs .ap-link:nth-child(2){grid-column:4/12;height:66%}
.ap-pairs .ap-link:nth-child(3){grid-column:6/10;height:32%}
.ap-identities{font-size:1.15em;line-height:1.75;margin:.65em 0}
.ap-formal .formula>span,.ap-formal p .formula{white-space:nowrap}
.ap-formal .callout{line-height:1.9}
.ap-formal .callout>.formula{padding-left:2.5em}
.page .ap-formal .callout{font-size:1.1em;margin:1em 0}
@media(max-width:700px){
 .ap-identities{font-size:clamp(16px,5.1vw,23px)}
 .page .ap-formal .callout,.ap-formal .callout{font-size:clamp(15px,4.6vw,21px);padding-inline:.35em}
 .ap-formal .callout>.formula{padding-left:.5em}
 .ap-formal .callout>.formula>span{display:block}
}
'''

ARITHMETIC_CSS = '''
@media(max-width:700px){
 .question .ap-minimum{font-size:clamp(17px,4.7vw,21px)}
 .question .ap-minimum .entry input{width:3.4em}
 .question .ap-minimum p{margin:.5em 0}
}
.teacher-keys:has(>sup){display:block}
.ap-question .formula{font-size:1.18em}
.ap-block{display:inline-grid;place-items:center;vertical-align:middle;width:2.1em;height:1.55em;
          background:#d6ede4;color:#105848;border:1px solid #92c4b2;border-radius:.2em}
.ap-diff{background:#fbe7cd;color:#874613;border-color:#dfb57f}
.ap-stairs{display:grid;grid-template-columns:max-content max-content;gap:.25em 2.5em;
           align-items:center;width:fit-content;margin:.75em auto 0;font-size:1.12em}
.ap-stairs>div{display:flex;align-items:center;gap:.22em}
.ap-stairs .ap-skip{justify-content:center;width:2.1em;line-height:1}
.ap-stairs .ap-bracket{grid-column:2;margin-left:2.32em;justify-content:center;color:#874613;
                       border-top:2px solid currentColor;position:relative}
.ap-bracket::before,.ap-bracket::after{content:"";position:absolute;bottom:100%;height:.22em;border-left:2px solid}
.ap-bracket::before{left:0}.ap-bracket::after{right:0}
.ap-counts{display:grid;gap:.7em}
.ap-counts>div.formula{font-size:1.1em}
.ap-counts>div.formula>span,.ap-counts span.formula{white-space:nowrap}
.ap-regroup{padding-left:1.16em}
.page .ap-result{font-size:1.28em;margin:1em 0 0;text-align:center;border:2px solid #277966;border-left-width:5px}
@media(min-width:701px){
 .page .ap-stairs{font-size:min(1.12em,3.6vh)}
 .page:has(.ap-stairs) h1{margin-bottom:.3em}
}
@media(max-height:670px){
 .deck main:has(.ap-stairs,.ap-counts){padding-block:6px}
 .page .ap-stairs{margin-top:.4em}
 .page .ap-counts{gap:.4em}
 .page .ap-result{margin-top:.55em}
}
@media(max-width:700px){
 .ap-stairs{font-size:clamp(14px,4.4vw,23px);column-gap:.8em;row-gap:.5em}
 .ap-stairs .ap-block,.ap-stairs .ap-skip{width:1.65em}
 .ap-stairs .ap-bracket{margin-left:1.87em}
 .ap-counts{font-size:clamp(16px,4.6vw,21px);gap:.55em}
 .ap-counts>div.formula{font-size:1em}
 .page .ap-result{font-size:1.12em;margin-top:.65em}
}
''' + PAIR_CSS + '''.deck main:has(.ap-pairs){padding-block:14px}
.page:has(.ap-pairs) #content>p:last-child{margin-bottom:0}
.page:has(.ap-pairs) .callout{margin:.3em 0;padding-block:.35em}
.pair-mean{margin:.5em 0;font-size:1.15em}
@media(max-width:420px){
 .page:has(.pair-mean){font-size:clamp(16px,4.8vw,20px)}
 .page:has(.pair-mean) h1{font-size:6vw;margin-bottom:.4em}
}
@media(min-width:701px) and (max-height:780px){
 .page .ap-pairs{grid-template-rows:1.65em auto;line-height:1.25;margin:.2em 0}
 .page:has(.ap-pairs) .callout:last-child{margin-bottom:0}
}
.sum-rows{display:table;margin:.55em 0;font-size:1.15em;line-height:1.55}
.sum-rows>div{display:table-row}
.sum-rows>div>span{display:table-cell;white-space:nowrap}
.sum-rows>div>span:first-child{text-align:center;padding-right:.4em}
.sum-rows .cancel{color:#c32020}
.sum-mean{margin-bottom:.45em}
.sum-mean .fraction{font-family:Cambria,Georgia,serif}
.page .sum-rows+.explore-answer{margin-top:.6em;padding-top:.3em}
@media(max-width:700px){
 .sum-rows{font-size:clamp(15px,4.7vw,22px)}
 .page .sum-rows+.explore-answer .callout{font-size:18px}
}
@media(min-width:701px) and (max-height:950px){
 .deck main:has(.sum-rows){padding-block:14px}
 .page:has(.sum-rows) h1{margin-bottom:.3em}
 .page:has(.sum-rows) #content>p{margin:.25em 0}
 .page .sum-rows{margin:.3em 0;font-size:min(1.15em,3.6vh);line-height:1.4}
 .page .sum-rows+.explore-answer .callout{margin:.35em 0 0}
}
'''

ANSWER_GROUP_CSS = '''
.question .answer-group{display:inline-block;white-space:nowrap}
.question .answer-group .entry input.wide{max-width:52vw}
'''
JS = (ENGINE / 'deck.js').read_text(encoding='utf-8')
JS = JS.replace('o.textContent=`${i+1} · ${p.kind} · ${p.title}`;',
                "o.textContent=p.kind==='空白页'?String(i+1):`${i+1} · ${p.kind} · ${p.title}`;")
JS = JS.replace(
    'page.innerHTML=`<section class="page"><div class="tag" data-kind="${esc(p.kind)}">${esc(p.kind)}</div><h1>${esc(p.title)}</h1><div id="content"></div></section>`;',
    '''page.innerHTML=p.kind==='空白页'
  ? '<section class="page divider-page"><div class="divider-art" aria-hidden="true"><span class="rest-steam"></span><span class="rest-cup"></span></div><div id="content" hidden></div></section>'
  : `<section class="page"><div class="tag" data-kind="${esc(p.kind)}">${esc(p.kind)}</div><h1>${esc(p.title)}</h1><div id="content"></div></section>`;''')
JS = JS.replace(':`#${DATA.slug}`);',
                ":(p.kind==='思考题'||p.kind==='例题')?`#${DATA.slug}-p${index+1}`:`#${DATA.slug}`);")
# Keep the shared navigation and grader. Sequence exercises can combine
# paper answers with numeric inputs in any blank order.
start = JS.index('  let j=0;', JS.index('function show()'))
end = JS.index("\n }\n $('#prev')", start)
EXERCISE_JS = r"""
  const record=work[index];
  let j=0;
  content.innerHTML='<div class="question">'+p.text.replace(/___/g,()=>{
   const i=j++, key=p.keys[i], label=`第${p.qnum}题第${i+1}空`;
   if(key.reveal){
    return `<span class="paper-blank" role="img" aria-label="${label}，在纸上作答"></span>`;
   }
   return `<label class="entry" data-mark=""><input type="text" data-j="${i}" aria-label="${label}" autocomplete="off" spellcheck="false" maxlength="160"><b aria-hidden="true"></b></label>`;
  })+'</div>';
  if(p.keys.some(key=>key.reveal)){
   const answers=p.keys.map((key,i)=>{
    const prefix=p.keys.length>1?`<span class="blank-label">第${i+1}空</span>`:'';
    const value=key.reveal ?? esc(String(key.value ?? key).replace(/-/g,'−'));
    return `<p>${prefix}<span class="key">${value}</span></p>`;
   }).join('');
   const explanation=esc(p.reason || '').replace(/&lt;(br|\/?sup|\/?sub)&gt;/g,'<$1>');
   const reason=explanation?`<p class="reason">${explanation}</p>`:'';
   content.insertAdjacentHTML('beforeend',`<details class="explore-answer"><summary>查看答案</summary><div class="callout"><div class="answer-list">${answers}</div>${reason}</div></details>`);
  }
  const inputs=[...content.querySelectorAll('input')];
  if(inputs.length){
   const mixed=inputs.length<p.keys.length;
   const action=mixed?'检查数值':'检查本题';
   content.insertAdjacentHTML('beforeend',`<div class="marking"><button id="check" type="button">${action}</button><span role="status" aria-live="polite" id="feedback"></span></div>
    <p class="work-note">${mixed?'答题框内填数值，横线处的答案请在纸上作答。':'请在纸上保留简要演算，答题框只填最终答案。'}</p>
    <details class="format-help"><summary>输入格式</summary><p>负数写 -3，小数写 0.5，分数写 1/2。</p></details>`);
   function feedback(){
    const issues=[];
    for(const input of inputs){
     const i=Number(input.dataset.j);
     const mark=record.checked?grade(input.value,p.keys[i]):'';
     input.parentElement.dataset.mark=mark;
     input.setAttribute('aria-invalid',String(mark==='wrong'||mark==='format'));
     input.nextElementSibling.textContent={right:'✓',wrong:'×',pending:'未填',format:'格式'}[mark]||'';
     if(mark && mark!=='right'){
      const message={wrong:'再检查一下',pending:'尚未填写',format:'请按输入格式重写'}[mark];
      issues.push(`第${i+1}空：${message}`);
     }
    }
    const success=mixed?'数值填写正确，其他空请自行核对。':'本题各空均正确';
    $('#feedback').textContent=record.checked?(issues.join('；')||success):'';
   }
   function check(){record.checked=true;feedback()}
   for(const input of inputs){
    const i=Number(input.dataset.j);
    input.value=record.values[i];
    input.oninput=()=>{record.values[i]=input.value;record.checked=false;feedback()};
    input.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();check()}};
   }
   $('#check').onclick=check;
   feedback();
  }
"""


def deck_script(book=False, interactive=False):
    if interactive:
        return (JS.replace("key.type==='interval'||key.type==='expression'", "key.type==='interval'||key.type==='expression'||key.type==='text'")
                .replace('<details class="format-help"><summary>输入格式</summary><p>分数写 1/2，根式写 sqrt(2)，幂写 x^2，π 写 pi；自然对数写 ln(3)，其他底数可写 log_2(3)。区间示例：[0,1)；并集用 ∪ 或 U；无穷大用 inf，负无穷用 -inf。文字按题干要求填写。</p></details>',
                         '<div class="format-help"><p>输入格式：分数写 1/2，乘法写 *，幂写 ^，<br>例如 3*n+2、n^2、2*(1/3)^(n-1)。负数或分数作底数、多个项作指数时加括号；只填等号右边。文字按题意填写。</p></div>')
                .replace('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+', '[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ]+')
                .replace('return same(value,key.value??key)?', '''if(key.prefix){
   const candidate=nerdamer(expr(value));
   if(candidate.variables().some(v=>v!=='n'))return 'format';
   return key.prefix.every((term,i)=>same(candidate.sub('n',String(i+1)).text(),String(term)))?'right':'wrong';
  }
  return [key.value??key,...(key.alternatives??[])].some(answer=>same(value,answer))?'''))
    exercise = EXERCISE_JS
    if book:
        exercise = exercise.replace('if(p.keys.some(key=>key.reveal))', 'if(p.reason)')
        exercise = exercise.replace('检查数值', '检查填空').replace('数值填写正确', '答题框填写正确')
        exercise += textbook3_lesson6.BOOK_JS
    return JS[:start] + exercise + JS[end:]


LICENSE = (ENGINE / 'THIRD-PARTY-LICENSE.txt').read_text(encoding='utf-8').strip()
ALGEBRA = f'/*!\n{LICENSE}\n*/\n' + (ENGINE / 'nerdamer.js').read_text(encoding='utf-8')


def wrap(title, body, script='', deck=False, extra_css=''):
    styles = CSS + extra_css
    if deck:
        script += '\n' + Path(__file__).with_name('teacher_shortcut.js').read_text('utf8')
    return ('<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)}</title><style>{styles}</style></head>'
            f'<body{" class=deck" if deck else ""}>{body}'
            + (f'<script>{script}</script>' if script else '') + '</body></html>\n')


def write(path, title, body, script='', deck=False, extra_css=''):
    path.write_text(wrap(title, body, script, deck, extra_css), encoding='utf-8')


def math_text(text):
    """Keep the math and layout markup used by lesson authors."""
    return re.sub(r'<(?!/?(?:p|span|b|i|strong|em|sub|sup|div|br|table|tr|th|td|svg|circle|g|text)\b)', '&lt;', text)


def is_numeric_blank(key):
    return bool(re.fullmatch(r'[+-]?(?:\d+(?:\.\d+)?|\.\d+|\d+/\d+)', key))


def student_key(key):
    if is_numeric_blank(key):
        return key
    return {'type': 'expression', 'value': key, 'reveal': answer_text(key)}


def interactive_key(key):
    if is_numeric_blank(key):
        return key
    text_answers = {
        '等差数列': ['等差数列', '等差', 'AP', 'ap', 'Arithmetic progression', 'arithmetic progression'],
        '等比数列': ['等比数列', '等比', 'GP', 'gp', 'Geometric progression', 'geometric progression'],
        '不是': ['不是', '否', '不', 'No', 'no'],
        '正确': ['正确', '对', '是', 'True', 'true'],
    }
    if key in text_answers:
        return dict(type='text', accept=text_answers[key])
    alternatives = {
        '(-1)^n': ['-(-1)^(n-1)', '(-1)^(n+2)', '(-1)^(n-2)', '-(-1)^(n+1)', '(-1)^(3*n)'],
        '-48*(-1/2)^(n-1)': ['96*(-1/2)^n', '-48/(-2)^(n-1)', '96*(-1)^n/2^n'],
        '(4^n-1)/3': ['(2^(2*n)-1)/3'],
    }
    return dict(type='expression', value=key, alternatives=alternatives.get(key, []))


def answer_text(key):
    text = escape(key.replace('-', '−'))
    text = re.sub(r'sqrt\((\d+)\)', r'√\1', text)
    text = re.sub(r'\^\(([^()]+)\)|\^([a-z]|\d+)', r'<sup>\1\2</sup>', text)
    text = re.sub(r'\^\[([^\]]+)\]', r'<sup>\1</sup>', text)
    return re.sub(r'\*(?=[a-z√(])', '', text).replace('*', '×')


TRAINING_CSS = """
.sets{display:flex;gap:.6em;flex-wrap:wrap;font-size:17px;margin:1em 0}
.vec{display:inline-block;position:relative;line-height:1.2;padding-top:.4em}
.vec:before{content:"";position:absolute;top:.28em;height:1px;background:currentColor;width:100%}
.vec:after{content:"";position:absolute;right:0;top:.18em;width:.19em;height:.19em;
 border-top:1px solid;border-right:1px solid;transform:rotate(45deg)}
.question,.page .callout,.answer-list .key{overflow-wrap:anywhere}
@media(min-width:701px) and (max-height:760px){
 .page:has(.explore-answer[open]){font-size:21px}
 .page:has(.explore-answer[open]) h1{font-size:28px;margin-bottom:.25em}
 .page:has(.explore-answer[open]) .work-note{margin:4px 0}
 .explore-answer[open]{margin-top:8px;padding-top:5px}
}
@media(max-width:700px){.page h1{font-size:26px}.sets{font-size:15px}.sets button{padding:6px 9px}}
"""


def group_links(lesson):
    groups = {}
    number = 0
    for index, p in enumerate(lesson['pages'], 1):
        if p['kind'] == '练习':
            number += 1
            group = p['purpose']
            if group not in groups:
                groups[group] = (index, number)
    buttons = []
    for i, (group, (index, first)) in enumerate(groups.items(), 1):
        name = group if group.startswith('第') else f'第 {i} 组'
        last = first + sum(p.get('purpose') == group for p in lesson['pages']) - 1
        # Include the review page if it precedes this group's first question.
        if index > 1 and lesson['pages'][index-2]['kind'] == '回顾':
            index -= 1
        buttons.append(f'<button data-page="{index}">{name} · 第 {first}–{last} 题</button>')
    return '<div class="sets">' + ''.join(buttons) + '</div>'


ANSWER_VIEW = '''
if(new URLSearchParams(location.search).get('answers')==='1'){
 document.title=DATA.title+' · 参考答案';
 document.body.classList.remove('deck');
 const answers=document.getElementById('teacher-answers').content.cloneNode(true);
 document.body.replaceChildren(answers);
 const target=document.getElementById(location.hash.slice(1));
 if(target)target.scrollIntoView();
}else{
'''


def make_deck(lesson):
    title, slug = lesson['title'], lesson['slug']
    if slug == arithmetic_properties.LESSON['slug']:
        body = arithmetic_properties.render(lesson) + f'<template id="teacher-answers">{teacher_answers(lesson)}</template>'
        script = 'const DATA=' + json.dumps({'title': title}, ensure_ascii=False) + ';' + ANSWER_VIEW + arithmetic_properties.SCRIPT + '}'
        write(OUT / (slug + '.html'), '第4章 · ' + title, body, script, deck=True,
              extra_css=PROGRESSION_CSS + PAIR_CSS + ANSWER_CSS + arithmetic_properties.CSS)
        return lesson
    book = slug == textbook3_lesson6.LESSON['slug']
    series = slug == infinite_series.SLUG
    interactive = slug in ('01-sequences-and-terms', '02-arithmetic-progressions', '03-geometric-progressions')
    exercises = [p for p in lesson['pages'] if p['kind'] == '练习']
    thinking_count = sum(p['kind'] == '思考题' for p in lesson['pages'])
    exercise_summary = f'本课共 {len(exercises)} 道填空练习'
    if thinking_count:
        exercise_summary += f'、{thinking_count} 道思考题'
    chapter = header = lesson.get('section', '基础过关')
    exercise_summary += '。'
    instructions = '请先在纸上作答。数值填入答题框，按回车或点击检查按钮核对。横线处点击“查看答案”自行核对。翻页时保留已填数值，可以修改后重新检查。'
    if interactive:
        instructions = '请将每道练习的最终答案填入答题框，按回车或点击检查按钮核对。分数写 1/2，乘法写 *，幂写 ^，例如 2*(1/3)^(n-1)。翻页时保留作答，可以修改后重新检查。思考题可以展开答案。'
    cover = dict(kind='课件', title=title, body=(
        f'<p class="subtitle">{lesson["sub"]}</p>'
        f'<p class="small">第4章 · {chapter} · 考纲 {lesson["ids"]}</p>'
        f'<p>{exercise_summary}</p><p class="small">{instructions}</p>'
        '<p class="small">左右方向键、下方按钮与页面目录均可用来翻页。</p>'))
    if book:
        cover.update(kind='A1 教材第三册 · 设计稿', body=lesson['cover'])
    elif series:
        cover['body'] = lesson['cover']
    elif 'section' in lesson:
        cover['body'] += group_links(lesson)
    pages, qnum = [cover], 0
    for original in lesson['pages']:
        if original['kind'] == '练习':
            qnum += 1
            original['qnum'] = qnum
            blanks = original['text'].count('___')
            assert blanks == len(original['keys']), (slug, qnum)
            prompt = original['text'] if series else math_text(original['text'])
            page = dict(kind='练习', title=f'第 {qnum:02d} 题', qnum=qnum, text=prompt)
            if series:
                page['series'] = original['series'].copy()
                if page['series']['example']:
                    page['series']['solution'] = original['solution_html']
            if 'section' in lesson:
                stage = original['level'] if original['level'] != '综合题' else original['purpose']
                if stage:
                    page['title'] += f' · {stage}'
            source = original.get('source')
            if original['level'] == '难题' and (not source or (
                    isinstance(source, str) and (source.startswith(('自编', '新增题')) or '改编' in source))):
                raise ValueError(f'{slug} 第 {qnum} 题须注明教材或题库原题出处')
            page['keys'] = [interactive_key(k) if interactive else student_key(k) for k in original['keys']]
            if interactive and 'prefix' in original:
                assert blanks == 1, (slug, qnum)
                page['keys'][0]['prefix'] = original['prefix']
            if book:
                page.update(title=original['level'], group=original['purpose'], book_page=original['book_page'],
                            keys=[textbook3_lesson6.fill_key(k) or student_key(k) for k in original['keys']])
            if book or (not interactive and any(not is_numeric_blank(k) for k in original['keys'])):
                page['reason'] = original.get('reason') or original.get('solution')
                assert page['reason'], (slug, qnum, '缺少答案分析')
            pages.append(page)
        elif original['kind'] == '思考题':
            body = math_text(original['text']) + '<details class="explore-answer"><summary>查看答案</summary>'
            body += f'<div class="callout">{math_text(original["solution"])}</div></details>'
            pages.append(dict(kind='思考题', title=original['title'], body=body))
        else:
            pages.append({k: v for k, v in original.items() if k != 'teacher'})
    teacher = '?answers=1'
    data = dict(slug=slug, title=title, teacher=teacher, pages=pages)
    encoded = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    body = (f'<header><strong>{header} · {title}</strong>'
            '<nav aria-label="课程导航"><a href="index.html">本章目录</a>'
            '<button id="cover">封面</button>'
            f'<a hidden id="teacher-link" href="{teacher}#{slug}" target="_blank" rel="noopener"></a></nav></header>'
            '<main id="page" tabindex="-1" aria-label="当前页面"></main>'
            f'<footer{" class=series-footer" if series else ""}><nav aria-label="翻页">'
            '<button id="prev">← 上一页</button><button id="next">下一页 →</button></nav>'
            '<div class="controls"><select id="jump" aria-label="选择页面"></select><span id="count" aria-live="polite"></span></div></footer>'
            '<noscript>请启用浏览器 JavaScript 以使用翻页和逐题检查。</noscript>'
            f'<template id="teacher-answers">{teacher_answers(lesson)}</template>')
    controls = deck_script(book, interactive)
    extra_css = EXERCISE_CSS + ANSWER_CSS
    if series:
        controls = (controls.replace(" $('#prev').disabled=index===0;", " seriesPage(p, content, work[index]);\n $('#prev').disabled=index===0;")
                    .replace("${i+1} · ${p.kind} · ${p.title}", "${i+1} · ${p.kind==='练习'?'':p.kind+' · '}${p.title}"))
        controls = Path(__file__).with_name('infinite_series.js').read_text('utf8') + '\n' + controls
        extra_css += Path(__file__).with_name('infinite_series.css').read_text('utf8')
    script = ALGEBRA + '\nconst DATA=' + encoded + ';\n' + ANSWER_VIEW + controls + '\n}'
    if slug == '02-arithmetic-progressions':
        extra_css += PROGRESSION_CSS + ARITHMETIC_CSS
    if slug == '03-geometric-progressions':
        extra_css += PROGRESSION_CSS + GEOMETRIC_CSS
    if any('teacher_kind' in p for p in pages):
        script = script.replace("p.kind==='例题'", "p.kind==='例题'||p.teacher_kind")
    if any('class="answer-group"' in p['text'] for p in exercises):
        extra_css += ANSWER_GROUP_CSS
    if 'section' in lesson:
        extra_css += TRAINING_CSS
        script += '''
document.getElementById('page')?.addEventListener('click', event => {
 const button=event.target.closest('[data-page]');
 if(!button)return;
 const select=document.getElementById('jump');
 select.value=button.dataset.page;
 select.dispatchEvent(new Event('change'));
});
'''
    if book:
        extra_css += textbook3_lesson6.CSS
    write(OUT / (slug + '.html'), '第4章 · ' + title, body, script, deck=True,
          extra_css=extra_css)
    return data


ANSWER_CSS = """
.answers{max-width:900px}
.answers section{margin:28px 0;scroll-margin-top:16px}
.teacher-card{margin:20px 0;padding:clamp(15px,3vw,26px);border:1px solid var(--line);border-radius:12px;background:var(--white);scroll-margin-top:16px;overflow-wrap:anywhere}
.teacher-card:target{border-color:#bc783c;box-shadow:inset 4px 0 #bc783c}
.teacher-card h2{font-size:20px;color:var(--accent);margin:0 0 16px}
.teacher-card h3{font-size:15px;color:var(--muted);margin:0 0 8px}
.teacher-prompt{font-size:20px;line-height:1.8}
.teacher-card p{margin:.45em 0}
.teacher-card p:first-child{margin-top:0}
.teacher-card p:last-child{margin-bottom:0}
.teacher-solution{margin-top:18px;padding-top:15px;border-top:1px solid var(--line)}
.teacher-keys{display:flex;flex-wrap:wrap;gap:8px 24px;color:var(--accent);font-size:20px;font-weight:600}
.teacher-keys ol{width:100%;padding-left:1.6em;margin:0}
.teacher-keys li{padding-left:.25em;margin:.3em 0}
.teacher-reason{font-size:17px;line-height:1.8}
.teacher-source{margin-top:16px!important;font-size:14px;color:var(--muted)}
.key{overflow-wrap:anywhere}
@media(max-width:600px){.teacher-prompt,.teacher-keys{font-size:18px}.teacher-reason{font-size:16px}}
@media print{.teacher-card{break-inside:avoid;border-radius:0;padding:12px 14px}.teacher-card h2{break-after:avoid}.teacher-source a{color:var(--muted)}}
.method-nav{margin:18px 0 8px;padding:14px 22px;border:1px solid var(--line);border-radius:12px;background:var(--white)}
.method-nav h2{font-size:17px;margin:0 0 6px;color:var(--muted)}
.method-nav ol{margin:0;padding-left:1.4em;font-size:16px;line-height:1.9}
.teacher-method{margin:40px 0 18px;padding:clamp(16px,3vw,28px);border-radius:12px;background:var(--wash);scroll-margin-top:16px;font-size:17px;line-height:1.85;overflow-wrap:anywhere}
.teacher-method h2{font-size:23px;margin:0 0 4px;color:var(--ink)}
.teacher-method .method-span{margin:0 0 12px;font-size:14px;color:var(--muted)}
.teacher-method .callout{background:var(--white);margin:12px 0 16px}
.teacher-method .callout p:first-child{margin-top:0}.teacher-method .callout p:last-child{margin-bottom:0}
.method-body p{margin:.6em 0}
@media print{.method-nav{display:none}.teacher-method{break-inside:avoid;background:none;border:1px solid var(--line)}}
"""


def method_sections(lesson):
    """Each group's method, keyed by the purpose of its first question."""
    slug = lesson['slug']
    questions = [q for q in lesson['pages'] if q['kind'] == '练习']
    sections, links = {}, []
    for i, m in enumerate(lesson.get('methods', []), 1):
        numbers = [q['qnum'] for q in questions if q['purpose'] == m['purpose']]
        span = f'第 {numbers[0]} 题' if len(numbers) == 1 else f'第 {numbers[0]}–{numbers[-1]} 题'
        anchor = f'{slug}-g{i}'
        links.append(f'<li><a href="#{anchor}">第 {i} 组　{escape(m["name"])}</a>（{span}）</li>')
        sections[m['purpose']] = '\n'.join([
            f'<section class="teacher-method" id="{anchor}">',
            f'  <h2>第 {i} 组　{escape(m["name"])}</h2>',
            f'  <p class="method-span">{span} · 方法讲解</p>',
            f'  <div class="callout">{math_text(m["statement"])}</div>',
            f'  <div class="method-body">{math_text(m["explanation"])}</div>',
            '</section>'])
    nav = f'<nav class="method-nav" aria-label="本课各组解法"><h2>本课各组解法</h2><ol>{"".join(links)}</ol></nav>' if links else ''
    return nav, sections


BOOK_NUMBERS = {'1': '一', '3': '三', '4': '四'}


def source_link(source):
    """Label and PDF link of a question's source; None for questions written for the course."""
    if isinstance(source, tuple):
        return source
    if not source or source.startswith(('自编', '新增')):
        return None
    if ':' in source:
        return citation(source)
    if m := re.fullmatch(r'教材(\d) (第\d+讲 第(\d+)页 .*?)(?:（原题）)?', source):
        book, rest, page = m.groups()
        return f'主教材第{BOOK_NUMBERS[book]}册 {rest}', citation(f'主{book}:{page}:')[1]
    if m := re.fullmatch(r'数列(讲义|配套) (\d+) 第 (\d+) 页[， ](.*?)(?:（原题）)?', source):
        kind, lecture, page, rest = m.groups()
        label = f'{kind} {lecture} 第 {page} 页 {rest.replace("，", " ")}'
        return label, citation(f'{kind[0]}{lecture}:{page}:')[1]
    raise ValueError(f'无法识别的出处：{source}')


def teacher_card(anchor, heading, prompt, answer, reason, source):
    cite = source_link(source)
    return '\n'.join([
        f'<article class="teacher-card" id="{anchor}">',
        f'  <h2>{heading}</h2>',
        f'  <div class="teacher-prompt question">{prompt}</div>',
        f'  <div class="teacher-solution"><h3>答案</h3><div class="teacher-keys">{answer}</div></div>',
        f'  <div class="teacher-solution"><h3>解析</h3><div class="teacher-reason">{reason}</div></div>',
        *([f'  <p class="teacher-source">出处：<a href="{cite[1]}" target="_blank" rel="noopener">{escape(cite[0])}</a></p>']
          if cite else []),
        '</article>'])


def teacher_answers(lesson):
    slug, training = lesson['slug'], 'section' in lesson
    nav, sections = method_sections(lesson)
    lines = ['', '<main class="catalog answers" id="top">',
             f'<a class="back" href="{slug}.html">← 返回课件</a>',
             f'<h1>{escape(lesson["title"])} · 参考答案</h1>', *([nav] if nav else []), f'<section id="{slug}">']
    for page, q in enumerate(lesson['pages'], lesson.get('first_page', 2)):
        if q['kind'] == '练习':
            if q['purpose'] in sections:
                lines.append(sections.pop(q['purpose']))
            stage = (q['purpose'] if q['level'] == '综合题' else q['level']) if training else ''
            if 'solution_html' in q:
                prompt = q['text'].replace('___', '<span class="paper-blank" aria-label="填写答案"></span>')
                answer, reason = q['answer_html'], q['solution_html']
            else:
                keys = [answer_text(key) for key in q['keys']]
                prompt = math_text(q['text'])
                answer = keys[0] if len(keys) == 1 else '<ol>' + ''.join(f'<li>{k}</li>' for k in keys) + '</ol>'
                reason = f'<p>{math_text(q.get("reason") or q["solution"])}</p>'
            lines.append(teacher_card(f'{slug}-q{q["qnum"]}', f'第 {q["qnum"]:02d} 题' + (f' · {stage}' if stage else ''),
                                      prompt, answer, reason, q.get('source')))
        elif q['kind'] == '思考题':
            lines.append(teacher_card(f'{slug}-p{page}', f'思考题 · 第 {page} 页 · {q["title"]}', math_text(q['text']),
                                      escape(q['short_answer']), math_text(q['solution']), q.get('source')))
        for i, (label, prompt, answer, reason) in enumerate(q.get('teacher', []), 1):
            category = q.get('teacher_kind', '例题')
            lines.append(teacher_card(f'{slug}-p{page}' + (f'-{i}' if i > 1 else ''), f'{category} · 第 {page} 页 · {label}',
                                      prompt, answer, reason if reason.startswith('<div') else f'<p>{reason}</p>', None))
    return '\n'.join([*lines, '</section>', '</main>', ''])


def count(lesson):
    return sum(p['kind'] in ('练习', '思考题') for p in lesson['pages'])


def cards(lessons):
    def size(l):
        if l.get('first_page') == 1:
            return f'{len(l["pages"])} 页 · {count(l)} 道思考题'
        return f'{count(l)} 题' if count(l) else f'{len(l["pages"])} 页'
    return ''.join(f'<a class="card" href="{l["slug"]}.html"><small>{l["slug"][:2]} · 考纲 {l["ids"]} · {size(l)}</small>'
                   f'<h2>{l["title"]}</h2><p>{l["sub"]}</p></a>' for l in lessons)


def source_index():
    details = []
    for lesson in [*PRACTICE, REVIEW]:
        slug = lesson['slug']
        items = []
        for page, q in enumerate(lesson['pages'], 2):
            if q['kind'] != '练习':
                continue
            label, link = citation(q['source'])
            group = q['purpose'] if q['level'] in ('综合题', '') else f'{q["purpose"]} · {q["level"]}'
            number = len(items) + 1
            items.append(f'<li><a href="{slug}.html#page={page}">第 {number:02d} 题</a> · {group}　'
                         f'<a href="{link}">{escape(label)}</a></li>')
        details.append(f'<details id="sources-{slug[:2]}"><summary>{slug[:2]} {lesson["title"]} · '
                       f'考纲 {lesson["ids"]} · {len(items)} 题</summary><ul>{"".join(items)}</ul></details>')
    return ''.join(details)


def catalog_and_sources():
    counts = [Counter('思考题' if p['kind'] == '思考题' else p['level']
                      for p in lesson['pages'] if p['kind'] in ('练习', '思考题')) for lesson in LESSONS]
    total = sum(counts, Counter())
    question_count = sum(total.values())
    practice_count = sum(map(count, PRACTICE))
    group_count = sum(len({p['purpose'] for p in l['pages'] if p['kind'] == '练习'}) for l in PRACTICE)
    basic = BASIC_LESSONS
    advanced = [arithmetic_properties.LESSON, *PRACTICE]
    property_thoughts = count(arithmetic_properties.LESSON)
    chapter = ('<main class="catalog"><a class="back" href="../index.html">← 新课程总入口</a><header>'
               '<small>深国交 A1 数学 · 第 4 章</small><h1>数列</h1><p class="lead" lang="en">Sequences</p>'
               '</header><h2 class="section-title">基础</h2>'
               f'<p>{len(basic)} 课 · {total["简单题"] + total["难题"]} 道练习 · {total["思考题"] - property_thoughts} 道思考题</p>'
               f'<nav class="grid" aria-label="基础">{cards(basic)}</nav>'
               '<h2 class="section-title">进阶</h2>'
               f'<p>{len(advanced)} 课 · {group_count} 组训练 · {practice_count} 题 · {property_thoughts} 道思考题</p>'
               f'<nav class="grid" aria-label="进阶">{cards(advanced)}</nav>'
               '<h2 class="section-title">习题集</h2>'
               f'<nav class="grid" aria-label="习题集">{cards([REVIEW])}</nav>'
               '<h2 class="section-title">老师资料</h2>'
               '<div class="site-links"><a href="sources.html">考纲覆盖与教材来源</a></div><footer>每个课件均可独立离线打开。'
               '用方向键或按钮翻页，答题框填好后按回车检查。思考题和其他课件中的纸笔练习可按页面提示核对。</footer></main>')
    write(OUT / 'index.html', '第4章 · 数列', chapter, extra_css='''
    .card p{margin:0}
    .catalog header{margin-bottom:0}.catalog .lead{margin:0}.catalog h1{margin-bottom:0}
    ''')
    build_index()

    def breakdown(c):
        if not c:
            return '<td>仅列性质</td><td>—</td>'
        if not (c["简单题"] + c["难题"]):
            return f'<td>0 / 0 / {c["思考题"]}</td><td>—</td>'
        ratio = c["难题"] / (c["简单题"] + c["难题"])
        return f'<td>{c["简单题"]} / {c["难题"]} / {c["思考题"]}</td><td>{ratio:.0%}</td>'

    rows = ''.join(f'<tr><td><a href="{l["slug"]}.html">{l["slug"][:2]} {l["title"]}</a></td><td>{l["ids"]}</td>'
                   f'{breakdown(c)}</tr>'
                   for l, c in zip(LESSONS, counts))
    handouts = '../../reference/高考教材/07-数列/'
    body = ('<main class="catalog guide"><a class="back" href="index.html">← 本章目录</a>'
            '<h1>数列 · 考纲覆盖与教材来源</h1>'
            '<p><a href="../../course-prompts/scie-a1-math-syllabus.md#4-数列">深国交 A1 数学考纲</a>　'
            '<a href="课件规划.md">本章规划与选题记录</a></p>'
            '<h2>基础过关</h2><div class="table-scroll"><table><thead><tr><th>课次</th><th>考纲</th>'
            '<th>简单练习 / 难题 / 思考题</th><th>难题占比</th></tr></thead>'
            f'<tbody>{rows}<tr><td>合计（{question_count} 题）</td><td></td>'
            f'{breakdown(total)}</tr></tbody></table></div>'
            f'<p>编号练习共 {total["简单题"] + total["难题"]} 道，其中难题 {total["难题"]} 道。'
            f'另有 {total["思考题"]} 道思考题，不计入难题比例。</p>'
            '<p>基础过关覆盖 4.1 至 4.3。第 13 课 C07 涉及 4.4，第 12 课练习 4.5 中的周期问题。</p>'
            '<p id="sources-04">04 数学语言表达依据 <a href="../../reference/A1教材/textbook3.pdf#page=46">'
            'A1 教材第三册第 6 讲第 53–54 页</a>，共 7 节，20 页。<a href="04-arithmetic-properties.html#page=4">第 4 页</a>观察等间隔取项，'
            '<a href="04-arithmetic-properties.html#page=7">第 7 页</a>比较等长分段的和，'
            '<a href="04-arithmetic-properties.html#page=10">第 10 页</a>从中间项求前 2n−1 项的和，'
            '<a href="04-arithmetic-properties.html#page=13">第 13 页</a>由奇数项求和公式推导项比与和比的关系，'
            '<a href="04-arithmetic-properties.html#page=16">第 16 页</a>由求和公式推导前 n 项平均数的通项公式，'
            '<a href="04-arithmetic-properties.html#page=19">第 19 页</a>用阶梯图说明前 n 项和的最大值。</p>'
            f'{infinite_series.source_index()}'
            '<h2>分类题型与综合题</h2>'
            f'<p>分类训练 {practice_count} 题，综合题 {count(REVIEW)} 题。点击题号进入课件，点击出处查看原题。'
            '查阅 PDF 需要保留仓库中的 reference 目录。</p>'
            f'{source_index()}'
            '<h2 id="references">教材与练习</h2><ul>'
            '<li><a href="../../reference/A1教材/textbook3.pdf#page=46">A1 教材第三册</a>'
            '第 6、7 讲的等差与等比数列，第 8 讲的周期求和。</li>'
            f'<li><a href="{handouts}第1讲　数列的概念及简单表示法.pdf">数列讲义 1</a>'
            '第 2 至 6 页的定义、通项、递推与前 n 项和。</li>'
            f'<li><a href="{handouts}第2讲　等差数列及其前n项和.pdf#page=2">数列讲义 2</a>'
            '第 2 至 4、8 至 10、13 页的等差数列与求和练习。</li>'
            f'<li><a href="{handouts}第3讲　等比数列及其前n项和.pdf#page=2">数列讲义 3</a>'
            '第 2、3、9、10、12 页的概念辨析、插项、求公比与有限求和。</li>'
            f'<li><a href="{handouts}第5讲　数列的综合应用.pdf#page=3">数列讲义 5</a>'
            '第 3 页的等差数列求和与分桃问题。</li>'
            f'<li>配套练习 <a href="{handouts}第1讲　高效演练分层突破.pdf">第 1 讲</a>、'
            f'<a href="{handouts}第4讲　高效演练分层突破.pdf#page=4">第 4 讲</a>、'
            f'<a href="{handouts}第5讲　高效演练分层突破.pdf#page=2">第 5 讲</a>，'
            '练习由和还原项、分组求和与实际应用。</li></ul>'
            '<p>全章以 A1 教材为基础，三部分都先从这套教材选题。只有需要补充同类题或降低难度时，才从 tmp/source 中的教材和习题选题。'
            '2024–2026 年深国交真题留作摸底，模考题留作测试。</p>'
            '<p>数值及表达式判题使用 Nerdamer。</p></main>')
    write(OUT / 'sources.html', '数列 · 课次规划与资料说明', body, '''
function showSources(){
 const section=document.getElementById(location.hash.slice(1));
 if(section?.matches('details'))section.open=true;
}
showSources();
window.addEventListener('hashchange',showSources);
''')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for lesson in ALL_LESSONS:
        make_deck(lesson)
    catalog_and_sources()
    question_count = sum(map(count, ALL_LESSONS))
    print(f'Built {len(ALL_LESSONS)} lessons, {question_count} exercises and answer key: {OUT}')


if __name__ == '__main__':
    main()
