/* Âm thanh tổng hợp bằng WebAudio: không cần file âm thanh, không cần mạng.
   3 bộ âm: 1 = Gỗ & tre, 2 = Đàn & sáo, 3 = Trống hội. 0 = tắt.
   Mỗi hàm âm nhận (ctx, dest, t, ...) nên có thể chạy cả với OfflineAudioContext để kiểm thử. */
(function () {
  const PENT = [0, 2, 4, 7, 9];
  const note = (base, i) => base * Math.pow(2, (PENT[((i % 5) + 5) % 5] + 12 * Math.floor(i / 5)) / 12);
  const nbufs = new WeakMap();
  function nbuf(ctx) {
    let b = nbufs.get(ctx);
    if (!b) { b = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate); const d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; nbufs.set(ctx, b); }
    return b;
  }
  function env(ctx, dest, t, att, dec, peak) {
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(Math.max(peak, 0.0002), t + att);
    g.gain.exponentialRampToValueAtTime(0.0001, t + att + dec);
    g.connect(dest); return g;
  }
  function tone(ctx, dest, t, f, o) {
    o = Object.assign({ type: 'sine', att: 0.005, dec: 0.3, peak: 0.3, to: 0, vib: 0, lp: 0 }, o || {});
    const osc = ctx.createOscillator(); osc.type = o.type;
    osc.frequency.setValueAtTime(f, t);
    if (o.to) osc.frequency.exponentialRampToValueAtTime(o.to, t + o.att + o.dec);
    const g = env(ctx, dest, t, o.att, o.dec, o.peak);
    if (o.lp) { const fl = ctx.createBiquadFilter(); fl.type = 'lowpass'; fl.frequency.value = o.lp; osc.connect(fl); fl.connect(g); } else osc.connect(g);
    if (o.vib) { const l = ctx.createOscillator(), lg = ctx.createGain(); l.frequency.value = 5.5; lg.gain.value = o.vib; l.connect(lg); lg.connect(osc.frequency); l.start(t); l.stop(t + o.att + o.dec + 0.05); }
    osc.start(t); osc.stop(t + o.att + o.dec + 0.05);
  }
  function noise(ctx, dest, t, o) {
    o = Object.assign({ dec: 0.05, peak: 0.2, f: 2000, q: 1, type: 'bandpass' }, o || {});
    const s = ctx.createBufferSource(); s.buffer = nbuf(ctx);
    const fl = ctx.createBiquadFilter(); fl.type = o.type; fl.frequency.value = o.f; fl.Q.value = o.q;
    const g = env(ctx, dest, t, 0.001, o.dec, o.peak);
    s.connect(fl); fl.connect(g); s.start(t); s.stop(t + o.dec + 0.05);
  }
  const drum = (c, d, t, f, dec, peak) => { tone(c, d, t, f, { type: 'sine', att: 0.003, dec, peak, to: f * 0.5 }); noise(c, d, t, { dec: dec * 0.4, peak: peak * 0.35, f: 900 }); };
  const gong = (c, d, t, f, peak) => [1, 2.76, 5.4, 8.9].forEach((m, k) => tone(c, d, t, f * m, { att: 0.01, dec: 2.2 / (k + 1), peak: peak / (k + 1.3) }));
  const pluck = (c, d, t, f, peak) => { tone(c, d, t, f, { type: 'sawtooth', att: 0.004, dec: 0.55, peak: (peak || 0.2), lp: 1900 }); tone(c, d, t, f * 2, { att: 0.004, dec: 0.3, peak: (peak || 0.2) * 0.4 }); };
  const bell = (c, d, t, f, peak, dec) => { tone(c, d, t, f, { dec: dec || 0.7, peak }); tone(c, d, t, f * 2.01, { dec: (dec || 0.7) * 0.5, peak: peak * 0.4 }); };

  const mf = n => 440 * Math.pow(2, (n - 69) / 12);
  function key(ctx, dest, t, v) { noise(ctx, dest, t, { dec: 0.025, peak: 0.07 * v, f: 3500, type: 'highpass' }); tone(ctx, dest, t, 1900 + Math.random() * 300, { type: 'square', att: 0.001, dec: 0.02, peak: 0.03 * v, lp: 4000 }); }
  function ting(ctx, dest, t, m) { m = m || 1; bell(ctx, dest, t, 2093 * m, 0.22, 1.3); bell(ctx, dest, t, 3136 * m, 0.06, 0.8); }
  const JP = [60, 62, 64, 67, 69, 72, 74, 76, 79, 81];
  const epiano = (c, d, t, f, peak) => { tone(c, d, t, f, { att: 0.006, dec: 0.9, peak, lp: 3200 }); tone(c, d, t, f * 2, { att: 0.004, dec: 0.25, peak: peak * 0.3 }); };
  const coin = (c, d, t) => { [1318.5, 1760, 2093].forEach((f, k) => bell(c, d, t + k * 0.07, f, 0.16, 0.35)); noise(c, d, t, { dec: 0.12, peak: 0.05, f: 6500, type: 'highpass' }); };
  const PACKS = {
    1: { name: 'Gỗ & tre',
      sfx: {
        click: (c, d, t) => tone(c, d, t, 900, { type: 'triangle', dec: 0.05, peak: 0.25 }),
        pick: (c, d, t) => { tone(c, d, t, 420, { type: 'triangle', dec: 0.12, peak: 0.4, to: 300 }); noise(c, d, t, { dec: 0.04, peak: 0.15, f: 1500 }); },
        sow: (c, d, t, i) => { const f = 700 + ((i || 0) % 6) * 60 + Math.random() * 30; tone(c, d, t, f, { type: 'triangle', att: 0.002, dec: 0.09, peak: 0.32, to: f * 0.8 }); noise(c, d, t, { dec: 0.03, peak: 0.12, f: 3000 }); },
        cap: (c, d, t, q) => { [880, 1175, 1568].forEach((f, k) => bell(c, d, t + k * 0.07, f, 0.2, 0.6)); if (q) { tone(c, d, t, 196, { type: 'triangle', dec: 1.2, peak: 0.4 }); bell(c, d, t + 0.2, 1760, 0.2, 0.9); } },
        win: (c, d, t) => [0, 2, 4, 5, 7].forEach((k, j) => bell(c, d, t + j * 0.14, note(523, k), 0.22, 0.9)),
        lose: (c, d, t) => [4, 3, 2, 0].forEach((k, j) => tone(c, d, t + j * 0.22, note(330, k), { type: 'triangle', dec: 0.5, peak: 0.25 }))
      },
      step: 0.55,
      music: (c, d, t, k) => { if (Math.random() < 0.6) tone(c, d, t, note(262, (Math.random() * 7) | 0), { type: 'triangle', att: 0.004, dec: 0.5, peak: 0.1 }); if (k % 4 === 0) tone(c, d, t, 130, { dec: 0.9, peak: 0.09 }); }
    },
    2: { name: 'Đàn & sáo',
      sfx: {
        click: (c, d, t) => pluck(c, d, t, 660, 0.14),
        pick: (c, d, t) => pluck(c, d, t, note(147, 0), 0.25),
        sow: (c, d, t, i) => pluck(c, d, t, note(294, (i || 0) % 10), 0.2),
        cap: (c, d, t, q) => { tone(c, d, t, 392, { att: 0.04, dec: 0.9, peak: 0.3, to: 587, vib: 7 }); pluck(c, d, t + 0.1, note(392, 2), 0.2); pluck(c, d, t + 0.2, note(392, 4), 0.2); if (q) tone(c, d, t, 196, { att: 0.05, dec: 1.4, peak: 0.28, to: 294, vib: 5 }); },
        win: (c, d, t) => [0, 1, 2, 4, 5, 7].forEach((k, j) => tone(c, d, t + j * 0.2, note(440, k), { att: 0.06, dec: 0.5, peak: 0.2, vib: 4 })),
        lose: (c, d, t) => tone(c, d, t, 392, { att: 0.06, dec: 1.4, peak: 0.28, to: 196, vib: 6 })
      },
      step: 1.1,
      music: (c, d, t, k) => { if (Math.random() < 0.65) tone(c, d, t, note(587, (Math.random() * 5) | 0), { att: 0.12, dec: 0.9, peak: 0.09, vib: 4 }); if (k % 8 === 0) tone(c, d, t, 147, { att: 0.5, dec: 4, peak: 0.07 }); if (k % 3 === 0) pluck(c, d, t + 0.3, note(294, (Math.random() * 8) | 0), 0.07); }
    },
    3: { name: 'Trống hội',
      sfx: {
        click: (c, d, t) => drum(c, d, t, 220, 0.08, 0.25),
        pick: (c, d, t) => drum(c, d, t, 110, 0.2, 0.5),
        sow: (c, d, t, i) => drum(c, d, t, 170 + ((i || 0) % 4) * 15, 0.09, 0.32),
        cap: (c, d, t, q) => { gong(c, d, t, 196, 0.3); drum(c, d, t, 90, 0.25, 0.5); if (q) { gong(c, d, t + 0.25, 147, 0.34); drum(c, d, t + 0.25, 80, 0.3, 0.5); } },
        win: (c, d, t) => { for (let k = 0; k < 8; k++) drum(c, d, t + k * 0.09, 150 + k * 6, 0.1, 0.26); gong(c, d, t + 0.8, 196, 0.38); },
        lose: (c, d, t) => { drum(c, d, t, 90, 0.4, 0.5); drum(c, d, t + 0.35, 70, 0.5, 0.5); }
      },
      step: 0.3,
      music: (c, d, t, k) => { if (k % 4 === 0) drum(c, d, t, 70, 0.18, 0.32); if (k % 4 === 2) { drum(c, d, t, 140, 0.1, 0.16); noise(c, d, t, { dec: 0.05, peak: 0.08, f: 3500 }); } if (k % 8 === 6) bell(c, d, t, note(523, (Math.random() * 5) | 0), 0.07, 0.8); if (k % 16 === 0) gong(c, d, t, 98, 0.07); }
    },
    4: { name: 'Quan họ',
      sfx: {
        click: (c, d, t) => pluck(c, d, t, 587, 0.12),
        pick: (c, d, t) => pluck(c, d, t, note(220, 0), 0.22),
        sow: (c, d, t, i) => pluck(c, d, t, note(293.66, (i || 0) % 10), 0.18),
        cap: (c, d, t, q) => { const L = [[4, 0], [5, 0.28], [7, 0.56]]; L.forEach(([k, o]) => tone(c, d, t + o, note(293.66, k), { att: 0.05, dec: 0.55, peak: 0.24, vib: 5 })); tone(c, d, t + 0.84, note(293.66, 9), { att: 0.08, dec: 1.1, peak: 0.24, to: note(293.66, 8), vib: 6 }); if (q) pluck(c, d, t + 0.1, 146.8, 0.3); },
        win: (c, d, t) => [4, 5, 7, 9, 7, 5, 4, 2].forEach((k, j) => tone(c, d, t + j * 0.26, note(293.66, k), { att: 0.05, dec: 0.5, peak: 0.22, vib: 5 })),
        lose: (c, d, t) => [5, 4, 2, 0].forEach((k, j) => tone(c, d, t + j * 0.35, note(293.66, k), { att: 0.06, dec: 0.7, peak: 0.22, vib: 5 }))
      },
      step: 0.62,
      music: (c, d, t, k) => {
        /* câu hát kiểu quan họ: thang ngũ cung Rê, nhịp chậm, luyến láy (giai điệu tự soạn, không phải một bài cụ thể) */
        const M = [4, -1, 5, 7, 9, -1, 7, 5, 4, 5, 4, 2, 0, -1, 2, 4, 5, 7, 5, 4, 2, 4, 2, 0, -2, -1, -1, -1];
        const k2 = k % M.length, n = M[k2];
        if (n >= -2 && n !== -1) { const f = note(293.66, n); tone(c, d, t, f, { att: 0.09, dec: 0.95, peak: 0.12, vib: 6, to: k2 % 4 === 3 ? f * 0.94 : 0 }); tone(c, d, t, f * 2, { att: 0.09, dec: 0.5, peak: 0.025, vib: 6 }); }
        if (k2 % 4 === 0) pluck(c, d, t, note(146.83, k2 % 8 === 0 ? 0 : 2), 0.09);
        if (k2 % 2 === 1 && Math.random() < 0.6) pluck(c, d, t + 0.05, note(293.66, [0, 2, 4][(Math.random() * 3) | 0]), 0.045);
        if (k2 % 7 === 0) noise(c, d, t, { dec: 0.03, peak: 0.05, f: 2500 });
      }
    },
    5: { name: 'Lounge jazz',
      sfx: {
        click: (c, d, t) => bell(c, d, t, 1568, 0.07, 0.25),
        pick: (c, d, t) => epiano(c, d, t, mf(55), 0.16),
        sow: (c, d, t, i) => { const f = mf(JP[(i || 0) % 10]); epiano(c, d, t, f, 0.16); bell(c, d, t, f * 2, 0.03, 0.2); },
        coin: (c, d, t) => coin(c, d, t),
        cap: (c, d, t, q) => { coin(c, d, t); if (q) [60, 64, 67, 71].forEach((n, k) => epiano(c, d, t + 0.18 + k * 0.07, mf(n), 0.12)); },
        cart: (c, d, t) => { tone(c, d, t, 62, { type: 'sawtooth', att: 0.15, dec: 0.9, peak: 0.1, to: 120, lp: 320 }); noise(c, d, t, { dec: 0.8, peak: 0.04, f: 180, type: 'lowpass' }); },
        win: (c, d, t) => [60, 64, 67, 71, 72, 76, 79, 84].forEach((n, j) => epiano(c, d, t + j * 0.13, mf(n), 0.14)),
        lose: (c, d, t) => [72, 69, 65, 62, 57].forEach((n, j) => epiano(c, d, t + j * 0.3, mf(n), 0.14))
      },
      step: 0.42,
      music: (c, d, t, k) => {
        /* nhạc lounge/jazz nhẹ: Dm7 - G7 - Cmaj7 - Am7, mỗi hợp âm 8 bước, đàn điện comping, bass đi bộ, chổi quẹt, vibraphone thưa (tự soạn) */
        const PR = [[62, 65, 69, 72, 38], [59, 62, 65, 67, 43], [60, 64, 67, 71, 36], [57, 60, 64, 67, 45]], bar = Math.floor(k / 8) % 4, st = k % 8, ch = PR[bar];
        if (st === 0 || st === 3 || (st === 6 && bar % 2)) ch.slice(0, 4).forEach((n, j) => epiano(c, d, t + j * 0.012, mf(n), 0.035));
        if (st % 2 === 0) { const w = [0, 4, 7, 5][st / 2], f = mf(ch[4] + 12 + (w > 6 ? w - 12 : w)); tone(c, d, t, f, { type: 'triangle', att: 0.01, dec: 0.5, peak: 0.16, lp: 500 }); }
        noise(c, d, t, { dec: 0.05, peak: st % 2 ? 0.012 : 0.022, f: 7000, type: 'highpass' });
        if ([1, 4, 6].includes(st) && Math.random() < 0.55) { const n = [72, 74, 76, 79, 81, 84][(Math.random() * 6) | 0]; bell(c, d, t, mf(n), 0.045, 1.0); }
      }
    },
    6: { name: 'Văn phòng',
      sfx: {
        click: (c, d, t) => key(c, d, t, 0.9),
        pick: (c, d, t) => { key(c, d, t, 1); key(c, d, t + 0.06, 0.8); },
        sow: (c, d, t, i) => { key(c, d, t, 1); bell(c, d, t + 0.01, mf(JP[(i || 0) % 10] + 12), 0.025, 0.25); },
        coin: (c, d, t) => ting(c, d, t),
        cap: (c, d, t, q) => { ting(c, d, t); if (q) { ting(c, d, t + 0.16, 1.26); ting(c, d, t + 0.32, 1.5); } },
        phone: (c, d, t) => { for (let k = 0; k < 4; k++) { const u = t + k * 0.22; tone(c, d, u, 1480, { type: 'square', att: 0.005, dec: 0.07, peak: 0.07, lp: 3200 }); tone(c, d, u + 0.08, 1180, { type: 'square', att: 0.005, dec: 0.07, peak: 0.07, lp: 3200 }); } },
        power: (c, d, t) => { tone(c, d, t, 600, { type: 'sawtooth', att: 0.01, dec: 0.7, peak: 0.1, to: 50, lp: 900 }); noise(c, d, t + 0.5, { dec: 0.3, peak: 0.05, f: 120, type: 'lowpass' }); },
        cart: (c, d, t) => key(c, d, t, 1),
        win: (c, d, t) => [72, 76, 79, 84, 88].forEach((n, j) => ting(c, d, t + j * 0.14, Math.pow(2, (n - 84) / 12))),
        lose: (c, d, t) => [72, 69, 65, 60].forEach((n, j) => epiano(c, d, t + j * 0.3, mf(n), 0.14))
      },
      step: 0.5,
      music: (c, d, t, k) => {
        /* nhạc nền văn phòng nhẹ: Fmaj7 - Em7 - Dm7 - Cmaj7, đàn điện mềm, bass tròn, nhịp gõ phím rất khẽ (tự soạn) */
        const PR = [[65, 69, 72, 76, 41], [64, 67, 71, 74, 40], [62, 65, 69, 72, 38], [60, 64, 67, 71, 36]], bar = Math.floor(k / 8) % 4, st = k % 8, ch = PR[bar];
        if (st === 0 || st === 4) ch.slice(0, 4).forEach((n, j) => epiano(c, d, t + j * 0.015, mf(n), 0.03));
        if (st % 4 === 0) tone(c, d, t, mf(ch[4] + 12), { type: 'sine', att: 0.02, dec: 0.7, peak: 0.16, lp: 400 });
        if (st % 2 === 1) key(c, d, t, 0.22);
        if (Math.random() < 0.3) key(c, d, t + 0.25, 0.14);
        if ([2, 5, 7].includes(st) && Math.random() < 0.5) { const n = [76, 79, 81, 83, 88][(Math.random() * 5) | 0]; bell(c, d, t, mf(n), 0.035, 0.9); }
      }
    }
  };

  const S = { ctx: null, sfxG: null, musG: null, pack: 0, timer: null, step: 0, next: 0, last: 1 };
  function unlock() {
    if (!S.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null;
      S.ctx = new AC(); const m = S.ctx.createGain(); m.gain.value = 0.85; m.connect(S.ctx.destination);
      S.sfxG = S.ctx.createGain(); S.sfxG.gain.value = 1; S.sfxG.connect(m);
      S.musG = S.ctx.createGain(); S.musG.gain.value = 0.55; S.musG.connect(m);
    }
    if (S.ctx.state === 'suspended') S.ctx.resume();
    return S.ctx;
  }
  function sfx(name, arg) {
    if (!S.pack) return; const c = unlock(); if (!c) return;
    const f = PACKS[S.pack].sfx[name]; if (f) { try { f(c, S.sfxG, c.currentTime + 0.01, arg); } catch (e) { } }
  }
  function tick() {
    const c = S.ctx, p = PACKS[S.pack]; if (!c || !p) return;
    while (S.next < c.currentTime + 0.25) { try { p.music(c, S.musG, Math.max(S.next, c.currentTime), S.step++); } catch (e) { } S.next += p.step; }
  }
  function stopMusic() { if (S.timer) { clearInterval(S.timer); S.timer = null; } }
  function startMusic() {
    stopMusic(); if (!S.pack) return; const c = unlock(); if (!c) return;
    S.step = 0; S.next = c.currentTime + 0.1; S.timer = setInterval(tick, 120); tick();
  }
  function setPack(n, preview) {
    n = +n || 0; if (n) S.last = n; S.pack = n;
    if (!n) { stopMusic(); return; }
    unlock(); startMusic(); if (preview) sfx('cap', 0);
  }
  window.OAQSnd = { PACKS, setPack, sfx, startMusic, stopMusic, unlock, state: S, toggle() { setPack(S.pack ? 0 : S.last, false); return S.pack; } };
})();
