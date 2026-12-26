(() => {
  const explorer = document.querySelector('#deck .exp-explorer');
  if (!explorer) return;

  const plots = [...explorer.querySelectorAll('.exp-case')];
  const buttons = [...explorer.querySelectorAll('button[data-base]')];
  const { originX, originY, unitX, unitY, limitX, limitY } = Object.fromEntries(
    Object.entries(explorer.dataset).map(([key, value]) => [key, Number(value)])
  );

  function curve(base) {
    const edge = Math.log(limitY) / Math.log(base);
    const left = base > 1 ? -limitX : Math.max(-limitX, edge);
    const right = base > 1 ? Math.min(limitX, edge) : limitX;
    return Array.from({ length: 121 }, (_, i) => {
      const x = left + (right - left) * i / 120;
      const px = originX + unitX * x;
      const py = originY - unitY * base ** x;
      return `${i === 0 ? 'M' : 'L'}${px.toFixed(2)} ${py.toFixed(2)}`;
    }).join('');
  }

  function select(button) {
    const { base, numerator, denominator } = button.dataset;
    const [increase, decrease] = plots;
    increase.querySelector('.exp-plot-title mn').textContent = base;
    const [top, bottom] = decrease.querySelectorAll('.exp-plot-title mn');
    top.textContent = numerator;
    bottom.textContent = denominator;
    increase.querySelector('.exp-curve').setAttribute('d', curve(Number(base)));
    decrease.querySelector('.exp-curve').setAttribute('d', curve(Number(numerator) / Number(denominator)));
    increase.querySelector('svg').setAttribute('aria-label', `底数为 ${base} 的增函数，过定点（0，1）`);
    decrease.querySelector('svg').setAttribute('aria-label', `底数为 ${numerator}/${denominator} 的减函数，过定点（0，1）`);
    buttons.forEach(choice => choice.setAttribute('aria-pressed', String(choice === button)));
  }

  buttons.forEach(button => button.addEventListener('click', () => select(button)));
})();
