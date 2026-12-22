// done: loud rising two-note chime. ask: three lower, harsher notes.
const SOUNDS = {
  done: { wave: 'triangle', notes: [784, 1175], length: 0.45, volume: 0.9 },
  ask: { wave: 'square', notes: [440, 660, 440], length: 0.18, volume: 0.2 },
};

chrome.runtime.onMessage.addListener((msg) => {
  if (msg.type !== 'play') return;
  const { wave, notes, length, volume } = SOUNDS[msg.kind];
  const ctx = new AudioContext();
  notes.forEach((freq, i) => {
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    const at = ctx.currentTime + i * (length + 0.05);
    osc.type = wave;
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(volume, at);
    gain.gain.exponentialRampToValueAtTime(0.001, at + length);
    osc.connect(gain).connect(ctx.destination);
    osc.start(at);
    osc.stop(at + length);
    if (i === notes.length - 1) osc.onended = () => ctx.close();
  });
});
