// FOOTIGMA v1.2 — ekran uzayında "çekim" (shot) katmanı.
// dosya.js'teki dünya sahneleri (board/dark/map) aynen çalışır; burada tam ekran kompozisyonlar,
// Ken Burns kamera, dinamik tipografi, yayın tarzı futbol grafikleri, altyazı, renk derecelendirme ve kapanış kartı var.
// sahne.js şunları ekler: LOOK (profil görünümü), CAPS (altyazı parçaları), ENDCARD, BRAND; SPACES içinde s:'shot' sahneleri,
// OBJECTS içinde space:'shot' öğeleri (type: k | num | lt | g).
'use strict';
const LK = (typeof LOOK !== 'undefined' && LOOK) || {};
const SAFE = { x0: .08, x1: .86, top: .12, capY: .735, capMaxW: .80, capCx: .47 };   // platform arayüzü güvenli alanı (1080x1920 oranları)
const SLOT = { score: .165, top: .25, mid: .44, low: .535 };   // dikey yuvalar: logo .07 | skor .165 | üst .25 | görsel odağı .41 | alt .535 | isim bandı .645 | altyazı .735
const CINZEL = 'Cinzel';
const WARN = new Set(); window.WARN = WARN;
const C_ = {};   // önbellek: derecelendirilmiş ve bulanık görsel kanvasları

// ---------------- yardımcılar ----------------
function gradeOf(sc) { return Object.assign({ brightness: 1, contrast: 1, saturate: 1, sepia: 0 }, LK.grade || {}, sc.grade || {}); }
function gradedImg(k, sc) {
  const im = IMG[k]; if (!im || !im.naturalWidth) return null; const g = gradeOf(sc), mono = sc.color === false;
  const key = `${k}|${g.brightness}|${g.contrast}|${mono ? 0 : g.saturate}|${g.sepia}`; if (C_[key]) return C_[key];
  const s = Math.min(1, 1800 / Math.max(im.naturalWidth, im.naturalHeight));
  return C_[key] = mk(Math.round(im.naturalWidth * s), Math.round(im.naturalHeight * s), (c, w, h) => { c.filter = `brightness(${g.brightness}) contrast(${g.contrast}) saturate(${mono ? 0 : g.saturate}) sepia(${g.sepia})`; c.drawImage(im, 0, 0, w, h); });
}
function blurImg(k, sc, dark = .5) {
  const src = gradedImg(k, sc); if (!src) return null; const key = `blur|${k}|${dark}|${sc.color === false}`; if (C_[key]) return C_[key];
  const w = 240, h = Math.round(240 * src.height / src.width);
  const small = mk(w, h, c => { c.filter = `blur(7px) brightness(${dark}) saturate(1.1)`; c.drawImage(src, -10, -10, w + 20, h + 20); });
  return C_[key] = small;
}
// görseli kutuyu kaplayacak şekilde çiz; odak noktası (fx, fy) kutunun hedef noktasına (tx, ty) yerleşir, kenarlar dışarı taşmaz
function cover(ctx, src, bx, by, bw, bh, f = [.5, .4], zoom = 1, dx = 0, dy = 0, ty = .42) {
  if (!src) return; const s = Math.max(bw / src.width, bh / src.height) * zoom, dw = src.width * s, dh = src.height * s;
  let x = bx + bw / 2 - f[0] * dw + dx * bw, y = by + bh * ty - f[1] * dh + dy * bh;
  x = Math.min(bx, Math.max(bx + bw - dw, x)); y = Math.min(by, Math.max(by + bh - dh, y));
  ctx.drawImage(src, x, y, dw, dh);
}
function softImg(k, sc) { // alan derinliği için hafif bulanık arka katman
  const src = gradedImg(k, sc); if (!src) return null; const key = `soft|${k}|${sc.color === false}`; if (C_[key]) return C_[key];
  const s = Math.min(1, 1000 / Math.max(src.width, src.height)); return C_[key] = mk(Math.round(src.width * s), Math.round(src.height * s), (c, w, h) => { c.filter = 'blur(2.2px) brightness(.86)'; c.drawImage(src, 0, 0, w, h); });
}
let LAYER = null; function layerCtx() { if (!LAYER) LAYER = mk(FORMAT.w, FORMAT.h, () => {}); const c = LAYER.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; c.clearRect(0, 0, FORMAT.w, FORMAT.h); return c; }
let OCC = [];   // bu karede ekranda yer kaplayan öğeler [x0,y0,x1,y1] (0-1): altyazı bunlarla çakışmayan yere yerleşir
function occ(x0, y0, x1, y1) { OCC.push([x0 / FORMAT.w, y0 / FORMAT.h, x1 / FORMAT.w, y1 / FORMAT.h]); }
function segOf(sc, t) {
  if (!sc.segs || !sc.segs.length) return { img: sc.img, f: sc.f1, z: 1, move: sc.move, t0: sc.t, t1: sc.t1, k: 0 };
  let k = 0; for (let i = 0; i < sc.segs.length; i++) if (t >= sc.segs[i].t) k = i; const s = sc.segs[k];
  return { img: s.img, f: s.f || sc.f1, z: s.z || 1, move: s.move || sc.move, t0: s.t, t1: sc.segs[k + 1] ? sc.segs[k + 1].t : sc.t1, k };
}
// 2.5D derinlik: arka katman (yumuşak, ters yöne kayar) + özne katmanı (net, odak çevresinde yumuşak maske, daha çok yaklaşır)
function depthDraw(ctx, k, sc, f, K, u, W, H, ty = .42) {
  const sharp = gradedImg(k, sc), soft = softImg(k, sc); if (!sharp) return; const d = (LK.depth != null ? LK.depth : 1);
  cover(ctx, soft, 0, 0, W, H, f, K.z * 1.04, -K.dx * 1.5 - .014 * d * (u - .5), K.dy * 1.3, ty);
  ctx.fillStyle = `rgba(0,0,0,${.1 * d})`; ctx.fillRect(0, 0, W, H);
  const lc = layerCtx(); cover(lc, sharp, 0, 0, W, H, f, K.z * 1.04 * (1 + .03 * d * u), K.dx * .5 + .007 * d * (u - .5), K.dy * .5, ty);
  const cx = W / 2, cy = H * ty, g = lc.createRadialGradient(cx, cy, W * .22, cx, cy, W * .78); g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(.62, 'rgba(0,0,0,.92)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  lc.globalCompositeOperation = 'destination-in'; lc.fillStyle = g; lc.fillRect(0, 0, W, H); ctx.drawImage(LAYER, 0, 0);
}
function panDraw(ctx, k, sc, f, K, u, W, H) { // yatay görsel: tam yükseklik, görselin bir ucundan öbür ucuna belgesel taraması
  const src = gradedImg(k, sc); if (!src) return; const s = H / src.height * (1.06 + (K.z - 1) * .6), dw = src.width * s, dh = src.height * s, tr = dw - W;
  if (tr < W * .15) return depthDraw(ctx, k, sc, f, K, u, W, H);
  const dir = sc.move === 'right' ? 1 : sc.move === 'left' ? -1 : (sc.i % 2 ? 1 : -1), c = clamp(f[0], .2, .8), a = clamp(c - .3, 0, 1), b = clamp(c + .3, 0, 1), e = u * .7 + smooth(u) * .3;
  const fr = dir > 0 ? lerp(a, b, e) : lerp(b, a, e), x = -tr * fr, y = Math.min(0, Math.max(H - dh, H * .42 - f[1] * dh));
  ctx.drawImage(src, x, y, dw, dh);
}
function contain(src, bw, bh) { const s = Math.min(bw / src.width, bh / src.height); return [src.width * s, src.height * s]; }
function rrect(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
function hexA(c, a) { if (!c || c[0] !== '#') return c; const n = c.length === 4 ? c.slice(1).split('').map(x => parseInt(x + x, 16)) : [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)); return `rgba(${n[0]},${n[1]},${n[2]},${a})`; }
const ACC = () => (LK.captions && LK.captions.highlight) || (typeof PROFILE !== 'undefined' && PROFILE.accent) || '#C9A66B';
const GOLD = '#C9A66B';
function fitFont(ctx, text, weight, size, family, maxW, minFrac = .5) { let s = size; ctx.font = `${weight} ${s}px ${family}`; let w = ctx.measureText(text).width; if (w > maxW) { s = Math.max(size * minFrac, s * maxW / w); ctx.font = `${weight} ${s}px ${family}`; } return s; }
function kb(sc, u) { // Ken Burns: zoom ve kaydırma (u: 0..1 sahne ilerlemesi)
  const A = sc.kb != null ? sc.kb : (LK.kenburns != null ? LK.kenburns : .07), P = LK.pan != null ? LK.pan : .04, e = u * .65 + smooth(u) * .35;
  switch (sc.move) {
    case 'out': return { z: 1 + A * (1 - e), dx: 0, dy: 0 };
    case 'left': return { z: 1 + A * .7, dx: P * (.5 - e), dy: 0 };
    case 'right': return { z: 1 + A * .7, dx: P * (e - .5), dy: 0 };
    case 'up': return { z: 1 + A * .7, dx: 0, dy: P * (.5 - e) };
    case 'down': return { z: 1 + A * .7, dx: 0, dy: P * (e - .5) };
    case 'still': return { z: 1.02, dx: 0, dy: 0 };
    default: return { z: 1 + A * e, dx: 0, dy: 0 };
  }
}

// ---------------- kompozisyonlar ----------------
function bgGradient(ctx, sc, t) {
  const W = FORMAT.w, H = FORMAT.h, c = sc.bg || LK.bg || ['#070707', '#1A1A1A'];
  const g = ctx.createRadialGradient(W * .5, H * .42, W * .1, W * .5, H * .5, H * .75); g.addColorStop(0, c[1]); g.addColorStop(1, c[0]); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // yavaş ışık süpürmesi
  const x = W * (-.3 + 1.6 * ((t * .05) % 1)), lg = ctx.createLinearGradient(x - W * .4, 0, x + W * .4, H); lg.addColorStop(0, 'rgba(255,255,255,0)'); lg.addColorStop(.5, 'rgba(255,235,200,.05)'); lg.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = lg; ctx.fillRect(0, 0, W, H);
}
function scrims(ctx, top = .5, bot = .78) {
  const W = FORMAT.w, H = FORMAT.h; let g = ctx.createLinearGradient(0, 0, 0, H * .26); g.addColorStop(0, `rgba(0,0,0,${top})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H * .26);
  g = ctx.createLinearGradient(0, H * .5, 0, H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.45, `rgba(0,0,0,${bot * .7})`); g.addColorStop(1, `rgba(0,0,0,${bot})`); ctx.fillStyle = g; ctx.fillRect(0, H * .5, W, H * .5);
}
function photoCard(ctx, src, cx, cy, w, h, rot = 0, a = 1) {
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(cx, cy); ctx.rotate(rot); ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = 70; ctx.shadowOffsetY = 30;
  rrect(ctx, -w / 2, -h / 2, w, h, 14); ctx.fillStyle = '#000'; ctx.fill(); ctx.shadowColor = 'transparent'; ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 14); ctx.clip(); ctx.drawImage(src, -w / 2, -h / 2, w, h); ctx.restore();
  ctx.strokeStyle = 'rgba(255,255,255,.14)'; ctx.lineWidth = 2; rrect(ctx, -w / 2, -h / 2, w, h, 14); ctx.stroke(); ctx.restore();
}
function revealMask(ctx, sc, t, W, H) { // görselin ekrana gelişi: wipe / iris / blinds (yalnızca sahnenin ilk ~0.6 sn'si)
  const u = clamp((t - sc.t) / .55); if (!sc.reveal || u >= 1) return false; const e = easeInOut(u);
  ctx.beginPath();
  if (sc.reveal === 'iris') ctx.arc(W / 2, H * .42, Math.hypot(W, H) * .6 * e, 0, TAU);
  else if (sc.reveal === 'blinds') { const n = 7; for (let i = 0; i < n; i++) ctx.rect(0, i * H / n, W, H / n * e); }
  else ctx.rect(0, 0, W * e, H);
  ctx.clip(); return true;
}
function drawShot(ctx, t, sc) {
  const W = FORMAT.w, H = FORMAT.h, S = segOf(sc, t), dur = Math.max(.5, (S.t1 || S.t0 + 4) - S.t0), u = clamp((t - S.t0) / dur), L = sc.layout;
  const K = kb(Object.assign({}, sc, { move: S.move }), u); K.z *= S.z; if (S.k > 0) K.z *= 1 + .05 * (1 - easeOut(clamp((t - S.t0) / .25)));   // kadraj değişiminde kısa itiş
  OCC = [];
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  const pk = sc.pk != null ? sc.pk : sc.t, ip = t - pk;
  if (sc.climax && ip > 0 && ip < .32) { const R = rng(Math.floor(t * 60) + 3), m = 14 * (1 - ip / .32); ctx.translate((R() - .5) * m, (R() - .5) * m); }   // darbe sarsıntısı
  ctx.save(); revealMask(ctx, sc, t, W, H);
  if (L === 'full') {
    const src = gradedImg(S.img, sc); if (src) { if (Math.min(src.width, src.height) < 700) WARN.add('düşük çözünürlüklü görsel tam ekranda: ' + S.img);
      depthDraw(ctx, S.img, sc, S.f || [.5, .4], K, u, W, H); } else bgGradient(ctx, sc, t);
    scrims(ctx, .45, .8);
  } else if (L === 'spotlight') { // v1.4 anahtar an: tam ekran görsel, odak noktasına ışık, çevre karanlık
    const src = gradedImg(S.img, sc); if (src) depthDraw(ctx, S.img, sc, S.f || sc.f1 || [.5, .4], K, u, W, H); else bgGradient(ctx, sc, t);
    spotlightFx(ctx, t, sc, S, u); scrims(ctx, .5, .82);
  } else if (L === 'pan') {
    if (gradedImg(S.img, sc)) panDraw(ctx, S.img, sc, S.f || [.5, .4], K, u, W, H); else bgGradient(ctx, sc, t);
    scrims(ctx, .45, .8);
  } else if (L === 'blur' || L === 'parallax') {
    const bgk = L === 'parallax' && sc.img2 ? sc.img2 : S.img, bsrc = L === 'parallax' ? softImg(bgk, sc) : blurImg(bgk, sc, .5), src = gradedImg(S.img, sc);
    if (bsrc) { const p = L === 'parallax' ? 2.2 : 1; cover(ctx, bsrc, 0, 0, W, H, [.5, .5], (L === 'parallax' ? 1.18 : 1.25) + (K.z - 1) * p, K.dx * p * 1.5 - (L === 'parallax' ? .03 * (u - .5) : 0), K.dy * p);
      if (L === 'parallax') { ctx.fillStyle = 'rgba(0,0,0,.38)'; ctx.fillRect(0, 0, W, H); } } else bgGradient(ctx, sc, t);
    if (src) {
      const maxH = H * (L === 'parallax' ? .56 : .6), [cw, ch] = contain(src, Math.min(W * .97, W * (L === 'parallax' ? .86 : .94) * (sc.card || 1)), maxH), zf = L === 'parallax' ? 1 + (K.z - 1) * .5 : K.z * .985 + .015;
      const cx = W / 2 - (L === 'parallax' ? K.dx * W * .6 : 0), cy = H * .41 - (L === 'parallax' ? K.dy * H * .4 : 0);
      if (Math.min(src.width, src.height) < 500) WARN.add('çok küçük görsel: ' + S.img);
      photoCard(ctx, src, cx + (L === 'parallax' ? W * .035 * (u - .5) : 0), cy, cw * zf, ch * zf, L === 'parallax' ? lerp(-.015, .015, u) : 0);
      if (L === 'parallax') drawLightLayer(ctx, t, sc, 1.6);
    }
    scrims(ctx, .35, .6);
  } else if (L === 'split') {
    const e = easeOut(clamp((t - sc.t) / .5)), c = sc.colors || ['#C8102E', '#1D428A'], s1 = gradedImg(sc.img, sc), s2 = gradedImg(sc.img2 || sc.img, sc), hh = H / 2;
    ctx.save(); ctx.translate(-W * (1 - e), 0); ctx.beginPath(); ctx.rect(0, 0, W, hh - 4); ctx.clip(); if (s1) cover(ctx, s1, 0, 0, W, hh, sc.f1 || [.5, .4], K.z, K.dx, 0, .45); else { ctx.fillStyle = c[0]; ctx.fillRect(0, 0, W, hh); }
    let g = ctx.createLinearGradient(0, 0, 0, hh); g.addColorStop(0, hexA(c[0], .05)); g.addColorStop(1, hexA(c[0], .55)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, hh); ctx.restore();
    ctx.save(); ctx.translate(W * (1 - e), 0); ctx.beginPath(); ctx.rect(0, hh + 4, W, hh); ctx.clip(); if (s2) cover(ctx, s2, 0, hh, W, hh, sc.f2 || [.5, .4], K.z, -K.dx, 0, .4); else { ctx.fillStyle = c[1]; ctx.fillRect(0, hh, W, hh); }
    g = ctx.createLinearGradient(0, hh, 0, H); g.addColorStop(0, hexA(c[1], .55)); g.addColorStop(1, hexA(c[1], .15)); ctx.fillStyle = g; ctx.fillRect(0, hh, W, hh); ctx.restore();
    ctx.fillStyle = '#0B0B0B'; ctx.fillRect(0, hh - 5, W, 10); ctx.fillStyle = GOLD; ctx.fillRect(0, hh - 2, W * e, 4);
    const lab = sc.labels || [];
    ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    [[lab[0], hh - 40, c[0], 0], [lab[1], hh + 110, c[1], 1]].forEach(([s, y, col, i]) => { if (!s) return; const a = clamp((t - sc.t - .25 - i * .12) / .35); if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; const fs = fitFont(ctx, s.toUpperCase(), 700, 84, COND, W * .58); /* VS rozetiyle çakışmasın */ ctx.fillStyle = col; ctx.fillRect(W * .07, y - fs * .82, 14, fs * .9); ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = 20; ctx.fillStyle = '#fff'; ctx.fillText(s.toUpperCase(), W * .07 + 34, y); ctx.restore(); });
    const vs = sc.vs === '' ? 0 : clamp((t - sc.t - .35) / .4); if (vs > 0) { ctx.save(); ctx.translate(W * .78, hh); ctx.scale(backOut(vs), backOut(vs)); ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(0, 0, 78, 0, TAU); ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.stroke(); ctx.fillStyle = GOLD; ctx.font = `700 70px ${COND}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(sc.vs || 'VS', 0, 4); ctx.restore(); }
    scrims(ctx, .25, .55);
  } else { // type: görsel varsa üst %62'de net ve hareketli görsel, yazı görselin alt kenarında; görsel yoksa hareketli grafik zemin
    bgGradient(ctx, sc, t);
    if (S.img && gradedImg(S.img, sc)) {
      const hh = H * .62; ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, hh); ctx.clip(); depthDraw(ctx, S.img, sc, S.f || [.5, .4], K, u, W, hh, .45); ctx.restore();
      const c = sc.bg || LK.bg || ['#070707', '#1A1A1A'], g = ctx.createLinearGradient(0, hh * .55, 0, hh + 2); g.addColorStop(0, hexA(c[0], 0)); g.addColorStop(1, c[0]); ctx.fillStyle = g; ctx.fillRect(0, hh * .55, W, hh * .45 + 2);
      scrims(ctx, .4, 0);
    } else drawGfxBackdrop(ctx, t, sc);
  }
  ctx.restore();
  if (sc.climax) climaxFx(ctx, t, sc); else if (sc.key) keyFx(ctx, t, sc);
  // öğeler
  for (const o of OBJECTS) if (o.space === 'shot' && o.sc === sc.i && t >= o.t0 - .02 && t <= (o.t1 || 1e9) + .3) SDRAW[o.type](ctx, o, t, sc);
  drawParticles(ctx, t, sc);
  return { x: 0, y: 0, z: 1 };
}

