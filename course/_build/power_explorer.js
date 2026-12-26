(() => {
  const extent = 4;
  const margin = 22;
  const span = 312;
  const plotEnd = margin + span;
  const line = (x1, y1, x2, y2, cssClass) =>
    `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" class="${cssClass}"/>`;

  function coordinatePlot(firstQuadrant) {
    const min = firstQuadrant ? 0 : -extent;
    const unit = span / (extent - min);
    const X = x => margin + unit * (x - min);
    const Y = y => plotEnd - unit * (y - min);
    const xAxis = Y(0);
    const yAxis = X(0);
    const range = Array.from({length: extent - min + 1}, (_, index) => index + min);
    const grid = range.filter(value => value !== 0).map(value => {
      const x = X(value);
      const y = Y(value);
      const label = String(value).replace('-', '−');
      return line(x, margin, x, plotEnd, 'power-grid') +
        line(margin, y, plotEnd, y, 'power-grid') +
        line(x, xAxis - 3, x, xAxis + 3, 'power-axis') +
        line(yAxis - 3, y, yAxis + 3, y, 'power-axis') +
        `<text x="${x}" y="${xAxis + 16}" text-anchor="middle">${label}</text>
        <text x="${yAxis - 8}" y="${y + 4}" text-anchor="end">${label}</text>`;
    }).join('');
    const axes = line(margin, xAxis, plotEnd, xAxis, 'power-axis') +
      line(yAxis, plotEnd, yAxis, margin, 'power-axis') +
      `<path class="power-axis" d="M${plotEnd - 6} ${xAxis - 4}l6 4 -6 4
        M${yAxis - 4} ${margin + 6}l4 -6 4 6"/>
        <text x="${plotEnd + 7}" y="${xAxis - 5}">x</text>
        <text x="${yAxis + 7}" y="${margin - 5}">y</text>
        <text x="${yAxis - 8}" y="${xAxis + 16}" text-anchor="end">0</text>`;
    const guide = firstQuadrant ? line(X(1), margin, X(1), xAxis, 'power-unit-guide') : '';
    const drawing = grid + guide + axes +
      `<svg x="${margin}" y="${margin}" width="${span}" height="${span}"
        viewBox="${margin} ${margin} ${span} ${span}" overflow="hidden">
        <path class="power-curve" data-branch="left"/><path class="power-curve" data-branch="right"/>
      </svg>
      <circle class="power-origin" cx="${X(0)}" cy="${Y(0)}" r="3.5"/>
      <circle class="power-hole" cx="${X(0)}" cy="${Y(1)}" r="4.2"/>
      <circle class="power-fixed-point" cx="${X(1)}" cy="${Y(1)}" r="4.7"/>
      <text class="power-fixed-label" x="${X(1) + 10}" y="${Y(1) - 9}">(1,1)</text>`;
    return {X, Y, drawing, cache: new Map()};
  }

  const fullPlot = coordinatePlot(false);
  const firstPlot = coordinatePlot(true);

  function positivePoints(exponent) {
    if (exponent === 0) return [[0, 1], [extent, 1]];
    // The visible endpoints are where the curve hits the top or right edge of the plot.
    const boundary = extent ** (1 / exponent);
    const start = exponent < 0 ? boundary : 0;
    const end = exponent > 0 ? Math.min(extent, boundary) : extent;
    const startY = start ** exponent;
    const endY = end ** exponent;
    const xs = [start, 1, end];
    for (let i = 1; i < 100; i++) {
      const step = i / 100;
      xs.push(start + step * (end - start));
      // Inverting regularly spaced y values resolves the steep part close to zero.
      const x = (startY + step * (endY - startY)) ** (1 / exponent);
      xs.push(Math.min(end, Math.max(start, x)));
    }
    return xs.sort((a, b) => a - b).map(x => [x, x ** exponent]);
  }

  function paths(numerator, denominator, firstQuadrant, {X, Y, cache}) {
    const key = `${numerator}/${denominator}`;
    if (cache.has(key)) return cache.get(key);
    const right = positivePoints(numerator / denominator);
    const odd = Math.abs(numerator) % 2 === 1;
    const left = !firstQuadrant && denominator % 2 === 1
      ? right.slice().reverse().map(([x, y]) => [-x, odd ? -y : y])
      : [];
    const toPath = points => points.map(([x, y], index) =>
      `${index ? 'L' : 'M'}${X(x).toFixed(6)},${Y(y).toFixed(6)}`).join('');
    const result = {left: toPath(left), right: toPath(right)};
    cache.set(key, result);
    return result;
  }

  for (const explorer of document.querySelectorAll('.power-explorer')) {
    const graph = explorer.querySelector('.power-coordinate');
    const firstQuadrant = graph.hasAttribute('data-first-quadrant');
    const plot = firstQuadrant ? firstPlot : fullPlot;
    const slider = explorer.querySelector('input');
    const controls = explorer.querySelector('.power-controls');
    const options = [...explorer.querySelectorAll('button[data-n]')];
    const exponent = explorer.querySelector('[data-exponent]');
    graph.innerHTML = plot.drawing;
    const left = graph.querySelector('[data-branch="left"]');
    const right = graph.querySelector('[data-branch="right"]');
    const zero = graph.querySelector('.power-origin');
    const hole = graph.querySelector('.power-hole');
    const fixedLabel = graph.querySelector('.power-fixed-label');

    function select(index) {
      const button = options[index];
      const n = Number(button.dataset.n);
      const d = Number(button.dataset.d);
      const label = button.getAttribute('aria-label');
      const next = paths(n, d, firstQuadrant, plot);
      slider.value = index;
      slider.setAttribute('aria-valuetext', label);
      for (const option of options) option.setAttribute('aria-pressed', String(option === button));
      exponent.replaceChildren(...[...button.querySelector('math').childNodes].map(node => node.cloneNode(true)));
      left.setAttribute('d', next.left);
      right.setAttribute('d', next.right);
      zero.toggleAttribute('hidden', n <= 0);
      hole.toggleAttribute('hidden', n !== 0);
      fixedLabel.setAttribute('y', plot.Y(1) + (n > 0 ? 16 : -9));
      graph.setAttribute('aria-label', `幂函数 y = x 的 ${label} 次幂，经过点 (1,1)${n === 0 ? '，点 (0,1) 为空心' : ''}`);
    }

    slider.addEventListener('input', () => select(slider.valueAsNumber));
    options.forEach((button, index) => button.addEventListener('click', () => select(index)));
    controls.addEventListener('keydown', event => {
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') event.stopPropagation();
    });
    select(slider.valueAsNumber);
  }
})();
