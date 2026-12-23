// Each copy works independently in the deck and the teacher's handout.
for (const view of document.querySelectorAll('.half')) {
  const choices = view.querySelectorAll('button');
  const frames = view.querySelectorAll(':scope > div:not(.relations)');
  choices.forEach((button,i) => button.onclick = () => {
    choices.forEach((b,j) => b.setAttribute('aria-pressed',String(i === j)));
    frames.forEach((frame,j) => frame.hidden = i !== j);
  });
}
