import json
import os

ROOT = '/tmp/pos_syifa_review/POS-Syifa/video-demo'
COMP_DIR = os.path.join(ROOT, 'compositions')
os.makedirs(COMP_DIR, exist_ok=True)

with open(os.path.join(ROOT, 'assets', 'timings.json'), encoding='utf-8') as f:
    TIMINGS = json.load(f)

SHARED_CSS = r"""
@font-face {
  font-family: 'Plus Jakarta Sans';
  src: url('file:///usr/share/fonts/truetype/remy-style-packs/PlusJakartaSans-Regular.ttf') format('truetype');
  font-weight: 400 600;
  font-style: normal;
}
@font-face {
  font-family: 'Plus Jakarta Sans';
  src: url('file:///usr/share/fonts/truetype/remy-style-packs/PlusJakartaSans-Bold.ttf') format('truetype');
  font-weight: 700 800;
  font-style: normal;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  font-family: 'Plus Jakarta Sans', sans-serif;
  background: radial-gradient(circle at 50% 18%, #F8FAFC 0%, #E2E8F0 100%);
  color: #0F172A;
  -webkit-font-smoothing: antialiased;
}
.stage {
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
}
.progress-track {
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 10px;
  background: rgba(15, 23, 42, 0.08);
  z-index: 60;
}
.progress-bar {
  height: 100%;
  width: 0%;
  background: #0F766E;
}
.top-pill {
  position: absolute;
  top: 34px;
  left: 50%;
  transform: translateX(-50%);
  background: #FFFFFF;
  border: 2px solid #E2E8F0;
  border-radius: 999px;
  padding: 12px 28px;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 26px;
  font-weight: 700;
  color: #0F172A;
  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
  z-index: 50;
  white-space: nowrap;
}
.top-pill .ep-dot {
  width: 14px; height: 14px;
  border-radius: 999px;
  background: #0F766E;
}
.camera-wrap {
  position: absolute;
  top: 126px;
  left: 0;
  width: 1080px;
  height: 1490px;
  display: flex;
  align-items: center;
  justify-content: center;
  transform-origin: 50% 50%;
}
.phone-frame {
  position: relative;
  width: 780px;
  height: 1370px;
  background: #F8FAFC;
  border-radius: 56px;
  border: 14px solid #0F172A;
  box-shadow: 0 32px 72px rgba(15, 23, 42, 0.18);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}
.status-bar {
  height: 44px;
  background: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32px;
  font-size: 20px;
  font-weight: 700;
  color: #0F172A;
}
.app-bar {
  height: 86px;
  background: #FFFFFF;
  border-bottom: 2px solid #E2E8F0;
  padding: 0 26px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.app-title { font-size: 32px; font-weight: 800; color: #0F172A; }
.conn-chip {
  padding: 8px 18px;
  border-radius: 999px;
  font-size: 20px;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 8px;
}
.conn-online { background: rgba(16, 185, 129, 0.15); color: #0F766E; }
.conn-offline { background: #FEF3C7; color: #92400E; }
.conn-dot { width: 10px; height: 10px; border-radius: 999px; background: currentColor; }
.screen-body {
  flex: 1;
  position: relative;
  padding: 20px 22px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  overflow: hidden;
}
.bottom-nav {
  height: 112px;
  background: #FFFFFF;
  border-top: 2px solid #E2E8F0;
  display: flex;
  align-items: center;
  justify-content: space-around;
  padding: 0 10px;
}
.nav-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 5px;
  font-size: 17px;
  font-weight: 700;
  color: #475569;
  width: 132px;
}
.nav-item.active { color: #0F766E; }
.nav-item.active-sky { color: #0369A1; }
.nav-item.active-amber { color: #92400E; }
.nav-scan {
  width: 96px; height: 70px;
  border-radius: 18px;
  background: #0F766E;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 21px;
  letter-spacing: 0.5px;
  font-weight: 800;
}
.card {
  background: #FFFFFF;
  border: 2px solid #E2E8F0;
  border-radius: 20px;
  padding: 18px 20px;
}
.tabular { font-variant-numeric: tabular-nums; font-weight: 800; }
.btn-primary {
  background: #0F766E;
  color: #FFFFFF;
  border-radius: 16px;
  padding: 18px 24px;
  font-size: 24px;
  font-weight: 800;
  text-align: center;
}
.btn-sky { background: #0369A1; color: #FFFFFF; border-radius: 16px; padding: 18px 24px; font-size: 24px; font-weight: 800; text-align: center; }
.btn-amber { background: #92400E; color: #FFFFFF; border-radius: 16px; padding: 18px 24px; font-size: 24px; font-weight: 800; text-align: center; }
.btn-outline {
  background: #FFFFFF;
  border: 2px solid #CBD5E1;
  color: #0F172A;
  border-radius: 16px;
  padding: 16px 20px;
  font-size: 22px;
  font-weight: 700;
  text-align: center;
}
.highlight-ring {
  box-shadow: 0 0 0 6px rgba(15, 118, 110, 0.35), 0 10px 28px rgba(15, 118, 110, 0.18);
  border-color: #0F766E !important;
}
.highlight-sky {
  box-shadow: 0 0 0 6px rgba(2, 132, 199, 0.35), 0 10px 28px rgba(2, 132, 199, 0.18);
  border-color: #0369A1 !important;
}
.highlight-amber {
  box-shadow: 0 0 0 6px rgba(217, 119, 6, 0.35), 0 10px 28px rgba(217, 119, 6, 0.18);
  border-color: #92400E !important;
}
.spotlight-dim {
  position: absolute;
  inset: 0;
  background: rgba(15, 23, 42, 0.48);
  opacity: 0;
  pointer-events: none;
  z-index: 20;
}
.sheet-overlay {
  position: absolute;
  left: 0; right: 0; bottom: 0;
  background: #FFFFFF;
  border-top-left-radius: 32px;
  border-top-right-radius: 32px;
  border-top: 3px solid #E2E8F0;
  padding: 26px 26px 34px;
  box-shadow: 0 -20px 50px rgba(15, 23, 42, 0.22);
  z-index: 30;
  transform: translateY(105%);
}
.tap-ripple {
  position: absolute;
  width: 96px;
  height: 96px;
  border-radius: 999px;
  border: 6px solid #0F766E;
  background: rgba(16, 185, 129, 0.25);
  transform: translate(-50%, -50%) scale(0.2);
  opacity: 0;
  pointer-events: none;
  z-index: 70;
}
.arrow-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 65;
}
.bumper {
  position: absolute;
  inset: 0;
  background: linear-gradient(160deg, #0F766E 0%, #0D5C56 100%);
  color: #FFFFFF;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 64px;
  text-align: center;
  z-index: 90;
}
.bumper-badge {
  background: rgba(255, 255, 255, 0.16);
  border: 2px solid rgba(255, 255, 255, 0.35);
  border-radius: 999px;
  padding: 12px 30px;
  font-size: 28px;
  font-weight: 800;
  letter-spacing: 0.5px;
  margin-bottom: 28px;
}
.bumper-title {
  font-size: 74px;
  font-weight: 800;
  line-height: 1.12;
  margin-bottom: 20px;
}
.bumper-sub {
  font-size: 32px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.9);
  max-width: 820px;
  line-height: 1.4;
}
.caption-box {
  position: absolute;
  left: 48px;
  right: 48px;
  bottom: 62px;
  min-height: 150px;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  z-index: 80;
  pointer-events: none;
}
.caption-line {
  display: inline-flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px 14px;
  background: rgba(15, 23, 42, 0.78);
  padding: 18px 28px;
  border-radius: 24px;
  box-shadow: 0 12px 32px rgba(15, 23, 42, 0.35);
}
.cap-word {
  font-size: 42px;
  font-weight: 800;
  color: #FFFFFF;
  text-shadow: 0 3px 8px rgba(0,0,0,0.6);
  display: inline-block;
  transform-origin: center;
}
.cap-word.active {
  color: #FACC15;
  transform: scale(1.08);
}
.cap-word.active-em {
  color: #10B981;
  transform: scale(1.08);
}
"""

