'use strict';
const $=s=>document.querySelector(s);
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function norm(s){
 return String(s).replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+/g,p=>'^('+p.normalize('NFKC')+')').normalize('NFKC').replace(/[−–—]/g,'-').replace(/[×·⋅]/g,'*').replace(/÷/g,'/').replace(/\*\*/g,'^').replace(/π/g,'pi').replace(/\s+/g,'').replace(/，/g,',');
}
function expr(s){
 s=norm(s).replace(/ln(?=\()/g,'log').replace(/lg(?=\()/g,'log10').replace(/√\(/g,'sqrt(').replace(/√([0-9]+(?:\.[0-9]+)?|[a-z])/g,'sqrt($1)');
 // Explicit base notation: log_2(3), log2(3), log_(1/2)(3).
 s=s.replace(/log_?\(([^()]*)\)\(([^()]*)\)/g,'(log($2)/log($1))');
 s=s.replace(/log_?([0-9]+)\(([^()]*)\)/g,'(log($2)/log($1))');
 if(s.length>160||!/^[0-9a-z+*/^().,-]+$/i.test(s)||/\^\(?\d{4,}/.test(s))throw Error('format');
 s=s.replace(/\b[abxy]{2,}\b/g,word=>word.split('').join('*'));
 const names=s.match(/[a-z]+/gi)||[];
 if(names.some(x=>!['x','y','a','b','t','m','n','k','r','s','c','pi','e','sqrt','log','abs'].includes(x)))throw Error('format');
 return s;
}
function same(a,b){
 a=expr(a);b=expr(b);
 const aa=nerdamer(a),bb=nerdamer(b);
 // Accept an exact symbolic identity only, without numerical sampling.
 return nerdamer('simplify(('+aa.text()+')-('+bb.text()+'))').expand().text()==='0';
}
function endpoint(s){s=norm(s).replace(/infinity|∞/gi,'inf');if(/^[+]?inf$/i.test(s))return 'inf';if(s==='-inf')return '-inf';return expr(s)}
function number(s){if(s==='inf')return Infinity;if(s==='-inf')return -Infinity;const a=nerdamer(s);if(a.variables().length)throw Error('format');const n=Number(a.evaluate().text());if(!Number.isFinite(n))throw Error('format');return n}
function endpointSame(a,b){return a===b||(!a.includes('inf')&&!b.includes('inf')&&same(a,b))}
function intervals(s){
 s=norm(s).replace(/∞/g,'inf').replace(/∪|或/g,'U').replace(/^x∈/,'').replace(/\\cup/g,'U');
 if(['R','ℝ','实数','全体实数'].includes(s))s='(-inf,inf)';
 if(['∅','空集','empty'].includes(s))return [];
 const out=s.split('U').map(part=>{
  const m=part.match(/^([[(])(.+),(.+)([\])])$/);if(!m)throw Error('format');
  const lo=endpoint(m[2]),hi=endpoint(m[3]);const a=number(lo),b=number(hi);
  if(a>b||a===b&&(m[1]!=='['||m[4]!==']')||a===Infinity||b===-Infinity)throw Error('format');
  if((!Number.isFinite(a)&&m[1]==='[')||(!Number.isFinite(b)&&m[4]===']'))throw Error('format');
  return {lo,hi,a,b,l:m[1]==='[',r:m[4]===']'};
 }).sort((a,b)=>a.a-b.a||Number(b.l)-Number(a.l));
 const merged=[];
 for(const cur of out){const last=merged.at(-1);if(last&&(cur.a<last.b||cur.a===last.b&&(cur.l||last.r))){if(cur.b>last.b){last.hi=cur.hi;last.b=cur.b;last.r=cur.r}else if(cur.b===last.b)last.r=last.r||cur.r}else merged.push({...cur})}
 return merged;
}
function grade(value,key){
 if(!value.trim())return 'pending';
 try{
  if(key.type==='text')return key.accept.some(a=>norm(a)===norm(value))?'right':'wrong';
  if(key.type==='interval'){
   const a=intervals(value),b=intervals(key.value);
   return a.length===b.length&&a.every((p,i)=>p.l===b[i].l&&p.r===b[i].r&&endpointSame(p.lo,b[i].lo)&&endpointSame(p.hi,b[i].hi))?'right':'wrong';
  }
  return same(value,key.value??key)?'right':'wrong';
 }catch(e){return 'format'}
}
const pages=DATA.pages;
const work=pages.map(p=>p.kind==='练习'?{values:p.keys.map(()=>''),checked:false}:null);
let index=0;
const jump=$('#jump');
pages.forEach((p,i)=>{const o=document.createElement('option');o.value=i;o.textContent=`${i+1} · ${p.kind} · ${p.title}`;jump.append(o)});
function show(){
 const p=pages[index];const page=$('#page');
 page.innerHTML=`<section class="page"><div class="tag" data-kind="${esc(p.kind)}">${esc(p.kind)}</div><h1>${esc(p.title)}</h1><div id="content"></div></section>`;
 const content=$('#content');
 if(p.kind!=='练习'){content.innerHTML=p.body+(p.art||'')}
 else{
  let j=0;
  content.innerHTML='<div class="question">'+p.text.replace(/___/g,()=>{
   const key=p.keys[j],wide=key.type==='interval'||key.type==='expression'||(typeof key==='string'&&key.length>10);
   return `<label class="entry" data-mark=""><input type="text" class="${wide?'wide':''}" data-j="${j++}" aria-label="第${p.qnum}题第${j}空" autocomplete="off" spellcheck="false" maxlength="160"><b aria-hidden="true"></b></label>`;
  })+'</div><div class="marking"><button id="check" type="button">检查本题</button><span role="status" aria-live="polite" id="feedback"></span></div><p class="work-note">请在纸上保留简要演算，答题框只填最终答案。</p><details class="format-help"><summary>输入格式</summary><p>分数写 1/2，根式写 sqrt(2)，幂写 x^2，π 写 pi；自然对数写 ln(3)，其他底数可写 log_2(3)。区间示例：[0,1)；并集用 ∪ 或 U；无穷大用 inf，负无穷用 -inf。文字按题干要求填写。</p></details>';
  const record=work[index];const inputs=[...content.querySelectorAll('input')];
  function feedback(){
   const marks=inputs.map((input,i)=>record.checked?grade(input.value,p.keys[i]):'');
   marks.forEach((m,i)=>{const field=inputs[i].parentElement;field.dataset.mark=m;inputs[i].setAttribute('aria-invalid',String(m==='wrong'));inputs[i].nextElementSibling.textContent={right:'✓',wrong:'×',pending:'未填',format:'格式'}[m]||''});
   $('#feedback').textContent=!record.checked?'':marks.every(m=>m==='right')?'本题各空均正确':marks.map((m,i)=>m==='right'?'':`第${i+1}空：`+({wrong:'再检查一下',pending:'尚未填写',format:'请按输入格式重写；仍不能识别时请老师复核'}[m])).filter(Boolean).join('；');
  }
  inputs.forEach((input,i)=>{input.value=record.values[i];input.oninput=()=>{record.values[i]=input.value;record.checked=false;feedback()};input.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();record.checked=true;feedback()}}});
  $('#check').onclick=()=>{record.checked=true;feedback()};feedback();
 }
 $('#prev').disabled=index===0;$('#next').disabled=index===pages.length-1;jump.value=index;$('#count').textContent=`${index+1} / ${pages.length}`;
 $('#teacher-link').href=DATA.teacher+(p.kind==='练习'?`#${DATA.slug}-q${p.qnum}`:`#${DATA.slug}`);
 page.scrollTop=0;
 try{history.replaceState(null,'',`#page=${index+1}`)}catch(e){}
}
function move(d){index=Math.max(0,Math.min(pages.length-1,index+d));show()}
$('#prev').onclick=()=>move(-1);$('#next').onclick=()=>move(1);$('#cover').onclick=()=>{index=0;show()};jump.onchange=()=>{index=Number(jump.value);show()};
document.addEventListener('keydown',e=>{if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)||e.ctrlKey||e.altKey||e.metaKey)return;if(e.key==='ArrowRight'){e.preventDefault();move(1)}if(e.key==='ArrowLeft'){e.preventDefault();move(-1)}});
const initial=location.hash.match(/^#page=(\d+)$/);if(initial)index=Math.min(pages.length-1,Math.max(0,Number(initial[1])-1));show();
