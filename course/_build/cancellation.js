(() => {
  function insert(el, text) {
    if (el.value.length < el.maxLength) el.setRangeText(text,el.selectionStart,el.selectionEnd,'end');
    el.dispatchEvent(new Event('input'));
    el.focus({preventScroll:true});
  }

  // Small integer polynomials. Monomial keys are sorted strings of variable names.
  // Retain the top-level product as well as its value to check complete factorisation.
  function check(test) { if (!test) throw new Error('format'); }
  function plus(a,b,sign=1n) {
    const c = new Map(a);
    for (const [k,n] of b) {
      const coefficient = (c.get(k)||0n) + sign*n;
      if (coefficient) c.set(k,coefficient); else c.delete(k);
    }
    check(c.size<=80);
    return c;
  }
  function times(a,b) {
    let c = new Map();
    for (const [x,u] of a) for (const [y,v] of b) {
      check(x.length+y.length<=12);
      const key = [...x,...y].sort().join('');
      const n = (c.get(key)||0n) + u*v;
      check(String(n).length<=45);
      if (n) c.set(key,n); else c.delete(key);
      check(c.size<=80);
    }
    return c;
  }
  const atom = poly => ({poly, factors:[poly], expanded:true});
  const scalar = n => atom(n ? new Map([['',n]]) : new Map());
  function product(a,b) {
    return {poly:times(a.poly,b.poly), factors:a.factors.concat(b.factors),
      expanded:a.expanded && b.expanded && a.poly.size<=1 && b.poly.size<=1};
  }
  function parse(raw) {
    const powers = '⁰¹²³⁴⁵⁶⁷⁸⁹';
    const s = raw.replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]+/gu,t=>'^'+[...t].map(c=>powers.indexOf(c)).join(''))
      .normalize('NFKC').replace(/[−–]/g,'-').replace(/[×·⋅]/g,'*').replace(/\*\*/g,'^');
    check(!/\d\s+\d/.test(s));
    const t = s.replace(/\s+/g,'').match(/\d+|./gu)||[];
    let i = 0;
    const take = x => t[i]===x && (++i>0);
    const digit = () => /^\d+$/.test(t[i]||'');
    const letter = () => /^[a-z]$/.test(t[i]||'');
    function power() {
      let v;
      if (take('(')) { v=sum(); check(take(')')); }
      else if (digit()) v=scalar(BigInt(t[i++]));
      else { check(letter()); v=atom(new Map([[t[i++],1n]])); }
      if (take('^')) {
        check(digit());
        const n=Number(t[i++]);
        check(n<=10 && v.factors.length*n<=70);
        let p=scalar(1n);
        for(let j=0;j<n;j++) p=product(p,v);
        return p;
      }
      return v;
    }
    function term() {
      let a=power();
      while(take('*') || t[i]==='(' || letter()) a=product(a,power());
      return a;
    }
    function sum() {
      const neg=take('-');
      if (!neg) take('+');
      let a=term();
      if(neg) a={...a,poly:plus(new Map(),a.poly,-1n)};
      while(t[i]==='+' || t[i]==='-') {
        const sign=t[i++]==='+' ? 1n : -1n, b=term();
        const poly=plus(a.poly,b.poly,sign);
        a={...atom(poly),expanded:a.expanded && b.expanded && poly.size===a.poly.size+b.poly.size};
      }
      return a;
    }
    const result=sum();
    check(i===t.length);
    return result;
  }
  function signature(p,ignoreSign=false) {
    const terms=[...p].sort(([a],[b])=>a<b?-1:a>b?1:0);
    const sign=ignoreSign && terms[0]?.[1]<0n ? -1n : 1n;
    return terms.map(([k,v])=>String(v*sign)+':'+k).join(',');
  }
  const factors = value => value.factors.filter(p=>p.size>1).map(p=>signature(p,true)).sort().join('|');
  for (const field of document.querySelectorAll('[data-property-check="polynomial"] input')) {
    const expected = signature(parse(field.dataset.key).poly);
    field.checkAnswer = raw => {
      // The input can contain the requested expression alone or its left-hand label.
      const value = raw.replace(/^\s*[fｆ][(（](?:[xｘ]|36|３６)[)）]\s*[=＝]\s*/i,'');
      try {
        return signature(parse(value).poly) === expected;
      } catch {
        return false;
      }
    };
  }
  for (const box of document.querySelectorAll('.algebra')) {
    const field=box.querySelector('input'), status=box.querySelector('[role=status]');
    const expected=parse(box.dataset.result);
    function grade() {
      const mark = (msg,state) => {
        box.dataset.mark=state;
        field.setAttribute('aria-invalid',String(state==='wrong'));
        status.textContent=msg;
      };
      if (!field.value.trim()) return mark('先写下你的结果。','pending');
      try {
        const value=parse(field.value);
        if(signature(value.poly)!==signature(expected.poly))
          return mark(box.dataset.feedback || '再检查一下每一项的符号和系数。','wrong');
        if(box.dataset.mode==='factor' && factors(value)!==factors(expected))
          return mark('等式成立。还能继续分解或提出公因数吗？','pending');
        if(box.dataset.mode==='expand' && !value.expanded)
          return mark('等式成立。请继续展开并合并同类项。','pending');
        mark('回答正确','right');
      } catch {
        mark('请用题中的字母写整系数式子，指数可写成 ^2。','pending');
      }
    }
    field.oninput=()=>{delete box.dataset.mark;field.removeAttribute('aria-invalid');status.textContent=''};
    field.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();grade()}};
    for(const button of box.querySelectorAll('[data-char]')) {
      button.onmousedown=e=>e.preventDefault();
      button.onclick=()=>insert(field,button.dataset.char);
    }
    box.querySelector('.check-it').onclick=grade;
  }
})();
