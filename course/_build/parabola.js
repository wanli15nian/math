'use strict';
const get = selector => document.querySelector(selector);
const all = selector => Array.from(document.querySelectorAll(selector));
const ink = '#0c6756', rust = '#b44723', grey = '#657971', pale = '#dce7de';
const number = x => String(+x.toFixed(5)).replace('-', '−');
const eq = (x, y) => '('+number(x)+', '+number(y)+')';
function stroke(commands,color=grey,width=1.6,extra='') {
  return '<path d="'+commands+'" fill="none" stroke="'+color+'" stroke-width="'+width+'" stroke-linecap="round" '+extra+'/>';
}
function segment(x,y,x2,y2,color,width,dashed=false) {
  return stroke('M'+x+' '+y+'L'+x2+' '+y2,color,width,dashed?'stroke-dasharray="7 6"':'');
}
function textAt(x,y,t,color=ink,cls='') {
  return '<text class="'+cls+'" x="'+x+'" y="'+y+'" text-anchor="middle" fill="'+color+'">'+t+'</text>';
}
function point(x,y,color=ink) {
  return '<circle cx="'+x+'" cy="'+y+'" r="6.8" fill="'+color+'" stroke="white" stroke-width="2"/>';
}
// A horizontal parameterization gives an exact quadratic segment in screen space.
function plane(x0,y0,sx,sy) {
  const X=x=>x0+sx*x, Y=y=>y0-sy*y;
  let grid='';
  for(let t=x0%sx;t<=505;t+=sx) if(t>15) grid+=segment(t,20,t,410,pale,1);
  for(let t=y0%sy;t<=410;t+=sy) if(t>18) grid+=segment(15,t,505,t,pale,1);
  grid+=segment(10,y0,506,y0)+segment(x0,413,x0,12)+
    stroke('M496 '+(y0-5)+'l10 5 -10 5 M'+(x0-5)+' 22l5 -10 5 10')+
    textAt(504,y0+24,'x',grey,'axisname')+textAt(x0-17,24,'y',grey,'axisname');
  function arc(f,l,r,color=ink,w=4) {
    const m=(l+r)/2,control=2*Y(f(m))-(Y(f(l))+Y(f(r)))/2;
    return stroke('M'+X(l)+' '+Y(f(l))+'Q'+X(m)+' '+control+' '+X(r)+' '+Y(f(r)),
                  color,w);
  }
  const axis=h=>segment(X(h),22,X(h),408,rust,2,true);
  return {X,Y,grid,arc,axis};
}
function stillGraph(svg,cover) {
  const {X,Y,grid,axis,arc}=cover ? plane(189,183,70,42) : plane(123,153,84,44);
  const f=x=>(x-1)**2-(cover?4:3);
  const r=cover?2.8:2.35;
  const marks=cover ? segment(X(-.6),Y(f(-.6)),X(2.6),Y(f(2.6)),rust,2,true)
    +point(X(-.6),Y(f(-.6)),rust)+point(X(2.6),Y(f(2.6)),rust)
    : textAt(X(1)+43,43,'x = h',rust)+textAt(450,54,'a > 0')
    +segment(X(1),Y(f(1)),X(1)+36,Y(f(1))+41,rust,1.5);
  svg.innerHTML=grid+axis(1)+arc(f,1-r,1+r)+marks+point(X(1),Y(f(1)),rust);
}
function interactive(svg) {
  const host=svg.closest('section');
  const controls=Array.from(host.querySelectorAll('input[type=range]'));
  const caption=host.querySelector('.caption');
  function paint() {
    const values={};
    controls.forEach(el=>{
      let v=+el.value;
      if(el.name==='a') v=(v-(v<6?6:5))/2;
      values[el.name]=v;
      el.nextElementSibling.value=number(v);
      el.setAttribute('aria-valuetext',number(v));
    });
    const {a,h,k}=values,{X,Y,grid,axis,arc}=plane(260,215,21,16);
    const f=x=>a*(x-h)**2+k;
    const span=Math.sqrt((Math.sign(a)*12-k)/a);
    const term=h===0?'x':'(x '+(h<0?'+ ':'− ')+number(Math.abs(h))+')';
    const formula='y = '+(a===1?'':a===-1?'−':number(a))+term+'²'+(k===0?'':(k<0?' − ':' + ')+number(Math.abs(k)));
    let image=grid+axis(h)+arc(f,h-span,h+span);
    for(const tick of [-10,-5,5,10]) {
      image+=textAt(X(tick),Y(0)+21,number(tick),grey,'tick')
        +textAt(X(0)-20,Y(tick)+6,number(tick),grey,'tick');
    }
    image+=point(X(h),Y(k),rust)+textAt(260,a>0?399:40,formula);
    const readout='顶点 '+eq(h,k)+'　对称轴 x = '+number(h);
    caption.textContent=readout;
    svg.setAttribute('aria-label',readout);
    svg.innerHTML=image;
  }
  controls.forEach(e=>e.addEventListener('input',paint));
  paint();
}
function prepare(svg) {
  const scene=svg.dataset.scene;
  if(scene==='positive' || scene==='negative') {
    const sign=scene==='positive'?1:-1;
    const {X,Y,arc,grid}=plane(302,215+sign*136,84,49);
    const f=x=>sign*(x*x+x+2);
    const h=-.5, k=f(h);
    svg.innerHTML=grid+arc(f,h-2.2,h+2.2)+point(X(h),Y(k),rust)
      +textAt(X(h)-30,Y(k)+(sign>0?50:-28),sign>0?'最低点':'最高点',rust,'extreme-label');
  } else if(['up','down'].includes(scene)) {
    const sign=scene==='up'?1:-1;
    const {X,Y,arc,grid,axis}=plane(188,215,72,47);
    const fn=x=>sign*((x-1)**2-3);
    svg.innerHTML=grid+axis(1)+arc(fn,-1.65,3.65)+point(X(1),Y(fn(1)),rust)
      +textAt(325,Y(fn(1))+sign*28,'(h, k)',rust);
  } else if(scene==='title' || scene==='fixed') stillGraph(svg,scene==='title');
  else interactive(svg);
}

