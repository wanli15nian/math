for (const form of document.querySelectorAll('.exp-question')) {
  const reason = form.querySelector('.exp-check-reason');
  if (!reason) continue;
  form.addEventListener('submit', () => {
    reason.hidden = !form.querySelector('input').value.trim();
  });
  form.addEventListener('input', () => { reason.hidden = true; });
}
