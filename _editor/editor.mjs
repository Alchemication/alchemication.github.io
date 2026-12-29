export function safeLink(url) {
  return /^(https?:\/\/|mailto:|\/(?!\/)|#)/i.test(url);
}

export function shortcutAction(event) {
  if (!(event.metaKey || event.ctrlKey) || event.altKey || event.isComposing) return;
  const key = event.key.toLowerCase();
  if (key === 's' && !event.shiftKey) return 'save';
  if (key === 'z') return event.shiftKey ? 'redo' : 'undo';
  if (key === 'y' && event.ctrlKey) return 'redo';
}