function drawGfxBackdrop(ctx, t, sc) { // yalnızca yazı sahneleri: boş ekran yerine yavaş hareket eden yayın grafiği zemini
  const W = FORMAT.w, H = FORMAT.h, c = sc.colors || [ACC(), '#ffffff']; ctx.save(); ctx.globalAlpha = .12; ctx.strokeStyle = c[0]; ctx.lineWidth = 3;
  for (let i = -6; i < 14; i++) { const x = ((i * 140 + t * 40) % (W + 600)) - 300; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + H * .35, H); ctx.stroke(); }
  ctx.globalAlpha = .08; ctx.fillStyle = c[0]; ctx.beginPath(); ctx.arc(W * .5, H * .44, W * (.42 + .02 * Math.sin(t * 1.3)), 0, TAU); ctx.fill(); ctx.restore();
}
function climaxFx(ctx, t, sc) { // hikâyenin zirvesi: sinema bantları, renk patlaması, ışık huzmeleri, şok dalgası
  const W = FORMAT.w, H = FORMAT.h, cl = LK.climax || {}, pk = sc.pk != null ? sc.pk : sc.t, ip = t - pk, a = easeOut(clamp((t - sc.t) / .45));
  if (ip < 0) { ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${.75 * a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }   // zirveden önce soluk renk
  else if (ip < .5) { ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${.75 * (1 - ip / .5)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  if (cl.rays !== false && ip > -.2) { const e = clamp((ip + .2) / .6), cx = W / 2, cy = H * .36; ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.translate(cx, cy); ctx.rotate(t * .12);
    for (let i = 0; i < 16; i++) { ctx.rotate(TAU / 16); const g = ctx.createLinearGradient(0, 0, 0, -H * .7); g.addColorStop(0, `rgba(255,214,140,${.16 * e})`); g.addColorStop(1, 'rgba(255,214,140,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-10, 0); ctx.lineTo(-70, -H * .7); ctx.lineTo(70, -H * .7); ctx.lineTo(10, 0); ctx.fill(); } ctx.restore(); }
  if (ip > 0 && ip < .9) { const e = easeOut(ip / .9); ctx.save(); ctx.strokeStyle = `rgba(242,212,150,${.85 * (1 - e)})`; ctx.lineWidth = 18 * (1 - e) + 2; ctx.beginPath(); ctx.arc(W / 2, H * .4, W * (.08 + .9 * e), 0, TAU); ctx.stroke(); ctx.restore(); }
  if (cl.letterbox !== false) { const bh = H * .055 * a; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, bh); ctx.fillRect(0, H - bh, W, bh); }
}
// ---------------- atmosfer: ışık sızıntısı, parçacıklar, flaş ----------------
function drawLightLayer(ctx, t, sc, k = 1) {
  const W = FORMAT.w, H = FORMAT.h, a = (LK.overlays && LK.overlays.leaks) || 0; if (a <= 0) return;
  ctx.save(); ctx.globalCompositeOperation = 'screen';
  for (let i = 0; i < 2; i++) { const x = W * (.15 + .7 * ((Math.sin(t * .23 * k + i * 2.1) + 1) / 2)), y = H * (.1 + .25 * i), r = W * (.55 + .2 * i), g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(255,${170 + 40 * i},110,${a * (.9 - .3 * i)})`); g.addColorStop(1, 'rgba(255,150,80,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  ctx.restore();
}
const PART = (() => { const R = rng(4242); return Array.from({ length: 90 }, () => ({ x: R(), y: R(), s: R(), p: R() * TAU, c: R(), v: R() })); })();
function drawParticles(ctx, t, sc) {
  const W = FORMAT.w, H = FORMAT.h, ov = LK.overlays || {}, kind = sc.fx || ov.particles || 'none', lt = t - (sc.pk != null ? sc.pk : sc.t);
  drawLightLayer(ctx, t, sc);
  if (kind === 'dust') { ctx.save(); ctx.globalCompositeOperation = 'screen'; for (const d of PART.slice(0, 40)) { const x = ((d.x + t * .004 * (d.v - .5)) % 1 + 1) % 1 * W, y = ((d.y - t * .006 * (.4 + d.v)) % 1 + 1) % 1 * H, r = 2 + d.s * 4, a = .12 + .18 * (Math.sin(t * 1.2 + d.p) + 1) / 2; ctx.fillStyle = `rgba(255,236,200,${a})`; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); } ctx.restore(); }
  const LIFE = sc.climax ? 4.6 : 3.2;
  for (let pass = 0; pass < (sc.climax ? 2 : 1); pass++) if ((kind === 'confetti' || kind === 'sparks') && sc.peak && lt - pass * .5 > .15 && lt - pass * .5 < LIFE) { // yalnızca zirve sahnelerinde
    ctx.save(); const cols = kind === 'confetti' ? [GOLD, '#FFFFFF', (sc.colors && sc.colors[0]) || '#C8102E'] : ['#FFE7A8', '#FFFFFF', GOLD];
    for (const d of PART) { const tt = lt - pass * .5 - .15 - d.v * .4; if (tt < 0) continue; const dx = pass ? 1 - d.x : d.x, x = W * (.5 + (dx - .5) * 1.4 * Math.min(1, tt * 1.8)), y = H * .38 - H * .25 * Math.sin(Math.min(1, tt * 1.6) * Math.PI / 2) * (d.s + .3) + H * .32 * tt * tt * (.6 + d.v) * (sc.climax ? .7 : 1), a = clamp(1 - tt / (LIFE - .2));
      ctx.globalAlpha = a; ctx.fillStyle = cols[(d.c * cols.length) | 0]; ctx.save(); ctx.translate(x, y); ctx.rotate(d.p + tt * 6 * (d.v - .5)); if (kind === 'confetti') ctx.fillRect(-7, -3, 14, 6); else { ctx.beginPath(); ctx.arc(0, 0, 2.5 + d.s * 3, 0, TAU); ctx.fill(); } ctx.restore(); }
    ctx.restore();
  }
  if (sc.peak && (ov.flash || sc.climax) && lt >= 0 && lt < .35) { ctx.save(); ctx.fillStyle = `rgba(255,248,230,${.55 * (1 - lt / .35) ** 2})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
}

// ---------------- dinamik tipografi ----------------
function slotY(o, def = 'mid') { return FORMAT.h * (o.y != null ? o.y : SLOT[o.slot || def]); }
function lifeA(o, t, inD = .22, outD = .25) { return clamp((t - o.t0) / inD) * (o.t1 != null ? 1 - clamp((t - (o.t1 - outD)) / outD) : 1); }
function drawRichLine(ctx, s, x, y, base, acc) { // *vurgulu* kelimeler vurgu renginde
  const parts = s.split(/(\*[^*]+\*)/).filter(Boolean), clean = parts.map(p => p.replace(/\*/g, '')), tw = ctx.measureText(clean.join('')).width; let cx = x - tw / 2;
  ctx.textAlign = 'left'; parts.forEach((p, i) => { ctx.fillStyle = p[0] === '*' ? acc : base; ctx.fillText(clean[i], cx, y); cx += ctx.measureText(clean[i]).width; }); ctx.textAlign = 'center';
}
function kText(ctx, o, t, sc) {
  const a = lifeA(o, t); if (a <= 0) return; const W = FORMAT.w, lines = o.text.split('\n'), st = o.style || 'slam', size = o.size || 150, lh = size * 1.02, y0 = slotY(o) - (lines.length - 1) * lh / 2, acc = o.accent || ACC();
  ctx.save(); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.letterSpacing = (size * .01) + 'px';
  let fs = size; for (const s of lines) fs = Math.min(fs, fitFont(ctx, s.replace(/\*/g, ''), 700, size, COND, W * .84, .45));
  ctx.font = `700 ${fs}px ${COND}`; if (fs < size * .62) WARN.add('başlık sığmadı, küçültüldü: ' + o.text.replace(/\n/g, ' '));
  lines.forEach((s, i) => {
    const d = o.t0 + i * (st === 'rise' ? .09 : st === 'slam' ? .07 : 0), u = clamp((t - d) / (st === 'stamp' ? .3 : .28)); if (u <= 0) return; const y = y0 + i * lh * (fs / size);
    ctx.save(); ctx.globalAlpha = a * (st === 'type' ? 1 : clamp(u * 2.2)); let k = 1, dy = 0, r = 0;
    if (st === 'slam') k = lerp(1.45, 1, easeOut(u)); else if (st === 'stamp') { k = lerp(1.9, 1, backOut(u)); r = -.06 * (1 - u) + (o.rot || -.03); } else if (st === 'rise') dy = (1 - easeOut(u)) * fs * .5; else if (st === 'fade') k = lerp(1.04, 1, u);
    ctx.translate(W / 2, y + dy); ctx.rotate(r); ctx.scale(k, k);
    let txt = s; if (st === 'type') { const n = Math.floor(clamp((t - o.t0) / Math.min(.9, .045 * s.length)) * s.length); txt = s.slice(0, n); }
    if (sc.layout !== 'type' || o.box) { ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = fs * .35; }
    if (sc.climax) { ctx.shadowColor = 'rgba(255,200,110,.85)'; ctx.shadowBlur = fs * .45; }
    ctx.lineWidth = fs * .07; ctx.strokeStyle = 'rgba(0,0,0,.55)'; ctx.strokeText(txt.replace(/\*/g, ''), 0, 0);
    drawRichLine(ctx, txt, 0, 0, o.color || '#F7F4EC', acc);
    if (st === 'stamp') { ctx.shadowColor = 'transparent'; const tw = ctx.measureText(txt.replace(/\*/g, '')).width; ctx.strokeStyle = o.color || acc; ctx.lineWidth = fs * .06; ctx.strokeRect(-tw / 2 - fs * .25, -fs * .62, tw + fs * .5, fs * 1.2); }
    ctx.restore();
  });
  { let mw = 0; for (const s of lines) mw = Math.max(mw, ctx.measureText(s.replace(/\*/g, '')).width); occ(W / 2 - mw / 2 - 20, y0 - fs * .62, W / 2 + mw / 2 + 20, y0 + (lines.length - 1) * lh * (fs / size) + fs * .62 + (o.sub ? size * .4 + (String(o.sub).split('\n').length - 1) * (o.subSize || size * .26) * 1.45 : 0)); }
  if (o.sub) { const u = clamp((t - o.t0 - .25) / .3); if (u > 0) { const subs = String(o.sub).split('\n'), sz0 = o.subSize || Math.round(size * .26); subs.forEach((sl, si) => { ctx.globalAlpha = a * u; ctx.font = `600 ${sz0}px ${MONO}`; ctx.letterSpacing = (o.subSize ? sz0 * .14 : size * .05) + 'px'; { const sw = ctx.measureText(sl).width, mx = W * .84; if (sw > mx) { const s2 = Math.max(26, Math.round(sz0 * mx / sw)); if (s2 < 30) WARN.add('başlık alt satırı mobil için uzun: ' + sl); ctx.font = `600 ${s2}px ${MONO}`; ctx.letterSpacing = (s2 * .12) + 'px'; } } ctx.fillStyle = si && o.subColor2 ? o.subColor2 : acc; ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = 16; ctx.fillText(sl, W / 2, y0 + lines.length * lh * (fs / size) - lh * .2 + si * sz0 * 1.45); }); } }
  ctx.restore();
}
function nText(ctx, o, t, sc) { // sayaç
  const a = lifeA(o, t); if (a <= 0) return; const W = FORMAT.w, roll = o.roll !== false, u = roll ? clamp((t - o.t0) / (o.dur || 1.2)) : 1, v = roll ? lerp(o.frm, o.to, easeOut(u)) : o.to, size = o.size || 260, y = slotY(o);
  const s = (o.prefix || '') + v.toFixed(o.dec || 0).replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (o.suffix || ''), pop = roll ? (u >= 1 ? 1 + .08 * (1 - clamp((t - o.t0 - (o.dur || 1.2)) / .25)) : 1) : lerp(1.3, 1, backOut(clamp((t - o.t0) / .35)));
  occ(W * .07, y - size * .62, W * .93, y + size * (o.sub ? .9 : .62));
  ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; const fs = fitFont(ctx, s, 700, size, COND, W * .86); ctx.translate(W / 2, y); ctx.scale(pop, pop);
  ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = fs * .3; ctx.fillStyle = o.color || '#F7F4EC'; ctx.fillText(s, 0, 0);
  if (o.sub) { ctx.font = `600 ${Math.round(fs * .17)}px ${MONO}`; ctx.letterSpacing = (fs * .03) + 'px'; ctx.fillStyle = ACC(); ctx.fillText(o.sub, 0, fs * .66); }
  ctx.restore();
}
function lowerThird(ctx, o, t, sc) { // isim bandı
  const a = lifeA(o, t); if (a <= 0) return; const W = FORMAT.w, H = FORMAT.h, y = H * (o.y != null ? o.y : .655), x = W * .07, u = easeOut(clamp((t - o.t0) / .45)), col = o.color || ACC();
  ctx.save(); ctx.globalAlpha = a; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  const fs = fitFont(ctx, o.name.toUpperCase(), 700, o.size || 66, COND, W * .74), w1 = ctx.measureText(o.name.toUpperCase()).width; occ(x, y - fs * 1.05, x + w1 + fs, y + fs * (o.sub ? 1.4 : .3));
  ctx.fillStyle = 'rgba(8,8,8,.78)'; ctx.fillRect(x, y - fs * 1.02, (w1 + fs * .9) * u, fs * 1.28); ctx.fillStyle = col; ctx.fillRect(x, y - fs * 1.02, 10, fs * 1.28 * u);
  ctx.save(); ctx.beginPath(); ctx.rect(x, y - fs * 1.1, (w1 + fs * .9) * u, fs * 1.5); ctx.clip(); ctx.fillStyle = '#FFFFFF'; ctx.fillText(o.name.toUpperCase(), x + fs * .45, y); ctx.restore();
  if (o.sub) { const v = clamp((t - o.t0 - .25) / .3); ctx.globalAlpha = a * v; const ss = fitFont(ctx, o.sub, 600, Math.max(36, Math.round(fs * .55)), MONO, W * .8); ctx.letterSpacing = (ss * .08) + 'px'; const w2 = ctx.measureText(o.sub).width; ctx.fillStyle = col; ctx.fillRect(x, y + fs * .3, w2 + ss * .9, ss * 1.5); ctx.fillStyle = '#0B0B0B'; ctx.fillText(o.sub, x + ss * .45, y + fs * .3 + ss * 1.08); }
  ctx.restore();
}

// ---------------- yayın tarzı futbol grafikleri ----------------
function panelIn(ctx, o, t, w, h, y) { const a = lifeA(o, t, .3), e = easeOut(clamp((t - o.t0) / .4)); ctx.save(); ctx.globalAlpha = a; ctx.translate(FORMAT.w / 2, y - (1 - e) * 40); return a; }
function gScore(ctx, o, t) {
  const W = FORMAT.w, w = W * .86, h = 210, y = slotY(o, 'score'); if (panelIn(ctx, o, t, w, h, y) <= 0) return ctx.restore();
  const c = o.colors || ['#C8102E', '#0B0B0B'], sc = String(o.score || '0-0').split(/\s*[-:–]\s*/).map(Number), pv = o.prev ? String(o.prev).split(/\s*[-:–]\s*/).map(Number) : sc, ct = o.t0 + .45;
  ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = 40; ctx.fillStyle = '#0E0E0F'; rrect(ctx, -w / 2, -h / 2, w, h * .7, 16); ctx.fill(); ctx.shadowColor = 'transparent';
  const bw = w * .3; [[c[0], -w / 2, o.home || 'HOME'], [c[1], w / 2 - bw, o.away || 'AWAY']].forEach(([col, x, name], i) => { ctx.save(); rrect(ctx, x, -h / 2, bw, h * .7, 16); ctx.clip(); const g = ctx.createLinearGradient(x, 0, x + bw, 0); g.addColorStop(i ? 1 : 0, col); g.addColorStop(i ? 0 : 1, hexA(col, .65)); ctx.fillStyle = g; ctx.fillRect(x, -h / 2, bw, h * .7); ctx.restore(); ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; fitFont(ctx, name, 700, 64, COND, bw * .86); ctx.fillText(name, x + bw / 2, -h / 2 + h * .35); });
  ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + bw, -h / 2, w - 2 * bw, h * .7); ctx.clip(); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `700 118px ${COND}`;
  [0, 1].forEach(i => { const x = (i ? 1 : -1) * w * .1, ch = sc[i] !== pv[i], uu = ch ? easeInOut(clamp((t - ct) / .35)) : 1, yy = -h / 2 + h * .36;
    if (ch && uu < 1) { ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.globalAlpha = 1 - uu; ctx.fillText(String(pv[i]), x, yy - uu * 90); }
    ctx.globalAlpha = 1; ctx.fillStyle = ch && t < ct + 1.4 ? GOLD : '#FFFFFF'; ctx.fillText(String(sc[i]), x, yy + (1 - uu) * 90); });
  ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.fillRect(-3, -h / 2 + h * .26, 6, h * .2); ctx.restore();
  if (o.minute || o.label) { ctx.font = `600 34px ${MONO}`; ctx.letterSpacing = '4px'; const s = [o.minute, o.label].filter(Boolean).join('  ·  '), tw = ctx.measureText(s).width; ctx.fillStyle = GOLD; rrect(ctx, -tw / 2 - 26, h * .23, tw + 52, 54, 27); ctx.fill(); ctx.fillStyle = '#0B0B0B'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, 0, h * .23 + 28); }
  const changed = sc.some((v, i) => v !== pv[i]); if (changed && o.event) { const e = clamp((t - ct - .2) / .3), f = 1 - clamp((t - ct - 1.6) / .4); if (e > 0 && f > 0) { ctx.globalAlpha *= f; ctx.translate(0, -h / 2 - 50); ctx.scale(backOut(e), backOut(e)); ctx.font = `700 64px ${COND}`; ctx.letterSpacing = '6px'; const tw = ctx.measureText(o.event).width; ctx.fillStyle = GOLD; rrect(ctx, -tw / 2 - 28, -40, tw + 56, 80, 10); ctx.fill(); ctx.fillStyle = '#0B0B0B'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(o.event, 0, 4); } }
  ctx.restore();
}
function gClock(ctx, o, t) {
  const y = slotY(o, 'mid'); if (panelIn(ctx, o, t, 0, 0, y) <= 0) return ctx.restore();
  const u = clamp((t - o.t0) / (o.dur || 1.6)), m = lerp(o.frm != null ? o.frm : (o.from || 0), o.to != null ? o.to : 90, easeOut(u)), mm = Math.floor(m), ss = Math.floor((m - mm) * 60), R = 210;
  ctx.strokeStyle = 'rgba(255,255,255,.12)'; ctx.lineWidth = 16; ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.stroke();
  ctx.strokeStyle = ACC(); ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(0, 0, R, -Math.PI / 2, -Math.PI / 2 + TAU * clamp(m / (o.max || 90)), false); ctx.stroke();
  ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `700 150px ${COND}`; ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 30; ctx.fillText(o.seconds === false ? `${mm}'` : `${String(mm).padStart(2, '0')}:${String(ss).padStart(2, '0')}`, 0, 8);
  if (o.label) { ctx.font = `600 38px ${MONO}`; ctx.letterSpacing = '5px'; ctx.fillStyle = ACC(); ctx.fillText(o.label, 0, R + 80); }
  ctx.restore();
}
function gVersus(ctx, o, t) {
  const W = FORMAT.w, H = FORMAT.h, y = slotY(o, 'mid'), a = lifeA(o, t, .3); if (a <= 0) return; const c = o.colors || ['#C8102E', '#1D428A'], n = o.names || ['A', 'B'], sub = o.subs || [], im = o.imgs || [];
  ctx.save(); ctx.globalAlpha = a; const cw = W * .43, chh = H * .3;
  [0, 1].forEach(i => { const e = easeOut(clamp((t - o.t0 - i * .1) / .45)), x = (i ? W * .53 : W * .04) + (i ? 1 : -1) * (1 - e) * W * .5, top = y - chh / 2;
    ctx.save(); rrect(ctx, x, top, cw, chh, 18); ctx.clip(); ctx.fillStyle = c[i]; ctx.fillRect(x, top, cw, chh); const src = im[i] ? gradedImg(im[i], { grade: {} }) : null;
    if (src) { cover(ctx, src, x, top, cw, chh * .78, (o.focus && o.focus[i]) || [.5, .35], 1.04); const g = ctx.createLinearGradient(0, top + chh * .45, 0, top + chh); g.addColorStop(0, hexA(c[i], 0)); g.addColorStop(1, c[i]); ctx.fillStyle = g; ctx.fillRect(x, top, cw, chh); }
    ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 16; fitFont(ctx, n[i].toUpperCase(), 700, 70, COND, cw * .9); ctx.fillText(n[i].toUpperCase(), x + cw / 2, top + chh - (sub[i] ? 62 : 30));
    if (sub[i]) { ctx.font = `600 30px ${MONO}`; ctx.fillText(sub[i], x + cw / 2, top + chh - 22); } ctx.restore(); });
  const v = clamp((t - o.t0 - .3) / .35); if (v > 0) { ctx.translate(W / 2, y); ctx.scale(backOut(v), backOut(v)); ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(0, 0, 74, 0, TAU); ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.stroke(); ctx.fillStyle = GOLD; ctx.font = `700 64px ${COND}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('VS', 0, 4); }
  ctx.restore();
}
function gStats(ctx, o, t) {
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const rows = o.rows || [], c = o.colors || [ACC(), '#9AA4AE'], w = W * .82, rh = 112;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, y - (rows.length - 1) * rh / 2); ctx.textBaseline = 'middle';
  if (o.names) { ctx.font = `700 46px ${COND}`; ctx.textAlign = 'left'; ctx.fillStyle = c[0]; ctx.fillText(o.names[0].toUpperCase(), -w / 2, -rh * .85); ctx.textAlign = 'right'; ctx.fillStyle = c[1]; ctx.fillText(o.names[1].toUpperCase(), w / 2, -rh * .85); }
  rows.forEach(([lab, va, vb], i) => { const e = easeOut(clamp((t - o.t0 - .15 - i * .14) / .6)), m = Math.max(+va, +vb, 1e-9), yy = i * rh;
    ctx.fillStyle = 'rgba(255,255,255,.1)'; ctx.fillRect(-w / 2, yy + 14, w, 18);
    ctx.fillStyle = c[0]; ctx.fillRect(-4 - (w / 2 - 4) * (+va / m) * e, yy + 14, (w / 2 - 4) * (+va / m) * e, 18);
    ctx.fillStyle = c[1]; ctx.fillRect(4, yy + 14, (w / 2 - 4) * (+vb / m) * e, 18);
    ctx.font = `600 32px ${MONO}`; ctx.letterSpacing = '3px'; ctx.textAlign = 'center'; ctx.fillStyle = 'rgba(255,255,255,.8)'; ctx.fillText(String(lab).toUpperCase(), 0, yy - 22);
    ctx.font = `700 58px ${COND}`; ctx.letterSpacing = '0px'; ctx.textAlign = 'left'; ctx.fillStyle = '#fff'; ctx.fillText(String(va), -w / 2, yy - 22); ctx.textAlign = 'right'; ctx.fillText(String(vb), w / 2, yy - 22); });
  ctx.restore();
}
function gCareer(ctx, o, t) { // kariyer yolu / zaman çizelgesi: [[yıl, etiket], ...], o.focus = vurgulanan düğüm
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const N = o.nodes || [], w = W * .8, step = N.length > 1 ? w / (N.length - 1) : 0, e = easeInOut(clamp((t - o.t0) / (o.dur || (.35 * N.length + .4))));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2 - w / 2, y); ctx.strokeStyle = 'rgba(255,255,255,.18)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(w, 0); ctx.stroke();
  ctx.strokeStyle = ACC(); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(w * e, 0); ctx.stroke();
  N.forEach(([yr, lab], i) => { const x = i * step, on = e * (N.length - 1) >= i - 1e-3; if (!on) return; const p = clamp((t - o.t0 - i * .3) / .3), f = o.focus === i;
    ctx.fillStyle = f ? ACC() : '#fff'; ctx.beginPath(); ctx.arc(x, 0, (f ? 22 : 14) * backOut(p), 0, TAU); ctx.fill();
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.globalAlpha = a * p; ctx.font = `700 ${f ? 64 : 50}px ${COND}`; ctx.fillStyle = f ? ACC() : '#fff'; ctx.fillText(String(yr), x, i % 2 ? 70 : -70);
    ctx.font = `600 ${f ? 32 : 27}px ${MONO}`; ctx.fillStyle = 'rgba(255,255,255,.85)'; fitFont(ctx, String(lab).toUpperCase(), 600, f ? 32 : 27, MONO, Math.max(160, step * .95)); ctx.fillText(String(lab).toUpperCase(), x, i % 2 ? 122 : -122); ctx.globalAlpha = a; });
  ctx.restore();
}
function gTrophy(ctx, o, t) { // o.lost = kaybedilen kupa (gri, çatlar, ışık yok); kazanılan kupada ışık + konfeti
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const u = clamp((t - o.t0) / .7), e = backOut(u), s = 1.25;
  if (o.lost) { ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, y + (1 - easeOut(u)) * -40); ctx.scale(s * 1.2, s * 1.2); ICON(ctx, 'cup_broken', 300, GOLD, clamp((t - o.t0 - .45) / 1.2)); ctx.restore();
    ctx.save(); ctx.globalAlpha = a * clamp((t - o.t0 - .35) / .35); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.85)'; ctx.shadowBlur = 24;
    if (o.title) { ctx.fillStyle = '#fff'; fitFont(ctx, o.title.toUpperCase(), 700, 96, COND, W * .86); ctx.fillText(o.title.toUpperCase(), W / 2, y - 330); }
    if (o.sub) { ctx.fillStyle = '#D8553F'; ctx.font = `600 36px ${MONO}`; ctx.letterSpacing = '5px'; ctx.fillText(o.sub, W / 2, y + 290); } ctx.restore(); return; }
  if (u > .5) { const R = rng(515), f = t - o.t0 - .35; ctx.save(); ctx.globalAlpha = a * clamp(1 - (f - 2.2) / .8); for (let i = 0; i < 70; i++) { const vx = (R() - .5) * 900, vy = -500 - R() * 700, x = W / 2 + vx * f * .6, yy = y - 60 + vy * f * .6 + 520 * f * f, sz = 8 + R() * 10; ctx.save(); ctx.translate(x, yy); ctx.rotate(f * (R() * 8 - 4)); ctx.fillStyle = [GOLD, '#FFF1C1', '#ffffff', ACC()][i % 4]; ctx.fillRect(-sz / 2, -sz / 4, sz, sz / 2); ctx.restore(); } ctx.restore(); }
  ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, y);
  ctx.save(); ctx.rotate(t * .25); ctx.globalCompositeOperation = 'screen'; for (let i = 0; i < 14; i++) { ctx.rotate(TAU / 14); const g = ctx.createLinearGradient(0, 0, 0, -520); g.addColorStop(0, 'rgba(255,215,140,.22)'); g.addColorStop(1, 'rgba(255,215,140,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-14, 0); ctx.lineTo(-60, -520); ctx.lineTo(60, -520); ctx.lineTo(14, 0); ctx.fill(); } ctx.restore();
  ctx.scale(e * s, e * s); const g = ctx.createLinearGradient(-110, -150, 110, 160); g.addColorStop(0, '#FFF1C1'); g.addColorStop(.35, '#E0B65A'); g.addColorStop(.7, '#9C7428'); g.addColorStop(1, '#F3D58A'); ctx.fillStyle = g; ctx.strokeStyle = g;
  ctx.beginPath(); ctx.moveTo(-95, -150); ctx.lineTo(95, -150); ctx.bezierCurveTo(95, -20, 55, 40, 0, 48); ctx.bezierCurveTo(-55, 40, -95, -20, -95, -150); ctx.fill();
  ctx.lineWidth = 16; ctx.beginPath(); ctx.arc(-110, -95, 42, Math.PI * .55, Math.PI * 1.45); ctx.stroke(); ctx.beginPath(); ctx.arc(110, -95, 42, -Math.PI * .45, Math.PI * .45); ctx.stroke();
  ctx.fillRect(-14, 46, 28, 70); ctx.fillRect(-70, 112, 140, 26); ctx.fillRect(-85, 136, 170, 26);
  const sx = lerp(-200, 200, clamp((t - o.t0 - .6) / .8)); ctx.save(); ctx.globalCompositeOperation = 'lighter'; const sg = ctx.createLinearGradient(sx - 50, 0, sx + 50, 0); sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(.5, 'rgba(255,255,255,.55)'); sg.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = sg; ctx.beginPath(); ctx.moveTo(-95, -150); ctx.lineTo(95, -150); ctx.bezierCurveTo(95, -20, 55, 40, 0, 48); ctx.bezierCurveTo(-55, 40, -95, -20, -95, -150); ctx.fill(); ctx.restore();
  ctx.restore();
  ctx.save(); ctx.globalAlpha = a * clamp((t - o.t0 - .35) / .35); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.85)'; ctx.shadowBlur = 24;
  if (o.title) { ctx.fillStyle = '#fff'; fitFont(ctx, o.title.toUpperCase(), 700, 96, COND, W * .86); ctx.fillText(o.title.toUpperCase(), W / 2, y - 330); }
  if (o.sub) { ctx.fillStyle = GOLD; ctx.font = `600 36px ${MONO}`; ctx.letterSpacing = '5px'; ctx.fillText(o.sub, W / 2, y + 290); }
  ctx.restore();
}
function gPlayer(ctx, o, t) {
  const W = FORMAT.w, H = FORMAT.h, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const e = easeOut(clamp((t - o.t0) / .5)), w = W * .88, h = H * .25, x = W / 2 - w / 2 + (1 - e) * W * .4, top = y - h / 2, col = o.color || ACC();
  ctx.save(); ctx.globalAlpha = a; ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = 50; ctx.fillStyle = 'rgba(10,10,10,.88)'; rrect(ctx, x, top, w, h, 20); ctx.fill(); ctx.shadowColor = 'transparent';
  const pw = h * .82; const src = o.img ? gradedImg(o.img, {}) : null; ctx.save(); rrect(ctx, x + h * .09, top + h * .09, pw, pw, 14); ctx.clip(); if (src) cover(ctx, src, x + h * .09, top + h * .09, pw, pw, o.focus || [.5, .33], 1.05); else { ctx.fillStyle = hexA(col, .3); ctx.fillRect(x, top, w, h); } ctx.restore();
  ctx.fillStyle = col; ctx.fillRect(x, top, 10, h);
  const tx = x + h * .09 + pw + 36, tw = w - (tx - x) - 30; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = '#fff'; fitFont(ctx, (o.name || '').toUpperCase(), 700, 74, COND, tw); ctx.fillText((o.name || '').toUpperCase(), tx, top + h * .3);
  if (o.sub) { ctx.font = `600 30px ${MONO}`; ctx.fillStyle = col; ctx.fillText(o.sub, tx, top + h * .43); }
  (o.lines || []).slice(0, 3).forEach(([k, v], i) => { const p = clamp((t - o.t0 - .3 - i * .12) / .3); ctx.globalAlpha = a * p; const yy = top + h * (.62 + i * .14); ctx.font = `600 27px ${MONO}`; ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.fillText(String(k).toUpperCase(), tx, yy); ctx.font = `700 46px ${COND}`; ctx.fillStyle = '#fff'; ctx.textAlign = 'right'; ctx.fillText(String(v), x + w - 30, yy + 4); ctx.textAlign = 'left'; });
  ctx.restore();
}
function gTactic(ctx, o, t) { // dikey saha; doğrulanmamış pozisyonlar "SCHEMATIC" etiketi alır
  const W = FORMAT.w, H = FORMAT.h, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const w = W * .8, h = H * .4, x0 = W / 2 - w / 2, y0 = y - h / 2, c = o.colors || ['#C8102E', '#F5F5F5'];
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = '#0F3A22'; rrect(ctx, x0 - 20, y0 - 20, w + 40, h + 40, 16); ctx.fill(); for (let i = 0; i < 8; i++) { ctx.fillStyle = i % 2 ? 'rgba(255,255,255,.035)' : 'rgba(0,0,0,.05)'; ctx.fillRect(x0, y0 + i * h / 8, w, h / 8); }
  ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 3; ctx.strokeRect(x0, y0, w, h); ctx.beginPath(); ctx.moveTo(x0, y0 + h / 2); ctx.lineTo(x0 + w, y0 + h / 2); ctx.stroke(); ctx.beginPath(); ctx.arc(x0 + w / 2, y0 + h / 2, w * .13, 0, TAU); ctx.stroke();
  ctx.strokeRect(x0 + w * .22, y0, w * .56, h * .15); ctx.strokeRect(x0 + w * .22, y0 + h * .85, w * .56, h * .15); ctx.strokeRect(x0 + w * .38, y0, w * .24, h * .055); ctx.strokeRect(x0 + w * .38, y0 + h * .945, w * .24, h * .055);
  const P = (px, py) => [x0 + px * w, y0 + py * h];
  (o.arrows || []).forEach((ar, i) => { const u = easeInOut(clamp((t - o.t0 - .3 - i * .45) / .5)); if (u <= 0) return; const [ax, ay] = P(ar[0], ar[1]), [bx, by] = P(ar[2], ar[3]), X = lerp(ax, bx, u), Y = lerp(ay, by, u), r = Math.atan2(by - ay, bx - ax);
    ctx.strokeStyle = ar[4] || GOLD; ctx.lineWidth = 7; ctx.setLineDash([18, 12]); ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(X, Y); ctx.stroke(); ctx.setLineDash([]); ctx.fillStyle = ar[4] || GOLD; ctx.beginPath(); ctx.moveTo(X + Math.cos(r) * 22, Y + Math.sin(r) * 22); ctx.lineTo(X + Math.cos(r + 2.5) * 22, Y + Math.sin(r + 2.5) * 22); ctx.lineTo(X + Math.cos(r - 2.5) * 22, Y + Math.sin(r - 2.5) * 22); ctx.fill(); });
  (o.players || []).forEach((p, i) => { const pu = backOut(clamp((t - o.t0 - i * .04) / .3)); if (pu <= 0) return; const [px, py] = P(p[0], p[1]), col = c[p[2] || 0]; ctx.save(); ctx.translate(px, py); ctx.scale(pu, pu); ctx.fillStyle = col; ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 10; ctx.beginPath(); ctx.arc(0, 0, 26, 0, TAU); ctx.fill(); ctx.shadowColor = 'transparent'; ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.stroke();
    if (p[3] != null) { ctx.fillStyle = col === '#F5F5F5' || col === '#FFFFFF' ? '#111' : '#fff'; ctx.font = `700 26px ${COND}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(String(p[3]), 0, 1); } ctx.restore(); });
  if (o.ball && o.ball.length > 1) { const B = o.ball.map(q => P(q[0], q[1])), n = B.length - 1, u = clamp((t - o.t0 - (o.ballAt || .6)) / (o.ballDur || 1.4)) * n, k = Math.min(n - 1, Math.floor(u)), f = u - k, bx = lerp(B[k][0], B[k + 1][0], f), by = lerp(B[k][1], B[k + 1][1], f);
    ctx.strokeStyle = 'rgba(255,255,255,.75)'; ctx.lineWidth = 4; ctx.setLineDash([6, 10]); ctx.beginPath(); ctx.moveTo(...B[0]); for (let i = 1; i <= k; i++) ctx.lineTo(...B[i]); ctx.lineTo(bx, by); ctx.stroke(); ctx.setLineDash([]); ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(bx, by, 13, 0, TAU); ctx.fill(); }
  if (!o.verified) { ctx.font = `600 26px ${MONO}`; ctx.letterSpacing = '4px'; ctx.textAlign = 'right'; ctx.textBaseline = 'top'; ctx.fillStyle = 'rgba(255,255,255,.75)'; ctx.fillText('SCHEMATIC', x0 + w, y0 + h + 30); }
  if (o.title) { ctx.font = `700 60px ${COND}`; ctx.letterSpacing = '0px'; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = '#fff'; ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 16; ctx.fillText(o.title.toUpperCase(), W / 2, y0 - 50); }
  ctx.restore();
}
function gTransfer(ctx, o, t) {
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const c = o.colors || [ACC(), '#ffffff'], ax = W * .2, bx = W * .8, u = easeInOut(clamp((t - o.t0 - .3) / 1.1));
  ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = 'rgba(255,255,255,.2)'; ctx.lineWidth = 5; ctx.setLineDash([12, 12]); ctx.beginPath(); ctx.moveTo(ax, y); ctx.quadraticCurveTo(W / 2, y - 260, bx, y); ctx.stroke(); ctx.setLineDash([]);
  ctx.strokeStyle = ACC(); ctx.lineWidth = 7; ctx.beginPath(); for (let k = 0; k <= 40; k++) { const s = u * k / 40, X = (1 - s) * (1 - s) * ax + 2 * (1 - s) * s * W / 2 + s * s * bx, Y = (1 - s) * (1 - s) * y + 2 * (1 - s) * s * (y - 260) + s * s * y; k ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); } ctx.stroke();
  [[ax, o.frm || o.from, c[0]], [bx, o.to, c[1]]].forEach(([x, name, col], i) => { const p = backOut(clamp((t - o.t0 - i * (1.1)) / .35)); if (p <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(p, p); ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, 0, 70, 0, TAU); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.stroke(); ctx.restore(); ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; fitFont(ctx, String(name || '').toUpperCase(), 700, 52, COND, W * .34); ctx.fillText(String(name || '').toUpperCase(), x, y + 125); });
  if (o.fee) { const p = clamp((t - o.t0 - 1.2) / .35); if (p > 0) { ctx.globalAlpha = a * p; ctx.font = `700 110px ${COND}`; ctx.fillStyle = ACC(); ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 24; ctx.fillText(o.fee, W / 2, y - 330); } }
  if (o.year) { ctx.globalAlpha = a; ctx.font = `600 36px ${MONO}`; ctx.fillStyle = 'rgba(255,255,255,.8)'; ctx.fillText(String(o.year), W / 2, y + 220); }
  ctx.restore();
}
// ---------------- v1.4: hikâyeye uygun semboller (basit geometrik şekil yerine) ----------------
// ICON(ctx, ad, boyut, renk, u): (0,0) merkezli çizer. u = animasyon ilerlemesi (kırılan kupa, yanan alev vb.)
const ICONS = ['cup', 'cup_broken', 'ball', 'x', 'check', 'star', 'hourglass', 'calendar', 'flame', 'crown', 'eye', 'lock', 'whistle', 'boot', 'clock', 'medal', 'phone', 'document', 'medical', 'heart', 'pulse'];
function cupPath(ctx, s) { const k = s / 300; ctx.beginPath(); ctx.moveTo(-95 * k, -150 * k); ctx.lineTo(95 * k, -150 * k); ctx.bezierCurveTo(95 * k, -20 * k, 55 * k, 40 * k, 0, 48 * k); ctx.bezierCurveTo(-55 * k, 40 * k, -95 * k, -20 * k, -95 * k, -150 * k); }
function cupBody(ctx, s, fill, line) { const k = s / 300; ctx.fillStyle = fill; ctx.strokeStyle = fill; cupPath(ctx, s); ctx.fill(); ctx.lineWidth = 16 * k; ctx.beginPath(); ctx.arc(-110 * k, -95 * k, 42 * k, Math.PI * .55, Math.PI * 1.45); ctx.stroke(); ctx.beginPath(); ctx.arc(110 * k, -95 * k, 42 * k, -Math.PI * .45, Math.PI * .45); ctx.stroke();
  ctx.fillRect(-14 * k, 46 * k, 28 * k, 70 * k); ctx.fillRect(-70 * k, 112 * k, 140 * k, 26 * k); ctx.fillRect(-85 * k, 136 * k, 170 * k, 26 * k); if (line) { ctx.strokeStyle = line; ctx.lineWidth = 3 * k; cupPath(ctx, s); ctx.stroke(); } }
function goldFill(ctx, s, dull) { const g = ctx.createLinearGradient(-s * .37, -s * .5, s * .37, s * .53); if (dull) { g.addColorStop(0, '#B8B2A2'); g.addColorStop(.4, '#7D7564'); g.addColorStop(.75, '#4A453B'); g.addColorStop(1, '#8F8775'); } else { g.addColorStop(0, '#FFF1C1'); g.addColorStop(.35, '#E0B65A'); g.addColorStop(.7, '#9C7428'); g.addColorStop(1, '#F3D58A'); } return g; }
const CRACK = [[0, -150], [-14, -112], [10, -80], [-8, -44], [12, -10], [-4, 22], [6, 46], [-2, 160]];
function ICON(ctx, name, s, col, u = 1) {
  const k = s / 300, c = col || GOLD; ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  if (name === 'cup' || name === 'medal' && false) { cupBody(ctx, s, goldFill(ctx, s)); }
  else if (name === 'cup_broken') { // kupa ortadan çatlar ve iki yarısı ayrılır (u: 0 → 1)
    const sp = easeOut(clamp((u - .35) / .65)) * 22 * k, pts = CRACK.map(([x, y]) => [x * k, y * k]), half = side => { ctx.beginPath(); ctx.moveTo(side * 400 * k, -400 * k); pts.forEach(([x, y]) => ctx.lineTo(x, y)); ctx.lineTo(side * 400 * k, 400 * k); ctx.closePath(); };
    [-1, 1].forEach(side => { ctx.save(); ctx.translate(side * sp, sp * .4); ctx.rotate(side * sp * .0016 / k); half(side); ctx.clip(); cupBody(ctx, s, goldFill(ctx, s, true)); ctx.restore(); });
    const n = Math.max(1, Math.round(pts.length * clamp(u / .4))); ctx.strokeStyle = 'rgba(10,10,10,.95)'; ctx.lineWidth = 7 * k; ctx.beginPath(); pts.slice(0, n).forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke();
    if (u > .35) { const R = rng(77); for (let i = 0; i < 9; i++) { const f = clamp((u - .35) / .65), x = (R() - .5) * 60 * k, y = lerp(-60, 260, f * (0.5 + R() * .5)) * k; ctx.globalAlpha = 1 - f; ctx.fillStyle = '#8F8775'; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 10 * k, y + 4 * k); ctx.lineTo(x + 3 * k, y + 12 * k); ctx.fill(); } }
  }
  else if (name === 'medal') { ctx.fillStyle = hexA(c, .9); ctx.beginPath(); ctx.moveTo(-60 * k, -160 * k); ctx.lineTo(-10 * k, -30 * k); ctx.lineTo(10 * k, -30 * k); ctx.lineTo(60 * k, -160 * k); ctx.lineTo(20 * k, -160 * k); ctx.lineTo(0, -90 * k); ctx.lineTo(-20 * k, -160 * k); ctx.fill(); ctx.fillStyle = goldFill(ctx, s); ctx.beginPath(); ctx.arc(0, 50 * k, 95 * k, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 8 * k; ctx.beginPath(); ctx.arc(0, 50 * k, 70 * k, 0, TAU); ctx.stroke(); }
  else if (name === 'ball') { ctx.fillStyle = '#F4F1EA'; ctx.beginPath(); ctx.arc(0, 0, 140 * k, 0, TAU); ctx.fill(); ctx.fillStyle = '#111'; const pent = (cx, cy, r, a0) => { ctx.beginPath(); for (let i = 0; i < 5; i++) { const a = a0 + i * TAU / 5; ctx.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); } ctx.fill(); };
    pent(0, 0, 46 * k, -Math.PI / 2); for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * TAU / 5 + TAU / 10; ctx.save(); ctx.beginPath(); ctx.arc(0, 0, 140 * k, 0, TAU); ctx.clip(); pent(Math.cos(a) * 128 * k, Math.sin(a) * 128 * k, 42 * k, a + Math.PI / 2); ctx.restore(); ctx.strokeStyle = '#111'; ctx.lineWidth = 6 * k; ctx.beginPath(); ctx.moveTo(Math.cos(a - TAU / 10) * 46 * k * .95, Math.sin(a - TAU / 10) * 46 * k * .95); ctx.lineTo(Math.cos(a) * 95 * k, Math.sin(a) * 95 * k); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(0,0,0,.5)'; ctx.lineWidth = 6 * k; ctx.beginPath(); ctx.arc(0, 0, 140 * k, 0, TAU); ctx.stroke(); }
  else if (name === 'x') { const e = easeOut(clamp(u / .6)); ctx.strokeStyle = c; ctx.lineWidth = 46 * k; ctx.beginPath(); ctx.moveTo(-110 * k, -110 * k); ctx.lineTo(lerp(-110, 110, e) * k, lerp(-110, 110, e) * k); ctx.stroke(); const e2 = easeOut(clamp((u - .3) / .6)); if (e2 > 0) { ctx.beginPath(); ctx.moveTo(110 * k, -110 * k); ctx.lineTo(lerp(110, -110, e2) * k, lerp(-110, 110, e2) * k); ctx.stroke(); } }
  else if (name === 'check') { const e = easeOut(clamp(u / .7)); ctx.strokeStyle = c; ctx.lineWidth = 44 * k; ctx.beginPath(); const P = [[-120, 0], [-40, 90], [130, -100]], L1 = Math.hypot(80, 90), L2 = Math.hypot(170, 190), d = e * (L1 + L2); ctx.moveTo(P[0][0] * k, P[0][1] * k); if (d <= L1) ctx.lineTo(lerp(-120, -40, d / L1) * k, lerp(0, 90, d / L1) * k); else { ctx.lineTo(-40 * k, 90 * k); const f = (d - L1) / L2; ctx.lineTo(lerp(-40, 130, f) * k, lerp(90, -100, f) * k); } ctx.stroke(); }
  else if (name === 'star') { ctx.fillStyle = c; ctx.beginPath(); for (let i = 0; i < 10; i++) { const r = (i % 2 ? 60 : 145) * k, a = -Math.PI / 2 + i * Math.PI / 5; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); ctx.fill(); }
  else if (name === 'hourglass') { ctx.strokeStyle = c; ctx.lineWidth = 14 * k; ctx.beginPath(); ctx.moveTo(-95 * k, -150 * k); ctx.lineTo(95 * k, -150 * k); ctx.moveTo(-95 * k, 150 * k); ctx.lineTo(95 * k, 150 * k); ctx.stroke(); ctx.lineWidth = 9 * k; ctx.beginPath(); ctx.moveTo(-75 * k, -140 * k); ctx.lineTo(75 * k, -140 * k); ctx.lineTo(8 * k, 0); ctx.lineTo(75 * k, 140 * k); ctx.lineTo(-75 * k, 140 * k); ctx.lineTo(-8 * k, 0); ctx.closePath(); ctx.stroke();
    const f = clamp(u); ctx.fillStyle = hexA(c, .85); ctx.beginPath(); const yt = lerp(-110, -10, f); ctx.moveTo(-75 * k * (1 - (yt + 140) / 140) , yt * k); ctx.lineTo(75 * k * (1 - (yt + 140) / 140), yt * k); ctx.lineTo(8 * k, -4 * k); ctx.lineTo(-8 * k, -4 * k); ctx.fill(); ctx.beginPath(); const yb = lerp(135, 40, f); ctx.moveTo(-70 * k, 135 * k); ctx.lineTo(70 * k, 135 * k); ctx.lineTo(70 * k * (yb / 140), yb * k); ctx.lineTo(-70 * k * (yb / 140), yb * k); ctx.fill(); ctx.fillRect(-3 * k, -4 * k, 6 * k, 140 * k * f * .9); }
  else if (name === 'calendar') { ctx.fillStyle = 'rgba(245,240,230,.95)'; rrect(ctx, -130 * k, -110 * k, 260 * k, 250 * k, 18 * k); ctx.fill(); ctx.fillStyle = c; rrect(ctx, -130 * k, -110 * k, 260 * k, 70 * k, 18 * k); ctx.fill(); ctx.fillRect(-130 * k, -60 * k, 260 * k, 20 * k); ctx.fillStyle = '#222'; [-70, 70].forEach(x => { rrect(ctx, (x - 10) * k, -145 * k, 20 * k, 60 * k, 10 * k); ctx.fill(); });
    ctx.fillStyle = 'rgba(0,0,0,.35)'; for (let r = 0; r < 3; r++) for (let q = 0; q < 4; q++) ctx.fillRect((-105 + q * 55) * k, (-20 + r * 50) * k, 38 * k, 30 * k); }
  else if (name === 'flame') { const fl = 1 + .06 * Math.sin(u * 20); ctx.scale(1, fl); const g = ctx.createLinearGradient(0, 150 * k, 0, -160 * k); g.addColorStop(0, '#FFE7A0'); g.addColorStop(.45, '#F08A24'); g.addColorStop(1, 'rgba(200,40,20,.9)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, -160 * k); ctx.bezierCurveTo(60 * k, -80 * k, 120 * k, -20 * k, 100 * k, 60 * k); ctx.bezierCurveTo(85 * k, 130 * k, 30 * k, 150 * k, 0, 150 * k); ctx.bezierCurveTo(-30 * k, 150 * k, -95 * k, 130 * k, -100 * k, 60 * k); ctx.bezierCurveTo(-110 * k, 0, -40 * k, -40 * k, 0, -160 * k); ctx.fill();
    ctx.fillStyle = 'rgba(255,245,210,.9)'; ctx.beginPath(); ctx.moveTo(0, -20 * k); ctx.bezierCurveTo(35 * k, 30 * k, 50 * k, 70 * k, 35 * k, 110 * k); ctx.bezierCurveTo(20 * k, 140 * k, -20 * k, 140 * k, -35 * k, 110 * k); ctx.bezierCurveTo(-50 * k, 70 * k, -20 * k, 30 * k, 0, -20 * k); ctx.fill(); }
  else if (name === 'crown') { ctx.fillStyle = goldFill(ctx, s); ctx.beginPath(); ctx.moveTo(-140 * k, 90 * k); ctx.lineTo(-140 * k, -70 * k); ctx.lineTo(-70 * k, 0); ctx.lineTo(0, -110 * k); ctx.lineTo(70 * k, 0); ctx.lineTo(140 * k, -70 * k); ctx.lineTo(140 * k, 90 * k); ctx.closePath(); ctx.fill(); ctx.fillRect(-140 * k, 100 * k, 280 * k, 30 * k); }
  else if (name === 'eye') { const o = clamp(u / .5); ctx.strokeStyle = c; ctx.lineWidth = 14 * k; ctx.beginPath(); ctx.moveTo(-150 * k, 0); ctx.quadraticCurveTo(0, -120 * k * o, 150 * k, 0); ctx.quadraticCurveTo(0, 120 * k * o, -150 * k, 0); ctx.stroke(); ctx.fillStyle = c; ctx.beginPath(); ctx.arc(0, 0, 48 * k * o, 0, TAU); ctx.fill(); ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(0, 0, 20 * k * o, 0, TAU); ctx.fill(); }
  else if (name === 'lock') { ctx.strokeStyle = c; ctx.lineWidth = 30 * k; ctx.beginPath(); ctx.arc(0, -40 * k, 75 * k, Math.PI, 0); ctx.lineTo(75 * k, 10 * k); ctx.moveTo(-75 * k, -40 * k); ctx.lineTo(-75 * k, 10 * k); ctx.stroke(); ctx.fillStyle = c; rrect(ctx, -120 * k, 0, 240 * k, 170 * k, 20 * k); ctx.fill(); ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(0, 70 * k, 22 * k, 0, TAU); ctx.fill(); ctx.fillRect(-9 * k, 70 * k, 18 * k, 55 * k); }
  else if (name === 'whistle') { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(-20 * k, 30 * k, 95 * k, 0, TAU); ctx.fill(); ctx.fillRect(-20 * k, -65 * k, 170 * k, 75 * k); ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(-20 * k, 30 * k, 38 * k, 0, TAU); ctx.fill(); ctx.strokeStyle = c; ctx.lineWidth = 10 * k; ctx.beginPath(); ctx.arc(-120 * k, -80 * k, 40 * k, 0, TAU); ctx.stroke(); }
  else if (name === 'boot') { ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(-120 * k, -150 * k); ctx.lineTo(-20 * k, -150 * k); ctx.lineTo(-10 * k, 10 * k); ctx.bezierCurveTo(60 * k, 20 * k, 150 * k, 40 * k, 150 * k, 90 * k); ctx.lineTo(150 * k, 120 * k); ctx.lineTo(-130 * k, 120 * k); ctx.closePath(); ctx.fill(); ctx.fillStyle = '#0B0B0B'; for (let i = 0; i < 4; i++) ctx.fillRect((-100 + i * 70) * k, 120 * k, 26 * k, 28 * k); }
  else if (name === 'clock') { ctx.strokeStyle = c; ctx.lineWidth = 16 * k; ctx.beginPath(); ctx.arc(0, 0, 140 * k, 0, TAU); ctx.stroke(); ctx.lineWidth = 14 * k; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -95 * k); ctx.stroke(); const a = -Math.PI / 2 + u * TAU; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * 115 * k, Math.sin(a) * 115 * k); ctx.stroke(); }
  else if (name === 'phone') { // v1.4 ek: 80'ler tuğla cep telefonu; u ilerledikçe hafif titrer ve çalma dalgaları yayılır
    ctx.rotate(.06 * Math.sin(u * 40) * clamp((u - .15) / .2)); ctx.fillStyle = '#1C1C1C'; ctx.strokeStyle = c; ctx.lineWidth = 8 * k; rrect(ctx, -62 * k, -120 * k, 124 * k, 270 * k, 22 * k); ctx.fill(); ctx.stroke();
    ctx.fillStyle = c; ctx.fillRect(28 * k, -205 * k, 18 * k, 90 * k); ctx.fillStyle = 'rgba(160,200,150,.85)'; rrect(ctx, -40 * k, -95 * k, 80 * k, 52 * k, 6 * k); ctx.fill();
    ctx.fillStyle = hexA(c, .9); for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) { rrect(ctx, (-38 + q * 28) * k, (-20 + r * 34) * k, 20 * k, 22 * k, 4 * k); ctx.fill(); }
    ctx.strokeStyle = c; ctx.lineWidth = 9 * k; for (let i = 0; i < 3; i++) { const f = ((u * 2.2) + i / 3) % 1; ctx.globalAlpha = (1 - f) * clamp((u - .15) / .2); ctx.beginPath(); ctx.arc(0, -40 * k, (95 + f * 90) * k, -Math.PI * .32, Math.PI * .32); ctx.stroke(); ctx.beginPath(); ctx.arc(0, -40 * k, (95 + f * 90) * k, Math.PI * .68, Math.PI * 1.32); ctx.stroke(); } ctx.globalAlpha = 1; }
  else if (name === 'document') { // v1.4 ek: kâğıt + gri satırlar (okunacak yazı değil), alt köşede imza çizgisi u ile çizilir
    ctx.fillStyle = 'rgba(242,236,222,.96)'; ctx.beginPath(); ctx.moveTo(-110 * k, -150 * k); ctx.lineTo(60 * k, -150 * k); ctx.lineTo(110 * k, -100 * k); ctx.lineTo(110 * k, 150 * k); ctx.lineTo(-110 * k, 150 * k); ctx.closePath(); ctx.fill();
    ctx.fillStyle = 'rgba(0,0,0,.18)'; ctx.beginPath(); ctx.moveTo(60 * k, -150 * k); ctx.lineTo(60 * k, -100 * k); ctx.lineTo(110 * k, -100 * k); ctx.fill(); ctx.fillStyle = 'rgba(60,60,60,.45)'; for (let i = 0; i < 6; i++) ctx.fillRect(-80 * k, (-105 + i * 32) * k, (i === 5 ? 90 : 160) * k, 10 * k);
    const e = clamp((u - .2) / .6); ctx.strokeStyle = c; ctx.lineWidth = 7 * k; ctx.beginPath(); for (let i = 0; i <= 24 * e; i++) { const x = -70 + i * 6, y = 112 + Math.sin(i * .9) * 12; i ? ctx.lineTo(x * k, y * k) : ctx.moveTo(x * k, y * k); } ctx.stroke(); }
  else if (name === 'heart' || name === 'pulse') { // v1.4.2 ek: kalp / nabız çizgisi (temsilî)
    if (name === 'heart') { ctx.save(); ctx.scale(k * 1.5, k * 1.5); heartPath(ctx, 200); ctx.restore(); ctx.fillStyle = hexA(c, .92); ctx.fill(); }
    else { ctx.strokeStyle = c; ctx.lineWidth = 14 * k; ctx.beginPath(); const P_ = [[-150, 0], [-60, 0], [-35, -40], [-10, 0], [10, 0], [30, -120], [55, 90], [75, 0], [150, 0]]; const m = Math.max(2, Math.round(P_.length * clamp(u / .8 + .1))); P_.slice(0, m).forEach(([x, y], i) => i ? ctx.lineTo(x * k, y * k) : ctx.moveTo(x * k, y * k)); ctx.stroke(); } }
  else if (name === 'medical') { // v1.4 ek: kırmızı haç + bandaj
    const p = backOut(clamp(u / .5)); ctx.scale(p, p); ctx.fillStyle = '#C8102E'; ctx.beginPath(); ctx.arc(0, 0, 140 * k, 0, TAU); ctx.fill(); ctx.fillStyle = '#F4F1EA'; ctx.fillRect(-30 * k, -95 * k, 60 * k, 190 * k); ctx.fillRect(-95 * k, -30 * k, 190 * k, 60 * k);
    ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 8 * k; ctx.beginPath(); ctx.arc(0, 0, 125 * k, 0, TAU); ctx.stroke(); }
  else { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(0, 0, 90 * k, 0, TAU); ctx.fill(); WARN.add('bilinmeyen sembol: ' + name); }
  ctx.restore();
}
const RES = { W: ['cup', GOLD], WON: ['cup', GOLD], L: ['x', '#D8553F'], LOST: ['x', '#D8553F'], D: ['=', '#9AA4AE'] };
function resIcon(ctx, r, s, u) { const R_ = RES[String(r).toUpperCase()]; if (!R_) { if (ICONS.includes(r)) ICON(ctx, r, s, GOLD, u); return; } if (R_[0] === '=') { ctx.fillStyle = R_[1]; ctx.fillRect(-s * .3, -s * .16, s * .6, s * .1); ctx.fillRect(-s * .3, s * .06, s * .6, s * .1); return; } ICON(ctx, R_[0], s, R_[1], u); }