SHARED_JS = r"""
function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
function prog(t, t0, t1) { return clamp((t - t0) / Math.max(0.001, t1 - t0), 0, 1); }
function easeOut(x) { return 1 - Math.pow(1 - clamp(x, 0, 1), 3); }
function easeInOut(x) {
  x = clamp(x, 0, 1);
  return x < 0.5 ? 4*x*x*x : 1 - Math.pow(-2*x + 2, 3)/2;
}
function formatRp(n) {
  const neg = n < 0 ? '-' : '';
  const s = Math.round(Math.abs(n)).toString();
  let out = '';
  for (let i = 0; i < s.length; i++) {
    const fromEnd = s.length - i;
    out += s[i];
    if (fromEnd > 1 && fromEnd % 3 === 1) out += '.';
  }
  return neg + 'Rp' + out;
}
function renderCaption(t, words, altEmerald) {
  const box = document.getElementById('caption-box');
  if (!box) return;
  let activeIdx = -1;
  for (let i = 0; i < words.length; i++) {
    if (t >= words[i].start && t < words[i].end) { activeIdx = i; break; }
  }
  if (activeIdx < 0) {
    box.style.opacity = '0';
    return;
  }
  const chunkSize = 4;
  const chunkStart = Math.floor(activeIdx / chunkSize) * chunkSize;
  const chunk = words.slice(chunkStart, Math.min(words.length, chunkStart + chunkSize));
  box.style.opacity = '1';
  const activeCls = altEmerald ? 'active-em' : 'active';
  box.innerHTML = '<div class="caption-line">' + chunk.map((w, j) => {
    const isAct = (chunkStart + j) === activeIdx;
    return `<span class="cap-word ${isAct ? activeCls : ''}">${w.word}</span>`;
  }).join('') + '</div>';
}
function setDynamicArrow(el, d, ap, op) {
  if (!el) return;
  if (op <= 0.001) { el.style.opacity = '0'; return; }
  el.setAttribute('d', d);
  const len = Math.max(1, el.getTotalLength());
  el.setAttribute('stroke-dasharray', String(len));
  el.setAttribute('stroke-dashoffset', String(len * (1 - ap)));
  el.style.opacity = String(op);
}
function renderRipple(id, t, tTap, x, y) {
  const el = document.getElementById(id);
  if (!el) return;
  const p = prog(t, tTap, tTap + 0.55);
  if (p <= 0 || p >= 1) { el.style.opacity = '0'; return; }
  el.style.left = x + 'px';
  el.style.top = y + 'px';
  el.style.opacity = String((1 - p) * 0.9);
  el.style.transform = `translate(-50%, -50%) scale(${0.3 + p * 1.15})`;
}
function renderBumper(t, bumperEnd) {
  const el = document.getElementById('bumper');
  if (!el) return;
  if (t < bumperEnd - 0.35) {
    el.style.opacity = '1';
    el.style.transform = `scale(${1 + prog(t, 0, bumperEnd) * 0.04})`;
  } else {
    const p = easeOut(prog(t, bumperEnd - 0.35, bumperEnd));
    el.style.opacity = String(1 - p);
    el.style.transform = `translateY(${-p * 60}px) scale(${1.04 + p * 0.04})`;
  }
}
"""


def build_part1():
    meta = TIMINGS['part1']
    html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>POS-Syifa Part 1/4: Kasir Toko</title>
<style>
{SHARED_CSS}
.scanner-card {{
  position: relative;
  height: 280px;
  border-radius: 22px;
  background: #0F172A;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #FFFFFF;
  flex-direction: column;
  gap: 10px;
}}
.scan-frame {{
  width: 440px; height: 150px;
  border: 4px solid #10B981;
  border-radius: 18px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(16, 185, 129, 0.08);
}}
.scan-laser {{
  position: absolute;
  left: 16px; right: 16px;
  height: 4px;
  background: #10B981;
  box-shadow: 0 0 14px #10B981;
}}
.prod-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}}
.prod-card {{
  background: #FFFFFF;
  border: 2px solid #E2E8F0;
  border-radius: 18px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  position: relative;
}}
.qty-badge {{
  position: absolute;
  top: 12px; right: 12px;
  background: #0F766E;
  color: #FFFFFF;
  font-size: 20px;
  font-weight: 800;
  padding: 4px 12px;
  border-radius: 10px;
  opacity: 0;
}}
.cart-bar {{
  margin-top: auto;
  background: #FFFFFF;
  border: 2px solid #0F766E;
  border-radius: 20px;
  padding: 18px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}}
