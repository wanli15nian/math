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
    : textAt(450,54,'a > 0')
    +segment(X(1),Y(f(1)),X(1)+36,Y(f(1))+41,rust,1.5);
  svg.innerHTML=grid+axis(1)+arc(f,1-r,1+r)+marks+point(X(1),Y(f(1)),rust);
}
function signedTerm(value,variable='') {
  if(!value) return '';
  const magnitude=variable && Math.abs(value)===1?'':number(Math.abs(value));
  return (value<0?' − ':' + ')+magnitude+variable;
}
function axisValue(a,b) {
  // Both sliders use half-unit steps. Keep recurring values exact.
  const n=-2*b*Math.sign(a), d=4*Math.abs(a);
  if(Number.isInteger(10000*n/d)) return number(n/d);
  const gcd=(x,y)=>y?gcd(y,x%y):x;
  const divisor=gcd(Math.abs(n),d);
  return number(n/divisor)+'/'+(d/divisor);
}
function interactive(svg) {
  const host=svg.closest('section');
  const general=svg.dataset.scene==='general';
  const controls=Array.from(host.querySelectorAll('input[type=range]'));
  const expression=host.querySelector('.graph-expression');
  const caption=host.querySelector('.caption');
  const {X,Y,grid,axis,arc}=plane(260,215,21,15);
  function paint() {
    const values={};
    controls.forEach(el=>{
      let v=+el.value;
      if(el.name==='a') v=(v-(v<6?6:5))/2;
      values[el.name]=v;
      el.nextElementSibling.value=number(v);
      el.setAttribute('aria-valuetext',number(v));
    });
    const {a,b,c}=values;
    const h=general?-b/(2*a):values.h;
    const k=general?c-b*b/(4*a):values.k;
    const f=x=>a*(x-h)**2+k;
    const span=Math.sqrt((Math.sign(a)*12.8-k)/a);
    const leading=a===1?'':a===-1?'−':number(a);
    const term=h===0?'x':'(x'+signedTerm(-h)+')';
    const formula='y = '+leading+(general?'x²'+signedTerm(b,'x')+signedTerm(c):term+'²'+signedTerm(k));
    expression.textContent=formula;
    let image=grid+axis(h)+arc(f,h-span,h+span);
    for(const tick of [-10,-5,5,10]) {
      image+=textAt(X(tick),Y(0)+21,number(tick),grey,'tick')
        +textAt(X(0)-20,Y(tick)+6,number(tick),grey,'tick');
    }
    if(!general || b!==0) image+=point(X(h),Y(k),rust);
    if(general) image+=point(X(0),Y(c));
    const readout=general?'对称轴 x = '+axisValue(a,b)+'　与 y 轴交于 '+eq(0,c)
                         :'顶点 '+eq(h,k)+'　对称轴 x = '+number(h);
    caption.textContent=readout;
    svg.setAttribute('aria-label',formula+'，'+readout);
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
  } else if(scene==='title' || scene==='fixed') stillGraph(svg,scene==='title');
  else interactive(svg);
}

function readGraph(){
  const svg=get('#read-graph svg');
  const buttons=all('.read-options button'), notes=all('#read-graph .caption>div');
  function select(i){
    buttons.forEach((b,j)=>{
      b.setAttribute('aria-pressed',String(i===j));
      notes[j].hidden=i!==j;
    });
    // x² − x − 6 = (x − 1/2)² − 25/4
    drawSolution(svg,-25/4,1,buttons[i].dataset.relation,true);
  }
  buttons.forEach((b,i)=>b.onclick=()=>select(i));
  select(0);
}

