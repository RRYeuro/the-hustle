// voices.js - who says what in The Hustle 3D. Free: recorded clips first, browser voice only as a backup.
// createVoiceSystem({ base, embedded }) -> { play, setMuted, isMuted, unlock, stopAll }  (+ preload, files, busy)
export const EVENTS = ['greet', 'hustle', 'chase_warn', 'hit', 'payout', 'talk_open', 'talk_win', 'talk_fail'];
export const SPEAKERS = { // pitch/rate are for the backup browser voice
  tank: { pitch: .6, rate: 1, cool: 1.8 }, bodega: { pitch: .85, rate: 1.05, cool: 2.2 }, barber: { pitch: .9, rate: 1.1, cool: 2 },
  laundry: { pitch: 1.25, rate: .95, cool: 2.4 }, pawn: { pitch: .7, rate: .9, cool: 2.4 }, chicken: { pitch: 1.35, rate: 1.1, cool: 2 }, npc: { pitch: 1, rate: 1.05, cool: 2.5 },
};
export const LINES = {
 "tank": {
  "greet": [
   "What's good? You made it out here."
  ],
  "hustle": [
   "I used to run this field. Now I run this block."
  ],
  "chase_warn": [
   "Watch that car. It came by twice already."
  ],
  "hit": [
   "Ah! You just messed up."
  ],
  "payout": [
   "That's money. Count it twice."
  ],
  "talk_open": [
   "You need something, or you just standing here?"
  ],
  "talk_win": [
   "See? That's all you had to say."
  ],
  "talk_fail": [
   "Nah. We done here."
  ]
 },
 "bodega": {
  "greet": [
   "Hey, my friend. Come in, come in."
  ],
  "hustle": [
   "Fresh coffee, cold drinks, no credit."
  ],
  "chase_warn": [
   "Police outside. Go out the back."
  ],
  "hit": [
   "Hey! Not in my store!"
  ],
  "payout": [
   "Cash is always good here."
  ],
  "talk_open": [
   "What you need, boss?"
  ],
  "talk_win": [
   "Okay, okay. For you, I do it."
  ],
  "talk_fail": [
   "No, no. Not today, my friend."
  ]
 },
 "barber": {
  "greet": [
   "Come on in. You're next in the chair."
  ],
  "hustle": [
   "Everybody talks in here. I just listen."
  ],
  "chase_warn": [
   "Heads up, they're rolling down the block."
  ],
  "hit": [
   "Yo! Watch the clippers!"
  ],
  "payout": [
   "Good looking on the tip."
  ],
  "talk_open": [
   "So what's the word outside?"
  ],
  "talk_win": [
   "Alright, I got you."
  ],
  "talk_fail": [
   "Man, get out of my chair."
  ]
 },
 "laundry": {
  "greet": [
   "Hi, baby. Machines on the left are open."
  ],
  "hustle": [
   "Everything comes out clean in here."
  ],
  "chase_warn": [
   "You better move. They're right outside."
  ],
  "hit": [
   "Oh my Lord!"
  ],
  "payout": [
   "Well, look at you with all that change."
  ],
  "talk_open": [
   "What's on your mind, sugar?"
  ],
  "talk_win": [
   "Alright now. I believe you."
  ],
  "talk_fail": [
   "Mm mm. Try that on somebody else."
  ]
 },
 "pawn": {
  "greet": [
   "You buying, selling, or crying?"
  ],
  "hustle": [
   "Everything in here got a story. I don't ask."
  ],
  "chase_warn": [
   "Put that away. Somebody's coming."
  ],
  "hit": [
   "Hey! Back up off the glass!"
  ],
  "payout": [
   "Pleasure doing business."
  ],
  "talk_open": [
   "Let me see what you got."
  ],
  "talk_win": [
   "Fine. You got a deal."
  ],
  "talk_fail": [
   "That's fake, and so are you."
  ]
 },
 "chicken": {
  "greet": [
   "Welcome to Crispy Coop. What you want?"
  ],
  "hustle": [
   "Two piece and a drink. Best deal on the block."
  ],
  "chase_warn": [
   "Uh oh. You better run!"
  ],
  "hit": [
   "Ow! I'm telling my manager!"
  ],
  "payout": [
   "Keep the change? For real? Thank you!"
  ],
  "talk_open": [
   "You ordering or just looking?"
  ],
  "talk_win": [
   "Okay, okay, I got you a extra wing."
  ],
  "talk_fail": [
   "Next in line, please."
  ]
 },
 "npc": {
  "greet": [
   "What's up?"
  ],
  "hustle": [
   "You from around here?"
  ],
  "chase_warn": [
   "Yo, they coming! Go!"
  ],
  "hit": [
   "Ah! What's wrong with you?"
  ],
  "payout": [
   "Bet. Appreciate it."
  ],
  "talk_open": [
   "Do I know you?"
  ],
  "talk_win": [
   "Alright, that's fair."
  ],
  "talk_fail": [
   "Leave me alone, man."
  ]
 }
};
const URGENT = { hit: 2, chase_warn: 1 };                    // these may cut somebody off
export const fileFor = (s, e, n = 1) => `${s}_${e}_${n}.mp3`;

