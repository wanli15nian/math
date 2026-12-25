(() => {
// Canonical fractions keep recurring decimals distinct from exact answers.
function scalar(s) {
  if(s==='inf' || s==='+inf') return 'inf';
  if(s==='-inf') return s;
  const m=/^([+-]?)(\d+(?:\.\d*)?|\.\d+)(?:\/([+-]?\d+))?$/.exec(s);
  if(!m) return null;
  let n=BigInt(m[1]+m[2].replace('.',''));
  let d=10n**BigInt(m[2].split('.')[1]?.length || 0)*BigInt(m[3] || 1);
  if(!d) return null;
  if(d<0n) {n=-n; d=-d;}
  let a=n<0n?-n:n, b=d;
  while(b) [a,b]=[b,a%b];
  return (n/a)+'/'+(d/a);
}
function canonical(s) {
  s=s.normalize('NFKC').toLowerCase().replace(/[−–]/g,'-').replace(/⁄/g,'/')
    .replace(/∞|infinity|oo|无穷大?/g,'inf').replace(/≤/g,'<=').replace(/≥/g,'>=');
  if(s.length>120 || /\d\s+\d/.test(s)) return null;
  s=s.replace(/\s/g,'').replace(/^[xab]∈/,'').replace(/^\{x[|:](.*)\}$/,'$1');
  if (/^[a-z]∈/.test(s)) s=s.slice(2);
  if (/[<>]/.test(s)) s=s.replace(/(?<![a-z])[ukypvm](?![a-z])/g,'x');
  if(['r','实数集','全体实数','所有实数','实数'].includes(s)) return '(-inf,inf)';
  if(['∅','无解','空集','{}','empty','ø','不存在'].includes(s)) return 'empty';
  if (/^\{[^{}]+\}$/.test(s)) {
    const values=s.slice(1,-1).split(/[,、]/).map(scalar);
    if (values.some(v=>v===null || v.endsWith('inf'))) return null;
    return '{'+[...new Set(values)].sort().join(',')+'}';
  }
  const except=/^(?:x(?:!=|≠)|r[\\∖-]\{([^{}]+)\}$)/.exec(s);
  if(except) {
    const v=scalar(except[1] || s.slice(except[0].length));
    return v && ['(-inf,'+v+')','('+v+',inf)'].sort().join('U');
  }
  if(!/[()[\]<>]/.test(s)) return scalar(s);
  const parts=[];
  for(let part of s.split(/∪|u|或/)) {
    // Convert a chained comparison or a single ray into interval notation.
    const m=/^(?:([^<>]+)([<>]=?))?[xab](?:([<>]=?)([^<>]+))?$/.exec(part);
    if(m && (m[2] || m[3])) {
      if(m[2] && m[3] && m[2][0]!==m[3][0]) return null;
      const lt=(m[2] || m[3])[0]==='<';
      const [a,l,r,b]=lt?m.slice(1):m.slice(1).reverse();
      part=(l?.endsWith('=')?'[':'(')+(a || '-inf')+','+(b || 'inf')+(r?.endsWith('=')?']':')');
    }
    const range=/^([[(])([^,]+),([^,]+)([\])])$/.exec(part);
    if(!range) return null;
    const left=scalar(range[2]),right=scalar(range[3]);
    if(!left || !right) return null;
    parts.push(range[1]+left+','+right+range[4]);
  }
  return [...new Set(parts)].sort().join('U');
}
function expected(input) {
  return input.dataset.key ?? input.dataset.answer ?? input.dataset.solution;
}
function matches(value,key) {
  const raw=value.normalize('NFKC').trim();
  if (!raw) return false;
  if (/^[A-D]$/.test(key)) return raw.toUpperCase()===key;
  if (/^[是否]$/.test(key)) return raw===key;
  if (/^[<>≤≥=]$/.test(key)) return raw.replace('>=','≥').replace('<=','≤')===key;
  const answer=canonical(key);
  return answer!==null && canonical(raw)===answer;
}
function checkAnswer(input,value,key) {
  return input.checkAnswer ? input.checkAnswer(value,key,matches) : matches(value,key);
}
for (const form of document.forms) {
  const fields=[...form.querySelectorAll('input')], status=form.querySelector('[role=status]');
  const choices=form.querySelectorAll('.choice-table button,.options button,[data-order]');
  let active=fields[0];
  for (const i of fields) {
    const key=expected(i);
    const interval=/^[(\[]/.test(key)||key==='∅'||key==='empty';
    i.dataset.kind=interval?'区间':/^[A-D是否<>≤≥=]$/.test(key)?'符号':'数值';
    if (/[U∪]/.test(key)) i.dataset.union='';
    i.maxLength=120;
    i.onfocus=()=>active=i;
    i.oninput=()=>{
      delete i.parentElement.dataset.mark;
      i.parentElement.classList.remove('ok','bad');
      i.nextElementSibling.textContent='';
      i.removeAttribute('aria-invalid');
      for (const b of choices) b.setAttribute('aria-pressed',String(checkAnswer(i,i.value,b.dataset.order||b.value)));
      status.textContent='';
    };
  }
  for (const b of choices) (b.closest('tr')||b).onclick=()=>{
    active=fields[0];
    active.value=b.dataset.order||b.value;
    active.focus({preventScroll:true});
    active.dispatchEvent(new Event('input',{bubbles:true}));
  };
  for(const btn of form.querySelectorAll('[data-insert]')){
    btn.onmousedown=e=>e.preventDefault();
    btn.onclick=()=>{
      const value=btn.dataset.insert;
      active.focus({preventScroll:true});
      if(active.dataset.kind==='符号')active.value=value;
      else active.setRangeText(value,active.selectionStart,active.selectionEnd,'end');
      active.dispatchEvent(new Event('input',{bubbles:true}));
    };
  }
  form.onsubmit=e=>{
    e.preventDefault();
    let correct=0;
    for(const i of fields){
      const ok=checkAnswer(i,i.value,expected(i));
      const mark=!i.value.trim()?'pending':ok?'right':'wrong';
      i.parentElement.dataset.mark=mark;
      i.parentElement.classList.toggle('ok',ok);
      i.parentElement.classList.toggle('bad',mark==='wrong');
      i.setAttribute('aria-invalid',String(mark==='wrong'));
      i.nextElementSibling.textContent={right:'✓',wrong:'×',pending:'未填'}[mark];
      if(ok) correct++;
    }
    status.textContent=correct===fields.length?'回答正确':fields.length===1?'请再检查一下。':'答对 '+correct+' / '+fields.length+' 空';
    const feedback=correct===fields.length?form.dataset.rightFeedback:form.dataset.wrongFeedback;
    if(feedback && fields.some(i=>i.value.trim())) status.textContent+=' '+feedback;
  };
}
})();
