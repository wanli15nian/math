'use strict';
const one = s => document.querySelector(s);
const pages = [...document.querySelectorAll('main section')];
let page = 1;
function showPage() {
  const target = Number(location.hash.match(/^#p(\d+)$/)?.[1]);
  page = pages[target-1] ? target : 1;
  const current = pages[page-1];
  pages.forEach(p => p.hidden = p !== current);
  one('select').value = page;
  one('#prev').disabled = page === 1;
  one('#next').disabled = page === pages.length;
  one('#count').textContent = page + ' / ' + pages.length;
  one('.progress').style.width = page / pages.length * 100 + '%';
  one('main').scrollTop = 0;
  one('#guide').href = '?teacher#' + (current.dataset.num ? 'q' + current.dataset.num : 'teacher');
}
function turn(to) {
  if (pages[to-1]) location.hash = 'p' + to;
}

// Compare exact decimal and fractional values by cross multiplication.
function rational(s) {
  const m = /^([+-]?)(\d+(?:\.\d*)?|\.\d+)(?:\/([+-]?\d+))?$/.exec(s);
  if (!m) return null;
  const places = (m[2].split('.')[1] || '').length;
  const d = 10n ** BigInt(places) * BigInt(m[3] || 1);
  return d ? [BigInt(m[1]+m[2].replace('.','')), d] : null;
}
function equal(a,b) {
  if (b === 'inf') return a === 'inf' || a === '+inf';
  if (b === '-inf') return a === '-inf';
  const x = rational(a), y = rational(b);
  return !!(x && y && x[0]*y[1] === x[1]*y[0]);
}
function matches(value,key) {
  let s = value.trim().normalize('NFKC').toLowerCase().replace(/[−–]/g,'-')
    .replace(/∞|infinity/g,'inf').replace(/⁄/g,'/');
  if (!s || s.length > 100 || /\d\s+\d/.test(s)) return false;
  s = s.replace(/\s/g,'');
  if (/^[A-D]$/.test(key)) return s === key.toLowerCase();
  if (key === 'empty') return ['无解','空集','{}','∅','ø','empty','不存在'].includes(s);
  if (!/^[[(]/.test(key)) return equal(s,key);
  if (s[0] !== key[0] || s.at(-1) !== key.at(-1)) return false;
  const pair = s.slice(1,-1).split(','), answer = key.slice(1,-1).split(',');
  return pair.length === 2 && pair.every((v,i)=>equal(v,answer[i]));
}
for (const form of document.forms) {
  const status = form.querySelector('[role=status]');
  const fields = [...form.querySelectorAll('input')];
  const choices = form.querySelectorAll('.choice-table button');
  for (const button of choices) {
    button.closest('tr').onclick = () => {
      fields[0].value = button.value;
      fields[0].dispatchEvent(new Event('input', {bubbles:true}));
      fields[0].focus({preventScroll:true});
    };
  }
  form.oninput = e => {
    for (const button of choices) {
      button.setAttribute('aria-pressed', String(matches(e.target.value,button.value)));
    }
    const label = e.target.parentNode;
    delete label.dataset.ok;
    label.querySelector('b').textContent = '';
    e.target.removeAttribute('aria-invalid');
    status.textContent = '按回车也能检查';
  };
  form.onsubmit = e => {
    e.preventDefault();
    let right = 0;
    for (const input of fields) {
      const ok = matches(input.value,input.dataset.key);
      input.parentNode.dataset.ok = ok ? 'yes':'no';
      input.setAttribute('aria-invalid', String(!ok));
      input.nextElementSibling.textContent = ok ? '✓':'×';
      if (ok) right++;
    }
    status.textContent = right === fields.length ? '全部正确' : '答对 ' + right + ' / ' + fields.length + ' 空，修改后再检查。';
  };
}

const green = '#087967', grey = '#59766e', orange = '#bc4c24', ink = '#143f38';
const fmt = v => String(Number(v.toFixed(4))).replace('-','−');
const path = (d,c,w=2,attrs='') => '<path d="'+d+'" stroke="'+c+'" fill="none" stroke-width="'+w+'" stroke-linecap="round" '+attrs+'/>';
const line = (x,y,u,v,c=grey,w=1.6,dash=false) =>
  path('M'+x+' '+y+'L'+u+' '+v,c,w,dash?'stroke-dasharray="6 6"':'');
const label = (x,y,t,c=ink,size=19) =>
  '<text x="'+x+'" y="'+y+'" fill="'+c+'" font-size="'+size+'" font-family="Cambria, Microsoft YaHei, serif" text-anchor="middle">'+t+'</text>';
const dot = (x,y,c=orange,r=6) =>
  '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'" stroke="#fbfaf5" stroke-width="2"/>';
function draw(fig) {
  const svg = fig.querySelector('svg'), mode = fig.dataset.plot;
  function render(desc,html) {
    svg.setAttribute('aria-label',desc);
    svg.innerHTML = html;
  }
  if (mode === 'opening') {
    let html = '';
    for (let i=0;i<2;i++) {
      const x = 114+232*i, y=i?65:229, c=i?orange:green;
      html += line(x-100,147,x+100,147)+line(x,32,x,255,grey,1.5,true)
        +path(i?'M256 234Q346 -104 436 234':'M24 60Q114 398 204 60',c,4)
        +dot(x,y,c)+label(x,298,i?'a < 0':'a > 0',c,25);
    }
    render('左图开口向上，顶点最低。右图开口向下，顶点最高。',html);
  } else if (mode === 'cover') {
    // Pixel coordinates X=155+64x, Y=156-32y. The quadratic Bézier is exact.
    let html = '';
    for(let x=27;x<=420;x+=64) html+=line(x,18,x,315,'#dfe9e0',1);
    for(let y=28;y<=315;y+=32) html+=line(18,y,424,y,'#dfe9e0',1);
    html += line(12,156,439,156) + path('M429 150L439 156L429 162',grey)
      + line(155,319,155,9) + path('M149 20L155 9L161 20',grey)
      + label(447,178,'x') + label(137,21,'y') + label(139,178,'O')
      + line(219,17,219,321,orange,1.7,true)
      + path('M39.8 33.12Q219 534.88 398.2 33.12',green,4)
      + dot(91,156,green) + dot(347,156,green) + dot(219,284);
    render('开口向上的抛物线',html);
  } else {
    const input = fig.querySelector('input');
    function update() {
      const v=Number(input.value), fixed = mode==='axis';
      const h=fixed?v:0, l=fixed?-1:v, r=fixed?3:v+2;
      const near=Math.max(l,Math.min(h,r));
      const far=h===(l+r)/2 ? [l,r] : [h<(l+r)/2?r:l];
      const f=x=>(x-h)**2, X=x=>230+55*(x-(fixed?1:0)), Y=x=>226-f(x)*(fixed?7.7:21);
      const curve=(a,b,c,w)=>path('M'+X(a)+' '+Y(a)+'Q'+X((a+b)/2)+' '+(2*Y((a+b)/2)-(Y(a)+Y(b))/2)+' '+X(b)+' '+Y(b),c,w);
      let html=line(14,226,446,226)+label(448,247,'x')
        +line(X(h),34,X(h),235,grey,1.7,true)+label(X(h),22,'x = '+fmt(h),ink,18)
        +curve(h-(fixed?5:3),h+(fixed?5:3),'#c4d4ce',3)
        +curve(l,r,green,5)+line(X(l),268,X(r),268,green,4);
      for (const x of [l,r]) html+=line(X(x),Y(x),X(x),232,green,1.2,true)
        +dot(X(x),268,green,5)+label(X(x),255,fmt(x),green,18)+dot(X(x),Y(x),green,5);
      html+=dot(X(near),Y(near),green,7);
      for (const x of far) html+=dot(X(x),Y(x),orange,7);
      const readout = '<b>最大值 '+fmt(f(far[0]))+'，x = '+far.map(fmt).join(' 或 ')+'</b><br>最小值 '+fmt(f(near))+'，x = '+fmt(near);
      fig.querySelector('output').value=fmt(v);
      fig.querySelector('figcaption').innerHTML=readout;
      render('区间 ['+fmt(l)+', '+fmt(r)+']，对称轴 x = '+fmt(h),html);
    }
    input.oninput=update;
    for(const btn of fig.querySelectorAll('button')) btn.onclick=()=>{input.value=btn.dataset.val;update()};
    update();
  }
}
if (new URLSearchParams(location.search).has('teacher')) {
  one('#deck').hidden = true;
  one('#teacher').hidden = false;
  document.title = one('#teacher h1').textContent;
  document.getElementById(location.hash.slice(1))?.scrollIntoView();
} else {
  document.querySelectorAll('figure[data-plot]').forEach(draw);
  one('select').onchange = e=>turn(Number(e.target.value));
  one('#prev').onclick=()=>turn(page-1);
  one('#next').onclick=()=>turn(page+1);
  window.addEventListener('hashchange',showPage);
  window.addEventListener('keydown',e=>{
    if (e.target.matches('input,select,textarea') || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key==='ArrowLeft' || e.key==='ArrowRight') {
      e.preventDefault();
      turn(page+(e.key==='ArrowLeft'?-1:1));
    }
  });
  showPage();
}
