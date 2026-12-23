'use strict';
const get = s => document.querySelector(s);
const all = s => [...document.querySelectorAll(s)];
const jade = '#006950', rust = '#b34b21', ink = '#183c34', grey = '#657e76', pale = '#dbe7df';
const num = n => String(n).replace('-', '−');
const label = (x,y,s,c=ink,size=23) =>
  '<text x="'+x+'" y="'+y+'" text-anchor="middle" fill="'+c+'" style="font-size:'+size+'px">'+String(s).replaceAll('<','&lt;')+'</text>';
const line = (x,y,r,b,c=grey,w=1.6,dash=false) =>
  '<line x1="'+x+'" y1="'+y+'" x2="'+r+'" y2="'+b+'" stroke="'+c+'" stroke-width="'+w+'" '+
  (dash?'stroke-dasharray="6 5"':'')+'/>';
const point = (x,y,closed,c=jade) =>
  '<circle cx="'+x+'" cy="'+y+'" r="6.5" stroke="'+c+'" fill="'+(closed?c:'#fcfbf6')+'" stroke-width="3.5"/>';
const axis = (y,x=24,r=478) => line(x,y,r,y)+line(r-10,y-6,r,y)+line(r-10,y+6,r,y);
const bar = (x,r,y,c=jade) => line(x,y,r,y,c,7);
const both = (l,r,y,closed,c=jade) => bar(l,r,y,c)+point(l,y,closed,c)+point(r,y,closed,c);
function prepare(svg) {
  const host=svg.closest('section'), slider=host.querySelector('input[type=range]');
  const low=Number(slider.min), high=Number(slider.max);
  const X=t=>40+420*(t-low)/(high-low);
  function fixedDistance(v) {
    const a=6, x=X(v), center=X(a);
    let drawing=axis(85,12,488);
    for(let i=low;i<=high;i++) {
      const major=i%6===0;
      drawing+=line(X(i),major?75:80,X(i),major?95:90,grey,1.6);
      if(major && i!==a) drawing+=label(X(i),128,num(i),grey,22);
    }
    drawing+=bar(x,center,85)+point(center,85,true,jade)+label(center,128,'a = 6',jade,26);
    const textX=Math.max(48,Math.min(452,x));
    drawing+=line(x,45,x,79,rust,2)+point(x,85,true,rust)+label(textX,33,'x = '+num(v),rust,25);
    svg.innerHTML=drawing;
    svg.setAttribute('aria-label','数轴上 a = 6，x = '+num(v));
  }
  function distanceSum(v) {
    const a=0, b=6, x=X(v), blue='#285ca0';
    const xa=Math.abs(v-a), xb=Math.abs(v-b), ab=Math.abs(a-b);
    const measure=(start,end,y,offset,formula,color)=>{
      const mid=Math.max(78,Math.min(422,(start+end)/2));
      const segment=start===end?point(start,y,true,color):both(start,end,y,true,color);
      return segment+label(mid,y+offset,formula,color,25);
    };
    let drawing=axis(187,12,488);
    for(let i=low;i<=high;i++) drawing+=line(X(i),182,X(i),192,grey,1.5);
    drawing+=line(X(a),54,X(a),260,grey,1.4,true)+line(X(b),120,X(b),260,grey,1.4,true)
      +line(x,54,x,187,rust,2,true);
    drawing+=measure(x,X(a),54,-19,'|x − a| = '+xa,jade)
      +measure(x,X(b),120,-19,'|x − b| = '+xb,blue)
      +measure(X(a),X(b),260,39,'|a − b| = '+ab,ink);
    drawing+=point(X(a),187,true,jade)+label(X(a),224,'a = '+a,jade,25)
      +point(X(b),187,true,blue)+label(X(b),224,'b = '+b,blue,25)
      +point(x,187,true,rust)+label(Math.max(48,Math.min(452,x)),166,'x = '+num(v),rust,25);
    const relation=xa+xb===ab?'=':'>';
    const caption=host.querySelector('figcaption');
    caption.innerHTML='<span>'+xa+'</span> + <span>'+xb+'</span> '+relation+' '+ab;
    svg.innerHTML=drawing;
    svg.setAttribute('aria-label','a = '+a+'，b = '+b+'，x = '+num(v)+'，'+caption.textContent);
  }
  function update() {
    const v=slider.valueAsNumber;
    slider.setAttribute('aria-valuetext',num(v));
    if(svg.dataset.plot==='distance') fixedDistance(v);
    else distanceSum(v);
  }
  slider.oninput=update;
  update();
}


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
    .replace(/∞|infinity/g,'inf').replace(/≤/g,'<=').replace(/≥/g,'>=');
  if(/\d\s+\d/.test(s)) return null;
  s=s.replace(/\s/g,'').replace(/^[xab]∈/,'').replace(/^\{x[|:](.*)\}$/,'$1');
  if(['>','<','='].includes(s)) return s;
  if(['r','实数集','全体实数'].includes(s)) return '(-inf,inf)';
  if(['∅','无解','空集','{}'].includes(s)) return 'empty';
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
function practice(form) {
  const inputs=form.querySelectorAll('input'), status=form.querySelector('[role=status]');
  const choice=/^[A-D]$/.test(inputs[0].dataset.answer);
  const normalize=value=>choice?value.normalize('NFKC').trim().toUpperCase():
    canonical(value.normalize('NFKC').replace(/[ck]/gi,'x'));
  const options=form.querySelectorAll('[data-order]');
  for(const option of options) option.onclick=()=>{
    const input=inputs[0];
    input.value=option.dataset.order;
    input.dispatchEvent(new Event('input'));
    input.focus({preventScroll:true});
  };
  for(const input of inputs) input.oninput=()=>{
    for(const option of options) option.setAttribute('aria-pressed',String(normalize(input.value)===option.dataset.order));
    input.parentElement.className='slot';
    input.nextElementSibling.textContent='';
    input.removeAttribute('aria-invalid');
    status.textContent='回车也可检查';
  };
  form.onsubmit=e=>{
    e.preventDefault();
    let correct=true;
    for(const input of inputs) {
      const answer=normalize(input.dataset.answer);
      const ok=answer!==null && normalize(input.value)===answer;
      input.setAttribute('aria-invalid',String(!ok));
      input.parentElement.className='slot '+(ok?'ok':'bad');
      input.nextElementSibling.textContent=ok?'✓':'×';
      if(!ok) correct=false;
    }
    status.textContent=correct?'正确':'再试一次';
  };
}

