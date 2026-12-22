const pending = new Map();
const lastPlayed = new Map();

function allowed(key) {
  if (Date.now() - (lastPlayed.get(key) || 0) < 30000) return false;
  lastPlayed.set(key, Date.now());
  return true;
}

async function play(kind) {
  if (!(await chrome.offscreen.hasDocument())) {
    try {
      await chrome.offscreen.createDocument({
        url: 'offscreen.html',
        reasons: ['AUDIO_PLAYBACK'],
        justification: 'Play a sound when Claude finishes or needs you',
      });
    } catch (e) {}
  }
  chrome.runtime.sendMessage({ type: 'play', kind }).catch(() => {});
}

const closePopup = (tabId) => chrome.notifications.clear('done' + tabId);

// Side notification for a finished reply.
async function popup(tabId, kind, title) {
  await closePopup(tabId);
  chrome.notifications.create('done' + tabId, {
    type: 'basic', iconUrl: 'icon.png', silent: true,
    title: 'Claude is waiting for your reply', message: title || 'Click to open the tab',
  });
}

chrome.tabs.onActivated.addListener(({ tabId }) => closePopup(tabId));
chrome.tabs.onRemoved.addListener((tabId) => closePopup(tabId));

// Puts the tab in an orange group, and restores its old group afterwards.
async function highlight(tab, title) {
  const key = 'tab' + tab.id;
  if ((await chrome.storage.session.get(key))[key]) return;
  const old = (await chrome.tabs.get(tab.id)).groupId;
  await chrome.storage.session.set({ [key]: { old } });
  try {
    if (!tab.pinned) {
      const groupId = await chrome.tabs.group({ tabIds: tab.id, createProperties: { windowId: tab.windowId } });
      await chrome.tabGroups.update(groupId, { color: 'orange', title: '⚠ NEEDS YOU' });
    }
  } catch (e) {}
  chrome.action.setBadgeText({ tabId: tab.id, text: '!' });
  chrome.windows.update(tab.windowId, { drawAttention: true });
  chrome.notifications.create(key, {
    type: 'basic', iconUrl: 'icon.png', silent: true,
    title: 'Claude needs permission', message: title || 'Click to open the tab',
  });
}

async function clear(tabId) {
  const key = 'tab' + tabId;
  const saved = (await chrome.storage.session.get(key))[key];
  if (!saved) return;
  await chrome.storage.session.remove(key);
  chrome.notifications.clear(key);
  try {
    chrome.action.setBadgeText({ tabId, text: '' });
    if (saved.old >= 0) await chrome.tabs.group({ tabIds: tabId, groupId: saved.old });
    else await chrome.tabs.ungroup(tabId);
  } catch (e) {}
}

chrome.runtime.onMessage.addListener((msg, sender) => {
  if (!sender.tab) return;
  const { id } = sender.tab;
  if (msg.type === 'hello') {
    // Stops Chrome's Memory Saver from unloading Claude tabs.
    chrome.tabs.update(id, { autoDiscardable: false });
    clear(id);
    return;
  }
  clearTimeout(pending.get(id));
  if (msg.state === 'ask') {
    console.log('[claude-sound] ask', new Date().toLocaleTimeString(), 'tab', id, msg.title);
    if (allowed('ask')) play('ask');
    highlight(sender.tab, msg.title);
    return;
  }
  if (msg.prev === 'ask') clear(id);
  if (msg.prev === 'ask' || msg.state === 'busy') closePopup(id);
  // Wait a moment so a short pause mid-reply does not ring.
  if (msg.state === 'idle') pending.set(id, setTimeout(() => {
    console.log('[claude-sound] done', new Date().toLocaleTimeString(), 'tab', id, msg.title);
    if (!allowed('done')) return;
    play('done');
    popup(id, 'done', msg.title);
  }, 1500));
});

chrome.notifications.onClicked.addListener(async (key) => {
  if (key.startsWith('test')) return;
  const tab = await chrome.tabs.update(Number(key.replace(/\D/g, '')), { active: true });
  chrome.windows.update(tab.windowId, { focused: true });
});

// Start watching tabs that were already open, so they don't need a refresh.
chrome.runtime.onInstalled.addListener(async () => {
  for (const t of await chrome.tabs.query({ url: 'https://claude.ai/*' })) {
    chrome.scripting.executeScript({ target: { tabId: t.id }, files: ['content.js'] }).catch(() => {});
  }
});

chrome.action.onClicked.addListener(async () => {
  await play('done');
  chrome.notifications.create('test' + Date.now(), {
    type: 'basic', iconUrl: 'icon.png', silent: true,
    title: 'Test notification', message: 'Claude reply sound can notify you',
  }, () => console.log('notification:', chrome.runtime.lastError?.message || 'sent'));
  setTimeout(() => play('ask'), 1200);
});
