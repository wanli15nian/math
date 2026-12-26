const seriesDemos = new Map();
const demoRatios = [0.5, -0.5, 1, -1, 2, -2];

function seriesPage(page, content, record) {
 const demo = content.querySelector('[data-series-demo]');
 if (demo) setupSeriesDemo(demo);
 if (!page.series) return;
 if (page.series.choice) renderSeriesJudgment(page, content, record);
 if (page.series.paper) content.insertAdjacentHTML('beforeend', '<p class="work-note">请在纸上写好两小问的过程，再展开核对。</p>');
 if (page.series.example) {
  content.insertAdjacentHTML('beforeend', `<details class="explore-answer series-example">
   <summary>查看答案</summary><div class="callout">${page.series.solution}</div></details>`);
 }
}

function setupSeriesDemo(demo) {
 const kind = demo.dataset.seriesDemo;
 const range = demo.querySelector('input[type=range]');
 const ratio = demo.querySelector('select');
 const previous = seriesDemos.get(kind);
 if (previous) {
  range.value = previous.n;
  if (ratio) ratio.value = previous.q;
 }
 function update() {
  const n = Number(range.value);
  const q = ratio ? Number(ratio.value) : 0.5;
  seriesDemos.set(kind, {n, q});
  range.setAttribute('aria-valuetext', `前 ${n} 项`);
  const stepDown = demo.querySelector('[data-step="-1"]');
  const stepUp = demo.querySelector('[data-step="1"]');
  stepDown.disabled = n === Number(range.min);
  stepUp.disabled = n === Number(range.max);
  if (kind === 'strip') showStrip(demo, n);
  else showPartialPlot(demo, n, q);
 }
 demo.querySelectorAll('[data-step]').forEach(button => {
  button.addEventListener('click', () => {
   range.value = Number(range.value) + Number(button.dataset.step);
   update();
   if (button.disabled) range.focus();
  });
 });
 range.addEventListener('input', update);
 ratio?.addEventListener('change', update);
 update();
}

function readout(demo, entries) {
 demo.querySelector('.series-readout').innerHTML = entries.map(([label, value]) =>
  `<div><dt>${label}</dt><dd>${value}</dd></div>`).join('');
}

function displayNumber(value) {
 return String(value).replace(/^-/, '−');
}

function reducedFraction(numerator, denominator) {
 let a = Math.abs(numerator);
 let b = denominator;
 while (b) [a, b] = [b, a % b];
 const top = displayNumber(numerator / a);
 const bottom = denominator / a;
 return bottom === 1 ? top : `${top}/${bottom}`;
}

function showStrip(demo, n) {
 const strip = demo.querySelector('.series-strip');
 strip.innerHTML = Array.from({length:n}, (_, i) =>
  `<span style="width:${100 / 2 ** (i + 1)}%"></span>`).join('');
 const denominator = 2 ** n;
 readout(demo, [
  ['项数 n', n], [`这一项 a<sub>${n}</sub>`, reducedFraction(4, denominator)],
  [`已填长度 S<sub>${n}</sub>`, displayNumber(4 - 4 / denominator)],
  [`还差 4 − S<sub>${n}</sub>`, reducedFraction(4, denominator)]
 ]);
}

