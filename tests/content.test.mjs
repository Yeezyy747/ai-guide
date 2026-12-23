// Tests for 02-reply-sound/chrome-extension/content.js on a fake claude.ai page.
// Run: cd tests && npm install && npm test
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { JSDOM } from 'jsdom';

const code = readFileSync(new URL('../02-reply-sound/chrome-extension/content.js', import.meta.url), 'utf8');

function page(body = '') {
  const dom = new JSDOM(`<!doctype html><title>Chat</title><main>${body}</main>`, { runScripts: 'outside-only' });
  const { window } = dom;
  const sent = [];
  let now = 1_000_000;
  window.Date.now = () => now;
  window.Element.prototype.getClientRects = () => [{}]; // jsdom has no layout; treat buttons as visible
  window.chrome = { runtime: { sendMessage: (m) => { sent.push(m); return Promise.resolve(); } } };
  window.eval(code);
  const flush = () => new Promise((r) => setTimeout(r, 0));
  const poke = async () => { // any change to the page makes the script check again
    window.document.querySelector('main').setAttribute('aria-label', String(now));
    await flush();
  };
  return { window, doc: window.document, sent, poke, tick: (ms) => { now += ms; }, close: () => window.close() };
}

const states = (sent) => sent.filter((m) => m.type === 'state').map((m) => `${m.prev}->${m.state}`);

test('says hello when it starts', async () => {
  const p = page();
  assert.equal(p.sent[0].type, 'hello');
  p.close();
});

test('a Stop button means Claude is replying, and its removal means done after 8 quiet seconds', async () => {
  const p = page('<button aria-label="Stop response">■</button><p>Thinking</p>');
  await p.poke();
  assert.deepEqual(states(p.sent), ['idle->busy']);
  p.doc.querySelector('button').remove();
  await p.poke();
  assert.deepEqual(states(p.sent), ['idle->busy'], 'should wait before calling it done');
  p.tick(9000);
  await p.poke();
  assert.deepEqual(states(p.sent), ['idle->busy', 'busy->idle']);
  p.close();
});

test('Allow and Deny buttons side by side mean a permission prompt', async () => {
  const p = page('<div><button>Allow once</button><button>Deny</button></div>');
  await p.poke();
  assert.deepEqual(states(p.sent), ['idle->ask']);
  assert.ok(p.doc.title.startsWith('🟠 NEEDS YOU'), 'tab title is marked');
  assert.ok(p.doc.getElementById('claude-sound-frame'), 'orange frame is shown');
  p.close();
});

test('answering a prompt clears the mark and does not chime straight away', async () => {
  const p = page('<div id="prompt"><button>Allow</button><button>Deny</button></div>');
  await p.poke();
  p.doc.getElementById('prompt').remove();
  await p.poke();
  assert.deepEqual(states(p.sent), ['idle->ask', 'ask->busy']);
  assert.ok(!p.doc.title.startsWith('🟠'), 'mark removed');
  assert.equal(p.doc.getElementById('claude-sound-frame'), null);
  p.close();
});

test('Allow and Deny far apart on the page are not a prompt', async () => {
  const p = page('<div><div><div><div><button>Allow</button></div></div></div></div><section><div><div><div><button>Deny</button></div></div></div></section>');
  await p.poke();
  assert.deepEqual(states(p.sent), []);
  p.close();
});

test('long text that merely starts with "allow" is ignored', async () => {
  const p = page(`<div><button>${'Allow '.repeat(20)}</button><button>Deny</button></div>`);
  await p.poke();
  assert.deepEqual(states(p.sent), []);
  p.close();
});
