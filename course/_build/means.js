'use strict';
function prepareLab(lab) {
  const find = selector => lab.querySelector(selector);
  const sumFixed = lab.dataset.fixed === 'sum';
  const slider = find('input');
  const reveal = find('.reveal');
  const shape = find('.shape');
  const caption = find('.conclusion');
  const format = n => (Math.abs(n - +n.toFixed(3)) < 1e-9 ? '= ' : '≈ ') + +n.toFixed(3);

  function showConclusion(show) {
    caption.hidden = !show;
    reveal.textContent = show ? '收起结论' : '看结论';
    reveal.setAttribute('aria-expanded', String(show));
  }
  function draw() {
    const a = slider.valueAsNumber;
    const b = sumFixed ? 10-a : 16/a;
    const square = a === b;
    const x = 244-18*a, y = 206-18*b;
    for (const [attr, n] of Object.entries({x, y, width:36*a, height:36*b})) {
      shape.setAttribute(attr, n);
    }
    const horizontal = find('.width'), vertical = find('.height');
    horizontal.setAttribute('x',244);
    horizontal.setAttribute('y',206+18*b+31);
    vertical.setAttribute('x',x-15);
    vertical.setAttribute('y',206);
    vertical.setAttribute('transform','rotate(-90 '+(x-15)+' 206)');
    horizontal.textContent = 'a = '+a;
    vertical.textContent = 'b '+format(b);
    const value = format(sumFixed ? a*b : a+b);
    find('output').value = value;
    lab.classList.toggle('square',square);
    find('svg').setAttribute('aria-label',(square?'正方形':'矩形')+'，a = '+a+'，b '+format(b));
    slider.setAttribute('aria-valuetext','a = '+a+'，b '+format(b)+'，'+(sumFixed?'积':'和')+value);
  }
  slider.oninput = draw;
  find('.reset').onclick = () => {
    slider.value = slider.defaultValue;
    showConclusion(false);
    draw();
  };
  reveal.onclick = () => showConclusion(caption.hidden);
  draw();
}

function correctAnswer(raw, key) {
  const s=raw.normalize('NFKC').trim().replace(/[−–]/g,'-').replace(/⁄/g,'/');
  if (/^[A-D]$/.test(key)) return s.toUpperCase()===key;
  const m=s.match(/^([+-]?)(\d+(?:\.\d*)?|\.\d+)(?:\s*\/\s*([+-]?\d+))?$/);
  if (!m || !Number(m[3] || 1)) return false;
  const [n,d=1n]=key.split('/').map(BigInt);
  const scale=10n**BigInt((m[2].split('.')[1] || '').length);
  return BigInt(m[1]+m[2].replace('.',''))*d===n*scale*BigInt(m[3] || 1);
}

function prepareExercise(form) {
  const input=form.querySelector('input'), status=form.querySelector('[role=status]');
  const choices=form.querySelectorAll('.options button');
  for (const button of choices) {
    button.onclick=()=>{
      input.value=button.value;
      input.dispatchEvent(new Event('input'));
      input.focus({preventScroll:true});
    };
  }
  input.oninput=()=>{
    for (const button of choices) button.setAttribute('aria-pressed',String(correctAnswer(input.value,button.value)));
    input.parentNode.className='slot';
    input.nextElementSibling.textContent='';
    input.removeAttribute('aria-invalid');
    status.textContent='按回车也能检查';
  };
  form.onsubmit=e=>{
    e.preventDefault();
    const ok=correctAnswer(input.value,input.dataset.key);
    input.parentNode.className=ok?'slot ok':'slot bad';
    input.nextElementSibling.textContent=ok?'✓':'×';
    input.setAttribute('aria-invalid',String(!ok));
    status.textContent=ok?'回答正确':'请修改后再试';
  };
}

const get = selector => document.querySelector(selector);
if (new URLSearchParams(location.search).has('teacher')) {
  get('#deck').hidden = true;
  get('#teacher').hidden = false;
  document.title = '基本不等式 · 讲解与答案';
  document.getElementById(location.hash.slice(1))?.scrollIntoView();
} else {
  const pages = Array.from(document.querySelectorAll('main section'));
  let page;
  function refresh() {
    const target = Number(location.hash.match(/^#p(\d+)$/)?.[1]);
    page = pages[target-1] ? target : 1;
    pages.forEach((p, i) => p.hidden = i !== page-1);
    get('#prev').disabled = page === 1;
    get('#next').disabled = page === pages.length;
    get('select').value = page;
    get('#count').textContent = page+' / '+pages.length;
    get('#progress').style.width = (100*page/pages.length)+'%';
    get('#guide').href = '?teacher#'+(page === 1 || pages[page-1].classList.contains('tea') ? 'teacher' : 'n'+page);
    get('main').scrollTop = 0;
  }
  function go(n) {
    if (pages[n-1]) location.hash = 'p'+n;
  }
  document.querySelectorAll('.experiment').forEach(prepareLab);
  document.querySelectorAll('.practice form').forEach(prepareExercise);
  get('#prev').onclick = () => go(page-1);
  get('#next').onclick = () => go(page+1);
  get('select').onchange = e => go(+e.target.value);
  window.addEventListener('hashchange',refresh);
  window.addEventListener('keydown', e => {
    if (e.target.matches('input,select,textarea') || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
      e.preventDefault();
      go(page+(e.key === 'ArrowRight' ? 1 : -1));
    }
  });
  refresh();
}