// v1.4 tablo: mobilde okunur (büyük yazı, ayrı sütunlar, en çok 5 satır görünür), satırlar söylendiği an sırayla gelir, o anki satır vurgulanır, sonuç sembolü
function gTable(ctx, o, t) { // rows=[[sıra/yıl, ad, sonuç/puan, (W|L|D|sembol)], ...], hl = kalıcı vurgu, frm = vurgulu satırın başladığı sıra (≤5 satırda hareket)
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const R = o.rows || [], n = R.length, vis = Math.min(n, o.max || 5), rh = o.rh || 132, w = W * .88, x0 = W / 2 - w / 2, hl = o.hl != null ? o.hl : -1;
  const RT = o.rowT || R.map((_, i) => o.t0 + .15 + i * .4), shown = RT.filter(v => t >= v - .02).length, cur = Math.max(0, shown - 1);
  const top = y - vis * rh / 2, scroll = n > vis ? Math.min(n - vis, Math.max(0, cur - vis + 1)) : 0, prevS = n > vis ? Math.min(n - vis, Math.max(0, cur - vis)) : 0, sc_ = lerp(prevS, scroll, easeInOut(clamp((t - (RT[cur] || o.t0)) / .35)));
  const c0 = String(R[0] && R[0][0]).length > 2 ? .2 : .12, hasRes = R.some(r => r[3] != null), c2w = hasRes ? .26 : .2;
  ctx.save(); ctx.globalAlpha = a; ctx.textBaseline = 'middle';
  if (o.title) { ctx.font = `600 40px ${MONO}`; ctx.letterSpacing = '6px'; ctx.textAlign = 'left'; ctx.fillStyle = ACC(); ctx.shadowColor = 'rgba(0,0,0,.85)'; ctx.shadowBlur = 16; ctx.fillText(o.title.toUpperCase(), x0, top - 56); ctx.shadowColor = 'transparent'; ctx.letterSpacing = '0px'; }
  if (n > vis) { ctx.font = `600 32px ${MONO}`; ctx.textAlign = 'right'; ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.fillText(`${Math.min(n, shown)}/${n}`, x0 + w, top - 56); }
  ctx.save(); ctx.beginPath(); ctx.rect(x0 - 30, top - 8, w + 60, vis * rh + 10); ctx.clip();
  R.forEach((r, i) => { const at = RT[i]; if (t < at - .02) return; const e = easeOut(clamp((t - at) / .35)); let yy = top + (i - sc_) * rh;
    if (i === hl && o.frm != null && n <= vis) yy = lerp(top + (o.frm - (+R[0][0] || 1)) * rh, yy, easeInOut(clamp((t - at - .4) / 1.0)));
    if (yy < top - rh || yy > top + vis * rh) return;
    const now = i === cur && (i < n - 1 ? true : t - at < 1.6), isH = i === hl, x = x0 + (1 - e) * 80;
    const edge = clamp(1 - Math.max(top - yy, yy + rh - 12 - (top + vis * rh)) / (rh * .45));   // pencereden çıkan/giren satır yumuşak solar
    ctx.globalAlpha = a * e * edge * (now || isH || shown < 2 ? 1 : .78);
    ctx.fillStyle = isH ? hexA(ACC(), .94) : 'rgba(12,14,13,.9)'; rrect(ctx, x, yy, w, rh - 12, 16); ctx.fill();
    if (now && !isH) { ctx.strokeStyle = ACC(); ctx.lineWidth = 5; rrect(ctx, x, yy, w, rh - 12, 16); ctx.stroke(); ctx.fillStyle = ACC(); ctx.fillRect(x, yy + 12, 10, rh - 36); }
    const fg = isH ? '#0B0B0B' : '#fff', cy = yy + (rh - 12) / 2 + 2;
    ctx.fillStyle = isH ? '#0B0B0B' : ACC(); ctx.textAlign = 'left'; fitFont(ctx, String(r[0]), 700, 64, COND, w * c0 - 20); ctx.fillText(String(r[0]), x + 28, cy);
    ctx.fillStyle = fg; const nameW = w * (1 - c0 - c2w) - 30; fitFont(ctx, String(r[1]).toUpperCase(), 700, 60, COND, nameW, .62); ctx.fillText(String(r[1]).toUpperCase(), x + w * c0 + 16, cy);
    if (String(r[1]).length > 18) WARN.add('tablo adı uzun (mobilde küçülür): ' + r[1]);
    if (r[2] != null) { ctx.textAlign = 'right'; fitFont(ctx, String(r[2]), 700, 64, COND, w * c2w - (hasRes ? 110 : 40)); ctx.fillText(String(r[2]), x + w - (hasRes ? 120 : 28), cy); }
    if (r[3] != null) { ctx.save(); ctx.translate(x + w - 62, cy - 2); const p = backOut(clamp((t - at - .25) / .35)); ctx.scale(p, p); resIcon(ctx, r[3], 82, clamp((t - at - .25) / .6)); ctx.restore(); } });
  ctx.restore(); ctx.restore();
}
function gStreak(ctx, o, t) { // seri: n kutu sırayla yanar; o.icon = kutudaki sembol (ör. 'cup_broken', 'x', 'ball'), o.miss = sönük/çarpı kutular
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const n = o.n || 5, per = Math.min(6, n), rows = Math.ceil(n / per), s = Math.min(130, W * .8 / per - 18), dur = o.dur || Math.min(2.4, .2 * n), miss = new Set(o.miss || []);
  ctx.save(); ctx.globalAlpha = a; const x0 = W / 2 - (per * (s + 18) - 18) / 2, y0 = y - rows * (s + 18) / 2;
  for (let i = 0; i < n; i++) { const r = Math.floor(i / per), c = i % per, on = clamp((t - o.t0 - .2 - i * dur / n) / .15), x = x0 + c * (s + 18), yy = y0 + r * (s + 18), m = miss.has(i);
    ctx.fillStyle = 'rgba(255,255,255,.1)'; rrect(ctx, x, yy, s, s, 16); ctx.fill(); if (on <= 0) continue;
    ctx.save(); ctx.translate(x + s / 2, yy + s / 2); const z = lerp(1.35, 1, easeOut(on)); ctx.scale(z, z); ctx.globalAlpha *= on;
    ctx.fillStyle = m ? 'rgba(60,60,60,.9)' : (o.icon ? 'rgba(12,14,13,.92)' : ACC()); rrect(ctx, -s / 2, -s / 2, s, s, 16); ctx.fill(); if (o.icon) { ctx.strokeStyle = m ? 'rgba(255,255,255,.2)' : ACC(); ctx.lineWidth = 4; rrect(ctx, -s / 2, -s / 2, s, s, 16); ctx.stroke(); }
    if (o.icon) ICON(ctx, m ? 'x' : o.icon, s * .62, m ? '#888' : (o.icon === 'x' ? '#D8553F' : ACC()), clamp((t - o.t0 - .2 - i * dur / n) / .7)); else { ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(0, 0, s * .22, 0, TAU); ctx.fill(); }
    ctx.restore(); }
  const done = clamp((t - o.t0 - .25 - dur) / .3); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = 20;
  if (done > 0) { ctx.globalAlpha = a * done; ctx.fillStyle = '#fff'; fitFont(ctx, (o.label || String(n)).toUpperCase(), 700, 120, COND, W * .86); ctx.fillText((o.label || String(n)).toUpperCase(), W / 2, y0 - 90); }
  if (o.sub) { ctx.globalAlpha = a * clamp((t - o.t0 - .3) / .3); ctx.font = `600 34px ${MONO}`; ctx.letterSpacing = '4px'; ctx.fillStyle = ACC(); ctx.fillText(o.sub, W / 2, y0 + rows * (s + 18) + 44); }
  ctx.restore();
}
// v1.4 final kartı: yıl, turnuva, rakip, yer, skor; KAZANDI → kupa parlar, KAYBETTİ → kupa çatlar + damga
function gFinal(ctx, o, t) { // G('final', at, year=1963, comp='European Cup final', opp='AC Milan', venue='Wembley', score='1-2', won=False)
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const won = !!o.won, e = easeOut(clamp((t - o.t0) / .45)), u = clamp((t - o.t0 - .7) / 1.1), acc = ACC(), cw = W * .86, ch = FORMAT.h * .4, top = y - ch / 2;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(0, (1 - e) * 60);
  ctx.fillStyle = 'rgba(8,10,9,.9)'; ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = 50; rrect(ctx, W / 2 - cw / 2, top, cw, ch, 26); ctx.fill(); ctx.shadowColor = 'transparent'; ctx.strokeStyle = hexA(acc, .7); ctx.lineWidth = 3; rrect(ctx, W / 2 - cw / 2 + 14, top + 14, cw - 28, ch - 28, 18); ctx.stroke();
  ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; const lx = W / 2 - cw / 2 + 56;
  if (o.year) { ctx.fillStyle = acc; ctx.font = `700 170px ${COND}`; ctx.fillText(String(o.year), lx, top + 200); }
  if (o.comp) { ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.font = `600 34px ${MONO}`; ctx.letterSpacing = '5px'; fitFont(ctx, o.comp.toUpperCase(), 600, 34, MONO, cw * .55); ctx.fillText(o.comp.toUpperCase(), lx, top + 258); ctx.letterSpacing = '0px'; }
  if (o.opp) { ctx.fillStyle = '#fff'; fitFont(ctx, 'VS ' + o.opp.toUpperCase(), 700, 84, COND, cw * .58); ctx.fillText('VS ' + o.opp.toUpperCase(), lx, top + 370); }
  if (o.venue) { ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.font = `600 32px ${MONO}`; ctx.letterSpacing = '4px'; fitFont(ctx, o.venue.toUpperCase(), 600, 32, MONO, cw * .58); ctx.fillText(o.venue.toUpperCase(), lx, top + 430); ctx.letterSpacing = '0px'; }
  if (o.score) { const p = clamp((t - o.t0 - .45) / .3); ctx.globalAlpha = a * p; ctx.fillStyle = '#fff'; ctx.font = `700 150px ${COND}`; ctx.fillText(String(o.score), lx, top + ch - 70); ctx.globalAlpha = a; }
  ctx.save(); ctx.translate(W / 2 + cw * .27, top + ch * .5); const ip = backOut(clamp((t - o.t0 - .2) / .45)); ctx.scale(ip, ip);
  if (won) { ctx.save(); ctx.rotate(t * .3); ctx.globalCompositeOperation = 'screen'; for (let i = 0; i < 12; i++) { ctx.rotate(TAU / 12); const g = ctx.createLinearGradient(0, 0, 0, -300); g.addColorStop(0, 'rgba(255,215,140,.25)'); g.addColorStop(1, 'rgba(255,215,140,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-10, 0); ctx.lineTo(-40, -300); ctx.lineTo(40, -300); ctx.lineTo(10, 0); ctx.fill(); } ctx.restore(); ICON(ctx, 'cup', 300, GOLD, u); }
  else ICON(ctx, 'cup_broken', 300, GOLD, u);
  ctx.restore();
  const st = clamp((t - o.t0 - 1.0) / .25); if (st > 0) { ctx.save(); ctx.translate(W / 2 + cw * .22, top + ch - 110); ctx.rotate(-.14); const z = lerp(1.8, 1, easeOut(st)); ctx.scale(z, z); ctx.globalAlpha = a * st; const lab = (o.stamp || (won ? 'WON' : 'LOST')).toUpperCase(), col = won ? GOLD : '#D8553F';
    ctx.font = `700 92px ${COND}`; ctx.letterSpacing = '6px'; const tw = ctx.measureText(lab).width; ctx.strokeStyle = col; ctx.lineWidth = 8; rrect(ctx, -tw / 2 - 26, -62, tw + 52, 112, 12); ctx.stroke(); ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(lab, 0, 0); ctx.restore(); }
  ctx.restore();
}
// v1.4 sembol listesi: items=[[sembol, etiket, (alt)], ...]; her öğe söylendiği an gelir (rowT)
function gIcons(ctx, o, t) {
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const I = o.items || [], n = I.length, per = n <= 3 ? n : Math.ceil(n / 2), rows = Math.ceil(n / per), cw = W * .86 / per, rh = 330, RT = o.rowT || I.map((_, i) => o.t0 + .15 + i * .45);
  const shown = RT.filter(v => t >= v - .02).length, top = y - rows * rh / 2;
  ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  if (o.title) { ctx.font = `600 40px ${MONO}`; ctx.letterSpacing = '6px'; ctx.fillStyle = ACC(); ctx.fillText(o.title.toUpperCase(), W / 2, top - 40); ctx.letterSpacing = '0px'; }
  I.forEach((it, i) => { const at = RT[i]; if (t < at - .02) return; const [ic, lab, sub] = Array.isArray(it) ? it : [it], r = Math.floor(i / per), c = i % per, rowN = Math.min(per, n - r * per), cx = W / 2 + (c - (rowN - 1) / 2) * cw, cy = top + r * rh + rh * .38, p = backOut(clamp((t - at) / .4)), now = i === shown - 1;
    ctx.save(); ctx.translate(cx, cy); ctx.scale(p, p); ctx.fillStyle = now ? hexA(ACC(), .18) : 'rgba(10,12,11,.75)'; ctx.beginPath(); ctx.arc(0, 0, 112, 0, TAU); ctx.fill(); ctx.strokeStyle = now ? ACC() : 'rgba(255,255,255,.22)'; ctx.lineWidth = 5; ctx.stroke(); ICON(ctx, ic, 150, ACC(), clamp((t - at) / .9)); ctx.restore();
    ctx.globalAlpha = a * clamp((t - at - .15) / .3); ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = 16;
    if (lab) { ctx.fillStyle = '#fff'; fitFont(ctx, String(lab).toUpperCase(), 700, 54, COND, cw * .94); ctx.fillText(String(lab).toUpperCase(), cx, cy + 158); }
    if (sub) { ctx.fillStyle = 'rgba(255,255,255,.72)'; ctx.font = `600 28px ${MONO}`; ctx.fillText(String(sub).toUpperCase(), cx, cy + 205); }
    ctx.shadowColor = 'transparent'; ctx.globalAlpha = a; });
  ctx.restore();
}
// v1.4 anahtar an: ince sinema bantları, altın çizgi süpürmesi, kısa ışık
function keyFx(ctx, t, sc) {
  const W = FORMAT.w, H = FORMAT.h, ip = t - sc.t; if (ip < 0) return; const e = easeOut(clamp(ip / .5)), bh = H * .05 * e;
  ctx.save(); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, bh); ctx.fillRect(0, H - bh, W, bh);
  const sw = clamp((ip - .1) / .8); if (sw < 1) { ctx.fillStyle = hexA(GOLD, .9 * (1 - sw)); ctx.fillRect(0, bh - 3, W * easeOut(sw), 3); ctx.fillRect(W * (1 - easeOut(sw)), H - bh, W * easeOut(sw), 3); }
  if (ip < .3 && !sc.calm) { ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = `rgba(255,236,200,${.22 * (1 - ip / .3)})`; ctx.fillRect(0, 0, W, H); }
  ctx.restore();
}
// v1.4 spotlight kompozisyonu: tam ekran görselde odak noktasına düşen ışık, çevresi karanlık, tepeden ışık huzmesi ve toz
function spotlightFx(ctx, t, sc, S, u) {
  const W = FORMAT.w, H = FORMAT.h, f = S.f || sc.f1 || [.5, .4], fx = W * f[0], fy = H * Math.min(.55, Math.max(.3, f[1])), ip = clamp((t - sc.t) / 1.2), r = W * lerp(.34, .52, easeOut(ip)) * (1 + .02 * Math.sin(t * 2));
  ctx.save(); const g = ctx.createRadialGradient(fx, fy, r * .3, fx, fy, r * 1.15); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.6, 'rgba(0,0,0,.4)'); g.addColorStop(1, 'rgba(0,0,0,.78)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.globalCompositeOperation = 'screen'; const fe = fy + r * .35, bg = ctx.createLinearGradient(0, 0, 0, fe); bg.addColorStop(0, 'rgba(255,236,190,.16)'); bg.addColorStop(.7, 'rgba(255,236,190,.05)'); bg.addColorStop(1, 'rgba(255,236,190,0)'); ctx.fillStyle = bg; ctx.beginPath(); ctx.moveTo(fx - W * .06, 0); ctx.lineTo(fx + W * .06, 0); ctx.lineTo(fx + r * .95, fe); ctx.lineTo(fx - r * .95, fe); ctx.closePath(); ctx.fill();
  const R = rng(91); for (let i = 0; i < 40; i++) { const yy = ((R() + t * .02 * (.5 + R())) % 1) * fy, spread = (yy / fy) * r * .75, xx = fx + (R() - .5) * 2 * spread; ctx.fillStyle = `rgba(255,240,210,${.12 + .25 * R()})`; ctx.beginPath(); ctx.arc(xx, yy, 1.5 + R() * 2.5, 0, TAU); ctx.fill(); }
  ctx.globalCompositeOperation = 'source-over'; const bk = clamp((t - sc.t - .3) / .5); if (bk > 0) { ctx.strokeStyle = hexA(GOLD, .75 * bk); ctx.lineWidth = 4; const L = 60, x0 = fx - r * .62, x1 = fx + r * .62, y0 = fy - r * .62, y1 = fy + r * .62;
    [[x0, y1, 1, -1], [x1, y1, -1, -1]].forEach(([x, y, sx, sy]) => { ctx.beginPath(); ctx.moveTo(x + sx * L, y); ctx.lineTo(x, y); ctx.lineTo(x, y + sy * L); ctx.stroke(); }); }
  ctx.restore();
}
// v1.4.1 ek: ön anlaşma / koşul akışı (fotoğrafsız hareketli grafik). G('pact', at, head=, parties=, conds=[a, b], result=, label='ILLUSTRATION', cues=[[kelime], ...])
// belge (okunacak madde metni yok, yalnız gri satırlar) + imza çizgisi → koşul kutuları (a + b) → ok → sonuç. rowT: derle.py cues'ları söylendiği ana bağlar.
function gPact(ctx, o, t) {
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const RT = o.rowT || [o.t0 + .2, o.t0 + .9, o.t0 + 1.5, o.t0 + 2.1], G_ = ACC(), C = o.conds || [], ip = t - o.t0;
  ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const sw = easeOut(clamp(ip / .9)); ctx.strokeStyle = hexA(G_, .55); ctx.lineWidth = 2; [y - 415, y + 335].forEach((yy, i) => { const g0 = i ? W * .17 : 0; ctx.beginPath(); ctx.moveTo(W / 2 - W * .44 * sw, yy); ctx.lineTo(W / 2 - Math.min(g0, W * .44 * sw), yy); ctx.moveTo(W / 2 + Math.min(g0, W * .44 * sw), yy); ctx.lineTo(W / 2 + W * .44 * sw, yy); ctx.stroke(); });   // alt çizgide sonuç yazısı için boşluk
  ctx.strokeStyle = hexA(G_, .35); [[W * .06, y - 415, 1], [W * .94, y - 415, -1]].forEach(([x, yy, d]) => { ctx.beginPath(); ctx.moveTo(x, yy + 60 * sw); ctx.lineTo(x, yy); ctx.stroke(); });
  if (o.head) { ctx.globalAlpha = a * clamp(ip / .4); ctx.font = `600 38px ${MONO}`; ctx.letterSpacing = '7px'; ctx.fillStyle = G_; ctx.fillText(String(o.head).toUpperCase(), W / 2, y - 372); ctx.letterSpacing = '0px'; ctx.globalAlpha = a; }
  const dp = backOut(clamp((t - RT[0] + .35) / .45)); if (dp > 0) { ctx.save(); ctx.translate(W / 2, y - 140); ctx.rotate(-.035); ctx.scale(dp, dp); ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 30; ICON(ctx, 'document', 360, G_, clamp((t - RT[0]) / 1.1)); ctx.restore();
    if (o.label) { ctx.font = `600 22px ${MONO}`; ctx.letterSpacing = '4px'; ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.textAlign = 'left'; ctx.fillText(String(o.label).toUpperCase(), W / 2 + 150, y + 22); ctx.textAlign = 'center'; ctx.letterSpacing = '0px'; }
  } { if (o.parties) { ctx.globalAlpha = a * clamp((ip - .5) / .5); /* taraflar sahne başında, belge 'signed' ile gelir */ ctx.font = `600 34px ${MONO}`; ctx.letterSpacing = '3px'; ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.fillText(o.parties.map(x => String(x).toUpperCase()).join('  ·  '), W / 2, y + 70); ctx.letterSpacing = '0px'; ctx.globalAlpha = a; } }
  const pw = W * .37, ph = 100, py = y + 175; C.slice(0, 2).forEach((c, i) => { const at = RT[1 + i] != null ? RT[1 + i] : o.t0 + 1 + i * .6, p = backOut(clamp((t - at) / .35)); if (p <= 0) return; const cx = W / 2 + (i ? 1 : -1) * W * .215;
    ctx.save(); ctx.translate(cx, py); ctx.scale(p, p); ctx.fillStyle = 'rgba(10,8,12,.85)'; rrect(ctx, -pw / 2, -ph / 2, pw, ph, 16); ctx.fill(); ctx.strokeStyle = G_; ctx.lineWidth = 4; ctx.stroke(); ctx.fillStyle = '#fff'; fitFont(ctx, String(c).toUpperCase(), 700, 54, COND, pw * .86); ctx.fillText(String(c).toUpperCase(), 0, 3); ctx.restore(); });
  if (C.length > 1 && t >= RT[2]) { ctx.globalAlpha = a * clamp((t - RT[2]) / .3); ctx.font = `700 64px ${COND}`; ctx.fillStyle = G_; ctx.fillText('+', W / 2, py); ctx.globalAlpha = a; }
  const rt = RT[3] != null ? RT[3] : o.t0 + 2.2, ru = easeOut(clamp((t - rt + .25) / .4)); if (o.result && ru > 0) { ctx.strokeStyle = G_; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(W / 2, py + ph / 2 + 8); ctx.lineTo(W / 2, py + ph / 2 + 8 + 44 * ru); ctx.stroke(); if (ru >= 1) { ctx.fillStyle = G_; ctx.beginPath(); ctx.moveTo(W / 2 - 16, py + ph / 2 + 50); ctx.lineTo(W / 2 + 16, py + ph / 2 + 50); ctx.lineTo(W / 2, py + ph / 2 + 70); ctx.fill(); }
    const rp = clamp((t - rt) / .3); if (rp > 0) { ctx.globalAlpha = a * rp; ctx.font = `600 40px ${MONO}`; ctx.letterSpacing = '10px'; ctx.fillStyle = G_; ctx.fillText(String(o.result).toUpperCase(), W / 2, py + ph / 2 + 105); ctx.letterSpacing = '0px'; } }
  ctx.restore();
}
// v1.4.3 ek: "MEDICAL ILLUSTRATION" rozeti (o.badge), sahne boyunca alt köşede; verilmezse eski küçük etiket çizilir.
function illusBadge(ctx, o, a) {
  if (!o.badge) return false; const W = FORMAT.w, H = FORMAT.h, txt = o.badge === true ? 'MEDICAL ILLUSTRATION' : String(o.badge), fs = o.badgeSize || 32;
  ctx.save(); ctx.globalAlpha = a; ctx.shadowBlur = 0; ctx.font = `600 ${fs}px ${MONO}`; ctx.letterSpacing = (fs * .16) + 'px'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  const tw = ctx.measureText(txt).width, x = W * .06, y = H * (o.badgeY || .838), ph = fs * 1.7;
  rrect(ctx, x, y - ph / 2, tw + fs * 1.3, ph, ph / 2); ctx.fillStyle = 'rgba(8,10,9,.72)'; ctx.fill(); ctx.strokeStyle = hexA(ACC(), .75); ctx.lineWidth = 3; ctx.stroke();
  ctx.fillStyle = 'rgba(255,255,255,.94)'; ctx.fillText(txt, x + fs * .65, y + 1); ctx.restore(); return true;
}
// G('cpr', at, cues=[['CPR'], ['defibrillator']], badge=True): göğüs silueti, sternumda ritmik bası çizgileri (rowT[0]'dan), rowT[1]'de defibrilatör simgesi + tek darbe.
// Temsilî şemadır: kişi, değer, ekran bilgisi yok. Flaş/sarsıntı yok.
function gCpr(ctx, o, t) {
  const W = FORMAT.w, a = lifeA(o, t); if (a <= 0) return; const y = slotY(o, 'mid'), RT = o.rowT || [], c1 = RT[0] != null ? RT[0] : o.t0 + .4, c2 = RT[1] != null ? RT[1] : c1 + 1.6, col = ACC(), ip = t - o.t0, cx = W / 2, cy = y + 60, S = o.scale || 1;
  ctx.save(); ctx.globalAlpha = a; const e = easeOut(clamp(ip / .7));
  ctx.save(); ctx.translate(cx, cy); ctx.scale(S, S);
  ctx.strokeStyle = `rgba(255,255,255,${.55 * e})`; ctx.lineWidth = 5; ctx.fillStyle = 'rgba(255,255,255,.05)';
  ctx.beginPath(); ctx.arc(0, -330, 92, 0, TAU); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-60, -238); ctx.lineTo(-60, -205); ctx.bezierCurveTo(-250, -190, -330, -150, -350, -40); ctx.lineTo(-380, 230); ctx.lineTo(380, 230); ctx.lineTo(350, -40); ctx.bezierCurveTo(330, -150, 250, -190, 60, -205); ctx.lineTo(60, -238); ctx.fill(); ctx.stroke();
  const per = .55, ph = ((t - c1) % per + per) % per / per, on = t >= c1, push = on ? Math.max(0, Math.sin(ph * Math.PI)) : 0;
  // bası halkaları
  if (on) for (let k = 0; k < 3; k++) { const r = ((ph + k / 3) % 1); ctx.strokeStyle = hexA(col, .55 * (1 - r)); ctx.lineWidth = 5; ctx.beginPath(); ctx.ellipse(0, -40, 90 + 170 * r, 40 + 80 * r, 0, 0, TAU); ctx.stroke(); }
  // eller (üst üste iki avuç, aşağı-yukarı)
  const hu = easeOut(clamp((t - c1 + .3) / .4)); if (hu > 0) { ctx.save(); ctx.globalAlpha = a * hu; ctx.translate(0, -150 + 34 * push);
    ctx.fillStyle = '#E9E2D2'; ctx.strokeStyle = 'rgba(0,0,0,.5)'; ctx.lineWidth = 3; rrect(ctx, -78, 40, 156, 70, 30); ctx.fill(); ctx.stroke(); rrect(ctx, -70, 0, 140, 62, 28); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(233,226,210,.9)'; ctx.fillRect(-26, -170, 52, 175); ctx.restore();
    // aşağı ok
    ctx.fillStyle = hexA(col, .9 * hu); ctx.beginPath(); ctx.moveTo(-26, -290 + 20 * push); ctx.lineTo(26, -290 + 20 * push); ctx.lineTo(0, -250 + 20 * push); ctx.fill(); }
  // defibrilatör: iki ped + cihaz simgesi, c2'de tek altın darbe
  const du = backOut(clamp((t - c2) / .45));
  if (du > 0) { ctx.save(); ctx.globalAlpha = a * clamp((t - c2) / .3);
    [[-210, -150], [190, 90]].forEach(([px, py]) => { ctx.fillStyle = '#F4F0E6'; rrect(ctx, px - 50, py - 36, 100, 72, 14); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.stroke(); });
    const zap = clamp((t - c2 - .35) / .5); if (zap > 0 && zap < 1) { ctx.strokeStyle = hexA('#FFF4D6', 1 - zap); ctx.lineWidth = 10; ctx.shadowColor = col; ctx.shadowBlur = 30; ctx.beginPath(); ctx.moveTo(-210, -150); ctx.lineTo(-60, -60); ctx.lineTo(-90, -20); ctx.lineTo(40, 40); ctx.lineTo(10, 70); ctx.lineTo(190, 90); ctx.stroke(); ctx.shadowBlur = 0; }
    ctx.restore();
    ctx.save(); ctx.translate(270, -300); ctx.scale(du, du); ctx.fillStyle = '#1B1F1D'; rrect(ctx, -95, -75, 190, 150, 26); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 6; ctx.stroke();
    ctx.save(); ctx.translate(-22, 0); heartPath(ctx, 95); ctx.fillStyle = 'rgba(200,16,46,.9)'; ctx.fill(); ctx.restore();
    ctx.fillStyle = '#FFE08A'; ctx.beginPath(); ctx.moveTo(40, -48); ctx.lineTo(8, 6); ctx.lineTo(34, 6); ctx.lineTo(18, 52); ctx.lineTo(64, -10); ctx.lineTo(38, -10); ctx.lineTo(58, -48); ctx.closePath(); ctx.fill(); ctx.restore(); }
  ctx.restore();
  // etiketler: söylendiği anda büyük
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = 18;
  const l1 = clamp((t - c1 + .1) / .35); if (l1 > 0) { ctx.globalAlpha = a * l1; ctx.font = `700 ${o.size1 || 150}px ${COND}`; ctx.letterSpacing = '8px'; ctx.fillStyle = '#fff'; ctx.fillText('CPR', cx, cy + 230 * S + 110 - 20 * (1 - l1)); }
  const l2 = clamp((t - c2 + .1) / .35); if (l2 > 0) { ctx.globalAlpha = a * l2; ctx.font = `700 ${o.size2 || 92}px ${COND}`; ctx.letterSpacing = '6px'; ctx.fillStyle = col; fitFont(ctx, 'DEFIBRILLATOR', 700, o.size2 || 92, COND, W * .86); ctx.fillText('DEFIBRILLATOR', cx, cy + 230 * S + 225 - 20 * (1 - l2)); }
  ctx.letterSpacing = '0px'; ctx.shadowBlur = 0;
  illusBadge(ctx, o, a); ctx.restore();
}
// v1.4.2 ek (Eriksen): temsilî kalp ritmi ve ICD şeması. Gerçek tıbbi kayıt değildir: değer/ekran bilgisi yok, köşede "ILLUSTRATION".
// G('ekg', at, mode='stop'|'restart'|'beat'|'flat', cues=[[kelime]]): stop = atar → rowT[0]'da düzleşir; restart = düz → rowT[0]'da yeniden atar.
function ekgWave(p) { const g = (c, w) => Math.exp(-(((p - c) / w) ** 2)); return .12 * g(.18, .03) - .14 * g(.3, .008) + 1 * g(.33, .012) - .3 * g(.36, .01) + .24 * g(.56, .05); }
function gEkg(ctx, o, t) {
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const RT = o.rowT || [], md = o.mode || 'stop', sw = W * .86, x0 = W / 2 - sw / 2, amp = o.amp || 150, span = 2.6, per = .86;
  const cut = RT[0] != null ? RT[0] : o.t0 + 1.2;
  const back = RT[1] != null ? RT[1] : cut + .7, live = tau => md === 'beat' ? true : md === 'flat' ? false : md === 'stop' ? tau < cut : md === 'shock' ? tau >= back : tau >= cut;
  ctx.save(); ctx.globalAlpha = a; const ap = easeOut(clamp((t - o.t0) / .5));
  ctx.strokeStyle = 'rgba(255,255,255,.07)'; ctx.lineWidth = 2; for (let i = 0; i <= 10; i++) { const xx = x0 + i * sw / 10; ctx.beginPath(); ctx.moveTo(xx, y - amp * 1.3); ctx.lineTo(xx, y + amp * 1.3); ctx.stroke(); }
  for (let j = -2; j <= 2; j++) { ctx.beginPath(); ctx.moveTo(x0, y + j * amp * .6); ctx.lineTo(x0 + sw, y + j * amp * .6); ctx.stroke(); }
  if (o.panel) { ctx.save(); ctx.globalAlpha = a * .62 * ap; rrect(ctx, x0 - 30, y - amp * 1.3 - (o.title ? (o.titleSize ? o.titleSize * 1.5 : 90) : 20), sw + 60, amp * 2.6 + (o.title ? (o.titleSize ? o.titleSize * 1.5 : 90) : 20) + 20, 24); ctx.fillStyle = '#050706'; ctx.fill(); ctx.restore(); }
  const n = 320, pts = []; for (let i = 0; i <= n; i++) { const f = i / n; if (f > ap) break; const tau = t - span * (1 - f), v = live(tau) ? ekgWave(((tau % per) + per) % per / per) : (md === 'shock' && tau >= cut && tau < cut + .22) ? 1.15 * Math.sin((tau - cut) / .22 * Math.PI * 3) * Math.exp(-(tau - cut) * 9) : 0; pts.push([x0 + f * sw, y - v * amp]); }
  const col = o.color || ACC(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const TH = o.thick || 1; [[16, hexA(col, .12)], [7, hexA(col, .35)], [3.5, col]].forEach(([lw, c]) => { ctx.strokeStyle = c; ctx.lineWidth = lw * TH; ctx.beginPath(); pts.forEach(([X, Y], i) => i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y)); ctx.stroke(); });
  if (pts.length) { const [X, Y] = pts[pts.length - 1]; ctx.fillStyle = '#fff'; ctx.shadowColor = col; ctx.shadowBlur = 24; ctx.beginPath(); ctx.arc(X, Y, 9, 0, TAU); ctx.fill(); ctx.shadowBlur = 0; }
  if (o.title) { ctx.globalAlpha = a * clamp((t - o.t0 - .2) / .4); ctx.font = o.titleSize ? `700 ${o.titleSize}px ${COND}` : `600 36px ${MONO}`; ctx.letterSpacing = '7px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = col; ctx.fillText(String(o.title).toUpperCase(), W / 2, y - amp * 1.3 - (o.titleSize ? o.titleSize * .75 : 46)); ctx.letterSpacing = '0px'; ctx.globalAlpha = a; }
  if (!illusBadge(ctx, o, a)) { ctx.font = `600 22px ${MONO}`; ctx.letterSpacing = '4px'; ctx.textAlign = 'right'; ctx.textBaseline = 'top'; ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.fillText(o.label || 'ILLUSTRATION', x0 + sw, y + amp * 1.3 + 14); ctx.letterSpacing = '0px'; }
  ctx.restore();
}
// G('icd', at, title='ICD', lines=[...], label='ILLUSTRATION', cues=[[kelime]]): göğüs silueti, köprücük altında küçük cihaz, kalbe giden ince kablo; rowT[0]'da cihazdan kalbe tek altın darbe.
function heartPath(ctx, s) { ctx.beginPath(); ctx.moveTo(0, s * .32); ctx.bezierCurveTo(-s * .62, -s * .08, -s * .42, -s * .62, 0, -s * .3); ctx.bezierCurveTo(s * .42, -s * .62, s * .62, -s * .08, 0, s * .32); ctx.closePath(); }
function gIcd(ctx, o, t) {
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const ip = t - o.t0, col = ACC(), RT = o.rowT || [], sh = RT[0] != null ? RT[0] : o.t0 + 1.6, cx = W / 2, cy = y + 40, SC_ = o.scale || 1, FS = o.sizes || [46, 30];
  ctx.save(); ctx.globalAlpha = a; const e = easeOut(clamp(ip / .8));
  ctx.save(); ctx.translate(cx, cy); ctx.scale(SC_, SC_); ctx.translate(-cx, -cy);
  ctx.strokeStyle = `rgba(255,255,255,${.5 * e})`; ctx.lineWidth = 5; ctx.fillStyle = 'rgba(255,255,255,.04)';
  ctx.beginPath(); ctx.arc(cx, cy - 330, 92, 0, TAU); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx - 60, cy - 238); ctx.lineTo(cx - 60, cy - 205); ctx.bezierCurveTo(cx - 250, cy - 190, cx - 330, cy - 150, cx - 350, cy - 40); ctx.lineTo(cx - 380, cy + 260); ctx.lineTo(cx + 380, cy + 260); ctx.lineTo(cx + 350, cy - 40); ctx.bezierCurveTo(cx + 330, cy - 150, cx + 250, cy - 190, cx + 60, cy - 205); ctx.lineTo(cx + 60, cy - 238); ctx.fill(); ctx.stroke();
  const hb = 1 + .06 * Math.max(0, Math.sin(t * TAU / .86) ** 16), hx = cx - 40, hy = cy + 40; ctx.save(); ctx.translate(hx, hy); ctx.scale(hb * e, hb * e); heartPath(ctx, 190); ctx.fillStyle = 'rgba(200,16,46,.55)'; ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,.7)'; ctx.lineWidth = 3; ctx.stroke(); ctx.restore();
  const dx = cx + 170, dy = cy - 120, dp = backOut(clamp((ip - .5) / .4));
  const lu = easeInOut(clamp((ip - .8) / .9)); if (lu > 0) { ctx.strokeStyle = hexA(col, .9); ctx.lineWidth = 4; ctx.beginPath(); for (let k = 0; k <= 30; k++) { const s = lu * k / 30, X = (1 - s) ** 2 * dx + 2 * (1 - s) * s * (cx + 110) + s * s * (hx + 30), Y = (1 - s) ** 2 * dy + 2 * (1 - s) * s * (cy - 20) + s * s * (hy + 10); k ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); } ctx.stroke(); }
  if (dp > 0) { ctx.save(); ctx.translate(dx, dy); ctx.scale(dp * (o.dev || 1), dp * (o.dev || 1)); ctx.fillStyle = '#1B1F1D'; rrect(ctx, -48, -34, 96, 68, 20); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.stroke(); ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, 0, 8, 0, TAU); ctx.fill(); ctx.restore(); }
  const pu = clamp((t - sh) / .7); if (pu > 0 && pu < 1) { const s = easeOut(pu), X = (1 - s) ** 2 * dx + 2 * (1 - s) * s * (cx + 110) + s * s * (hx + 30), Y = (1 - s) ** 2 * dy + 2 * (1 - s) * s * (cy - 20) + s * s * (hy + 10); ctx.fillStyle = '#FFF4D6'; ctx.shadowColor = col; ctx.shadowBlur = 30; ctx.beginPath(); ctx.arc(X, Y, 14, 0, TAU); ctx.fill(); ctx.shadowBlur = 0; }
  const ring = clamp((t - sh - .6) / .8); if (ring > 0 && ring < 1) { ctx.strokeStyle = hexA(col, .8 * (1 - ring)); ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(hx, hy, 80 + 120 * ring, 0, TAU); ctx.stroke(); }
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.85)'; ctx.shadowBlur = 16;
  if (o.title) { ctx.globalAlpha = a * dp; ctx.font = `700 ${o.titleSize || 64}px ${COND}`; ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.fillText(String(o.title).toUpperCase(), dx + 70 * (o.dev || 1), dy - 6); ctx.textAlign = 'center'; ctx.globalAlpha = a; }
  ctx.restore(); const ty0 = cy + 260 * SC_ + (o.scale ? 90 : 70);
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.85)'; ctx.shadowBlur = 16;
  (o.lines || []).forEach((ln, i) => { ctx.globalAlpha = a * clamp((ip - .9 - i * .3) / .4); ctx.fillStyle = i ? (o.sizes ? col : 'rgba(255,255,255,.8)') : '#fff'; fitFont(ctx, String(ln).toUpperCase(), i ? (o.sizes ? 700 : 600) : 700, FS[i ? 1 : 0], i && !o.sizes ? MONO : COND, W * (o.sizes ? .9 : .84)); ctx.fillText(String(ln).toUpperCase(), cx, (o.scale ? ty0 : cy + 330) + i * (o.sizes ? FS[0] * 1.25 : 58)); });
  ctx.globalAlpha = a; ctx.shadowBlur = 0; if (!illusBadge(ctx, o, a)) { ctx.font = `600 22px ${MONO}`; ctx.letterSpacing = '4px'; ctx.textAlign = 'right'; ctx.textBaseline = 'top'; ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.fillText(o.label || 'ILLUSTRATION', cx + 380, cy + 272); ctx.letterSpacing = '0px'; }
  ctx.restore();
}
// v1.4.4 ek: disiplin kararı kartı (temsilî). G('ruling', at, head=, date=, items=[...], stamp='BANNED', badge='ILLUSTRATION', cues=[[kelime], ...])
// Okunacak madde metni yok (yalnız gri satırlar); maddeler rowT[i]'de (söylendiği an) sırayla gelir, damga rowT[items.length]'te iner. Sarsıntı/flaş yok.
function gRuling(ctx, o, t) {
  const W = FORMAT.w, a = lifeA(o, t); if (a <= 0) return; const y = slotY(o, 'mid'), IT = o.items || [], RT = o.rowT || [], col = ACC(), ip = t - o.t0, cw = W * .86, chh = 300 + IT.length * 118, x0 = (W - cw) / 2, y0 = y - chh / 2;
  ctx.save(); ctx.globalAlpha = a * easeOut(clamp(ip / .4)); const e = easeOut(clamp(ip / .6));
  ctx.save(); ctx.translate(0, 40 * (1 - e)); ctx.shadowColor = 'rgba(0,0,0,.75)'; ctx.shadowBlur = 40; ctx.fillStyle = 'rgba(14,16,15,.9)'; rrect(ctx, x0, y0, cw, chh, 22); ctx.fill(); ctx.shadowBlur = 0; ctx.strokeStyle = hexA(col, .7); ctx.lineWidth = 3; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = col; ctx.font = `600 ${o.headSize || 34}px ${MONO}`; ctx.letterSpacing = '5px'; fitFont(ctx, String(o.head || '').toUpperCase(), 600, o.headSize || 34, MONO, cw * .9); ctx.fillText(String(o.head || '').toUpperCase(), W / 2, y0 + 62);
  if (o.date) { ctx.fillStyle = 'rgba(255,255,255,.8)'; ctx.font = `600 30px ${MONO}`; ctx.fillText(String(o.date).toUpperCase(), W / 2, y0 + 110); } ctx.letterSpacing = '0px';
  ctx.strokeStyle = hexA(col, .45); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x0 + 40, y0 + 145); ctx.lineTo(x0 + cw - 40, y0 + 145); ctx.stroke();
  [.92, .78, .86].forEach((f, i) => { const lw = (cw - 120) * f * easeOut(clamp((ip - .15 - i * .08) / .5)); ctx.fillStyle = 'rgba(255,255,255,.16)'; rrect(ctx, x0 + 60, y0 + 175 + i * 30, lw, 12, 6); ctx.fill(); });
  IT.forEach((it, i) => { const at = RT[i] != null ? RT[i] : o.t0 + .5 + i * .6, p = easeOut(clamp((t - at + .1) / .35)); if (p <= 0) return; const yy = y0 + 300 + i * 118;
    ctx.globalAlpha = a * p; ctx.fillStyle = col; ctx.fillRect(x0 + 56, yy - 34, 10, 68); ctx.textAlign = 'left'; ctx.fillStyle = '#fff'; fitFont(ctx, String(it).toUpperCase(), 700, o.size || 76, COND, cw - 150); ctx.fillText(String(it).toUpperCase(), x0 + 92 - 30 * (1 - p), yy + 3); });
  ctx.restore();
  const st = RT[IT.length]; if (o.stamp && st != null) { const p = clamp((t - st) / .3); if (p > 0) { const sc = lerp(1.5, 1, easeOut(p)); ctx.save(); ctx.globalAlpha = a * Math.min(1, p * 1.5) * .92; ctx.translate(x0 + cw - 190, y0 + chh - 70); ctx.rotate(-.14); ctx.scale(sc, sc);
    ctx.strokeStyle = o.stampColor || '#C8102E'; ctx.lineWidth = 7; rrect(ctx, -165, -52, 330, 104, 10); ctx.stroke(); ctx.lineWidth = 2.5; rrect(ctx, -152, -40, 304, 80, 6); ctx.stroke(); ctx.fillStyle = o.stampColor || '#C8102E'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; fitFont(ctx, String(o.stamp).toUpperCase(), 700, 64, COND, 280); ctx.letterSpacing = '6px'; ctx.fillText(String(o.stamp).toUpperCase(), 0, 4); ctx.letterSpacing = '0px'; ctx.restore(); } }
  if (o.badge) illusBadge(ctx, o, a);
  ctx.restore();
}
const GKIND = { table: gTable, streak: gStreak, final: gFinal, icons: gIcons, score: gScore, clock: gClock, versus: gVersus, stats: gStats, career: gCareer, timeline: gCareer, trophy: gTrophy, player: gPlayer, tactic: gTactic, transfer: gTransfer, pact: gPact, ekg: gEkg, icd: gIcd, cpr: gCpr, ruling: gRuling };
const GBOX = { score: [-.065, .085], clock: [-.15, .19], versus: [-.16, .16], stats: [-.2, .2], career: [-.1, .1], timeline: [-.1, .1], trophy: [-.21, .2], player: [-.13, .13], tactic: [-.24, .23], transfer: [-.2, .14], table: [-.23, .2], streak: [-.13, .15], final: [-.21, .21], icons: [-.2, .2], pact: [-.22, .18], ekg: [-.11, .11], icd: [-.24, .24], cpr: [-.24, .3], ruling: [-.2, .2] };
const SDRAW = { k: kText, num: nText, lt: lowerThird, g: (ctx, o, t, sc) => { const b = GBOX[o.kind] || [-.15, .15], y = slotY(o, o.kind === 'score' ? 'score' : 'mid'); if (lifeA(o, t) > 0) occ(FORMAT.w * .05, y + b[0] * FORMAT.h, FORMAT.w * .95, y + b[1] * FORMAT.h);
  (GKIND[o.kind] || (() => WARN.add('bilinmeyen grafik: ' + o.kind)))(ctx, o, t, sc); } };