if(new URLSearchParams(location.search).has('teacher')) {
  get('#deck').hidden=true;
  get('#teacher').hidden=false;
  document.title=get('#teacher h1').textContent;
  document.getElementById(location.hash.slice(1))?.scrollIntoView();
} else {
  const pages=all('main section');
  let page;
  function show() {
    const n=Number(location.hash.match(/^#p(\d+)$/)?.[1]);
    page=pages[n-1]?n:1;
    pages.forEach((p,i)=>p.hidden=i!==page-1);
    const current=pages[page-1];
    get('select').value=page;
    get('#count').textContent=page+' / '+pages.length;
    get('.progress').style.width=page/pages.length*100+'%';
    get('#prev').disabled=page===1;
    get('#next').disabled=page===pages.length;
    const id=current.dataset.num?'q'+current.dataset.num:'n'+page;
    get('#guide').href='?teacher#'+(document.getElementById(id)?id:'teacher');
    get('main').scrollTop=0;
  }
  function go(n) {
    if(pages[n-1]) location.hash='p'+n;
  }
  all('svg[data-plot]').forEach(prepare);
  all('form').forEach(practice);
  get('select').onchange=e=>go(+e.target.value);
  get('#prev').onclick=()=>go(page-1);
  get('#next').onclick=()=>go(page+1);
  window.addEventListener('hashchange',show);
  window.addEventListener('keydown',e=>{
    if(e.target.matches('input,textarea,select') || e.altKey || e.ctrlKey || e.metaKey) return;
    if(e.key==='ArrowLeft' || e.key==='ArrowRight') {
      e.preventDefault();
      go(page+(e.key==='ArrowLeft'?-1:1));
    }
  });
  show();
}
