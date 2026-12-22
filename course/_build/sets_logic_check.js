// Every question is self-contained so answers survive navigation in this deck.
const clean = text => text.replace(/ᶜ/g,"'").replace(/²/g,'^2').normalize('NFKC').trim()
 .replace(/[−–﹣]/g,'-').replace(/、/g,',').replace(/\s+/g,'')
 .replace(/<=/g,'≤').replace(/>=/g,'≥').replace(/!=|<>/g,'≠')
 .replace(/∗/g,'*').replace(/\^([+*])$/,'$1');

const synonyms = {
 '对':['正确','真','真命题','√','✓','✔','T','t'],
 '错':['错误','假','假命题','×','✗','✘','F','f'],
 '∈':['属于','in'], '∉':['不属于','notin'],
 '∀':['任意','任意的','所有','每个','对于任意','forall'], '∃':['存在','至少存在一个','exists'],
 '存在':['有','存在着','至少有','至少存在'], '不相等':['不等','不同','不一样','并不相等','≠'],
 '所有':['所有的','每个','每一个','任意','任意一个','一切','任何','全部','全部的'],
 '不是':['并非','不是一个','不属于'], '没有':['无','不存在','不含','没有任何','不具有'],
 '或':['∨','或者'], '且':['∧','并且'],
 '充分不必要':['充分非必要','充分但不必要','充分而不必要','充分且不必要','充分但非必要','充分而非必要','充分且非必要'],
 '必要不充分':['必要非充分','必要但不充分','必要而不充分','必要且不充分','必要但非充分','必要而非充分','必要且非充分'],
 '充要':['充分必要','充分且必要','充分又必要','既充分又必要','必要且充分','充分和必要','充分与必要','充分并且必要','⇔'],
 '图示法':['图示','图形法','图形表示法','韦恩图','韦恩图法','文氏图法','Venn图法','Venn图'],
 '自然语言':['自然语言法','自然语言表示法','自然语言描述法','语言描述法','文字法','文字描述法','自然语言描述'],
 '列举法':['列举','枚举法','列举表示法'], '描述法':['描述','特征性质描述法','特征描述法','性质描述法']
};
function matchesWord(value,key){
 if(key==='真')key='对';
 if(key==='假')key='错';
 if(['充分不必要','必要不充分','充要'].includes(key))value=value.replace(/条件$/,'');
 return value===key || (synonyms[key]||[]).includes(value);
}