function fraction(s) {
  const match=/^([+-]?)(\d*\.?\d+)(?:\/([+-]?\d+))?$/.exec(s);
  if(!match || Number(match[3])===0) return null;
  const den=BigInt(match[3]||1)*10n**BigInt((match[2].split('.')[1]||'').length);
  return [BigInt(match[1]+match[2].replace('.','')),den];
}
function same(a,b) {
  if(b==='-inf') return a==='-inf';
  if(b==='inf') return ['+inf','inf'].includes(a);
  const v=fraction(a),w=fraction(b);
  return !!v && !!w && v[0]*w[1]===v[1]*w[0];
}
function correct(input) {
  const key=input.dataset.solution;
  let v=input.value.normalize('NFKC').trim().toLowerCase().replace(/[−–]/g,'-').replace(/∞|infinity/g,'inf').replace(/⁄/g,'/');
  if(!v || v.length>90 || /\d\s+\d/.test(v)) return false;
  v=v.replace(/\s/g,'');
  if(key==='(-inf,inf)' && ['r','实数','全体实数','所有实数','实数集'].includes(v)) return true;
  if(key.startsWith('(') && key.endsWith(')')){
    const bounds=v.match(/^([^<>]+)([<>])x\2([^<>]+)$/);
    if(bounds) v=bounds[2]==='<'?'('+bounds[1]+','+bounds[3]+')':'('+bounds[3]+','+bounds[1]+')';
  }
  if(key.startsWith('[') || key.startsWith('(')){
    const parts=v.slice(1,-1).split(',');
    return v[0]===key[0] && v.at(-1)===key.at(-1) && parts.length===2 &&
      key.slice(1,-1).split(',').every((n,i)=>same(parts[i],n));
  }
  return same(v,key);
}
function grade(form) {
  const status=form.querySelector('[role=status]');
  form.oninput=e=>{
    e.target.parentNode.className='slot';
    e.target.nextElementSibling.textContent='';
    e.target.removeAttribute('aria-invalid');
    status.textContent='回车也可检查';
  };
  form.onsubmit=e=>{
    e.preventDefault();
    let right=0;
    const fields=form.querySelectorAll('input');
    for(const field of fields) {
      const ok=correct(field);
      right+=Number(ok);
      field.parentNode.className='slot '+(ok?'ok':'bad');
      field.nextElementSibling.textContent=ok?'✓':'×';
      field.setAttribute('aria-invalid',String(!ok));
    }
    status.textContent=right===fields.length?'全部正确':'答对 '+right+' / '+fields.length+' 空，可修改后重试。';
  };
}

const teacherMode=new URLSearchParams(location.search).has('teacher');
if(teacherMode) {
  get('#deck').hidden=true;
  get('#teacher').hidden=false;
  document.title='二次函数 · 参考答案';
  document.getElementById(location.hash.slice(1))?.scrollIntoView();
} else {
  const pages=all('main section');
  let at=1;
  function go(n) {
    if(n<1 || n>pages.length) return;
    location.hash='p'+n;
    refresh();
  }
  function refresh() {
    const n=Number(location.hash.match(/^#p(\d+)$/)?.[1]);
    at=pages[n-1]?n:1;
    pages.forEach((s,i)=>s.hidden=i!==at-1);
    const active=pages[at-1];
    get('select').value=at;
    get('#count').textContent=at+' / '+pages.length;
    get('#progress').style.width=(100*at/pages.length)+'%';
    get('#prev').disabled=at===1;
    get('#next').disabled=at===pages.length;
    get('#guide').href='?teacher#'+(active.dataset.q?'q'+active.dataset.q:'teacher');
    get('main').scrollTop=0;
  }
  all('svg[data-scene]').forEach(prepare);
  all('form').forEach(grade);
  get('#prev').onclick=()=>go(at-1);
  get('#next').onclick=()=>go(at+1);
  get('select').onchange=e=>go(+e.target.value);
  window.addEventListener('hashchange',refresh);
  window.addEventListener('keydown',e=>{
    if(e.target.matches('input,select,textarea') || e.altKey || e.ctrlKey || e.metaKey) return;
    if(['ArrowRight','ArrowLeft'].includes(e.key)) {
      e.preventDefault();
      go(at+(e.key==='ArrowRight'?1:-1));
    }
  });
  refresh();
}
