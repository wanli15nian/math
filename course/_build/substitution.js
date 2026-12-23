// t = x². A horizontal line at height t meets the parabola at the real roots.
for (const figure of document.querySelectorAll('.roots')) {
  const slider = figure.querySelector('input');
  const svg = figure.querySelector('svg');
  const update = () => {
    const t = Number(slider.value);
    const y = 184 - 32*t;
    const root = Number.isInteger(Math.sqrt(t)) ? String(Math.sqrt(t)) : '√' + t;
    const result = t < 0 ? '没有交点，无实数解' : t === 0 ? '一个交点，x = 0' : '两个交点，x = ±' + root;
    let drawing = line(18,184,385,184) + path('M375 179L385 184L375 189', grey)
      + line(200,262,200,12) + path('M195 22L200 12L205 22',grey)
      + label(386,206,'x') + label(182,22,'y') + label(85,26,'y = x²',green,21)
      + path('M39 14.72Q200 353.28 361 14.72',green,3.6)
      + line(18,y,382,y,orange,2.5) + label(342,y-10,'y = '+fmt(t),orange);
    for (const x of t < 0 ? [] : t === 0 ? [0] : [-Math.sqrt(t),Math.sqrt(t)]) {
      const px = 200 + 70*x;
      if (t > 0) drawing += line(px,y,px,184,grey,1.5,true);
      drawing += dot(px,y) + label(x===0?184:px,207,(x<0?'−':'')+root);
    }
    svg.innerHTML = drawing;
    svg.setAttribute('aria-label','y = x² 与 y = '+fmt(t)+'，'+result);
    figure.querySelector('output').value = fmt(t);
    figure.querySelector('figcaption').textContent = result;
  };
  slider.addEventListener('input',update);
  update();
}
