function updateFractionComparison(fractionShift) {
  const fractionM = fractionShift.querySelector('input');
  const n = Number(fractionShift.dataset.numerator);
  const d = Number(fractionShift.dataset.denominator);
  const m = fractionM.valueAsNumber;
  const difference = n * (d + m) - d * (n + m);
  const sign = difference < 0 ? '<' : difference > 0 ? '>' : '=';
  const shift = (m < 0 ? ' − ' : ' + ') + Math.abs(m);
  fractionShift.querySelector('output').value = num(m);
  fractionShift.querySelector('.shift-condition').textContent =
    m < 0 ? '−b < m < 0' : m > 0 ? 'm > 0' : 'm = 0';
  fractionShift.classList.toggle('reversed', m < 0);
  for (const relation of fractionShift.querySelectorAll('.relation')) {
    relation.textContent = sign;
  }
  const substitution = fractionShift.querySelector('.substitution');
  const result = fractionShift.querySelector('.result');
  substitution.firstElementChild.textContent = n + shift;
  substitution.lastElementChild.textContent = d + shift;
  result.firstElementChild.textContent = n + m;
  result.lastElementChild.textContent = d + m;
}

for (const panel of document.querySelectorAll('.fraction-shift')) {
  panel.querySelector('input').addEventListener('input', () => updateFractionComparison(panel));
  updateFractionComparison(panel);
}
