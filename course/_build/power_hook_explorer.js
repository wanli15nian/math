(() => {
  const explorer = document.querySelector('.power-hook-explorer');
  if (!explorer) return;

  const graph = explorer.querySelector('svg');
  const sliders = [...explorer.querySelectorAll('input')];
  const values = explorer.querySelectorAll('[data-hook-value]');
  const inequalities = explorer.querySelectorAll('[data-hook-inequality]');
  const signs = [...explorer.querySelectorAll('[data-hook-sign]')];
  let sign = 1;

  const xLimit = 5;
  const yLimit = 8;
  const X = x => 200 + 34 * x;
  const Y = y => 145 - 15 * y;
  const line = (x1, y1, x2, y2, style) =>
    `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" class="${style}"/>`;
  const text = (x, y, label, anchor = 'middle') =>
    `<text x="${x}" y="${y}" text-anchor="${anchor}">${label}</text>`;
  const number = value => String(value).replace('-', '−');
  const left = X(-xLimit);
  const right = X(xLimit);
  const top = Y(yLimit);
  const bottom = Y(-yLimit);

  let grid = '';
  let ticks = '';
  for (let x = -xLimit; x <= xLimit; x++) {
    if (x === 0) continue;
    grid += line(X(x), top, X(x), bottom, 'power-grid');
    ticks += line(X(x), Y(0)-3, X(x), Y(0)+3, 'power-axis');
    ticks += text(X(x), Y(0)+18, number(x));
  }
  for (let y = -yLimit; y <= yLimit; y += 2) {
    if (y === 0) continue;
    grid += line(left, Y(y), right, Y(y), 'power-grid');
    ticks += line(X(0)-3, Y(y), X(0)+3, Y(y), 'power-axis');
    ticks += text(left-8, Y(y)+5, number(y), 'end');
  }
  graph.innerHTML = grid +
    `<svg x="${left}" y="${top}" width="${right-left}" height="${bottom-top}"
      viewBox="${left} ${top} ${right-left} ${bottom-top}" overflow="hidden">
      <path class="power-curve" data-hook-branch="left"/>
      <path class="power-curve" data-hook-branch="right"/>
    </svg>` + ticks +
    line(left, Y(0), right, Y(0), 'power-axis') +
    line(X(0), bottom, X(0), top, 'power-axis') +
    `<path class="power-axis" d="M${right-6} ${Y(0)-4}l6 4 -6 4
      M${X(0)-4} ${top+6}l4 -6 4 6"/>` +
    text(right+14, Y(0)-6, 'x') + text(X(0)+12, top-8, 'y') +
    text(X(0)-8, Y(0)+18, '0', 'end');
  const branches = graph.querySelectorAll('[data-hook-branch]');

  function update() {
    const [a, b] = sliders.map(slider => slider.valueAsNumber);
    // A positive branch meets the top edge at the two roots of a*x² - 8*x + b = 0.
    const edge = yLimit + Math.sqrt(yLimit*yLimit - 4*a*b);
    const start = 2*b/edge;
    const turn = Math.sqrt(b/a);
    const end = Math.min(xLimit, edge/(2*a));
    const samples = [start];
    for (let i = 1; i <= 64; i++) {
      samples.push(start * (turn/start)**(i/64));
    }
    for (let i = 1; i <= 64; i++) {
      samples.push(turn + (end-turn)*i/64);
    }
    for (const [index, direction] of [-1, 1].entries()) {
      const path = samples.map(x =>
        `${X(direction*x).toFixed(3)},${Y(direction*sign*(a*x+b/x)).toFixed(3)}`).join('L');
      branches[index].setAttribute('d', 'M' + path);
    }

    const labels = [number(sign*a), number(sign*b)];
    values.forEach((value, i) => {
      value.textContent = labels[i];
      sliders[i].setAttribute('aria-valuetext', labels[i]);
    });
    inequalities.forEach(symbol => { symbol.textContent = sign > 0 ? '>' : '<'; });
    signs.forEach(button => button.setAttribute('aria-pressed', String(Number(button.dataset.hookSign) === sign)));
    graph.setAttribute('aria-label', `对勾函数 y=ax+b/x，a=${labels[0]}，b=${labels[1]}。图像在${sign > 0 ? '第一、第三' : '第二、第四'}象限。`);
  }

  sliders.forEach(slider => slider.addEventListener('input', update));
  signs.forEach(button => button.addEventListener('click', () => {
    sign = Number(button.dataset.hookSign);
    update();
  }));
  update();
})();