</style>
</head>
<body>
<div class="stage">
  <div class="progress-track"><div class="progress-bar" id="pbar"></div></div>
  <div class="top-pill"><span class="ep-dot"></span>POS-Syifa • 1/4: Kasir Toko</div>

  <div class="camera-wrap" id="camera">
    <div class="phone-frame">
      <div class="status-bar"><span>09:15</span><span>4G • 94%</span></div>
      <div class="app-bar">
        <div class="app-title">Kasir Toko</div>
        <div class="conn-chip conn-online"><span class="conn-dot"></span>Online</div>
      </div>

      <div class="screen-body">
        <div class="scanner-card" id="scanner-box">
          <div style="font-size:20px;color:#94A3B8;font-weight:700;">Kamera Scan Barcode HP</div>
          <div class="scan-frame">
            <div class="scan-laser" id="laser"></div>
            <div id="scan-label" style="font-size:26px;font-weight:800;color:#FFFFFF;">Arahkan ke barcode...</div>
          </div>
          <div id="scan-toast" style="font-size:20px;font-weight:700;color:#10B981;opacity:0;">Terbaca!</div>
        </div>

        <div class="btn-outline" id="btn-nominal-bebas" style="border-color:#0F766E;color:#0F766E;">
          + Nominal Bebas (Sayuran &amp; Ikan)
        </div>

        <div class="prod-grid">
          <div class="prod-card" id="card-beras">
            <div class="qty-badge" id="qty-beras">x1</div>
            <div style="font-size:23px;font-weight:800;">Beras Ramos 5kg</div>
            <div style="font-size:18px;color:#475569;">Sembako • Stok 18</div>
            <div class="tabular" style="font-size:24px;color:#0F766E;">Rp68.000</div>
          </div>
          <div class="prod-card" id="card-minyak">
            <div class="qty-badge" id="qty-minyak">x1</div>
            <div style="font-size:23px;font-weight:800;">Minyak Goreng 1L</div>
            <div style="font-size:18px;color:#475569;">Sembako • Stok 24</div>
            <div class="tabular" style="font-size:24px;color:#0F766E;">Rp18.000</div>
          </div>
          <div class="prod-card" id="card-indomie">
            <div class="qty-badge" id="qty-indomie">x1</div>
            <div style="font-size:23px;font-weight:800;">Indomie Goreng</div>
            <div style="font-size:18px;color:#475569;">Jajanan • Auto +1</div>
            <div class="tabular" style="font-size:24px;color:#0F766E;">Rp3.500</div>
          </div>
          <div class="prod-card" id="card-sayur">
            <div class="qty-badge" id="qty-sayur">x1</div>
            <div style="font-size:23px;font-weight:800;">Sayuran &amp; Ikan</div>
            <div style="font-size:18px;color:#475569;">Nominal Bebas</div>
            <div class="tabular" style="font-size:24px;color:#0F766E;" id="price-sayur">Input Rp</div>
          </div>
        </div>

        <div class="cart-bar" id="cart-bar">
          <div>
            <div style="font-size:19px;color:#475569;font-weight:700;" id="cart-count">0 item di keranjang</div>
            <div class="tabular" style="font-size:38px;color:#0F766E;" id="cart-total">Rp0</div>
          </div>
          <div class="btn-primary" style="padding:16px 34px;">Bayar</div>
        </div>

        <div class="spotlight-dim" id="dim-layer"></div>

        <!-- Bottom Sheet Nominal Bebas -->
        <div class="sheet-overlay" id="sheet-openprice">
          <div style="font-size:30px;font-weight:800;margin-bottom:14px;">Produk Nominal Bebas</div>
          <div style="display:flex;gap:10px;margin-bottom:16px;">
            <div class="btn-primary" style="flex:1;padding:14px;font-size:21px;">Sayuran &amp; Ikan</div>
            <div class="btn-outline" style="flex:1;padding:14px;font-size:21px;">Jajanan</div>
          </div>
          <div class="card" style="background:#F8FAFC;margin-bottom:16px;">
            <div style="font-size:18px;color:#475569;font-weight:700;">Nominal Harga (Rp)</div>
            <div class="tabular" style="font-size:44px;color:#0F766E;margin-top:4px;" id="openprice-val">Rp15.000</div>
          </div>
          <div class="btn-primary">Masukkan ke Keranjang</div>
        </div>

        <!-- Bottom Sheet Checkout Tunai -->
        <div class="sheet-overlay" id="sheet-checkout">
          <div style="font-size:30px;font-weight:800;margin-bottom:14px;">Checkout Kasir Toko (Tunai)</div>
          <div class="card" style="background:#F8FAFC;margin-bottom:14px;display:flex;flex-direction:column;gap:8px;font-size:21px;">
            <div style="display:flex;justify-content:space-between;"><span>Beras Ramos 5kg x1</span><span class="tabular">Rp68.000</span></div>
            <div style="display:flex;justify-content:space-between;"><span>Minyak Goreng 1L x1</span><span class="tabular">Rp18.000</span></div>
            <div style="display:flex;justify-content:space-between;"><span>Indomie Goreng x2</span><span class="tabular">Rp7.000</span></div>
            <div style="display:flex;justify-content:space-between;"><span>Sayuran &amp; Ikan (Bebas)</span><span class="tabular">Rp15.000</span></div>
            <div style="border-top:2px solid #E2E8F0;padding-top:10px;display:flex;justify-content:space-between;font-size:26px;">
              <strong>Total Belanja</strong><span class="tabular" style="color:#0F766E;">Rp108.000</span>
            </div>
          </div>
          <div class="card" style="margin-bottom:14px;display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:22px;font-weight:700;color:#475569;">Uang Tunai Diterima</span>
            <span class="tabular" style="font-size:32px;">Rp150.000</span>
          </div>
          <div class="card" id="change-box" style="background:rgba(16,185,129,0.14);border-color:#10B981;margin-bottom:16px;display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:24px;font-weight:800;color:#0F766E;">Kembalian Otomatis</span>
            <span class="tabular" style="font-size:40px;color:#0F766E;" id="change-val">Rp42.000</span>
          </div>
          <div class="btn-primary" id="checkout-done-btn">Transaksi Tersimpan!</div>
        </div>
      </div>

      <div class="bottom-nav">
        <div class="nav-item active"><div>Kasir Toko</div></div>
        <div class="nav-item"><div>Jasa Saldo</div></div>
        <div class="nav-scan">SCAN</div>
        <div class="nav-item"><div>Kasbon</div></div>
        <div class="nav-item"><div>Laporan</div></div>
      </div>
    </div>
  </div>

  <!-- Animated Curved Arrow SVG -->
  <svg class="arrow-layer" viewBox="0 0 1080 1920">
    <defs>
      <marker id="ah-em" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="22" refY="15" orient="auto">
        <path d="M 3 5 L 25 15 L 3 25 L 8 15 Z" fill="#FACC15" />
      </marker>
    </defs>
    <path id="arrow-indomie" d="M 120 1040 Q 210 920 340 970" fill="none" stroke="#FACC15" stroke-width="10" stroke-linecap="round" marker-end="url(#ah-em)" stroke-dasharray="320" stroke-dashoffset="320" opacity="0" />
    <path id="arrow-change" d="M 110 1320 Q 210 1240 310 1270" fill="none" stroke="#FACC15" stroke-width="10" stroke-linecap="round" marker-end="url(#ah-em)" stroke-dasharray="280" stroke-dashoffset="280" opacity="0" />
  </svg>

  <div class="tap-ripple" id="ripple1"></div>

  <div class="bumper" id="bumper">
    <div class="bumper-badge">POS-Syifa • Episode 1/4</div>
    <div class="bumper-title">Kasir Toko &amp;<br>Scan Kamera HP</div>
    <div class="bumper-sub">Scan banyak produk otomatis, tambah Sayuran Nominal Bebas, dan hitung kembalian instan.</div>
  </div>

  <div class="caption-box" id="caption-box"></div>
</div>

<script>
const DURATION = {meta['duration']};
const WORDS = {json.dumps(meta['words'], ensure_ascii=False)};
{SHARED_JS}