// ---------------- altyazı ----------------
function drawCaptions(ctx, t) {
  if (typeof CAPS === 'undefined' || !CAPS.length) return; if (typeof ENDCARD !== 'undefined' && ENDCARD && t >= ENDCARD.t0) return;
  let i = -1; for (let k = 0; k < CAPS.length; k++) { const n = CAPS[k + 1]; if (t >= CAPS[k].s - .06 && t < (n ? Math.min(n.s - .06, CAPS[k].e + .45) : CAPS[k].e + .45)) { i = k; break; } } if (i < 0) return;
  if (CAPS[i].hide) return;   // v1.4: aynı sözler ekranda büyük başlık olarak var
  const C = CAPS[i], cs = Object.assign({ style: 'box', anim: 'pop', size: .064, upper: true }, LK.captions || {}), W = FORMAT.w, H = FORMAT.h, acc = cs.highlight || ACC();
  let fs = W * cs.size; const maxW = W * SAFE.capMaxW, up = s => cs.upper ? s.toUpperCase() : s;
  ctx.save(); ctx.font = `700 ${fs}px ${COND}`; ctx.letterSpacing = (fs * .015) + 'px';
  const widths = C.lines.map(L => ctx.measureText(up(L.map(w => w.w).join(' '))).width), mw = Math.max(...widths);
  if (mw > maxW) { fs *= maxW / mw; ctx.font = `700 ${fs}px ${COND}`; if (fs < W * .045) WARN.add('altyazı çok uzun: ' + C.lines.map(L => L.map(w => w.w).join(' ')).join(' / ')); }
  const lh = fs * 1.22, n = C.lines.length, bh = (n * lh) / H, cands = n > 1 ? [SAFE.capY, .69, .645] : [SAFE.capY, .772, .69, .645];
  const live = OCC.filter(r => r[2] > .12 && r[0] < .88), hit = cy_ => live.some(r => r[1] < cy_ + bh / 2 + .01 && r[3] > cy_ - bh / 2 - .01);
  const ov = cy_ => live.reduce((s, r) => s + Math.max(0, Math.min(r[3], cy_ + bh / 2 + .01) - Math.max(r[1], cy_ - bh / 2 - .01)), 0);
  let capY = cands.find(c => !hit(c)); if (capY == null) { capY = [...cands, .80].sort((p, q) => ov(p) - ov(q))[0]; WARN.add('altyazı yerleşecek boş alan bulamadı, en az çakışan yuva (' + t.toFixed(1) + ' sn)'); }
  const cy = H * capY, y0 = cy - (n - 1) * lh / 2, u = clamp((t - C.s + .06) / .14), k = cs.anim === 'pop' ? lerp(.86, 1, backOut(u)) : 1;
  ctx.globalAlpha = cs.anim === 'fade' ? smooth(u) : clamp(u * 2.5); ctx.translate(W * SAFE.capCx, cy); ctx.scale(k, k); ctx.translate(-W * SAFE.capCx, -cy); ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  C.lines.forEach((L, li) => {
    const sp = ctx.measureText(' ').width + fs * .14, ws = L.map(w => ctx.measureText(up(w.w)).width), tw = ws.reduce((a, b) => a + b, 0) + sp * (L.length - 1), y = y0 + li * lh; let x = W * SAFE.capCx - tw / 2;
    if (cs.style === 'box') { ctx.fillStyle = 'rgba(0,0,0,.66)'; rrect(ctx, x - fs * .32, y - fs * .62, tw + fs * .64, fs * 1.2, fs * .16); ctx.fill(); }
    L.forEach((w, wi) => { const spoken = t >= w.s - .03, active = spoken && t < w.e + .05; if (cs.anim === 'type' && !spoken) { x += ws[wi] + sp; return; }
      ctx.save(); const col = w.h ? acc : '#FFFFFF'; ctx.globalAlpha *= spoken ? 1 : .55;
      if (cs.style !== 'box') { ctx.lineJoin = 'round'; ctx.lineWidth = fs * .17; ctx.strokeStyle = 'rgba(0,0,0,.92)'; ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = fs * .25; ctx.strokeText(up(w.w), x, y); ctx.shadowColor = 'transparent'; }
      if (active && cs.anim === 'pop') { ctx.translate(x + ws[wi] / 2, y); ctx.scale(1.06, 1.06); ctx.translate(-(x + ws[wi] / 2), -y); }
      ctx.fillStyle = col; ctx.fillText(up(w.w), x, y); ctx.restore(); x += ws[wi] + sp; });
  });
  ctx.restore();
}

