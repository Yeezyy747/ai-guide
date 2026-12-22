// Tracks each claude.ai tab: idle, busy (replying) or ask (waiting on your permission).
(() => {
  let state = 'idle';
  let quietSince = 0;
  let lastLength = 0;
  const MARK = '🟠 NEEDS YOU · ';
  const STOP = ['stop', 'stop response', 'stop generating', 'stop claude', 'interrupt'];

  function read() {
    let stop = false;
    const allows = [], denies = [];
    for (const b of document.querySelectorAll('button, [role=button]')) {
      if (getComputedStyle(b).visibility === 'hidden') continue;
      if (!b.getClientRects().length && !document.hidden) continue;
      const label = (b.getAttribute('aria-label') || '').trim().toLowerCase();
      const copy = b.cloneNode(true);
      copy.querySelectorAll('kbd').forEach((k) => k.remove());
      const text = (copy.textContent || '').trim().toLowerCase();
      if (STOP.includes(label)) stop = true;
      for (const s of [label, text]) {
        if (s.length > 80) continue;
        if (/^(allow|always allow|approve)\b/.test(s)) allows.push(b);
        if (/^(deny|decline|don['’]t allow|reject)\b/.test(s)) denies.push(b);
      }
    }
    // A real prompt has both buttons close together.
    const near = (a, d) => {
      let p = a;
      for (let i = 0; i < 3 && p; i++) {
        p = p.parentElement;
        if (p && p !== document.body && p.contains(d)) return true;
      }
      return false;
    };
    if (allows.some((a) => denies.some((d) => near(a, d)))) return 'ask';
    return stop || document.querySelector('[data-is-streaming=true]') ? 'busy' : 'idle';
  }

  function paint() {
    const ask = state === 'ask';
    const marked = document.title.startsWith(MARK);
    if (ask && !marked) document.title = MARK + document.title;
    if (!ask && marked) document.title = document.title.slice(MARK.length);
    let frame = document.getElementById('claude-sound-frame');
    if (ask && !frame) {
      frame = document.createElement('div');
      frame.id = 'claude-sound-frame';
      frame.style.cssText = 'position:fixed;inset:0;border:6px solid #ff7a00;pointer-events:none;z-index:2147483647';
      document.documentElement.appendChild(frame);
    } else if (!ask && frame) frame.remove();
  }

  function send(msg) {
    try { chrome.runtime.sendMessage(msg).catch(() => {}); } catch (e) {}
  }

  function check() {
    let now = read();
    // Just after a prompt is answered, wait as if still replying.
    if (state === 'ask' && now === 'idle') now = 'busy';
    const prev = state;
    if (prev === 'busy' && now === 'idle') {
      const length = (document.querySelector('main') || document.body).textContent.length;
      if (!quietSince || length !== lastLength) { quietSince = Date.now(); lastLength = length; }
      if (Date.now() - quietSince < 8000) return;
    }
    quietSince = 0;
    state = now;
    paint();
    if (now === prev) return;
    console.log('[claude-sound]', prev, '->', now);
    send({ type: 'state', state: now, prev, title: document.title.replace(MARK, '') });
  }

  send({ type: 'hello' });
  new MutationObserver(check).observe(document.documentElement, {
    subtree: true, childList: true, attributes: true,
    attributeFilter: ['data-is-streaming', 'aria-label'],
  });
  setInterval(check, 1000);
})();