// k is the vertex height for a = 1. The displayed height is direction * k.
function signCase(k, direction, op) {
  if(!op) return {closed:true,outside:false,inside:false};
  const equals=op==='=', closed=equals || op==='≥' || op==='≤';
  const outside=!equals && (op==='>' || op==='≥')===(direction>0);
  const inside=!equals && !outside;
  const left=closed?'≤':'<', right=closed?'≥':'>';
  let result;
  if(k<0) result=equals?'{x₁, x₂}':outside?
    `x ${left} x₁ 或 x ${right} x₂`:`x₁ ${left} x ${left} x₂`;
  else if(k===0) result=outside?(closed?'ℝ':'x ≠ x₀'):(closed?'{x₀}':'∅');
  else result=outside?'ℝ':'∅';
  return {closed,outside,inside,result};
}
function drawSolution(svg,k,direction,op,example=false) {
  const {closed,outside,inside,result}=signCase(k,direction,op);
  const [cx,cy,sx,sy]=example?[210,178,42,23]:[210,170,48,30];
  const h=example ? 0.5 : 1, yAxis=cx-sx*h;
  const X=u=>cx+sx*u, Y=u=>cy-sy*direction*(u*u+k);
  const edge=2*cx-16, span=Math.sqrt((cy-12)/sy-k);
  const roots=k<0?[-Math.sqrt(-k),Math.sqrt(-k)]:k===0?[0]:[];
  const labels=example?roots.map(u=>number(u+h)):k<0?['x₁','x₂']:['x₀'];
  let g=segment(14,cy,edge,cy)+segment(yAxis,2*cy-8,yAxis,9)
    +stroke(`M${edge-8} ${cy-4}l8 4 -8 4 M${yAxis-4} 17l4 -8 4 8`)
    +textAt(edge,cy+24,'x',grey,'axisname')+textAt(yAxis+(example?17:-17),20,'y',grey,'axisname');
  const cuts=[-span,...roots,span];
  for(let i=1;i<cuts.length;i++){
    const l=cuts[i-1],r=cuts[i],m=(l+r)/2;
    const active=op && (m*m+k>0?outside:inside);
    const control=2*Y(m)-(Y(l)+Y(r))/2;
    g+=stroke(`M${X(l)} ${Y(l)}Q${X(m)} ${control} ${X(r)} ${Y(r)}`,active?rust:ink,active?5:3);
    if(active){
      const x1=i===1?16:X(l),x2=i===cuts.length-1?edge:X(r);
      g+=segment(x1,cy,x2,cy,rust,5);
      if(i===1) g+=stroke(`M26 ${cy-6}l-10 6 10 6`,rust,3);
      if(i===cuts.length-1) g+=stroke(`M${edge-10} ${cy-6}l10 6 -10 6`,rust,3);
    }
  }
  roots.forEach((r,i)=>{
    const color=!op?ink:closed || outside || (inside && k<0)?rust:grey;
    g+=`<circle cx="${X(r)}" cy="${cy}" r="6" fill="${!op?ink:closed?rust:'var(--paper)'}" stroke="${color}" stroke-width="2.8"/>`;
    if(!example && k===0){
      g+=textAt(cx+30,cy+(direction>0?31:-19),'x₀ = h',ink);
    }else{
      g+=textAt(X(r)+(r<0?-17:17),cy+(direction>0?26:-14),labels[i],ink);
    }
  });
  if(example){
    if(op!=='='){
      for(const x of (inside?[-1.3,1.3]:[-3.1,3.1])){
        g+=segment(X(x),Y(x),X(x),cy,rust,1.6,true)+point(X(x),Y(x),rust);
      }
    }
  }else if(k!==0){
    g+=segment(yAxis,Y(0),cx,Y(0),grey,1.5,true)
      +segment(cx,Y(0),cx,cy,grey,1.5,true)
      +textAt(cx,cy+(direction*k>0?27:-12),'h',grey,'axisname')
      +textAt(yAxis-15,Y(0)+7,'k',grey,'axisname')
      +point(cx,Y(0),op?ink:rust);
  }
  svg.innerHTML=g;
  if(example){
    const desc={'=':'图像与 x 轴交于 (−2, 0) 和 (3, 0)','>':'x < −2 或 x > 3 时，图像在 x 轴上方','<':'−2 < x < 3 时，图像在 x 轴下方'};
    svg.setAttribute('aria-label','y = x² − x − 6，'+desc[op]);
    return;
  }
  svg.setAttribute('aria-label',op?`f(x) ${op} 0 的解集为 ${result}`:
    (direction>0?'开口向上，':'开口向下，')+(k<0?'与 x 轴有两个交点':k===0?'与 x 轴相切':'与 x 轴没有交点'));
}

function signDiagrams(){
  readGraph();
  const board=get('.comparison');
  const aButtons=all('.comparison [data-a]');
  const deltaButtons=all('.comparison [data-delta]');
  const rowButtons=all('.comparison [data-row]');
  const includeEquality=board.querySelector('.include-equality input');
  const graph=board.querySelector('svg');
  // The coefficient magnitudes are illustrative. Only the signs appear in the table.
  const heights=[-4,0,2];
  let direction=1, column=0, row=0;
  function paint(){
    const relations=includeEquality.checked?'=≥≤':'=><';
    aButtons.forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.a===direction)));
    deltaButtons.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===column)));
    rowButtons.forEach((b,i)=>{
      if(i) b.textContent='f(x) '+relations[i]+' 0 的解';
      b.setAttribute('aria-pressed',String(i===row));
    });
    const table=board.querySelector('table');
    for(const tr of table.tBodies[0].rows){
      Array.from(tr.cells).forEach((cell,i)=>cell.classList.toggle('current',i===column+1));
    }
    heights.forEach((k,j)=>{
      const height=direction*k;
      board.querySelector('.height-row').cells[j+1].textContent='k '+(height<0?'<':height>0?'>':'=')+' 0';
      board.querySelector('.vertex-row').cells[j+1].textContent=height<0?'x 轴下方':height>0?'x 轴上方':'x 轴上';
      for(const i of [1,2]){
        rowButtons[i].closest('tr').cells[j+1].textContent=signCase(k,direction,relations[i]).result;
      }
      const values=direction>0?['有正有负','恒非负','恒正']:['有正有负','恒非正','恒负'];
      board.querySelector('.verdict').cells[j+1].textContent=values[j];
    });
    drawSolution(graph,heights[column],direction,relations[row]);
  }
  aButtons.forEach(b=>b.onclick=()=>{direction=Number(b.dataset.a);paint();});
  deltaButtons.forEach((b,j)=>b.onclick=()=>{column=j;paint();});
  rowButtons.forEach((b,i)=>b.onclick=()=>{row=i;paint();});
  includeEquality.onchange=paint;
  paint();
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
  all('#teacher svg[data-scene]').forEach(prepare);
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
  all('main svg[data-scene]').forEach(prepare);
  signDiagrams();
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
