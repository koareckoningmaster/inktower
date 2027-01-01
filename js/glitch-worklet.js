/* glitch-worklet.js: the signature of the game. It sits in the music line only, never in the voices or the effects.
   It remembers the last seconds of the song and can play them broken: stuck like a scratched record, chewed like tape,
   stopped, rewound, crushed, torn out into silence, or screaming in feedback. The song itself runs on underneath, so it
   always comes back in time. Without an order it hands the sound through untouched. */
const TAU = Math.PI * 2;
class Glitch extends AudioWorkletProcessor {
  constructor() {
    super();
    this.N = Math.ceil(sampleRate * 9);
    this.b = [new Float32Array(this.N), new Float32Array(this.N)];
    this.w = 0;            // samples written so far
    this.q = [];           // orders that wait for their moment
    this.j = null;         // the order that runs now
    this.v = [0, 0]; this.tn = 0; // the last broken sample fades out while the song comes back
    this.h = [0, 0];       // sample and hold
    this.hc = 0;
    this.r1 = [0, 0]; this.r2 = [0, 0]; // two resonators for the screech
    this.lp = [0, 0];
    this.lv = 0;           // how loud the song is right now: every added noise and every step of the crusher follows it
    this.port.onmessage = e => { const o = e.data; if (o.k === 'clear') { this.q = []; if (this.j) this.j.end = 1; return; } this.q.push(o); this.q.sort((a, b) => a.at - b.at); };
  }
  /* a sample from the past, between two neighbours */
  rd(c, p) {
    const N = this.N, i = Math.floor(p), f = p - i, B = this.b[c];
    return B[((i % N) + N) % N] * (1 - f) + B[(((i + 1) % N) + N) % N] * f;
  }
  start(o) {
    const s = sampleRate, j = { ...o, t: 0, p: this.w, p0: this.w, end: 0, lv: this.lv };
    j.L = Math.max(64, Math.round((o.len || .25) * s));
    j.D = Math.round((o.dur || (o.len || .25) * (o.n || 3)) * s);
    j.R = Math.round((o.rest || 0) * s);
    this.j = j; this.hc = 0; this.h = [0, 0]; this.lp = [0, 0]; this.r1 = [0, 0]; this.r2 = [0, 0];
  }
  process(I, O) {
    const inp = I[0], out = O[0], n = out[0].length, N = this.N, s = sampleRate;
    const L = inp[0], R = inp[1] || inp[0];
    for (let i = 0; i < n; i++) {
      const l = L ? L[i] : 0, r = R ? R[i] : 0, wi = this.w % N;
      this.b[0][wi] = l; this.b[1][wi] = r;
      { const a = Math.abs(l) > Math.abs(r) ? Math.abs(l) : Math.abs(r); this.lv = a > this.lv ? this.lv + (a - this.lv) * .02 : this.lv * .999985; }
      if (!this.j && this.q.length && this.q[0].at <= currentTime + i / s) this.start(this.q.shift());
      const j = this.j;
      if (!j) { let e = 0; if (this.tn > 0) e = this.tn-- / (s * .003); out[0][i] = l * (1 - e) + this.v[0] * e; if (out[1]) out[1][i] = r * (1 - e) + this.v[1] * e; this.w++; continue; }
      const V = Math.max(1e-4, j.lv), t = j.t++, u = t / j.D, live = [l, r], y = [0, 0];
      let mix = 1, done = t >= j.D + j.R || j.end;
      const edge = Math.round(s * .0022);
      if (j.k === 'skip') {
        /* the needle jumps back: the last piece again and again, each jump with a small dull knock. slow: every round drags more */
        const k = Math.floor(t / j.L), m = t - k * j.L, sl = 1 - (j.slow || 0) * k, z = Math.min(1, m / edge, (j.L - m) / edge);
        const p = j.p0 - j.L + m * Math.max(.3, sl), kn = Math.exp(-m / (s * .006)) * Math.sin(m / s * TAU * 62) * (j.knock == null ? .3 : j.knock) * V;
        const cr = Math.random() < .0009 ? (Math.random() - .5) * .4 * V : 0;
        for (const c of [0, 1]) y[c] = this.rd(c, p) * z * (1 - .06 * k) + kn + cr;
      } else if (j.k === 'chew') {
        /* tape between dirty wheels: the pitch sways and sinks, and it comes back from below */
        const e = Math.sin(Math.min(1, u) * Math.PI), rate = 1 - e * (.10 + .09 * Math.sin(t / s * TAU * 5.3) + .06 * Math.sin(t / s * TAU * 9.1 + 1));
        j.p += rate; const lag = this.w - j.p; if (lag > s * .4) j.p += (lag - s * .4) * .0004;
        const drop = Math.sin(t / s * TAU * 3.1) > .965 ? .35 : 1;
        for (const c of [0, 1]) { const v = this.rd(c, j.p - 2); this.lp[c] += (v - this.lp[c]) * (1 - .55 * e); y[c] = this.lp[c] * drop; }
      } else if (j.k === 'stop' || j.k === 'wind') {
        /* the motor dies: slower, lower, silence. wind: and it starts again */
        const f = Math.max(0, 1 - Math.min(1, u)), back = j.k === 'wind' && u > .62 ? Math.min(1, (u - .62) / .38) : 0, rate = back ? back : Math.pow(f, 1.25);
        j.p += rate; const a = back ? Math.min(1, back * 1.4) : Math.min(1, f * 5);
        for (const c of [0, 1]) y[c] = this.rd(c, j.p - 2) * a;
      } else if (j.k === 'crank') {
        /* an old player wound up by hand: the pitch climbs in three pulls until it runs */
        const v = Math.min(1, u), rate = Math.min(1, v * 1.08 + .10 * Math.sin(v * Math.PI * 6) * (1 - v)); j.p += Math.max(.02, rate);
        for (const c of [0, 1]) y[c] = this.rd(c, j.p - 2) * Math.min(1, v * 3);
      } else if (j.k === 'rewind') {
        /* the reel runs back with a chirp, then the song snaps in again */
        const e = Math.min(1, t / (s * .05)), rate = -(j.sp || 2.6) * (.6 + .4 * Math.sin(Math.min(1, u) * Math.PI));
        j.p += rate; const a = Math.min(1, e, (j.D - t) / (s * .012));
        for (const c of [0, 1]) { const v = this.rd(c, j.p - 2); this.lp[c] += (v - this.lp[c]) * .42; y[c] = (v * .75 + (v - this.lp[c]) * .8) * Math.max(0, a) + (Math.random() - .5) * .03 * V * Math.max(0, a); }
      } else if (j.k === 'crush' || j.k === 'redux') {
        /* the resolution runs out. redux: the whole song sinks into a half-speed copy of itself, falling apart */
        const deep = j.k === 'redux', v = Math.min(1, u), hz = deep ? 11000 * Math.pow(1 - v, 1.6) + 900 : (j.hz || 5200) * (1 - .45 * Math.sin(v * Math.PI)), q = deep ? 14 - 10.5 * v : (j.q || 8);
        j.p += deep ? 1 - .5 * Math.min(1, v * 1.7) : 1;
        this.hc += hz / s; if (this.hc >= 1) { this.hc -= 1; for (const c of [0, 1]) this.h[c] = Math.round(this.rd(c, j.p - 2) / V * q) / q * V; }
        const a = deep ? 1 - .25 * v : .92; for (const c of [0, 1]) { this.lp[c] += (this.h[c] - this.lp[c]) * .6; y[c] = this.lp[c] * a; }
      } else if (j.k === 'drop') {
        /* torn out. Nothing. */
        y[0] = y[1] = 0;
      } else if (j.k === 'screech') {
        /* the song feeds back into itself until it screams, very short and never loud */
        const v = Math.min(1, u), f = (j.f || 1300) * Math.pow(2, v * (j.up == null ? .9 : j.up)) * (1 + .006 * Math.sin(t / s * TAU * 6.5)), rr = .9982, a1 = 2 * rr * Math.cos(TAU * f / s), e = Math.pow(v, 1.7) * Math.min(1, (j.D - t) / (s * .006));
        for (const c of [0, 1]) { const z = live[c] / V * .1 + (Math.random() - .5) * .006 + a1 * this.r1[c] - rr * rr * this.r2[c]; this.r2[c] = this.r1[c]; this.r1[c] = z; this.h[c] = Math.max(this.h[c] * .9996, Math.abs(z), 1e-5); const q = z / this.h[c]; y[c] = live[c] * (1 - .6 * e) + (q * .8 + q * q * q * .35) * e * (j.g || .2) * V; }
      }
      if (t >= j.D && j.R) y[0] = y[1] = 0;           // the silence after it
      mix = Math.min(1, t / edge);
      const a = live[0] * (1 - mix) + y[0] * mix, b = live[1] * (1 - mix) + y[1] * mix;
      if (done) { this.j = null; this.v = [a, b]; this.tn = Math.round(s * .003); } // back into the running song without a click
      out[0][i] = a; if (out[1]) out[1][i] = b; this.w++;
    }
    return true;
  }
}
registerProcessor('glitch', Glitch);