// ---------------- marka: küçük logo + kapanış kartı ----------------
function drawBrandBug(ctx, t) {
  if (typeof ENDCARD !== 'undefined' && ENDCARD && t >= ENDCARD.t0) return; const W = FORMAT.w, H = FORMAT.h, a = clamp((t - .4) / .5) * .85; if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.font = `600 ${Math.round(W * .03)}px ${CINZEL}`; ctx.letterSpacing = (W * .006) + 'px'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 12; ctx.fillStyle = GOLD; ctx.fillText('FOOTIGMA', W * .065, H * .072); ctx.restore();
}
function drawEndcard(ctx, t) { // v1.4: slogan söylendiği an açılır; logo + slogan (kelime kelime) + soru + çağrı; toplam ~3-4 sn
  if (typeof ENDCARD === 'undefined' || !ENDCARD || t < ENDCARD.t0) return; const E = ENDCARD, W = FORMAT.w, H = FORMAT.h, u = clamp((t - E.t0) / .3), lg = IMG.__logo, acc = ACC();
  ctx.save(); ctx.globalAlpha = smooth(u); const g = ctx.createRadialGradient(W / 2, H * .36, W * .05, W / 2, H * .5, H * .75); g.addColorStop(0, '#11301F'); g.addColorStop(1, '#030605'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const ly = E.q ? H * .3 : H * .4, lw = W * (E.q ? .6 : .74);
  if (lg && lg.naturalWidth) { const s = lw / lg.naturalWidth * (1 + .03 * clamp((t - E.t0) / 4)), w = lg.naturalWidth * s, h = lg.naturalHeight * s; ctx.save(); ctx.beginPath(); ctx.arc(W / 2, ly, w * .5, 0, TAU); ctx.clip(); ctx.globalCompositeOperation = 'lighten'; ctx.drawImage(lg, W / 2 - w / 2, ly - h / 2, w, h); ctx.restore(); }
  else { ctx.font = `700 ${W * .1}px ${CINZEL}`; ctx.textAlign = 'center'; ctx.fillStyle = GOLD; ctx.fillText('FOOTIGMA', W / 2, ly); }
  const words = (E.slogan || 'Every legend hides a story').toUpperCase().split(' '); ctx.font = `600 ${Math.round(W * .043)}px ${CINZEL}`; ctx.letterSpacing = (W * .007) + 'px'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  const sp = ctx.measureText(' ').width, ws = words.map(w => ctx.measureText(w).width), tw = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1); let x = W / 2 - tw / 2; const sy = ly + lw * .46;
  words.forEach((w, i) => { const at = E.say ? E.say[i] : E.t0 + .3 + i * .12, v = clamp((t - at + .05) / .25); ctx.globalAlpha = smooth(u) * v; ctx.fillStyle = '#E9D3A1'; ctx.fillText(w, x, sy + (1 - v) * 10); x += ws[i] + sp; });
  if (E.q) { const v = clamp((t - (E.qT || E.t0 + 1.0) + .05) / .25); if (v > 0) { ctx.globalAlpha = v; ctx.textAlign = 'center'; ctx.letterSpacing = '0px'; const q = E.q.toUpperCase(), fs = fitFont(ctx, q, 700, Math.round(W * .11), COND, W * .86);
      ctx.save(); ctx.translate(W / 2, H * .66); ctx.scale(lerp(1.2, 1, backOut(v)), lerp(1.2, 1, backOut(v))); ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 24; ctx.fillStyle = '#FFFFFF'; ctx.fillText(q, 0, 0); ctx.restore();
      if (E.cta) { const c = clamp((t - (E.qT || E.t0 + 1.0) - .45) / .25); ctx.globalAlpha = c; ctx.font = `600 ${Math.round(W * .032)}px ${MONO}`; ctx.letterSpacing = (W * .006) + 'px'; const ct = E.cta.toUpperCase().replace(/[.!]$/, ''), cw = ctx.measureText(ct).width; ctx.fillStyle = acc; rrect(ctx, W / 2 - cw / 2 - 30, H * .735 - 34, cw + 60, 68, 34); ctx.fill(); ctx.fillStyle = '#0B0B0B'; ctx.fillText(ct, W / 2, H * .735 + 2); } } }
  ctx.restore();
}
// profil renk tonu + vinyet (dünya ve çekim sahnelerinin hepsine)
function finishGrade(ctx) {
  const W = FORMAT.w, H = FORMAT.h, gr = LK.grade || {}, vg = LK.vignette != null ? LK.vignette : .72;
  if (gr.tint && gr.tint !== 'rgba(0,0,0,0)') { ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = gr.tint; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over'; }
  const v = ctx.createRadialGradient(W / 2, H * .47, Math.min(W, H) * .34, W / 2, H / 2, Math.hypot(W, H) * .56); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${vg})`); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
}
