import assert from 'node:assert/strict';
import test from 'node:test';
import {safeLink, shortcutAction} from './editor.mjs';

test('save, undo and redo across platforms', () => {
  for (const modifier of ['metaKey', 'ctrlKey']) {
    const press = (key, shiftKey = false) => shortcutAction({key, [modifier]: true, shiftKey});
    assert.equal(press('s'), 'save');
    assert.equal(press('z'), 'undo');
    assert.equal(press('Z', true), 'redo');
  }
  assert.equal(shortcutAction({key: 'y', ctrlKey: true}), 'redo');
});

test('typing, composition and unrelated shortcuts stay with the browser', () => {
  for (const event of [{key: 'z'}, {key: 's', ctrlKey: true, shiftKey: true},
    {key: 'z', metaKey: true, altKey: true}, {key: 'z', ctrlKey: true, isComposing: true}]) {
    assert.equal(shortcutAction(event), undefined);
  }
});

test('only site paths, fragments, email and web links are allowed', () => {
  for (const url of ['/project/', '#work', 'mailto:a@example.com', 'https://example.com']) {
    assert.ok(safeLink(url), url);
  }
  for (const url of ['//example.com', 'javascript:void(0)', 'data:text/plain,x', '']) {
    assert.equal(safeLink(url), false);
  }
});
