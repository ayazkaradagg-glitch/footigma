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
  } else if (L === 'pan') {
    if (gradedImg(S.img, sc)) panDraw(ctx, S.img, sc, S.f || [.5, .4], K, u, W, H); else bgGradient(ctx, sc, t);
    scrims(ctx, .45, .8);
  } else if (L === 'blur' || L === 'parallax') {
    const bgk = L === 'parallax' && sc.img2 ? sc.img2 : S.img, bsrc = L === 'parallax' ? softImg(bgk, sc) : blurImg(bgk, sc, .5), src = gradedImg(S.img, sc);
    if (bsrc) { const p = L === 'parallax' ? 2.2 : 1; cover(ctx, bsrc, 0, 0, W, H, [.5, .5], (L === 'parallax' ? 1.18 : 1.25) + (K.z - 1) * p, K.dx * p * 1.5 - (L === 'parallax' ? .03 * (u - .5) : 0), K.dy * p);
      if (L === 'parallax') { ctx.fillStyle = 'rgba(0,0,0,.38)'; ctx.fillRect(0, 0, W, H); } } else bgGradient(ctx, sc, t);
    if (src) {
      const maxH = H * (L === 'parallax' ? .56 : .6), [cw, ch] = contain(src, W * (L === 'parallax' ? .86 : .94), maxH), zf = L === 'parallax' ? 1 + (K.z - 1) * .5 : K.z * .985 + .015;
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
    const vs = clamp((t - sc.t - .35) / .4); if (vs > 0) { ctx.save(); ctx.translate(W * .78, hh); ctx.scale(backOut(vs), backOut(vs)); ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(0, 0, 78, 0, TAU); ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.stroke(); ctx.fillStyle = GOLD; ctx.font = `700 70px ${COND}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('VS', 0, 4); ctx.restore(); }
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
  if (sc.climax) climaxFx(ctx, t, sc);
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
  { let mw = 0; for (const s of lines) mw = Math.max(mw, ctx.measureText(s.replace(/\*/g, '')).width); occ(W / 2 - mw / 2 - 20, y0 - fs * .62, W / 2 + mw / 2 + 20, y0 + (lines.length - 1) * lh * (fs / size) + fs * .62 + (o.sub ? size * .4 : 0)); }
  if (o.sub) { const u = clamp((t - o.t0 - .25) / .3); if (u > 0) { ctx.globalAlpha = a * u; ctx.font = `600 ${Math.round(size * .26)}px ${MONO}`; ctx.letterSpacing = (size * .05) + 'px'; ctx.fillStyle = acc; ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = 16; ctx.fillText(o.sub, W / 2, y0 + lines.length * lh * (fs / size) - lh * .2); } }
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
function gTrophy(ctx, o, t) {
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const u = clamp((t - o.t0) / .7), e = backOut(u), s = 1.25;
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
function gTable(ctx, o, t) { // lig tablosu: rows=[[sıra, takım, puan], ...], hl = vurgulanan satır, frm = vurgulanan satırın başladığı sıra (hareket)
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const R = o.rows || [], rh = 82, w = W * .84, top = y - R.length * rh / 2, hl = o.hl != null ? o.hl : -1;
  ctx.save(); ctx.globalAlpha = a; ctx.textBaseline = 'middle';
  if (o.title) { ctx.font = `600 34px ${MONO}`; ctx.letterSpacing = '5px'; ctx.textAlign = 'left'; ctx.fillStyle = ACC(); ctx.fillText(o.title.toUpperCase(), W / 2 - w / 2, top - 46); ctx.letterSpacing = '0px'; }
  R.forEach((r, i) => { const e = easeOut(clamp((t - o.t0 - i * .07) / .4)); let yy = top + i * rh;
    if (i === hl && o.frm != null) yy = lerp(top + (o.frm - (R[0][0] || 1)) * rh, yy, easeInOut(clamp((t - o.t0 - .6) / 1.0)));
    const x = W / 2 - w / 2 + (1 - e) * 60; ctx.globalAlpha = a * e; ctx.fillStyle = i === hl ? hexA(ACC(), .92) : (i % 2 ? 'rgba(20,20,22,.86)' : 'rgba(30,30,34,.86)'); ctx.fillRect(x, yy, w, rh - 6);
    ctx.fillStyle = i === hl ? '#0B0B0B' : '#fff'; ctx.font = `700 44px ${COND}`; ctx.textAlign = 'left'; ctx.fillText(String(r[0]), x + 24, yy + rh / 2 - 2); fitFont(ctx, String(r[1]).toUpperCase(), 700, 44, COND, w * .6); ctx.fillText(String(r[1]).toUpperCase(), x + 110, yy + rh / 2 - 2);
    if (r[2] != null) { ctx.font = `700 44px ${COND}`; ctx.textAlign = 'right'; ctx.fillText(String(r[2]), x + w - 24, yy + rh / 2 - 2); } });
  ctx.restore();
}
function gStreak(ctx, o, t) { // seri: n kutu sırayla yanar (ör. 11 maç üst üste); sayı yalnızca seri tamamlanınca yazılır
  const W = FORMAT.w, y = slotY(o, 'mid'), a = lifeA(o, t); if (a <= 0) return; const n = o.n || 5, per = Math.min(6, n), rows = Math.ceil(n / per), s = Math.min(120, W * .8 / per - 18), dur = o.dur || Math.min(1.8, .14 * n);
  ctx.save(); ctx.globalAlpha = a; const x0 = W / 2 - (per * (s + 18) - 18) / 2, y0 = y - rows * (s + 18) / 2;
  for (let i = 0; i < n; i++) { const r = Math.floor(i / per), c = i % per, on = clamp((t - o.t0 - .2 - i * dur / n) / .15), x = x0 + c * (s + 18), yy = y0 + r * (s + 18);
    ctx.fillStyle = 'rgba(255,255,255,.1)'; rrect(ctx, x, yy, s, s, 14); ctx.fill(); if (on > 0) { ctx.save(); ctx.translate(x + s / 2, yy + s / 2); ctx.scale(lerp(1.3, 1, easeOut(on)), lerp(1.3, 1, easeOut(on))); ctx.fillStyle = ACC(); ctx.globalAlpha *= on; rrect(ctx, -s / 2, -s / 2, s, s, 14); ctx.fill(); ctx.fillStyle = '#0B0B0B'; ctx.beginPath(); ctx.arc(0, 0, s * .22, 0, TAU); ctx.fill(); ctx.restore(); } }
  const done = clamp((t - o.t0 - .25 - dur) / .3); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.9)'; ctx.shadowBlur = 20;
  if (done > 0) { ctx.globalAlpha = a * done; ctx.fillStyle = '#fff'; fitFont(ctx, (o.label || String(n)).toUpperCase(), 700, 120, COND, W * .86); ctx.fillText((o.label || String(n)).toUpperCase(), W / 2, y0 - 90); }
  if (o.sub) { ctx.globalAlpha = a * clamp((t - o.t0 - .3) / .3); ctx.font = `600 32px ${MONO}`; ctx.letterSpacing = '4px'; ctx.fillStyle = ACC(); ctx.fillText(o.sub, W / 2, y0 + rows * (s + 18) + 40); }
  ctx.restore();
}
const GKIND = { table: gTable, streak: gStreak, score: gScore, clock: gClock, versus: gVersus, stats: gStats, career: gCareer, timeline: gCareer, trophy: gTrophy, player: gPlayer, tactic: gTactic, transfer: gTransfer };
const GBOX = { score: [-.065, .085], clock: [-.15, .19], versus: [-.16, .16], stats: [-.2, .2], career: [-.1, .1], timeline: [-.1, .1], trophy: [-.21, .2], player: [-.13, .13], tactic: [-.24, .23], transfer: [-.2, .14], table: [-.2, .2], streak: [-.12, .14] };
const SDRAW = { k: kText, num: nText, lt: lowerThird, g: (ctx, o, t, sc) => { const b = GBOX[o.kind] || [-.15, .15], y = slotY(o, o.kind === 'score' ? 'score' : 'mid'); if (lifeA(o, t) > 0) occ(FORMAT.w * .05, y + b[0] * FORMAT.h, FORMAT.w * .95, y + b[1] * FORMAT.h);
  (GKIND[o.kind] || (() => WARN.add('bilinmeyen grafik: ' + o.kind)))(ctx, o, t, sc); } };

// ---------------- altyazı ----------------
function drawCaptions(ctx, t) {
  if (typeof CAPS === 'undefined' || !CAPS.length) return; if (typeof ENDCARD !== 'undefined' && ENDCARD && t >= ENDCARD.t0) return;
  let i = -1; for (let k = 0; k < CAPS.length; k++) { const n = CAPS[k + 1]; if (t >= CAPS[k].s - .06 && t < (n ? Math.min(n.s - .06, CAPS[k].e + .45) : CAPS[k].e + .45)) { i = k; break; } } if (i < 0) return;
  const C = CAPS[i], cs = Object.assign({ style: 'box', anim: 'pop', size: .064, upper: true }, LK.captions || {}), W = FORMAT.w, H = FORMAT.h, acc = cs.highlight || ACC();
  let fs = W * cs.size; const maxW = W * SAFE.capMaxW, up = s => cs.upper ? s.toUpperCase() : s;
  ctx.save(); ctx.font = `700 ${fs}px ${COND}`; ctx.letterSpacing = (fs * .015) + 'px';
  const widths = C.lines.map(L => ctx.measureText(up(L.map(w => w.w).join(' '))).width), mw = Math.max(...widths);
  if (mw > maxW) { fs *= maxW / mw; ctx.font = `700 ${fs}px ${COND}`; if (fs < W * .045) WARN.add('altyazı çok uzun: ' + C.lines.map(L => L.map(w => w.w).join(' ')).join(' / ')); }
  const lh = fs * 1.22, n = C.lines.length, bh = (n * lh) / H, cands = n > 1 ? [SAFE.capY, .69, .645] : [SAFE.capY, .772, .69, .645];
  const live = OCC.filter(r => r[2] > .12 && r[0] < .88), hit = cy_ => live.some(r => r[1] < cy_ + bh / 2 + .01 && r[3] > cy_ - bh / 2 - .01);
  let capY = cands.find(c => !hit(c)); if (capY == null) { capY = SAFE.capY; WARN.add('altyazı yerleşecek boş alan bulamadı (' + t.toFixed(1) + ' sn)'); }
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
function drawEndcard(ctx, t) { // v1.3: slogan söylendiği an açılır; logo + slogan (kelime kelime) + soru + çağrı; toplam ~4-5 sn
  if (typeof ENDCARD === 'undefined' || !ENDCARD || t < ENDCARD.t0) return; const E = ENDCARD, W = FORMAT.w, H = FORMAT.h, u = clamp((t - E.t0) / .3), lg = IMG.__logo, acc = ACC();
  ctx.save(); ctx.globalAlpha = smooth(u); const g = ctx.createRadialGradient(W / 2, H * .36, W * .05, W / 2, H * .5, H * .75); g.addColorStop(0, '#11301F'); g.addColorStop(1, '#030605'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const ly = E.q ? H * .3 : H * .4, lw = W * (E.q ? .6 : .74);
  if (lg && lg.naturalWidth) { const s = lw / lg.naturalWidth * (1 + .03 * clamp((t - E.t0) / 4)), w = lg.naturalWidth * s, h = lg.naturalHeight * s; ctx.save(); ctx.beginPath(); ctx.arc(W / 2, ly, w * .5, 0, TAU); ctx.clip(); ctx.globalCompositeOperation = 'lighten'; ctx.drawImage(lg, W / 2 - w / 2, ly - h / 2, w, h); ctx.restore(); }
  else { ctx.font = `700 ${W * .1}px ${CINZEL}`; ctx.textAlign = 'center'; ctx.fillStyle = GOLD; ctx.fillText('FOOTIGMA', W / 2, ly); }
  const words = (E.slogan || 'Every legend hides a story').toUpperCase().split(' '); ctx.font = `600 ${Math.round(W * .043)}px ${CINZEL}`; ctx.letterSpacing = (W * .007) + 'px'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  const sp = ctx.measureText(' ').width, ws = words.map(w => ctx.measureText(w).width), tw = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1); let x = W / 2 - tw / 2; const sy = ly + lw * .46;
  words.forEach((w, i) => { const at = E.say ? E.say[i] : E.t0 + .3 + i * .12, v = clamp((t - at + .05) / .25); ctx.globalAlpha = smooth(u) * v; ctx.fillStyle = '#E9D3A1'; ctx.fillText(w, x, sy + (1 - v) * 10); x += ws[i] + sp; });
  if (E.q) { const v = clamp((t - (E.qT || E.t0 + 1.5) + .05) / .3); if (v > 0) { ctx.globalAlpha = v; ctx.textAlign = 'center'; ctx.letterSpacing = '0px'; const q = E.q.toUpperCase(), fs = fitFont(ctx, q, 700, Math.round(W * .11), COND, W * .86);
      ctx.save(); ctx.translate(W / 2, H * .66); ctx.scale(lerp(1.2, 1, backOut(v)), lerp(1.2, 1, backOut(v))); ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 24; ctx.fillStyle = '#FFFFFF'; ctx.fillText(q, 0, 0); ctx.restore();
      if (E.cta) { const c = clamp((t - (E.qT || 0) - .8) / .3); ctx.globalAlpha = c; ctx.font = `600 ${Math.round(W * .032)}px ${MONO}`; ctx.letterSpacing = (W * .006) + 'px'; const ct = E.cta.toUpperCase().replace(/[.!]$/, ''), cw = ctx.measureText(ct).width; ctx.fillStyle = acc; rrect(ctx, W / 2 - cw / 2 - 30, H * .735 - 34, cw + 60, 68, 34); ctx.fill(); ctx.fillStyle = '#0B0B0B'; ctx.fillText(ct, W / 2, H * .735 + 2); } } }
  ctx.restore();
}
// profil renk tonu + vinyet (dünya ve çekim sahnelerinin hepsine)
function finishGrade(ctx) {
  const W = FORMAT.w, H = FORMAT.h, gr = LK.grade || {}, vg = LK.vignette != null ? LK.vignette : .72;
  if (gr.tint && gr.tint !== 'rgba(0,0,0,0)') { ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = gr.tint; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over'; }
  const v = ctx.createRadialGradient(W / 2, H * .47, Math.min(W, H) * .34, W / 2, H / 2, Math.hypot(W, H) * .56); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${vg})`); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
}