window.__HYPERFRAMES_DURATION__ = DURATION;
window.__HYPERFRAMES_SEEK__ = function(t) {{
  document.getElementById('pbar').style.width = (clamp(t / DURATION, 0, 1) * 100) + '%';
  renderBumper(t, 2.2);
  renderCaption(t, WORDS, false);

  // Laser animation
  const laserY = 20 + ((Math.sin(t * 7) + 1) / 2) * 105;
  document.getElementById('laser').style.top = laserY + 'px';

  // Camera subtle zoom on key focal points
  const cam = document.getElementById('camera');
  let scale = 1.0, tx = 0, ty = 0;
  if (t >= 8.5 && t < 18.5) {{
    const z = easeInOut(prog(t, 8.5, 9.4)) * (1 - easeInOut(prog(t, 17.5, 18.5)));
    scale = 1 + z * 0.04;
    ty = z * 12;
  }} else if (t >= 32.0 && t < 41.5) {{
    const z = easeInOut(prog(t, 32.0, 33.2)) * (1 - easeInOut(prog(t, 40.5, 41.5)));
    scale = 1 + z * 0.04;
    ty = -z * 10;
  }}
  cam.style.transform = `translate(${{tx}}px, ${{ty}}px) scale(${{scale}})`;

  // Scan progression
  let total = 0, count = 0;
  const sLabel = document.getElementById('scan-label');
  const sToast = document.getElementById('scan-toast');
  const setBadge = (id, show, txt) => {{
    const b = document.getElementById(id);
    b.style.opacity = show ? '1' : '0';
    if (txt) b.textContent = txt;
  }};
  ['card-beras','card-minyak','card-indomie','card-sayur'].forEach(id => document.getElementById(id).classList.remove('highlight-ring'));

  if (t >= 9.2) {{
    total += 68000; count += 1;
    setBadge('qty-beras', true, 'x1');
    if (t < 12.2) {{
      sLabel.textContent = '8991002100011';
      sToast.textContent = '+ Beras Ramos 5kg (Rp68.000)';
      sToast.style.opacity = '1';
      document.getElementById('card-beras').classList.add('highlight-ring');
    }}
  }} else {{
    setBadge('qty-beras', false);
    sLabel.textContent = 'Arahkan ke barcode...';
    sToast.style.opacity = '0';
  }}

  if (t >= 12.2) {{
    total += 18000; count += 1;
    setBadge('qty-minyak', true, 'x1');
    if (t < 14.8) {{
      sLabel.textContent = '8991002100028';
      sToast.textContent = '+ Minyak Goreng 1L (Rp18.000)';
      sToast.style.opacity = '1';
      document.getElementById('card-minyak').classList.add('highlight-ring');
    }}
  }} else {{
    setBadge('qty-minyak', false);
  }}

  if (t >= 14.8 && t < 16.2) {{
    total += 3500; count += 1;
    setBadge('qty-indomie', true, 'x1');
    sLabel.textContent = '8991002100035';
    sToast.textContent = '+ Indomie Goreng x1';
    sToast.style.opacity = '1';
    document.getElementById('card-indomie').classList.add('highlight-ring');
  }} else if (t >= 16.2) {{
    total += 7000; count += 2;
    setBadge('qty-indomie', true, 'x2');
    if (t < 21.5) {{
      sLabel.textContent = '8991002100035';
      sToast.textContent = 'Auto-increment: Indomie Goreng x2!';
      sToast.style.opacity = '1';
      document.getElementById('card-indomie').classList.add('highlight-ring');
    }}
  }} else {{
    setBadge('qty-indomie', false);
  }}

  // Arrow pointing to Indomie x2 auto-increment
  const aInd = document.getElementById('arrow-indomie');
  if (t >= 16.3 && t <= 20.5) {{
    const ap = easeOut(prog(t, 16.3, 17.0));
    const op = 1 - prog(t, 19.8, 20.5);
    const cr = document.getElementById('card-indomie').getBoundingClientRect();
    const ty = cr.top + cr.height * 0.52;
    const tx = cr.left - 14;
    const d = `M 42 ${{ty + 85}} Q 85 ${{ty + 5}} ${{tx}} ${{ty}}`;
    setDynamicArrow(aInd, d, ap, op);
  }} else {{
    aInd.style.opacity = '0';
  }}

  // Nominal Bebas sheet (22.5s - 29.5s)
  const shOpen = document.getElementById('sheet-openprice');
  const dim = document.getElementById('dim-layer');
  const openIn = easeOut(prog(t, 22.8, 23.4));
  const openOut = easeOut(prog(t, 28.0, 28.6));
  const openVis = openIn * (1 - openOut);
  shOpen.style.transform = `translateY(${{(1 - openVis) * 105}}%)`;

  if (t >= 28.0) {{
    total += 15000; count += 1;
    setBadge('qty-sayur', true, 'x1');
    document.getElementById('price-sayur').textContent = 'Rp15.000';
    if (t < 31.8) document.getElementById('card-sayur').classList.add('highlight-ring');
  }} else {{
    setBadge('qty-sayur', false);
    document.getElementById('price-sayur').textContent = 'Input Rp';
  }}

  document.getElementById('cart-count').textContent = count + ' item di keranjang';
  document.getElementById('cart-total').textContent = formatRp(total);

  // Checkout Tunai sheet (31.8s - end)
  const shChk = document.getElementById('sheet-checkout');
  const chkVis = easeOut(prog(t, 31.8, 32.5));
  shChk.style.transform = `translateY(${{(1 - chkVis) * 105}}%)`;
  dim.style.opacity = String(Math.max(openVis, chkVis));

  const chBox = document.getElementById('change-box');
  if (t >= 35.2) {{
    chBox.classList.add('highlight-ring');
    const roll = easeOut(prog(t, 35.2, 36.2));
    document.getElementById('change-val').textContent = formatRp(Math.round(42000 * roll));
  }} else {{
    chBox.classList.remove('highlight-ring');
    document.getElementById('change-val').textContent = 'Rp0';
  }}

  const aChg = document.getElementById('arrow-change');
  if (t >= 35.8 && t <= 41.0) {{
    const ap = easeOut(prog(t, 35.8, 36.5));
    const op = 1 - prog(t, 40.2, 41.0);
    const cr = document.getElementById('change-box').getBoundingClientRect();
    const ty = cr.top + cr.height * 0.50;
    const tx = cr.right + 14;
    const d = `M 1038 ${{ty + 75}} Q 995 ${{ty + 5}} ${{tx}} ${{ty}}`;
    setDynamicArrow(aChg, d, ap, op);
  }} else {{
    aChg.style.opacity = '0';
  }}

  // Tap ripples
  if (t >= 22.3 && t < 23.2) renderRipple('ripple1', t, 22.4, 540, 620);
  else if (t >= 31.4 && t < 32.3) renderRipple('ripple1', t, 31.5, 760, 1340);
  else document.getElementById('ripple1').style.opacity = '0';
}};
window.__HYPERFRAMES_SEEK__(0);
</script>
</body>
</html>"""
    with open(os.path.join(COMP_DIR, 'part1_kasir_toko.html'), 'w', encoding='utf-8') as f:
        f.write(html)


def build_part2():
    meta = TIMINGS['part2']
    html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>POS-Syifa Part 2/4: Jasa Saldo</title>
<style>
{SHARED_CSS}
.top-pill .ep-dot {{ background: #0369A1; }}
.progress-bar {{ background: #0369A1; }}
.bumper {{ background: linear-gradient(160deg, #0369A1 0%, #075985 100%); }}
.seg-row {{ display: flex; gap: 12px; }}
.seg-btn {{
  flex: 1; padding: 16px; border-radius: 16px; border: 2px solid #E2E8F0;
  background: #FFFFFF; font-size: 22px; font-weight: 800; text-align: center; color: #0F172A;
}}
.seg-btn.active {{ background: #0369A1; border-color: #0369A1; color: #FFFFFF; }}
.flow-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; position: relative; }}
.ledger-box {{
  background: #FFFFFF; border: 2px solid #E2E8F0; border-radius: 18px; padding: 18px;
  display: flex; flex-direction: column; gap: 6px;
}}
</style>
</head>
<body>
<div class="stage">
  <div class="progress-track"><div class="progress-bar" id="pbar"></div></div>
  <div class="top-pill"><span class="ep-dot"></span>POS-Syifa • 2/4: Jasa Saldo</div>

  <div class="camera-wrap" id="camera">
    <div class="phone-frame">
      <div class="status-bar"><span>10:05</span><span>4G • 92%</span></div>
      <div class="app-bar">
        <div class="app-title" style="color:#0369A1;">Jasa Saldo</div>
        <div class="conn-chip conn-online"><span class="conn-dot"></span>Terpisah dari Omzet</div>
      </div>

      <div class="screen-body">
        <div class="seg-row">
          <div class="seg-btn active" id="tab-topup">Top-Up / Transfer</div>
          <div class="seg-btn" id="tab-tarik">Tarik Tunai</div>
        </div>

        <div class="card" style="display:flex;justify-content:space-between;align-items:center;border-color:#0369A1;background:rgba(2,132,199,0.06);">
          <div>
            <div style="font-size:18px;color:#475569;font-weight:700;">Sumber Saldo Aktif</div>
            <div style="font-size:26px;font-weight:800;color:#0369A1;">DANA Toko Syifa</div>
          </div>
          <div class="tabular" style="font-size:30px;color:#0369A1;" id="dana-top-bal">Rp1.500.000</div>
        </div>

        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="card">
            <div style="font-size:18px;color:#475569;font-weight:700;">Nominal Pokok</div>
            <div class="tabular" style="font-size:32px;margin-top:4px;" id="val-principal">Rp50.000</div>
          </div>
          <div class="card">
            <div style="font-size:18px;color:#475569;font-weight:700;">Biaya Admin (Laba)</div>
            <div class="tabular" style="font-size:32px;color:#0F766E;margin-top:4px;" id="val-admin">Rp2.000</div>
          </div>
        </div>

        <div class="card" id="preview-card" style="background:#F8FAFC;">
          <div style="font-size:22px;font-weight:800;margin-bottom:14px;">Preview Dampak Transaksi</div>
          <div class="flow-grid">
            <div class="ledger-box" id="box-cash">
              <div style="font-size:18px;color:#475569;font-weight:700;">Kas Tunai (Laci)</div>
              <div class="tabular" style="font-size:30px;" id="cash-delta">+Rp52.000</div>
              <div style="font-size:17px;color:#475569;" id="cash-after">Akhir: Rp552.000</div>
            </div>
            <div class="ledger-box" id="box-dana">
              <div style="font-size:18px;color:#475569;font-weight:700;">Saldo DANA</div>
              <div class="tabular" style="font-size:30px;" id="dana-delta">-Rp50.000</div>
              <div style="font-size:17px;color:#475569;" id="dana-after">Akhir: Rp1.450.000</div>
            </div>
          </div>

          <div class="card" id="profit-box" style="margin-top:66px;background:rgba(16,185,129,0.12);border-color:#10B981;display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:22px;font-weight:800;color:#0F766E;">Laba Jasa Saldo</span>
            <span class="tabular" style="font-size:34px;color:#0F766E;" id="profit-val">+Rp2.000</span>
          </div>
        </div>

        <div class="btn-sky" id="submit-jasa" style="margin-top:auto;">Simpan Transaksi Jasa Saldo</div>
      </div>

      <div class="bottom-nav">
        <div class="nav-item"><div>Kasir Toko</div></div>
        <div class="nav-item active-sky"><div>Jasa Saldo</div></div>
        <div class="nav-scan">SCAN</div>
        <div class="nav-item"><div>Kasbon</div></div>
        <div class="nav-item"><div>Laporan</div></div>
      </div>
    </div>
  </div>

  <!-- Flow Connector Lines SVG -->
  <svg class="arrow-layer" viewBox="0 0 1080 1920">
    <defs>
      <marker id="ah-sky" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="22" refY="15" orient="auto">
        <path d="M 3 5 L 25 15 L 3 25 L 8 15 Z" fill="#0369A1" />
      </marker>
      <marker id="ah-em2" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="22" refY="15" orient="auto">
        <path d="M 3 5 L 25 15 L 3 25 L 8 15 Z" fill="#10B981" />
      </marker>
    </defs>
    <path id="flow-topup" d="M 700 1020 C 600 940, 480 940, 380 1020" fill="none" stroke="#10B981" stroke-width="10" stroke-linecap="round" marker-end="url(#ah-em2)" stroke-dasharray="420" stroke-dashoffset="420" opacity="0" />
    <path id="flow-tarik" d="M 380 1020 C 480 940, 600 940, 700 1020" fill="none" stroke="#0369A1" stroke-width="10" stroke-linecap="round" marker-end="url(#ah-sky)" stroke-dasharray="420" stroke-dashoffset="420" opacity="0" />
  </svg>

  <div class="tap-ripple" id="ripple2"></div>

  <div class="bumper" id="bumper">
    <div class="bumper-badge">POS-Syifa • Episode 2/4</div>
    <div class="bumper-title">Jasa Saldo:<br>Top-Up &amp; Tarik Tunai</div>
    <div class="bumper-sub">Saldo DANA, Kas Tunai laci, dan laba admin terhitung otomatis tanpa campur omzet toko.</div>
  </div>

  <div class="caption-box" id="caption-box"></div>
</div>

<script>
const DURATION = {meta['duration']};
const WORDS = {json.dumps(meta['words'], ensure_ascii=False)};
{SHARED_JS}

window.__HYPERFRAMES_DURATION__ = DURATION;
window.__HYPERFRAMES_SEEK__ = function(t) {{
  document.getElementById('pbar').style.width = (clamp(t / DURATION, 0, 1) * 100) + '%';
  renderBumper(t, 2.2);
  renderCaption(t, WORDS, false);

  const isTarik = t >= 25.2;
  document.getElementById('tab-topup').classList.toggle('active', !isTarik);
  document.getElementById('tab-tarik').classList.toggle('active', isTarik);

  const cam = document.getElementById('camera');
  let scale = 1.0, ty = 0;
  if (t >= 13.0 && t < 23.0) {{
    const z = easeInOut(prog(t, 13.0, 14.0)) * (1 - easeInOut(prog(t, 22.0, 23.0)));
    scale = 1 + z * 0.04; ty = 0;
  }} else if (t >= 28.0 && t < 38.0) {{
    const z = easeInOut(prog(t, 28.0, 29.0)) * (1 - easeInOut(prog(t, 37.0, 38.0)));
    scale = 1 + z * 0.04; ty = 0;
  }}
  cam.style.transform = `translate(0px, ${{ty}}px) scale(${{scale}})`;

  const boxCash = document.getElementById('box-cash');
  const boxDana = document.getElementById('box-dana');
  const profBox = document.getElementById('profit-box');
  boxCash.className = 'ledger-box';
  boxDana.className = 'ledger-box';
  profBox.classList.remove('highlight-ring');

  if (!isTarik) {{
    document.getElementById('dana-top-bal').textContent = t >= 19.5 ? 'Rp1.450.000' : 'Rp1.500.000';
    document.getElementById('val-principal').textContent = 'Rp50.000';
    document.getElementById('val-admin').textContent = 'Rp2.000';
    document.getElementById('cash-delta').textContent = '+Rp52.000';
    document.getElementById('cash-delta').style.color = '#0F766E';
    document.getElementById('cash-after').textContent = 'Akhir: Rp552.000';
    document.getElementById('dana-delta').textContent = '-Rp50.000';
    document.getElementById('dana-delta').style.color = '#991B1B';
    document.getElementById('dana-after').textContent = 'Akhir: Rp1.450.000';
    document.getElementById('profit-val').textContent = '+Rp2.000';
    document.getElementById('submit-jasa').textContent = t >= 19.5 ? 'Tersimpan! Laba +Rp2.000' : 'Simpan Transaksi Jasa Saldo';
    if (t >= 13.5 && t < 18.0) boxCash.classList.add('highlight-ring');
    if (t >= 16.0 && t < 20.0) boxDana.classList.add('highlight-sky');
    if (t >= 19.0) profBox.classList.add('highlight-ring');
  }} else {{
    document.getElementById('dana-top-bal').textContent = t >= 34.5 ? 'Rp1.550.000' : 'Rp1.450.000';
    document.getElementById('val-principal').textContent = 'Rp100.000';
    document.getElementById('val-admin').textContent = 'Rp3.000';
    document.getElementById('cash-delta').textContent = '-Rp97.000';
    document.getElementById('cash-delta').style.color = '#991B1B';
    document.getElementById('cash-after').textContent = 'Akhir: Rp455.000';
    document.getElementById('dana-delta').textContent = '+Rp100.000';
    document.getElementById('dana-delta').style.color = '#0369A1';
    document.getElementById('dana-after').textContent = 'Akhir: Rp1.550.000';
    document.getElementById('profit-val').textContent = '+Rp3.000';
    document.getElementById('submit-jasa').textContent = t >= 34.5 ? 'Tersimpan! Laba +Rp3.000' : 'Simpan Tarik Tunai';
    if (t >= 28.5 && t < 34.0) boxDana.classList.add('highlight-sky');
    if (t >= 31.0 && t < 35.0) boxCash.classList.add('highlight-ring');
    if (t >= 34.5) profBox.classList.add('highlight-ring');
  }}

  const rCash = boxCash.getBoundingClientRect();
  const rDana = boxDana.getBoundingClientRect();
  const cxCash = rCash.left + rCash.width * 0.5;
  const cxDana = rDana.left + rDana.width * 0.5;
  const baseY = Math.max(rCash.bottom, rDana.bottom) + 10;
  const midX = (cxCash + cxDana) * 0.5;
  const dipY = baseY + 46;

  const fTop = document.getElementById('flow-topup');
  if (t >= 14.0 && t <= 20.5) {{
    const fp = easeOut(prog(t, 14.0, 15.0));
    const op = 1 - prog(t, 19.6, 20.5);
    const d = `M ${{cxDana}} ${{baseY}} Q ${{midX}} ${{dipY}} ${{cxCash}} ${{baseY + 4}}`;
    setDynamicArrow(fTop, d, fp, op);
  }} else fTop.style.opacity = '0';

  const fTar = document.getElementById('flow-tarik');
  if (t >= 29.0 && t <= 36.0) {{
    const fp = easeOut(prog(t, 29.0, 30.0));
    const op = 1 - prog(t, 35.0, 36.0);
    const d = `M ${{cxCash}} ${{baseY}} Q ${{midX}} ${{dipY}} ${{cxDana}} ${{baseY + 4}}`;
    setDynamicArrow(fTar, d, fp, op);
  }} else fTar.style.opacity = '0';

  if (t >= 25.0 && t < 25.8) renderRipple('ripple2', t, 25.1, 690, 390);
  else document.getElementById('ripple2').style.opacity = '0';
}};
window.__HYPERFRAMES_SEEK__(0);
</script>
</body>
</html>"""
    with open(os.path.join(COMP_DIR, 'part2_jasa_saldo.html'), 'w', encoding='utf-8') as f:
        f.write(html)


