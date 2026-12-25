(() => {
  for (const group of document.querySelectorAll('.example .fields,#teacher article[id^="q"] .fields')) {
    if (group.children.length < 2) continue;
    const rows = [...group.children];
    const slots = rows.map(row => row.querySelector(':scope > .entry,:scope > .blank'));
    if (slots.some(slot => !slot)) continue;
    group.classList.add('aligned-fields');
    for (const [index, row] of rows.entries()) {
      const slot = slots[index];
      const before = document.createElement('span');
      const after = document.createElement('span');
      while (row.firstChild !== slot) before.append(row.firstChild);
      while (slot.nextSibling) after.append(slot.nextSibling);
      row.prepend(before);
      row.append(after);
    }
  }

  const verdictWords = new Map([
    ['√','是'],['×','否'],['对','是'],['错','否'],['正确','是'],['错误','否']
  ]);
  for (const input of document.querySelectorAll('#deck input:is([data-key="是"],[data-key="否"])')) {
    input.checkAnswer = (value,key,matches) => matches(verdictWords.get(value.trim()) ?? value,key);
  }

  const parityWords = new Map([
    ['奇','A'],['奇函数','A'],['偶','B'],['偶函数','B'],['非奇非偶','C'],['既非奇函数也非偶函数','C'],
    ['既不是奇函数也不是偶函数','C'],['既奇又偶','D'],['既是奇函数又是偶函数','D']
  ]);
  for (const input of document.querySelectorAll('[data-property-check="parity"] input')) {
    input.checkAnswer = (value,key,matches) => matches(
      parityWords.get(value.trim().replace(/[，,。\s]/g,'')) ?? value,key);
  }

  // The shared checker compares canonical ranges and exact rational endpoints.
  for (const input of document.querySelectorAll('[data-property-check="intervals"] input')) {
    input.checkAnswer = (value,key,matches) => matches(value.normalize('NFKC')
      .replace(/([)\]])\s*(?:[,、;]|和|及)\s*(?=[[(])/g,'$1∪'),key);
  }

  for (const input of document.querySelectorAll('[data-property-check="parameter-range"] input')) {
    input.checkAnswer = (value,key,matches) => matches(value.normalize('NFKC').trim()
      .replace(/^\{\s*m(?:\s*∈\s*(?:R|ℝ))?\s*[|∣:]\s*(.+)\s*\}$/i,'$1'),key);
  }
  for (const input of document.querySelectorAll('[data-property-check="parameter-value"] input')) {
    input.checkAnswer = (value,key,matches) => matches(value.normalize('NFKC').trim().replace(/^a\s*=\s*/i,''),key);
  }

  for (const input of document.querySelectorAll('[data-property-check="monotonicity"] input[data-key="增"]')) {
    input.checkAnswer = value => /^(?:增|(?:严格|单调)?递增|(?:单调)?增函数)$/.test(value.trim());
  }

  for (const form of document.querySelectorAll('[data-property-check="letters"]')) {
    const field = form.querySelector('input');
    const buttons = form.querySelectorAll('.practice-options button');
    const allowed = new Set([...buttons].map(button => button.value));
    const selections = value => [...value.normalize('NFKC').toUpperCase().replace(/[\s(),、;和及]/g,'')];
    field.checkAnswer = (value,key) => {
      const choices = selections(value);
      return choices.every(choice => allowed.has(choice)) && [...new Set(choices)].sort().join('') === key;
    };
    const sync = () => {
      const letters = selections(field.value);
      for (const button of buttons) button.setAttribute('aria-pressed',String(letters.includes(button.value)));
    };
    field.addEventListener('input',sync);
    for (const button of buttons) {
      button.addEventListener('click',() => {
        const current = new Set(selections(field.value).filter(choice => allowed.has(choice)));
        if (current.has(button.value)) current.delete(button.value);
        else current.add(button.value);
        field.value = [...current].sort().join('');
        field.dispatchEvent(new Event('input',{bubbles:true}));
      });
    }
  }

  for (const form of document.querySelectorAll('.parity-fill')) {
    const rows = [...form.querySelectorAll('.parity-fill-row')].map(row => ({
      field: row.querySelector('select'),
      result: row.querySelector('.parity-result'),
      reason: row.querySelector('.practice-reasons'),
    }));
    const status = form.querySelector('[role=status]');
    form.addEventListener('change', () => {
      for (const {field, result, reason} of rows) {
        field.removeAttribute('aria-invalid');
        field.removeAttribute('aria-describedby');
        result.textContent = '';
        delete result.dataset.state;
        reason.hidden = true;
      }
      status.textContent = '';
    });
    form.addEventListener('submit', event => {
      event.preventDefault();
      event.stopImmediatePropagation();
      const answered = rows.filter(({field}) => field.value).length;
      if (!answered) {
        status.textContent = '请先作答。';
        return;
      }
      let correct = 0;
      for (const {field, result, reason} of rows) {
        const filled = Boolean(field.value);
        const right = field.value === field.dataset.key;
        result.dataset.state = !filled ? 'pending' : right ? 'right' : 'wrong';
        result.textContent = !filled ? '未填' : right ? '正确' : '错误';
        reason.hidden = !filled;
        if (filled) {
          field.setAttribute('aria-invalid', String(!right));
          field.setAttribute('aria-describedby', reason.id);
        }
        if (right) correct++;
      }
      const remaining = rows.length - answered;
      status.textContent = correct === rows.length ? '回答正确' :
        `答对 ${correct} / ${rows.length} 空${remaining ? `，另有 ${remaining} 空未填` : ''}。`;
    }, true);
  }

  for (const panel of document.querySelectorAll('#deck form > .practice-reasons')) {
    const form = panel.closest('form');
    const fields = [...form.querySelectorAll('input')];
    const reasons = [...panel.querySelectorAll('[data-reason-for]')];
    form.addEventListener('input', () => { panel.hidden = true; });
    form.addEventListener('submit', event => {
      const answered = fields.map(field => Boolean(field.value.trim()));
      reasons.forEach(reason => { reason.hidden = !answered[Number(reason.dataset.reasonFor)]; });
      panel.hidden = reasons.every(reason => reason.hidden);
      if (answered.every(value => !value)) {
        event.preventDefault();
        event.stopImmediatePropagation();
        form.querySelector('[role=status]').textContent = '请先作答。';
      }
    },true);
  }
})();