// Four bits represent the four truth assignments or the four Venn regions.
// Parse only the permitted symbols. No submitted text is executed.
function regions(value,isSet){
 let s=isSet ? value.replace(/∁_?U|C_?U(?=[(AB])|C(?=[(AB])/g,'∁')
                    .replace(/[\\-]/g,'∖').replace(/补/g,'∁').replace(/交/g,'∩').replace(/并/g,'∪')
             : value.replace(/并且|且|&&|&/g,'∧').replace(/或者|或|\|\|/g,'∨').replace(/非|!|~/g,'¬');
 if(isSet ? /[^ABU∁∩∪∖'()]/.test(s) : /[^pq¬∧∨()]/.test(s))return null;
 const names=isSet?{A:12,B:10,U:15}:{p:12,q:10};
 const neg=isSet?'∁':'¬', meet=isSet?'∩':'∧',join=isSet?'∪':'∨';
 let i=0;
 function atom(){
  if(s[i]===neg){i++;return 15^atom()}
  let bits;
  if(s[i]==='('){
   i++;bits=union();
   if(s[i++]!==')')throw Error();
  }else{
   bits=names[s[i++]];
   if(bits===undefined)throw Error();
  }
  while(s[i]==="'"){bits^=15;i++}
  return bits;
 }
 function intersection(){
  let x=atom();
  while(s[i]===meet||s[i]==='∖'){
   const op=s[i++],y=atom();
   x&=op===meet?y:15^y;
  }
  return x;
 }
 function union(){
  let x=intersection();
  while(s[i]===join){i++;x|=intersection()}
  return x;
 }
 try{const bits=union();return i===s.length?bits:null}catch{return null}
}
function finiteSet(raw,key){
 // Keep spaces between digits from silently joining two elements.
 const parts=raw.normalize('NFKC').trim().replace(/^\{(.*)\}$/,'$1').split(/[,、]/)
  .map(part=>part.trim().replace(/[−–]/g,'-'));
 if(!parts.every(part=>/^[+-]?\d+$/.test(part)))return false;
 const actual=parts.map(Number),expected=key.split(',').map(Number);
 return actual.length===expected.length && expected.every(n=>actual.includes(n));
}
function interval(value){
 // Normalize complete integer endpoints only. Keep extra signs and nonzero decimals.
 return value.replace(/infinity|inf|oo|无穷大?/gi,'∞').replace(/,\+∞/g,',∞')
  .replace(/([[(,])([+-]?\d+)(?:\.0+)?(?=[,\])])/g,(_,before,n)=>before+BigInt(n))
  .split(/[∪U]/).sort().join('∪');
}
function range(value,key){
 if(key==='m≤-2或m≥2'){
  if(['|m|≥2','∣m∣≥2','2≤|m|','m^2≥4','4≤m^2'].includes(value))return true;
  const sides=value.split(/[或∨]/).map(x=>x==='-2≥m'?'m≤-2':x==='2≤m'?'m≥2':x);
  return sides.sort().join('或')===key.split('或').sort().join('或')||
         interval(value.replace(/^m∈/,''))===interval('(-∞,-2]∪[2,+∞)');
 }
 const cut=key.slice(2);
 return value===key||value===cut+'≤a'||interval(value.replace(/^a∈/,''))==='['+cut+',∞)';
}
function statement(value,key){
 if(key==='a=0或b=0'||key==='a≠0且b≠0'){
  const zero=key.startsWith('a=');
  const words=value.replace(/^[ab][,和与][ab]中?/,'').replace(/零/g,'0');
  if(/^(a[,和与]b|b[,和与]a)/.test(value)&&
     (zero?/^至少有?一个(为|等于|是)0$/:/^(都|均)(不为|不是|不等于|非)0$/).test(words))return true;
  const parts=value.replace(/且/g,'∧').replace(/或/g,'∨').split(zero?'∨':'∧');
  return parts.map(x=>x.replace(/^0([=≠])([ab])$/,(_,op,v)=>v+op+'0')).sort().join(zero?'或':'且')===key;
 }
 const match=value.match(/^([^=≠<>≤≥]+)([=≠<>≤≥])([^=≠<>≤≥]+)$/);
 if(!match)return false;
 let [,left,op,right]=match;
 if(left==='0'||left==='3'){
  [right,left]=[left,right];
  op=({'<':'>','>':'<','≥':'≤','≤':'≥'})[op]||op;
 }
 left=left.replace(/^(a|b)[*×·](a|b)$/,'$1$2').replace(/^ba$/,'ab');
 return left.split('+').sort().join('+')+op+right===key;
}
function valid(el){
 const {kind,key}=el.dataset,raw=el.value,value=clean(raw);
 switch(kind){
  // optional:命题
  case '命题':return value.toLowerCase().replace(/^(非|~|!)/,'¬')===key;
  // end optional
  // optional:条件词
  case '条件词':{
   const word=value.replace(/条件$/,'');
   if(key==='既不充分也不必要')return /^(既)?不充分(也|又|且|和|、|,)?不必要$/.test(word);
   return word===key;
  }
  // end optional
  // optional:判推
  case '判推':{
   const pair=raw.normalize('NFKC').trim().replace(/[−–]/g,'-').replace(/^\((.*)\)$/,'$1')
    .match(/^\s*([+-]?\d+)\s*[,、]\s*([+-]?\d+)\s*$/);
   if(!pair)return false;
   const a=BigInt(pair[1]),b=BigInt(pair[2]);
   if(key==='绝对值到大小')return a*a>b*b&&a<=b;
   if(key==='大小到绝对值')return a>b&&a*a<=b*b;
   // a/b > 1 and a <= b require a negative denominator.
   return key==='商与大小'&&b<0n&&a<b;
  }
  // end optional
  // optional:反例
  case '反例':{
   const pair=raw.normalize('NFKC').trim().replace(/[−–]/g,'-').replace(/^\((.*)\)$/,'$1')
    .match(/^\s*([+-]?\d+)\s*[,、]\s*([+-]?\d+)\s*$/);
   if(!pair)return false;
   const a=BigInt(pair[1]),b=BigInt(pair[2]);
   return key==='平方比较'&&a*a>b*b&&a<b;
  }
  // end optional
  case '数值':return /^\+?\d+(?:\.0+)?$/.test(raw.normalize('NFKC').trim())&&Number(value)===Number(key);
  case '数集':return key.split(',').includes(value);
  case '集合':return finiteSet(raw,key);
  case '序号':return /^[1-4](,?[1-4])*$/.test(value)&&value.replace(/,/g,'').split('').sort().join('')===key;
  case '区间':return interval(value)===interval(key);
  case '范围':return range(value,key);
  case '式':return statement(value,clean(key));
  case '逻辑':case '区域':{
   const set=kind==='区域',result=regions(value,set);
   return result!==null&&result===regions(key,set);
  }
  default:return matchesWord(value,key);
 }
}
document.querySelectorAll('form').forEach(form=>{
 const inputs=[...form.querySelectorAll('input')],status=form.querySelector('[role=status]');
 let active=inputs[0];
 function clear(el){
  el.parentNode.removeAttribute('data-mark');
  el.nextElementSibling.textContent='';
  el.removeAttribute('aria-invalid');
 }
 inputs.forEach(el=>{
  el.onfocus=()=>{active=el};
  el.oninput=()=>{
   clear(el);
   if(el.dataset.group)inputs.filter(other=>other.dataset.group===el.dataset.group).forEach(clear);
   status.textContent='';
  };
 });
 form.querySelectorAll('[data-insert]').forEach(btn=>{
  btn.onmousedown=e=>e.preventDefault();
  btn.onclick=()=>{
   const value=btn.dataset.insert;
   active.focus();
   if(active.classList.contains('short'))active.value=value;
   else active.setRangeText(value,active.selectionStart,active.selectionEnd,'end');
   active.dispatchEvent(new Event('input',{bubbles:true}));
  };
 });
 form.onsubmit=e=>{
  e.preventDefault();
  let correct=0;
  const used=new Set();
  for(const el of inputs){
   const {group}=el.dataset;
   let ok=valid(el);
   if(group){
    const match=inputs.find(other=>other.dataset.group===group&&matchesWord(clean(el.value),other.dataset.key));
    ok=!!match&&!used.has(match);
    if(ok)used.add(match);
   }
   const mark=!el.value.trim()?'pending':ok?'right':'wrong';
   el.parentNode.dataset.mark=mark;
   el.setAttribute('aria-invalid',String(mark==='wrong'));
   el.nextElementSibling.textContent={right:'✓',wrong:'×',pending:'未填'}[mark];
   if(ok)correct++;
  }
  status.textContent=correct===inputs.length?'回答正确':inputs.length===1?'请再检查一下。':'答对 '+correct+' / '+inputs.length+' 空';
 };
});