def build_part3():
    meta = TIMINGS['part3']
    html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>POS-Syifa Part 3/4: Kasbon Pelanggan</title>
<style>
{SHARED_CSS}
.top-pill .ep-dot {{ background: #92400E; }}
.progress-bar {{ background: #92400E; }}
.bumper {{ background: linear-gradient(160deg, #92400E 0%, #78350F 100%); }}
.amber-hero {{
  background: #FEF3C7;
  border: 2px solid #D97706;
  border-radius: 20px;
  padding: 20px 22px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
</style>
</head>
<body>
<div class="stage">
  <div class="progress-track"><div class="progress-bar" id="pbar"></div></div>
  <div class="top-pill"><span class="ep-dot"></span>POS-Syifa • 3/4: Kasbon</div>

  <div class="camera-wrap" id="camera">
    <div class="phone-frame">
      <div class="status-bar"><span>11:20</span><span>4G • 90%</span></div>
      <div class="app-bar">
        <div class="app-title" style="color:#92400E;" id="p3-title">Checkout Kasbon</div>
        <div class="conn-chip conn-online"><span class="conn-dot"></span>Online</div>
      </div>

      <div class="screen-body">
        <!-- View A: Checkout Kasbon (0 - 14.5s) -->
        <div id="view-checkout" style="display:flex;flex-direction:column;gap:16px;">
          <div class="card" style="background:#F8FAFC;">
            <div style="font-size:19px;color:#475569;font-weight:700;">Total Belanja Sembako</div>
            <div class="tabular" style="font-size:42px;color:#0F172A;margin-top:4px;">Rp35.000</div>
          </div>
          <div style="display:flex;gap:10px;">
            <div class="btn-outline" style="flex:1;padding:14px;font-size:20px;">Tunai</div>
            <div class="btn-outline" style="flex:1;padding:14px;font-size:20px;">Transfer</div>
            <div class="btn-amber highlight-amber" style="flex:1;padding:14px;font-size:20px;">Kasbon</div>
          </div>
          <div class="card highlight-amber" style="background:#FEF3C7;display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="font-size:18px;color:#92400E;font-weight:700;">Pelanggan Dipilih</div>
              <div style="font-size:28px;font-weight:800;color:#0F172A;">Bu Sari</div>
            </div>
            <div style="font-size:20px;color:#475569;font-weight:700;">0812-3456-7890</div>
          </div>
          <div class="card" style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:20px;color:#475569;font-weight:700;">Kas Tunai Laci</span>
            <span class="tabular" style="font-size:24px;color:#0F172A;">Tetap Rp500.000</span>
          </div>
          <div class="btn-amber">Catat sebagai Kasbon</div>
        </div>

        <!-- View B: Tab Kasbon & Cicilan (14.5s - end) -->
        <div id="view-tab" style="display:none;flex-direction:column;gap:16px;flex:1;">
          <div class="amber-hero" id="hero-kasbon">
            <div>
              <div style="font-size:20px;color:#92400E;font-weight:700;">Total Kasbon Aktif</div>
              <div class="tabular" style="font-size:44px;color:#92400E;" id="total-kasbon-val">Rp35.000</div>
            </div>
            <div class="btn-outline" style="padding:12px 18px;font-size:19px;">+ Pelanggan</div>
          </div>

          <div class="card" id="bu-sari-card">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
              <div>
                <div style="font-size:26px;font-weight:800;">Bu Sari</div>
                <div style="font-size:19px;color:#475569;" id="bu-sari-sub">1 catatan aktif • Belanja Toko</div>
              </div>
              <div class="tabular" style="font-size:32px;color:#92400E;" id="bu-sari-sisa">Sisa Rp35.000</div>
            </div>
            <div class="btn-amber" id="btn-bayar-cicil">Bayar Cicil / Lunasi</div>
          </div>

          <div class="card" id="cash-after-card" style="background:rgba(16,185,129,0.12);border-color:#10B981;opacity:0;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <div>
                <div style="font-size:19px;font-weight:800;color:#0F766E;">Cicilan Masuk Kas Tunai</div>
                <div style="font-size:18px;color:#475569;">Riwayat pembayaran tersimpan</div>
              </div>
              <div class="tabular" style="font-size:32px;color:#0F766E;">+Rp20.000</div>
            </div>
          </div>
        </div>

        <div class="spotlight-dim" id="dim-layer"></div>

        <!-- Bottom Sheet Bayar Cicil -->
        <div class="sheet-overlay" id="sheet-cicil">
          <div style="font-size:30px;font-weight:800;margin-bottom:6px;">Bayar Kasbon Bu Sari</div>
          <div style="font-size:20px;color:#475569;margin-bottom:16px;">Sisa tagihan: Rp35.000</div>
          <div class="card" style="background:#F8FAFC;margin-bottom:14px;">
            <div style="font-size:18px;color:#475569;font-weight:700;">Nominal Bayar Cicil (Rp)</div>
            <div class="tabular" style="font-size:40px;color:#0F766E;margin-top:4px;">Rp20.000</div>
          </div>
          <div style="display:flex;gap:10px;margin-bottom:16px;">
            <div class="btn-primary" style="flex:1;padding:14px;font-size:20px;">Masuk Kas Tunai</div>
            <div class="btn-outline" style="flex:1;padding:14px;font-size:20px;">Sumber Saldo</div>
          </div>
          <div class="btn-primary">Simpan Pembayaran</div>
        </div>
      </div>

      <div class="bottom-nav">
        <div class="nav-item"><div>Kasir Toko</div></div>
        <div class="nav-item"><div>Jasa Saldo</div></div>
        <div class="nav-scan">SCAN</div>
        <div class="nav-item active-amber"><div>Kasbon</div></div>
        <div class="nav-item"><div>Laporan</div></div>
      </div>
    </div>
  </div>

  <svg class="arrow-layer" viewBox="0 0 1080 1920">
    <defs>
      <marker id="ah-amb" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="22" refY="15" orient="auto">
        <path d="M 3 5 L 25 15 L 3 25 L 8 15 Z" fill="#FACC15" />
      </marker>
    </defs>
    <path id="arrow-sisa" d="M 940 760 Q 870 670 760 700" fill="none" stroke="#FACC15" stroke-width="10" stroke-linecap="round" marker-end="url(#ah-amb)" stroke-dasharray="280" stroke-dashoffset="280" opacity="0" />
  </svg>

  <div class="tap-ripple" id="ripple3"></div>

  <div class="bumper" id="bumper">
    <div class="bumper-badge">POS-Syifa • Episode 3/4</div>
    <div class="bumper-title">Kasbon Pelanggan<br>&amp; Bayar Cicil</div>
    <div class="bumper-sub">Catat Kasbon tanpa mengubah Kas Tunai, lalu terima cicilan dengan sisa tagihan otomatis.</div>
  </div>

  <div class="caption-box" id="caption-box"></div>
</div>

<script>
const DURATION = {meta['duration']};
const WORDS = {json.dumps(meta['words'], ensure_ascii=False)};
{SHARED_JS}

window.__HYPERFRAMES_DURATION__ = DURATION;
window.__HYPERFRAMES_SEEK__ = function(t) {{
  document.getElementById('pbar').style.width = (clamp(t / DURATION, 0, 1) * 100) + '%';
  renderBumper(t, 2.2);
  renderCaption(t, WORDS, false);

  const inTab = t >= 14.5;
  document.getElementById('view-checkout').style.display = inTab ? 'none' : 'flex';
  document.getElementById('view-tab').style.display = inTab ? 'flex' : 'none';
  document.getElementById('p3-title').textContent = inTab ? 'Kasbon Pelanggan' : 'Checkout Kasbon';

  const shIn = easeOut(prog(t, 22.5, 23.2));
  const shOut = easeOut(prog(t, 28.0, 28.6));
  const shVis = shIn * (1 - shOut);
  document.getElementById('sheet-cicil').style.transform = `translateY(${{(1 - shVis) * 105}}%)`;
  document.getElementById('dim-layer').style.opacity = String(shVis);

  const paid = t >= 28.5;
  const rollP = easeOut(prog(t, 28.5, 29.6));
  const curSisa = paid ? Math.round(35000 - 20000 * rollP) : 35000;
  document.getElementById('total-kasbon-val').textContent = formatRp(curSisa);
  document.getElementById('bu-sari-sisa').textContent = 'Sisa ' + formatRp(curSisa);
  document.getElementById('cash-after-card').style.opacity = paid ? String(easeOut(prog(t, 28.6, 29.3))) : '0';

  const buCard = document.getElementById('bu-sari-card');
  if (paid) buCard.classList.add('highlight-amber');
  else buCard.classList.remove('highlight-amber');

  const aSisa = document.getElementById('arrow-sisa');
  if (t >= 29.0 && t <= 33.8) {{
    const ap = easeOut(prog(t, 29.0, 29.7));
    const op = 1 - prog(t, 33.0, 33.8);
    const cr = buCard.getBoundingClientRect();
    const sr = document.getElementById('bu-sari-sisa').getBoundingClientRect();
    const ty = sr.top + sr.height * 0.50;
    const tx = cr.right + 14;
    const d = `M 1038 ${{ty + 70}} Q 995 ${{ty + 5}} ${{tx}} ${{ty}}`;
    setDynamicArrow(aSisa, d, ap, op);
  }} else aSisa.style.opacity = '0';

  if (t >= 22.2 && t < 23.0) renderRipple('ripple3', t, 22.3, 540, 740);
  else document.getElementById('ripple3').style.opacity = '0';
}};
window.__HYPERFRAMES_SEEK__(0);
</script>
</body>
</html>"""
    with open(os.path.join(COMP_DIR, 'part3_kasbon.html'), 'w', encoding='utf-8') as f:
        f.write(html)


def build_part4():
    meta = TIMINGS['part4']
    html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>POS-Syifa Part 4/4: Offline, Multi-HP &amp; Laporan</title>
<style>
{SHARED_CSS}
.dual-stage {{
  position: absolute;
  top: 120px; left: 40px; right: 40px; height: 1460px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 24px;
}}
.server-node {{
  width: 640px;
  background: #FFFFFF;
  border: 3px solid #E2E8F0;
  border-radius: 26px;
  padding: 20px 26px;
  text-align: center;
  box-shadow: 0 12px 32px rgba(15, 23, 42, 0.08);
}}
.phones-row {{
  display: flex;
  gap: 24px;
  width: 100%;
  justify-content: center;
}}
.mini-phone {{
  width: 470px;
  height: 980px;
  background: #F8FAFC;
  border: 10px solid #0F172A;
  border-radius: 40px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 24px 48px rgba(15, 23, 42, 0.16);
}}
.mini-bar {{
  background: #FFFFFF;
  border-bottom: 2px solid #E2E8F0;
  padding: 16px 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
.mini-body {{
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  flex: 1;
}}
.tx-pill {{
  background: #FFFFFF;
  border: 2px solid #E2E8F0;
  border-radius: 16px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}}
.report-wrap {{
  position: absolute;
  top: 112px; left: 0; width: 1080px; height: 1490px;
  display: flex; align-items: center; justify-content: center;
  opacity: 0;
  pointer-events: none;
}}
</style>
</head>
<body>
<div class="stage">
  <div class="progress-track"><div class="progress-bar" id="pbar"></div></div>
  <div class="top-pill"><span class="ep-dot"></span>POS-Syifa • 4/4: Offline &amp; Multi-HP</div>

  <!-- Scene 1: Split 2 HP Offline -> Online Sync -->
  <div class="dual-stage" id="dual-stage">
    <div class="server-node" id="server-node">
      <div style="font-size:20px;color:#475569;font-weight:700;">Server Cloud POS-Syifa (Append-Only UUID)</div>
      <div style="font-size:30px;font-weight:800;margin-top:4px;" id="server-status">Menunggu Koneksi Internet...</div>
    </div>

    <div class="phones-row" style="margin-top:90px;">
      <div class="mini-phone" id="mini-hp1">
        <div class="mini-bar">
          <strong style="font-size:24px;">HP 1 (Kasir)</strong>
          <span class="conn-chip conn-offline" id="hp1-conn" style="font-size:16px;padding:6px 12px;">Offline</span>
        </div>
        <div class="mini-body">
          <div class="tx-pill highlight-ring" id="hp1-tx1" style="opacity:0;">
            <div style="font-size:17px;color:#0F766E;font-weight:800;">Kasir Toko (Lokal HP 1)</div>
            <div style="font-size:22px;font-weight:800;">Sembako</div>
            <div class="tabular" style="font-size:28px;color:#0F766E;">Rp45.000</div>
          </div>
          <div class="tx-pill" id="hp1-tx2" style="opacity:0;border-color:#0369A1;background:rgba(2,132,199,0.06);">
            <div style="font-size:17px;color:#0369A1;font-weight:800;">Tersinkron dari HP 2!</div>
            <div style="font-size:22px;font-weight:800;">Top-Up DANA</div>
            <div class="tabular" style="font-size:24px;color:#0369A1;">Rp50.000 (+Admin Rp2.000)</div>
          </div>
        </div>
      </div>

      <div class="mini-phone" id="mini-hp2">
        <div class="mini-bar">
          <strong style="font-size:24px;">HP 2 (Pemilik)</strong>
          <span class="conn-chip conn-offline" id="hp2-conn" style="font-size:16px;padding:6px 12px;">Offline</span>
        </div>
        <div class="mini-body">
          <div class="tx-pill highlight-sky" id="hp2-tx1" style="opacity:0;">
            <div style="font-size:17px;color:#0369A1;font-weight:800;">Jasa Saldo (Lokal HP 2)</div>
            <div style="font-size:22px;font-weight:800;">Top-Up DANA</div>
            <div class="tabular" style="font-size:24px;color:#0369A1;">Rp50.000 (+Admin Rp2.000)</div>
          </div>
          <div class="tx-pill" id="hp2-tx2" style="opacity:0;border-color:#0F766E;background:rgba(16,185,129,0.08);">
            <div style="font-size:17px;color:#0F766E;font-weight:800;">Tersinkron dari HP 1!</div>
            <div style="font-size:22px;font-weight:800;">Sembako</div>
            <div class="tabular" style="font-size:28px;color:#0F766E;">Rp45.000</div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Sync Connector SVG -->
  <svg class="arrow-layer" viewBox="0 0 1080 1920" id="sync-svg">
    <defs>
      <marker id="ah-sync" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="22" refY="15" orient="auto">
        <path d="M 3 5 L 25 15 L 3 25 L 8 15 Z" fill="#10B981" />
      </marker>
      <marker id="ah-sync-sky" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="22" refY="15" orient="auto">
        <path d="M 3 5 L 25 15 L 3 25 L 8 15 Z" fill="#0369A1" />
      </marker>
    </defs>
    <path id="sync-left" d="M 290 385 Q 290 295 430 270" fill="none" stroke="#10B981" stroke-width="10" stroke-linecap="round" marker-end="url(#ah-sync)" stroke-dasharray="280" stroke-dashoffset="280" opacity="0" />
    <path id="sync-right" d="M 790 385 Q 790 295 650 270" fill="none" stroke="#0369A1" stroke-width="10" stroke-linecap="round" marker-end="url(#ah-sync-sky)" stroke-dasharray="280" stroke-dashoffset="280" opacity="0" />
  </svg>

  <!-- Scene 2: Laporan Harian Pemilik + Teaser Cetak Struk -->
  <div class="report-wrap" id="report-wrap">
    <div class="phone-frame">
      <div class="status-bar"><span>18:30</span><span>4G • Tersinkron</span></div>
      <div class="app-bar">
        <div class="app-title">Laporan Harian Pemilik</div>
        <div class="conn-chip conn-online"><span class="conn-dot"></span>Sinkron</div>
      </div>
      <div class="screen-body">
        <div class="card highlight-ring">
          <div style="font-size:19px;color:#475569;font-weight:700;">Omzet Kasir Toko (Hari Ini)</div>
          <div class="tabular" style="font-size:40px;color:#0F766E;">Rp153.000</div>
        </div>
        <div class="card">
          <div style="font-size:19px;color:#475569;font-weight:700;">Laba Jasa Saldo (Admin Bersih)</div>
          <div class="tabular" style="font-size:40px;color:#0369A1;">Rp7.000</div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="card">
            <div style="font-size:18px;color:#475569;font-weight:700;">Kas Tunai Laci</div>
            <div class="tabular" style="font-size:28px;">Rp605.000</div>
          </div>
          <div class="card" style="background:#FEF3C7;border-color:#D97706;">
            <div style="font-size:18px;color:#92400E;font-weight:700;">Kasbon Aktif</div>
            <div class="tabular" style="font-size:28px;color:#92400E;">Rp15.000</div>
          </div>
        </div>
        <div class="card">
          <div style="font-size:19px;font-weight:800;margin-bottom:8px;">Rincian Saldo Digital</div>
          <div style="display:flex;justify-content:space-between;font-size:21px;margin-bottom:6px;">
            <span>DANA</span><span class="tabular" style="color:#0369A1;">Rp1.500.000</span>
          </div>
          <div style="display:flex;justify-content:space-between;font-size:21px;">
            <span>Bank / Transfer</span><span class="tabular" style="color:#0369A1;">Rp2.000.000</span>
          </div>
        </div>
        <div class="btn-outline" id="bt-teaser" style="border-color:#0F766E;color:#0F766E;margin-top:auto;">
          Siap Cetak Struk Thermal Bluetooth (58mm)
        </div>
      </div>
      <div class="bottom-nav">
        <div class="nav-item"><div>Kasir Toko</div></div>
        <div class="nav-item"><div>Jasa Saldo</div></div>
        <div class="nav-scan">SCAN</div>
        <div class="nav-item"><div>Kasbon</div></div>
        <div class="nav-item active"><div>Laporan</div></div>
      </div>
    </div>
  </div>

  <div class="bumper" id="bumper">
    <div class="bumper-badge">POS-Syifa • Episode 4/4</div>
    <div class="bumper-title">Offline-First,<br>Multi-HP &amp; Laporan</div>
    <div class="bumper-sub">Tetap jualan tanpa sinyal, sinkron saling melengkapi antar HP, plus laporan harian rapi.</div>
  </div>

  <div class="caption-box" id="caption-box"></div>
</div>

<script>
const DURATION = {meta['duration']};
const WORDS = {json.dumps(meta['words'], ensure_ascii=False)};
{SHARED_JS}

window.__HYPERFRAMES_DURATION__ = DURATION;
window.__HYPERFRAMES_SEEK__ = function(t) {{
  document.getElementById('pbar').style.width = (clamp(t / DURATION, 0, 1) * 100) + '%';
  renderBumper(t, 2.2);
  renderCaption(t, WORDS, true);

  const inReport = t >= 26.5;
  const repFade = easeOut(prog(t, 26.5, 27.2));
  document.getElementById('dual-stage').style.opacity = String(1 - repFade);
  document.getElementById('sync-svg').style.opacity = String(1 - repFade);
  document.getElementById('report-wrap').style.opacity = String(repFade);

  // Offline recordings
  document.getElementById('hp1-tx1').style.opacity = String(easeOut(prog(t, 9.0, 9.6)));
  document.getElementById('hp2-tx1').style.opacity = String(easeOut(prog(t, 13.2, 13.8)));

  // Online sync (18.5s)
  const isOnline = t >= 18.5;
  ['hp1-conn', 'hp2-conn'].forEach(id => {{
    const el = document.getElementById(id);
    el.textContent = isOnline ? 'Online' : 'Offline';
    el.className = 'conn-chip ' + (isOnline ? 'conn-online' : 'conn-offline');
  }});

  const srv = document.getElementById('server-node');
  const srvTxt = document.getElementById('server-status');
  if (t >= 20.8) {{
    srv.classList.add('highlight-ring');
    srvTxt.textContent = 'Sinkron Selesai! Data Saling Melengkapi';
    srvTxt.style.color = '#0F766E';
  }} else if (isOnline) {{
    srv.classList.add('highlight-ring');
    srvTxt.textContent = 'Menyinkronkan HP 1 & HP 2...';
    srvTxt.style.color = '#0369A1';
  }} else {{
    srv.classList.remove('highlight-ring');
    srvTxt.textContent = 'Offline (Tersimpan Lokal di Tiap HP)';
    srvTxt.style.color = '#92400E';
  }}

  const sl = document.getElementById('sync-left');
  const sr = document.getElementById('sync-right');
  if (t >= 18.6 && t < 26.5) {{
    const sp = easeOut(prog(t, 18.6, 20.0));
    const r1 = document.getElementById('mini-hp1').getBoundingClientRect();
    const r2 = document.getElementById('mini-hp2').getBoundingClientRect();
    const rs = srv.getBoundingClientRect();
    const d1 = `M ${{r1.left + r1.width * 0.5}} ${{r1.top - 8}} Q ${{r1.left + r1.width * 0.5}} ${{rs.bottom + 42}} ${{rs.left + rs.width * 0.30}} ${{rs.bottom + 14}}`;
    const d2 = `M ${{r2.left + r2.width * 0.5}} ${{r2.top - 8}} Q ${{r2.left + r2.width * 0.5}} ${{rs.bottom + 42}} ${{rs.left + rs.width * 0.70}} ${{rs.bottom + 14}}`;
    setDynamicArrow(sl, d1, sp, 1);
    setDynamicArrow(sr, d2, sp, 1);
  }} else {{
    sl.style.opacity = '0'; sr.style.opacity = '0';
  }}

  // Complementary records appear on opposite phones
  const compFade = easeOut(prog(t, 20.8, 21.6));
  document.getElementById('hp1-tx2').style.opacity = String(compFade);
  document.getElementById('hp2-tx2').style.opacity = String(compFade);

  // Highlight Bluetooth teaser near end
  const bt = document.getElementById('bt-teaser');
  if (t >= 37.0) bt.classList.add('highlight-ring');
  else bt.classList.remove('highlight-ring');
}};
window.__HYPERFRAMES_SEEK__(0);
</script>
</body>
</html>"""
    with open(os.path.join(COMP_DIR, 'part4_offline_multi_hp.html'), 'w', encoding='utf-8') as f:
        f.write(html)


def main():
    build_part1()
    build_part2()
    build_part3()
    build_part4()
    print('Generated 4 Hyperframes HTML compositions in', COMP_DIR)


if __name__ == '__main__':
    main()
