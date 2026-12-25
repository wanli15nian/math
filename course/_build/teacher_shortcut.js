// The deck keeps the hidden link's destination in sync with the current slide.
document.addEventListener('keydown', event => {
  if (!event.altKey || event.ctrlKey || event.metaKey || event.shiftKey ||
      event.code !== 'KeyT' || event.isComposing || event.defaultPrevented) return;
  const link = document.querySelector('#guide, #teacher-link');
  if (!link || link.parentElement.closest('[hidden]')) return;
  event.preventDefault();
  if (!event.repeat) link.click();
});