function showPartialPlot(demo, n, q) {
 if (!demoRatios.includes(q)) return;
 const target = Math.abs(q) < 1 ? 2 / (1 - q) : null;
 const sum = i => q === 1 ? 2 * i : 2 * (1 - q ** i) / (1 - q);
 const values = Array.from({length:n}, (_, i) => sum(i + 1));
 const ceiling = Math.max(2, target ?? 0, ...values);
 const floor = Math.min(0, ...values);
 const x = i => 54 + (i - 1) * 48;
 const y = value => 112 - 87 * (value - floor) / (ceiling - floor);
 let axis = '';
 for (let i = 1; i <= 10; i += 1) {
  axis += `<text x="${x(i)}" y="142" text-anchor="middle">${i}</text>`;
 }
 const label = q === 0.5 ? '4' : '4/3';
 const guide = target === null ? '' :
  `<path class="limit-guide" d="M54 ${y(target)}H495"/><text x="42" y="${y(target) + 6}" text-anchor="end">${label}</text>`;
 const points = values.map((value, i) =>
  `<circle class="${i === n-1 ? 'current' : 'partial-point'}" cx="${x(i+1)}" cy="${y(value)}" r="${i === n-1 ? 6 : 4}"/>`).join('');
 const difference = target === null ? '无固定极限' :
  (q === 0.5 ? reducedFraction(4, 2 ** n) : reducedFraction(4, 3 * 2 ** n));
 const partial = q === -0.5 ? reducedFraction(4 * (2 ** n - (-1) ** n), 3 * 2 ** n) : displayNumber(sum(n));
 const svg = demo.querySelector('svg');
 svg.setAttribute('aria-label', `部分和图，当前 n 为 ${n}，部分和为 ${partial}`);
 svg.innerHTML = `<path class="partial-guide" d="M50 ${y(0)}H495"/>
  <text x="42" y="${y(0)+6}" text-anchor="end">0</text>${axis}${guide}${points}
  <text x="510" y="142">n</text>`;
 readout(demo, [
  ['项数 n', n], [`这一项 a<sub>${n}</sub>`, displayNumber(2 * q ** (n-1))],
  [`部分和 S<sub>${n}</sub>`, partial], [target === null ? '观察结果' : `离 ${label} 的距离`, difference]
 ]);
}

function renderSeriesJudgment(page, content, record) {
 const question = page.series.choice;
 content.insertAdjacentHTML('beforeend', `<form class="series-judgment">
  <fieldset class="series-choice"><legend>收敛判断</legend>
   <label><input type="radio" name="convergence" value="收敛">收敛</label>
   <label><input type="radio" name="convergence" value="发散">发散</label>
  </fieldset>
  <label class="series-sum-field" hidden>无穷和
   <span class="entry" data-mark=""><input type="text" autocomplete="off" maxlength="160"><b aria-hidden="true"></b></span>
  </label>
  <div class="marking"><button type="submit">检查本题</button></div>
  <div class="series-judgment-result" role="status" aria-live="polite"></div>
 </form>`);
 const form = content.querySelector('form');
 const sumField = form.querySelector('.series-sum-field');
 const sumInput = sumField.querySelector('input');
 const result = form.querySelector('.series-judgment-result');
 const choices = [...form.querySelectorAll('[type=radio]')];
 choices.forEach(input => { input.checked = record.choice === input.value; });
 sumInput.value = record.sum ?? '';
 function refresh() {
  sumField.hidden = record.choice !== '收敛';
  sumInput.parentElement.dataset.mark = '';
  sumInput.nextElementSibling.textContent = '';
  sumInput.removeAttribute('aria-invalid');
  result.replaceChildren();
  if (!record.checked) return;
  if (!record.choice) {
   result.textContent = '先选择收敛或发散。';
   return;
  }
  const correct = record.choice === question.answer;
  result.innerHTML = `<p>${correct ? '判断正确。' : '判断有误。'}${question.reason}</p>`;
  if (correct && question.sum) {
   const mark = grade(sumInput.value, question.sum);
   sumInput.parentElement.dataset.mark = mark;
   sumInput.nextElementSibling.textContent = {right:'✓',wrong:'×',pending:'未填',format:'格式'}[mark];
   sumInput.setAttribute('aria-invalid', String(mark === 'wrong' || mark === 'format'));
   result.insertAdjacentHTML('beforeend', `<p>${{
    right:'无穷和正确。', wrong:'请重算无穷和。', pending:'再填入无穷和。',
    format:'可输入分数 1/2 或小数 0.5。'
   }[mark]}</p>`);
  }
 }
 form.addEventListener('change', event => {
  if (event.target.type !== 'radio') return;
  record.choice = event.target.value;
  record.checked = false;
  refresh();
 });
 sumInput.addEventListener('input', () => {
  record.sum = sumInput.value;
  record.checked = false;
  refresh();
 });
 form.addEventListener('submit', event => {
  event.preventDefault();
  record.checked = true;
  refresh();
 });
 refresh();
}