export function createVoiceSystem({ base = 'voices/', embedded = {} } = {}) {
  const AC = window.AudioContext || window.webkitAudioContext, synth = window.speechSynthesis;
  let ac = null, gain = null, muted = false, now = null, open = false;
  const bank = {}, last = {}, turn = {};
  try { muted = localStorage.getItem('hustle3d_mute') === '1'; } catch (e) {}
  try { ac = new AC({ latencyHint: 'balanced' }); gain = ac.createGain(); gain.gain.value = muted ? 0 : 1; gain.connect(ac.destination); } catch (e) { ac = null; }
  const t = () => performance.now() / 1000;

  // trim the quiet start, and measure loudness 30 times a second so a mouth can follow it
  const prep = b => {
    const d = b.getChannelData(0), sr = b.sampleRate; let k = 0; while (k < d.length && Math.abs(d[k]) < .012) k++; k = Math.max(0, k - Math.round(sr * .008));
    const c = ac.createBuffer(1, d.length - k, sr), x = d.subarray(k); c.copyToChannel(x, 0);
    const h = Math.floor(sr / 30), o = [], r = []; let mx = .001;
    for (let i = 0; i + h <= x.length; i += h) { let s = 0, z = 0; for (let j = i + 1; j < i + h; j++) { s += x[j] * x[j]; if ((x[j] < 0) !== (x[j - 1] < 0)) z++; } const v = Math.sqrt(s / h); o.push(v); mx = Math.max(mx, v); r.push(Math.max(0, Math.min(1, 1 - z / h / .11))); }
    return { buf: c, d: c.duration, o: o.map(v => Math.min(1, v / mx * 1.25)), r };
  };
  const load = name => {
    if (bank[name]) return bank[name].p;
    const b = bank[name] = { clip: null, bad: false };
    return b.p = (async () => {
      try {
        if (!ac) throw 0; let a;
        if (embedded[name]) { const s = atob(embedded[name]), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); a = u.buffer; }
        else { if (base === null) throw 0; const f = await fetch(base + name); if (!f.ok) throw 0; a = await f.arrayBuffer(); }
        b.clip = prep(await new Promise((y, n) => { const p = ac.decodeAudioData(a, y, n); if (p && p.catch) p.catch(n); }));
      } catch (e) { b.bad = true; }
      return b.clip;
    })();
  };
  const stopAll = () => { if (now) { const n = now; now = null; try { n.src && n.src.stop(); } catch (e) {} if (n.say) try { synth.cancel(); } catch (e) {} n.line.over = true; } };

  // returns the line ({ text, d, t0, o, r, over }) or null if this speaker has to wait
  const play = (speaker, event) => {
    const L = LINES[speaker] && LINES[speaker][event], S = SPEAKERS[speaker]; if (!L || !S) return null;
    const pr = URGENT[event] || 0, T = t();
    if (now && T > now.end) now = null;
    if (now && pr <= now.pr) return null;
    if (!pr && last[speaker] !== undefined && T - last[speaker] < S.cool) return null;
    stopAll(); last[speaker] = T;
    const key = speaker + event, n = turn[key] = ((turn[key] ?? -1) + 1) % L.length, name = fileFor(speaker, event, n + 1), text = L[n];
    const line = { speaker, event, text, d: Math.max(1.2, text.length * .065), t0: T, o: null, r: null, over: false, how: 'text' }, me = now = { line, pr, end: T + line.d + 1 };
    const clip = bank[name] && bank[name].clip;
    if (clip && ac) {
      line.how = 'clip'; line.d = clip.d; line.o = clip.o; line.r = clip.r; me.end = T + clip.d + .1;
      const go = () => { if (now !== me) return; const s = me.src = ac.createBufferSource(); s.buffer = clip.buf; s.connect(gain); s.start(); line.t0 = t() + (ac.outputLatency || ac.baseLatency || 0); me.end = t() + clip.d + .1; };
      ac.state === 'running' ? go() : ac.resume().then(go, () => {});
    } else {
      load(name);                                             // ready for next time if the file shows up
      if (synth && !muted) try { const u = new SpeechSynthesisUtterance(text); u.pitch = S.pitch; u.rate = S.rate; u.lang = 'en-US'; u.onend = () => { if (now === me) now = null; line.over = true; }; me.say = true; line.how = 'browser'; synth.cancel(); synth.speak(u); } catch (e) {}
    }
    return line;
  };
  const unlock = () => { if (ac && ac.state !== 'running') ac.resume().catch(() => {}); if (!open && synth) { open = true; try { const u = new SpeechSynthesisUtterance(' '); u.volume = 0; synth.speak(u); } catch (e) {} } };
  ['pointerdown', 'touchend', 'keydown'].forEach(k => addEventListener(k, unlock, { capture: true, passive: true }));
  const setMuted = v => { muted = !!v; if (gain) gain.gain.value = muted ? 0 : 1; if (muted && now && now.say) synth.cancel(); try { localStorage.setItem('hustle3d_mute', muted ? '1' : '0'); } catch (e) {} };
  const files = () => Object.keys(LINES).flatMap(s => EVENTS.flatMap(e => LINES[s][e].map((_, i) => fileFor(s, e, i + 1))));
  const preload = who => Promise.all(files().filter(f => !who || who.includes(f.split('_')[0])).map(load));
  return { play, setMuted, isMuted: () => muted, unlock, stopAll, preload, files, busy: () => !!now && t() < now.end };
}
