// These diagrams use the same number-line primitives as the solving lesson.
function prepareSkill(svg) {
  const host=svg.closest('section'), control=host.querySelector('input[type=range]');
  function draw() {
    const v=control?.valueAsNumber;
    const scene=svg.dataset.skill;
    let s='',description='';
    if(scene==='map') {
      const X=t=>220+52*t;
      s=label(240,36,'t = −2x',jade,27)+axis(98,44,478)+axis(244,44,478)
        +label(21,105,'t')+label(21,251,'x')
        +line(X(-2),98,X(1),244,rust,2.3,true)+line(X(4),98,X(-2),244,jade,2.3,true)
        +both(X(-2),X(4),98,false)+both(X(-2),X(1),244,false,rust);
      for (const t of [-2,4]) s+=label(X(t),77,num(t))+label(X(-t/2),282,num(-t/2));
      description='t 从 −2 增大到 4 时，x 从 1 减小到 −2。';
    } else if(scene==='bounds') {
      const X=t=>106+43*t;
      for(let i=0;i<=8;i++) s+=line(X(i),54,X(i),266,pale,1.3)+label(X(i),294,num(i),grey,20);
      for(const [y,name,l,r,c] of [[76,'b',v,2*v,jade],[207,'b − a',0,v,rust]]) {
        s+=axis(y,84)+label(41,y+7,name,c)+both(X(l),X(r),y,true,c)
          +label(X(l),y-24,num(l),c)+label(X(r),y-24,num(r),c);
      }
      for(const t of [v,2*v]) s+=line(X(t),87,X(t-v),195,grey,1.7,true);
      description='b ∈ ['+v+', '+2*v+']\nb − a ∈ [0, '+v+']';
    } else if(scene==='root') {
      const X=t=>250+48*t;
      s=axis(202)+label(250,47,'|x| = '+Math.abs(v),jade,28);
      for(let i=-4;i<=4;i++) s+=line(X(i),196,X(i),209)+label(X(i),238,num(i),grey,21);
      s+=line(X(v),118,X(v),202,rust,2,true)+line(250,118,250,202,grey,2,true)
        +both(250,X(v),118,true)+point(X(v),202,true,rust)+label(X(v),94,'x',rust);
      description='√('+num(v*v)+') = '+Math.abs(v);
    }
    svg.innerHTML=s;
    svg.setAttribute('aria-label',description);
    if(control) {
      host.querySelector('output').value=num(v);
      host.querySelector('.readout').textContent=description;
    }
  }
  if(control) control.oninput=draw;
  draw();
}
all('svg[data-skill]').forEach(prepareSkill);
