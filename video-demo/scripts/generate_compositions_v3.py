#!/usr/bin/env python3
"""
Generate 5 Hyperframes 9:16 vertical HTML compositions (1080x1920)
with 1:1 Flutter POS-Syifa V3 Dense Operational POS UI parity:
- Live parent screen behind every modal scrim (zero grey void)
- Proportional modal heights (85% long forms, 58-62% compact sheets)
- Zero "Simulasi" wording (real operational Bluetooth 58mm thermal printing)
- In-menu transaction histories, Kelola Sumber button, open custom qty input,
  WhatsApp kasbon reminder, Tutup Kas, Laba Kotor, Perlu Perhatian, Produk Terlaris,
  and 2-HP sync displaying BOTH transactions in BOTH phone lists.
"""

import json
from pathlib import Path

ROOT = Path("/working_dir/c_c0433bea886374e9/POS-Syifa/video-demo")
COMP_DIR = ROOT / "compositions"
TIMINGS_PATH = ROOT / "assets" / "timings_v3.json"

COMP_DIR.mkdir(parents=True, exist_ok=True)


BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

:root {
  --bg-stage: #111817;
  --canvas: #F6F7F5;
  --surface: #FFFFFF;
  --surface-muted: #EFF2EE;
  --border: #DCE3DF;
  --primary: #0F766E;
  --primary-soft: #E6F4F1;
  --jasa: #0369A1;
  --jasa-soft: #E0F2FE;
  --kasbon: #92400E;
  --kasbon-soft: #FEF3C7;
  --danger: #B91C1C;
  --danger-soft: #FEE2E2;
  --text: #0F172A;
  --text-sec: #475569;
  --accent-active: #0F766E;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

html, body {
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: var(--bg-stage);
  font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  color: var(--text);
  -webkit-font-smoothing: antialiased;
}

.stage {
  position: relative;
  width: 1080px;
  height: 1920px;
  background:
    radial-gradient(circle at 20% 10%, rgba(15, 118, 110, 0.24), transparent 44%),
    radial-gradient(circle at 82% 84%, rgba(3, 105, 161, 0.18), transparent 42%),
    linear-gradient(165deg, #0D1413 0%, #162220 52%, #0F171A 100%);
  overflow: hidden;
}

.top-progress-track {
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 8px;
  background: rgba(255,255,255,0.12);
  z-index: 60;
}
.top-progress-fill {
  height: 100%;
  width: 0%;
  background: linear-gradient(90deg, #14B8A6, #38BDF8);
}

.episode-header {
  position: absolute;
  top: 34px;
  left: 56px;
  right: 56px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  z-index: 30;
}
.ep-badge {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 10px 20px;
  border-radius: 12px;
  background: rgba(255,255,255,0.1);
  border: 1px solid rgba(255,255,255,0.18);
  color: #F8FAFC;
  font-size: 22px;
  font-weight: 800;
  letter-spacing: 0.3px;
}
.ep-dot {
  width: 12px; height: 12px;
  border-radius: 50%;
  background: #14B8A6;
}
.ep-step-pill {
  padding: 10px 20px;
  border-radius: 12px;
  background: rgba(15, 118, 110, 0.26);
  border: 1px solid rgba(20, 184, 166, 0.45);
  color: #CCFBF1;
  font-size: 21px;
  font-weight: 700;
}

/* Single Phone Mockup */
.phone-wrap {
  position: absolute;
  top: 118px;
  left: 50%;
  transform: translateX(-50%);
  width: 720px;
  height: 1468px;
  border-radius: 54px;
  background: #0B0F10;
  padding: 16px;
  box-shadow: 0 34px 90px rgba(0, 0, 0, 0.55), 0 0 0 2px rgba(255,255,255,0.14);
  z-index: 10;
}
.phone-screen {
  position: relative;
  width: 100%;
  height: 100%;
  border-radius: 40px;
  background: var(--canvas);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.status-bar {
  height: 44px;
  padding: 0 26px;
  background: var(--surface);
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 16px;
  font-weight: 700;
  color: var(--text);
  flex-shrink: 0;
}

.app-bar {
  background: var(--surface);
  padding: 10px 20px 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 4px solid var(--accent-active);
  flex-shrink: 0;
}
.app-bar-title { font-size: 26px; font-weight: 800; color: var(--text); line-height: 1.15; }
.app-bar-sub { font-size: 14px; font-weight: 600; color: var(--text-sec); margin-top: 2px; }
.app-bar-actions { display: flex; align-items: center; gap: 10px; }

.gear-btn {
  width: 42px;
  height: 42px;
  border-radius: 12px;
  background: var(--surface-muted);
  border: 1.5px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  color: var(--text);
  font-weight: 800;
}

.conn-pill {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 7px 14px;
  border-radius: 999px;
  font-size: 14px;
  font-weight: 700;
  background: var(--primary-soft);
  color: var(--primary);
  border: 1px solid rgba(15, 118, 110, 0.25);
}
.conn-pill.offline {
  background: var(--kasbon-soft);
  color: var(--kasbon);
  border-color: rgba(146, 64, 14, 0.35);
}
.conn-dot { width: 9px; height: 9px; border-radius: 50%; background: currentColor; }

.phone-body {
  flex: 1;
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  background: var(--canvas);
}

.bottom-nav {
  height: 92px;
  background: var(--surface);
  border-top: 1.5px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-around;
  padding: 0 10px 8px;
  flex-shrink: 0;
}
.nav-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  color: var(--text-sec);
  font-size: 13px;
  font-weight: 600;
  height: 100%;
}
.nav-item .nav-indicator {
  width: 34px; height: 4px; border-radius: 3px; background: transparent; margin-bottom: 4px;
}
.nav-item.active { font-weight: 800; }
.nav-item.active.teal { color: var(--primary); }
.nav-item.active.teal .nav-indicator { background: var(--primary); }
.nav-item.active.sky { color: var(--jasa); }
.nav-item.active.sky .nav-indicator { background: var(--jasa); }
.nav-item.active.amber { color: var(--kasbon); }
.nav-item.active.amber .nav-indicator { background: var(--kasbon); }
.nav-item.active.slate { color: var(--text); }
.nav-item.active.slate .nav-indicator { background: var(--text); }

.nav-scan-btn {
  width: 82px; height: 56px; border-radius: 16px; background: var(--primary);
  color: #FFFFFF; display: flex; align-items: center; justify-content: center;
  font-size: 18px; letter-spacing: 0.6px; font-weight: 800;
  box-shadow: 0 6px 16px rgba(15, 118, 110, 0.3);
}

/* Primitives */
.tabular { font-variant-numeric: tabular-nums; }
.panel { background: var(--surface); border: 1.5px solid var(--border); border-radius: 16px; padding: 14px 16px; }
.strip { background: var(--surface-muted); border: 1.5px solid var(--border); border-radius: 14px; padding: 12px 14px; }
.chip-row { display: flex; gap: 8px; flex-wrap: nowrap; overflow: hidden; }
.chip {
  padding: 8px 14px; border-radius: 11px; background: var(--surface);
  border: 1.5px solid var(--border); font-size: 15px; font-weight: 700;
  color: var(--text); white-space: nowrap;
}
.chip.active-teal { background: var(--primary); border-color: var(--primary); color: #FFF; }
.chip.active-sky { background: var(--jasa); border-color: var(--jasa); color: #FFF; }
.chip.active-amber { background: var(--kasbon); border-color: var(--kasbon); color: #FFF; }
.chip.active-slate { background: var(--text); border-color: var(--text); color: #FFF; }

.subtab-bar {
  display: flex;
  gap: 8px;
  padding: 10px 16px 6px;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
}
.subtab-pill {
  flex: 1;
  padding: 10px 12px;
  border-radius: 12px;
  text-align: center;
  font-size: 16px;
  font-weight: 800;
  color: var(--text-sec);
  background: var(--surface-muted);
}
.subtab-pill.active {
  background: var(--primary);
  color: #FFF;
}
.subtab-pill.active-slate {
  background: var(--text);
  color: #FFF;
}

.badge {
  display: inline-flex; align-items: center; padding: 4px 10px;
  border-radius: 8px; font-size: 13px; font-weight: 700;
}
.badge-teal { background: var(--primary-soft); color: var(--primary); }
.badge-sky { background: var(--jasa-soft); color: var(--jasa); }
.badge-amber { background: var(--kasbon-soft); color: var(--kasbon); }
.badge-red { background: var(--danger-soft); color: var(--danger); }
.badge-neutral { background: var(--surface-muted); color: var(--text-sec); }

.btn-primary {
  width: 100%; padding: 14px 18px; border-radius: 14px; background: var(--primary);
  color: #FFF; font-size: 18px; font-weight: 800; text-align: center;
}
.btn-sky { background: var(--jasa); }
.btn-amber { background: var(--kasbon); }
.btn-wa { background: #15803D; }
.btn-outline {
  width: 100%; padding: 12px 16px; border-radius: 14px; background: var(--surface);
  border: 1.5px solid var(--border); color: var(--text); font-size: 16px; font-weight: 700; text-align: center;
}
.btn-danger-soft {
  padding: 8px 12px; border-radius: 10px; background: var(--danger-soft);
  border: 1px solid rgba(185,28,28,0.25); color: var(--danger); font-size: 13px; font-weight: 800;
}
.btn-teal-soft {
  padding: 8px 12px; border-radius: 10px; background: var(--primary-soft);
  border: 1px solid rgba(15,118,110,0.28); color: var(--primary); font-size: 13px; font-weight: 800;
}

.input-box { background: var(--surface); border: 1.8px solid var(--border); border-radius: 13px; padding: 10px 14px; }
.input-box.focused { border-color: var(--primary); box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14); }
.input-label { font-size: 13px; font-weight: 700; color: var(--text-sec); margin-bottom: 4px; }
.input-val { font-size: 19px; font-weight: 700; color: var(--text); min-height: 26px; display: flex; align-items: center; }
.input-val.placeholder { color: #94A3B8; font-weight: 500; }
.cursor-blink { display: inline-block; width: 2.5px; height: 20px; background: var(--primary); margin-left: 2px; }

/* Live-Backdrop Modal Sheet (ZERO dead grey void!) */
.sheet-scrim {
  position: absolute;
  inset: 0;
  background: rgba(15, 23, 42, 0.42);
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  z-index: 25;
}
.sheet-box {
  background: var(--surface);
  border-radius: 28px 28px 0 0;
  padding: 12px 20px 22px;
  display: flex;
  flex-direction: column;
  gap: 11px;
  box-shadow: 0 -16px 40px rgba(15, 23, 42, 0.25);
  overflow: hidden;
}
.sheet-handle {
  width: 46px;
  height: 5px;
  border-radius: 99px;
  background: #CBD5E1;
  margin: 0 auto 4px;
  flex-shrink: 0;
}
.sheet-title-row { display: flex; align-items: center; justify-content: space-between; }
.sheet-title { font-size: 22px; font-weight: 800; color: var(--text); }

/* Product Grid */
.prod-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 11px; padding: 12px 16px; }
.prod-card {
  background: var(--surface); border: 1.5px solid var(--border); border-radius: 16px;
  overflow: hidden; display: flex; flex-direction: column;
}
.prod-card.in-cart { border-color: var(--primary); border-width: 2.2px; }
.prod-thumb { height: 84px; position: relative; display: flex; align-items: center; justify-content: center; }
.prod-qty-pill {
  position: absolute; top: 8px; right: 8px; background: var(--primary); color: #FFF;
  font-size: 13px; font-weight: 800; padding: 3px 8px; border-radius: 8px;
}
.prod-info { padding: 9px 12px 11px; display: flex; flex-direction: column; gap: 4px; }
.prod-name { font-size: 16px; font-weight: 800; color: var(--text); line-height: 1.2; }
.prod-stock { font-size: 13px; font-weight: 600; color: var(--text-sec); }
.prod-price { font-size: 17px; font-weight: 800; color: var(--primary); }

.cart-bar {
  margin-top: auto; background: var(--surface); border-top: 2px solid var(--primary);
  padding: 12px 16px; display: flex; align-items: center; justify-content: space-between;
}

/* Scanner Overlay */
.scanner-overlay {
  position: absolute; inset: 0; background: #0F172A; color: #FFF;
  display: flex; flex-direction: column; z-index: 35;
}
.scanner-viewfinder {
  flex: 1; position: relative; display: flex; align-items: center; justify-content: center;
  background: radial-gradient(circle at center, #1E293B 0%, #090D16 75%);
}
.scan-frame {
  width: 440px; height: 240px; border: 4px solid #14B8A6; border-radius: 22px;
  position: relative; display: flex; flex-direction: column; align-items: center; justify-content: center;
  background: rgba(20, 184, 166, 0.08);
}
.scan-laser {
  position: absolute; left: 16px; right: 16px; height: 4px;
  background: #2DD4BF; box-shadow: 0 0 14px #2DD4BF;
}
.barcode-bars {
  font-family: 'JetBrains Mono', monospace; font-size: 20px; letter-spacing: 3px;
  color: #E2E8F0; margin-top: 10px;
}

/* Thermal 58mm Paper */
.receipt-paper {
  background: #FFFDF9; border: 1.5px solid #CBD5E1; border-radius: 10px;
  padding: 14px 16px; font-family: 'JetBrains Mono', monospace; font-size: 14px;
  line-height: 1.44; color: #0F172A; width: 100%; max-width: 460px; margin: 0 auto;
}
.receipt-dash { text-align: center; color: #64748B; letter-spacing: 1px; margin: 3px 0; }
.receipt-row { display: flex; justify-content: space-between; gap: 8px; }

/* Dual Phone Layout (Part 5 Offline -> Online Sync) */
.dual-phone-wrap {
  position: absolute; top: 158px; left: 30px; right: 30px;
  display: flex; gap: 20px; z-index: 10;
}
.mini-phone {
  flex: 1; height: 1320px; border-radius: 38px; background: #0B0F10; padding: 11px;
  box-shadow: 0 24px 60px rgba(0,0,0,0.48), 0 0 0 2px rgba(255,255,255,0.14);
}
.mini-screen {
  width: 100%; height: 100%; border-radius: 28px; background: var(--canvas);
  overflow: hidden; display: flex; flex-direction: column;
}

/* Dynamic Pointer / Spotlight / Arrow Layer */
.fx-layer { position: absolute; inset: 0; pointer-events: none; z-index: 45; }
.spotlight-ring {
  position: absolute; border-radius: 18px; border: 5px solid #FACC15;
  box-shadow: 0 0 0 6px rgba(250, 204, 21, 0.25), 0 0 28px rgba(250, 204, 21, 0.55);
  display: none;
}
.tap-ripple {
  position: absolute; width: 68px; height: 68px; margin-left: -34px; margin-top: -34px;
  border-radius: 50%; background: rgba(250, 204, 21, 0.35); border: 4px solid #FACC15;
  display: none;
}
.callout-pill {
  position: absolute; padding: 11px 18px; border-radius: 14px; background: #0F172A;
  color: #FEF08A; border: 2px solid #FACC15; font-size: 21px; font-weight: 800;
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45); max-width: 420px; line-height: 1.25;
  display: none;
}

/* Intro Bumper Overlay */
.bumper-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(155deg, #0D1B1A 0%, #0F766E 100%);
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  padding: 80px; text-align: center; color: #FFF; z-index: 55;
}
.bumper-ep {
  padding: 10px 24px; border-radius: 999px; background: rgba(255,255,255,0.16);
  border: 1.5px solid rgba(255,255,255,0.3); font-size: 24px; font-weight: 800;
  letter-spacing: 0.6px; margin-bottom: 24px;
}
.bumper-title { font-size: 58px; font-weight: 800; line-height: 1.12; margin-bottom: 20px; }
.bumper-sub { font-size: 27px; font-weight: 600; color: #CCFBF1; line-height: 1.38; }

/* Auto-Caption Bar */
.caption-wrap {
  position: absolute; left: 48px; right: 48px; bottom: 50px;
  display: flex; justify-content: center; z-index: 50;
}
.caption-box {
  background: rgba(15, 23, 42, 0.9); border: 1.5px solid rgba(255, 255, 255, 0.16);
  border-radius: 20px; padding: 16px 24px; text-align: center; max-width: 980px;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45); min-height: 88px;
  display: flex; align-items: center; justify-content: center; flex-wrap: wrap; gap: 7px 10px;
}
.cap-word { font-size: 31px; font-weight: 800; color: #F8FAFC; line-height: 1.24; }
.cap-word.active { color: #FACC15; transform: scale(1.06); }
"""


COMMON_JS = """
const TIMING_DATA = __TIMING_JSON__;
window.__HYPERFRAMES_DURATION__ = TIMING_DATA.duration;
function S(n) { return TIMING_DATA.sentences[n - 1]; }
function at(n, frac) { const x = S(n); return x.start + frac * (x.end - x.start); }

function renderCaption(t) {
  const box = document.getElementById('caption-box');
  const words = TIMING_DATA.words;
  if (!words || !words.length) { box.style.visibility = 'hidden'; return; }
  let activeIdx = -1;
  for (let i = 0; i < words.length; i++) {
    if (t >= words[i].start && t <= words[i].end + 0.12) { activeIdx = i; break; }
  }
  if (activeIdx === -1) {
    if (t < words[0].start || t > words[words.length - 1].end + 0.45) {
      box.style.visibility = 'hidden';
      return;
    }
    for (let i = words.length - 1; i >= 0; i--) {
      if (t >= words[i].start) { activeIdx = i; break; }
    }
  }
  box.style.visibility = 'visible';
  const chunkSize = 5;
  const chunkStart = Math.floor(activeIdx / chunkSize) * chunkSize;
  const chunk = words.slice(chunkStart, chunkStart + chunkSize);
  box.innerHTML = chunk.map((w, idx) => {
    const isAct = (chunkStart + idx) === activeIdx;
    return `<span class="cap-word ${isAct ? 'active' : ''}">${w.word}</span>`;
  }).join('');
}

function typedSlice(fullText, t, startT, endT) {
  if (t <= startT) return '';
  if (t >= endT) return fullText;
  const p = (t - startT) / Math.max(0.01, endT - startT);
  const n = Math.max(1, Math.min(fullText.length, Math.ceil(p * fullText.length)));
  return fullText.slice(0, n);
}

function hidePointer() {
  document.getElementById('spotlight-ring').style.display = 'none';
  document.getElementById('tap-ripple').style.display = 'none';
  document.getElementById('callout-pill').style.display = 'none';
  document.getElementById('arrow-path').setAttribute('d', '');
  document.getElementById('arrow-head').style.display = 'none';
}

function pointToTarget(selector, label, opts = {}) {
  const el = document.querySelector(selector);
  if (!el) { hidePointer(); return; }
  const rect = el.getBoundingClientRect();
  if (rect.width < 2 || rect.height < 2) { hidePointer(); return; }

  const pad = opts.pad ?? 6;
  const ring = document.getElementById('spotlight-ring');
  ring.style.display = 'block';
  ring.style.left = (rect.left - pad) + 'px';
  ring.style.top = (rect.top - pad) + 'px';
  ring.style.width = (rect.width + pad * 2) + 'px';
  ring.style.height = (rect.height + pad * 2) + 'px';

  const ripple = document.getElementById('tap-ripple');
  if (opts.tap) {
    ripple.style.display = 'block';
    ripple.style.left = (rect.left + rect.width / 2) + 'px';
    ripple.style.top = (rect.top + rect.height / 2) + 'px';
    const sc = 0.85 + 0.3 * (opts.tapProgress ?? 0.5);
    ripple.style.transform = `scale(${sc.toFixed(2)})`;
  } else {
    ripple.style.display = 'none';
  }

  const pill = document.getElementById('callout-pill');
  const arrowPath = document.getElementById('arrow-path');
  const arrowHead = document.getElementById('arrow-head');
  if (!label) {
    pill.style.display = 'none';
    arrowPath.setAttribute('d', '');
    arrowHead.style.display = 'none';
    return;
  }

  pill.style.display = 'block';
  pill.textContent = label;
  const pillRect = pill.getBoundingClientRect();
  const pw = pillRect.width || 280;
  const ph = pillRect.height || 54;

  const targetCx = rect.left + rect.width / 2;
  const targetCy = rect.top + rect.height / 2;
  const preferSide = opts.side || (targetCy > 1250 ? 'top' : (targetCx > 540 ? 'left' : 'right'));

  let px, py, sx, sy, ex, ey, cx1, cy1;
  if (preferSide === 'top') {
    px = Math.max(36, Math.min(1044 - pw, targetCx - pw / 2));
    py = Math.max(126, rect.top - ph - (opts.gap ?? 72));
    sx = px + pw / 2; sy = py + ph;
    ex = targetCx; ey = rect.top - pad - 4;
    cx1 = (sx + ex) / 2 + 22; cy1 = (sy + ey) / 2;
  } else if (preferSide === 'bottom') {
    px = Math.max(36, Math.min(1044 - pw, targetCx - pw / 2));
    py = Math.min(1630 - ph, rect.bottom + (opts.gap ?? 68));
    sx = px + pw / 2; sy = py;
    ex = targetCx; ey = rect.bottom + pad + 4;
    cx1 = (sx + ex) / 2 - 22; cy1 = (sy + ey) / 2;
  } else if (preferSide === 'left') {
    px = 28;
    py = Math.max(140, Math.min(1590 - ph, targetCy - ph / 2 - 36));
    sx = px + pw; sy = py + ph / 2;
    ex = rect.left - pad - 4; ey = targetCy;
    cx1 = (sx + ex) / 2; cy1 = sy - 24;
  } else {
    px = Math.max(1052 - pw, 620);
    py = Math.max(140, Math.min(1590 - ph, targetCy - ph / 2 - 36));
    sx = px; sy = py + ph / 2;
    ex = rect.right + pad + 4; ey = targetCy;
    cx1 = (sx + ex) / 2; cy1 = sy - 24;
  }

  pill.style.left = px + 'px';
  pill.style.top = py + 'px';

  arrowPath.setAttribute('d', `M ${sx} ${sy} Q ${cx1} ${cy1} ${ex} ${ey}`);
  const ang = Math.atan2(ey - cy1, ex - cx1);
  const sz = 14;
  const x1 = ex - sz * Math.cos(ang - 0.5);
  const y1 = ey - sz * Math.sin(ang - 0.5);
  const x2 = ex - sz * Math.cos(ang + 0.5);
  const y2 = ey - sz * Math.sin(ang + 0.5);
  arrowHead.setAttribute('points', `${ex},${ey} ${x1},${y1} ${x2},${y2}`);
  arrowHead.style.display = 'block';
}

function setShell(tabKey, title, subtitle, accentColor, onlineText, isOffline, showGear) {
  document.documentElement.style.setProperty('--accent-active', accentColor);
  document.getElementById('ab-title').textContent = title;
  document.getElementById('ab-sub').textContent = subtitle;
  const pill = document.getElementById('conn-pill');
  pill.className = 'conn-pill' + (isOffline ? ' offline' : '');
  document.getElementById('conn-text').textContent = onlineText;
  const gear = document.getElementById('ab-gear');
  if (gear) gear.style.display = showGear ? 'flex' : 'none';

  document.querySelectorAll('.nav-item').forEach(el => {
    const k = el.getAttribute('data-tab');
    el.className = 'nav-item' + (k === tabKey ? ' active ' + el.getAttribute('data-color') : '');
  });
}

function withSheet(parentHtml, sheetHtml, heightPct) {
  return `
    <div style="position:relative;flex:1;display:flex;flex-direction:column;overflow:hidden;">
      <div style="flex:1;display:flex;flex-direction:column;overflow:hidden;">${parentHtml}</div>
      <div class="sheet-scrim">
        <div class="sheet-box" style="height:auto;max-height:${heightPct}%;padding-bottom:24px;">
          <div class="sheet-handle"></div>
          ${sheetHtml}
        </div>
      </div>
    </div>
  `;
}

window.__HYPERFRAMES_SEEK__ = function(t) {
  const dur = window.__HYPERFRAMES_DURATION__;
  const pct = Math.max(0, Math.min(100, (t / dur) * 100));
  document.getElementById('top-progress-fill').style.width = pct.toFixed(2) + '%';
  renderScene(t);
  renderCaption(t);
};
"""


def build_html(part_num, ep_badge, bumper_title, bumper_sub, timing_entry, scene_js, dual_phone=False):
    timing_json = json.dumps(
        {
            "duration": timing_entry["total_duration"],
            "words": timing_entry["word_timings"],
            "sentences": timing_entry["sentences"],
        },
        ensure_ascii=False,
    )
    js = COMMON_JS.replace("__TIMING_JSON__", timing_json) + "\n" + scene_js

    dual_block = ""
    if dual_phone:
        dual_block = """
  <div id="dual-phone-wrap" class="dual-phone-wrap" style="display:none;">
    <div class="mini-phone"><div class="mini-screen" id="mini-hp1"></div></div>
    <div class="mini-phone"><div class="mini-screen" id="mini-hp2"></div></div>
  </div>
"""

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<title>POS-Syifa V3 Part {part_num}</title>
<style>{BASE_CSS}</style>
</head>
<body>
<div class="stage">
  <div class="top-progress-track"><div class="top-progress-fill" id="top-progress-fill"></div></div>

  <div class="episode-header">
    <div class="ep-badge"><span class="ep-dot"></span><span>{ep_badge}</span></div>
    <div class="ep-step-pill" id="ep-step-pill">POS-Syifa V3</div>
  </div>

  <div class="phone-wrap" id="single-phone-wrap">
    <div class="phone-screen">
      <div class="status-bar">
        <span>09:15</span>
        <span>5G &bull; 98%</span>
      </div>
      <div class="app-bar">
        <div>
          <div class="app-bar-title" id="ab-title">Kasir Toko</div>
          <div class="app-bar-sub" id="ab-sub">Toko Syifa</div>
        </div>
        <div class="app-bar-actions">
          <div class="conn-pill" id="conn-pill"><span class="conn-dot"></span><span id="conn-text">Online</span></div>
          <div class="gear-btn" id="ab-gear" style="display:none;" title="Pengaturan Toko">&#9881;</div>
        </div>
      </div>

      <div class="phone-body" id="phone-body"></div>

      <div class="bottom-nav">
        <div class="nav-item active teal" data-tab="kasir" data-color="teal"><div class="nav-indicator"></div><span>Kasir Toko</span></div>
        <div class="nav-item" data-tab="jasa" data-color="sky"><div class="nav-indicator"></div><span>Jasa Saldo</span></div>
        <div class="nav-scan-btn" id="nav-scan-btn">SCAN</div>
        <div class="nav-item" data-tab="kasbon" data-color="amber"><div class="nav-indicator"></div><span>Kasbon</span></div>
        <div class="nav-item" data-tab="laporan" data-color="slate"><div class="nav-indicator"></div><span>Laporan</span></div>
      </div>
    </div>
  </div>

{dual_block}

  <div class="fx-layer">
    <svg width="1080" height="1920" style="position:absolute;inset:0;overflow:visible;">
      <path id="arrow-path" d="" fill="none" stroke="#FACC15" stroke-width="5" stroke-linecap="round" />
      <polygon id="arrow-head" points="" fill="#FACC15" style="display:none;" />
    </svg>
    <div class="spotlight-ring" id="spotlight-ring"></div>
    <div class="tap-ripple" id="tap-ripple"></div>
    <div class="callout-pill" id="callout-pill"></div>
  </div>

  <div class="caption-wrap">
    <div class="caption-box" id="caption-box"></div>
  </div>

  <div class="bumper-overlay" id="bumper-overlay">
    <div class="bumper-ep">{ep_badge}</div>
    <div class="bumper-title">{bumper_title}</div>
    <div class="bumper-sub">{bumper_sub}</div>
  </div>
</div>

<script>
{js}
window.__HYPERFRAMES_SEEK__(0);
</script>
</body>
</html>
"""


# ==============================================================================
# PART 1: Pengaturan Toko & Printer + Kelola Produk + Batch Stok FEFO (82.70s)
# ==============================================================================
PART1_JS = """
function laporanBackdropHtml() {
  return `
    <div class="subtab-bar">
      <div class="subtab-pill active-slate">Laporan Harian</div>
      <div class="subtab-pill" id="btn-sub-kelola">Kelola Produk</div>
    </div>
    <div style="padding:14px 16px;display:flex;flex-direction:column;gap:12px;">
      <div class="chip-row">
        <div class="chip active-slate">Hari Ini</div>
        <div class="chip">7 Hari</div>
        <div class="chip">Bulan Ini</div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="panel"><div style="font-size:13px;color:var(--text-sec);font-weight:700;">Kas Tunai Awal</div><div class="tabular" style="font-size:22px;font-weight:800;color:var(--primary);margin-top:4px;">Rp500.000</div></div>
        <div class="panel"><div style="font-size:13px;color:var(--text-sec);font-weight:700;">Saldo Digital</div><div class="tabular" style="font-size:22px;font-weight:800;color:var(--jasa);margin-top:4px;">Rp3.500.000</div></div>
      </div>
      <div class="panel">
        <div style="font-size:15px;font-weight:800;margin-bottom:8px;">Sumber Saldo Aktif</div>
        <div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--border);"><span style="font-weight:700;">DANA</span><span class="tabular" style="font-weight:800;">Rp1.500.000</span></div>
        <div style="display:flex;justify-content:space-between;padding:8px 0;"><span style="font-weight:700;">BRI</span><span class="tabular" style="font-weight:800;">Rp2.000.000</span></div>
      </div>
      <div class="panel">
        <div style="font-size:15px;font-weight:800;margin-bottom:6px;">Perlu Perhatian</div>
        <div style="display:flex;gap:8px;"><span class="badge badge-amber">2 Segera Exp</span><span class="badge badge-red">1 Stok Menipis</span></div>
      </div>
    </div>
  `;
}

function kelolaProdukHtml(opts = {}) {
  const totalCount = opts.totalCount ?? 10;
  const expCount = opts.expCount ?? 2;
  const lowCount = opts.lowCount ?? 1;
  const minyakStock = opts.minyakStock ?? '12 liter';
  const extraRows = [];
  if (opts.hasKopi) {
    extraRows.push(`
      <div class="panel" style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px;border-color:var(--primary);background:#F0FDFA;">
        <div>
          <div style="font-size:16px;font-weight:800;">Kopi Kapal Api</div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Minuman &bull; 8991002101012 &bull; pcs</div>
        </div>
        <div style="text-align:right;">
          <div class="tabular" style="font-size:17px;font-weight:800;color:var(--primary);">Rp2.500</div>
          <span class="badge badge-teal">Baru Ditambah</span>
        </div>
      </div>
    `);
  }
  if (opts.hasBawang) {
    extraRows.push(`
      <div class="panel" style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px;border-color:#D97706;background:#FFFBEB;">
        <div>
          <div style="font-size:16px;font-weight:800;">Bawang Merah</div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Sayur &bull; 5 kg &bull; Exp +7 hari</div>
        </div>
        <div style="text-align:right;">
          <div class="tabular" style="font-size:17px;font-weight:800;color:var(--primary);">Rp40.000/kg</div>
          <span class="badge badge-amber">Segera Exp</span>
        </div>
      </div>
    `);
  }
  return `
    <div class="subtab-bar">
      <div class="subtab-pill">Laporan Harian</div>
      <div class="subtab-pill active-slate">Kelola Produk</div>
    </div>
    <div style="padding:12px 16px;display:flex;flex-direction:column;gap:10px;">
      <div id="metric-strip" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">
        <div class="strip" style="text-align:center;padding:10px 8px;">
          <div style="font-size:12px;color:var(--text-sec);font-weight:700;">Total Produk</div>
          <div class="tabular" style="font-size:21px;font-weight:800;color:var(--text);">${totalCount}</div>
        </div>
        <div class="strip" style="text-align:center;padding:10px 8px;background:var(--kasbon-soft);border-color:#FCD34D;">
          <div style="font-size:12px;color:var(--kasbon);font-weight:700;">Segera Exp</div>
          <div class="tabular" style="font-size:21px;font-weight:800;color:var(--kasbon);">${expCount}</div>
        </div>
        <div class="strip" style="text-align:center;padding:10px 8px;background:var(--danger-soft);border-color:#FCA5A5;">
          <div style="font-size:12px;color:var(--danger);font-weight:700;">Stok Menipis</div>
          <div class="tabular" style="font-size:21px;font-weight:800;color:var(--danger);">${lowCount}</div>
        </div>
      </div>
      <div style="display:flex;gap:10px;align-items:center;">
        <div class="input-box" style="flex:1;padding:9px 12px;"><span style="color:#94A3B8;font-size:15px;font-weight:600;">Cari produk atau barcode...</span></div>
        <div id="btn-add-prod" class="btn-primary" style="width:auto;padding:11px 16px;font-size:15px;">+ Tambah Produk</div>
      </div>
      ${extraRows.join('')}
      <div class="panel" style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px;">
        <div>
          <div style="font-size:16px;font-weight:800;">Minyak Goreng 1L</div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Sembako &bull; Stok ${minyakStock} &bull; FEFO</div>
        </div>
        <div style="display:flex;align-items:center;gap:8px;">
          <div class="tabular" style="font-size:16px;font-weight:800;color:var(--primary);">Rp18.000</div>
          <div id="btn-restock-minyak" class="btn-teal-soft">Restock Batch</div>
        </div>
      </div>
      <div class="panel" style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px;">
        <div>
          <div style="font-size:16px;font-weight:800;">Beras Ramos 5kg</div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Sembako &bull; 8991002100015 &bull; 14 karung</div>
        </div>
        <div class="tabular" style="font-size:16px;font-weight:800;color:var(--primary);">Rp68.000</div>
      </div>
      <div class="panel" style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px;">
        <div>
          <div style="font-size:16px;font-weight:800;">Ikan Lele Segar</div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Ikan &bull; 3.5 kg &bull; Exp +2 hari</div>
        </div>
        <span class="badge badge-amber">Segera Exp</span>
      </div>
    </div>
  `;
}

function renderScene(t) {
  const bumper = document.getElementById('bumper-overlay');
  const body = document.getElementById('phone-body');
  const stepPill = document.getElementById('ep-step-pill');

  if (t < 2.0) {
    bumper.style.display = 'flex';
    bumper.style.opacity = t > 1.55 ? String(Math.max(0, 1 - (t - 1.55) / 0.45)) : '1';
    hidePointer();
    return;
  }
  bumper.style.display = 'none';
  setShell('laporan', 'Laporan & Kelola', 'Toko Syifa', '#0F172A', 'Online', false, true);

  // S1-S3: Laporan & ketuk ikon pengaturan
  if (t < S(4).start) {
    stepPill.textContent = '1. Pengaturan Toko & Printer';
    body.innerHTML = laporanBackdropHtml();
    if (t >= at(3, 0.35)) {
      pointToTarget('#ab-gear', 'Ketuk Ikon Pengaturan Toko', { side: 'bottom', tap: t >= at(3, 0.78) });
    } else {
      hidePointer();
    }
    return;
  }

  // S4: Modal Pengaturan Toko & Printer
  if (t < S(5).start) {
    stepPill.textContent = '2. Atur Identitas & Printer 58mm';
    const saved = t >= at(4, 0.90);
    const sheet = `
      <div class="sheet-title-row">
        <div class="sheet-title">Pengaturan Toko &amp; Printer</div>
        <span class="badge badge-teal">Tersimpan Lokal</span>
      </div>
      <div class="input-box"><div class="input-label">Nama Toko</div><div class="input-val">Toko Syifa</div></div>
      <div class="input-box"><div class="input-label">Alamat Toko</div><div class="input-val">Jl. Raya Banjar No. 18</div></div>
      <div class="input-box"><div class="input-label">Nomor WhatsApp Toko</div><div class="input-val">0812-2345-6789</div></div>
      <div class="input-box"><div class="input-label">Catatan Footer Struk</div><div class="input-val">Terima kasih sudah berbelanja!</div></div>
      <div id="printer-bt-box" class="panel" style="border-color:var(--primary);background:var(--primary-soft);display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="font-size:13px;font-weight:700;color:var(--primary);">Printer Thermal Bluetooth (58mm)</div>
          <div style="font-size:17px;font-weight:800;color:var(--text);margin-top:2px;">RPP02N Thermal 58mm</div>
          <div style="font-size:13px;font-weight:700;color:#15803D;">&#9679; Terhubung</div>
        </div>
        <div class="btn-outline" style="width:auto;padding:8px 12px;font-size:13px;">Ganti Printer</div>
      </div>
      <div id="btn-save-settings" class="btn-primary" style="margin-top:6px;">${saved ? 'Pengaturan Tersimpan' : 'Simpan Pengaturan'}</div>
    `;
    body.innerHTML = withSheet(laporanBackdropHtml(), sheet, 85);
    if (t >= at(4, 0.40) && t < at(4, 0.78)) {
      pointToTarget('#printer-bt-box', 'Printer Bluetooth 58mm Terhubung', { side: 'top' });
    } else if (t >= at(4, 0.78)) {
      pointToTarget('#btn-save-settings', 'Simpan Pengaturan', { side: 'top', tap: t >= at(4, 0.88) });
    } else {
      hidePointer();
    }
    return;
  }

  // S5-S7: Sub-tab Kelola Produk + 3 ringkasan + Tekan Tambah Produk
  if (t < S(8).start) {
    stepPill.textContent = '3. Ringkasan Kelola Produk';
    body.innerHTML = kelolaProdukHtml();
    if (t >= S(6).start && t < S(7).start) {
      pointToTarget('#metric-strip', '3 Ringkasan Cepat Stok & Exp', { side: 'bottom' });
    } else if (t >= S(7).start) {
      pointToTarget('#btn-add-prod', 'Tambah Produk Baru', { side: 'bottom', tap: t >= at(7, 0.60) });
    } else {
      hidePointer();
    }
    return;
  }

  // S8-S9: Modal Tambah Produk Ber-Barcode (Kopi Kapal Api)
  if (t < S(10).start) {
    stepPill.textContent = '4. Tambah Produk Ber-Barcode';
    const scanStart = at(9, 0.22);
    const scanEnd = at(9, 0.42);
    const scanned = t >= scanEnd;
    const nama = scanned ? typedSlice('Kopi Kapal Api', t, at(9, 0.43), at(9, 0.68)) : '';
    const harga = scanned ? typedSlice('2500', t, at(9, 0.68), at(9, 0.84)) : '';
    const sheet = `
      <div class="sheet-title-row">
        <div class="sheet-title">Tambah Produk Baru</div>
        <span class="badge badge-teal">Barcode / Manual</span>
      </div>
      <div style="display:flex;gap:10px;align-items:stretch;">
        <div class="input-box ${scanned ? 'focused' : ''}" style="flex:1;">
          <div class="input-label">Kode Barcode (Opsional)</div>
          <div class="input-val tabular">${scanned ? '8991002101012' : '<span style="color:#94A3B8;">Belum dipindai</span>'}</div>
        </div>
        <div id="btn-scan-crud" class="btn-primary" style="width:116px;display:flex;align-items:center;justify-content:center;font-size:16px;">SCAN</div>
      </div>
      <div class="input-box"><div class="input-label">Nama Produk</div><div class="input-val">${nama || '<span style="color:#94A3B8;">Ketik nama produk</span>'}</div></div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="input-box"><div class="input-label">Kategori</div><div class="input-val">Minuman</div></div>
        <div class="input-box"><div class="input-label">Satuan</div><div class="input-val">pcs</div></div>
      </div>
      <div class="input-box"><div class="input-label">Harga Jual (Rp)</div><div class="input-val tabular">${harga ? 'Rp' + harga : 'Rp0'}</div></div>
      <div id="btn-save-kopi" class="btn-primary" style="margin-top:6px;">Simpan Produk</div>
    `;
    let html = withSheet(kelolaProdukHtml(), sheet, 85);
    if (t >= scanStart && t < scanEnd) {
      html += `
        <div class="scanner-overlay">
          <div style="padding:18px 20px;font-size:20px;font-weight:800;">Scan Barcode Produk</div>
          <div class="scanner-viewfinder">
            <div class="scan-frame">
              <div class="scan-laser" style="top:${40 + Math.sin(t*14)*60}px;"></div>
              <div style="font-size:18px;font-weight:800;color:#5EEAD4;">Barcode Terdeteksi</div>
              <div class="barcode-bars">8991002101012</div>
            </div>
          </div>
        </div>
      `;
    }
    body.innerHTML = html;
    if (t >= S(9).start && t < scanStart) {
      pointToTarget('#btn-scan-crud', 'Scan Barcode Otomatis', { side: 'left', tap: t >= at(9, 0.16) });
    } else if (t >= at(9, 0.85)) {
      pointToTarget('#btn-save-kopi', 'Simpan Produk', { side: 'top', tap: t >= at(9, 0.92) });
    } else {
      hidePointer();
    }
    return;
  }

  // S10: Tambah Bawang Merah Tanpa Barcode
  if (t < S(11).start) {
    stepPill.textContent = '5. Produk Timbangan & Exp';
    const sheet = `
      <div class="sheet-title-row">
        <div class="sheet-title">Tambah Produk Tanpa Barcode</div>
        <span class="badge badge-amber">Timbangan / kg</span>
      </div>
      <div class="input-box focused"><div class="input-label">Nama Produk</div><div class="input-val">Bawang Merah</div></div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="input-box"><div class="input-label">Kategori</div><div class="input-val">Sayur</div></div>
        <div class="input-box"><div class="input-label">Satuan</div><div class="input-val">kg (Pecahan Aktif)</div></div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="input-box"><div class="input-label">Harga per kg</div><div class="input-val tabular">Rp40.000</div></div>
        <div class="input-box"><div class="input-label">Stok Awal</div><div class="input-val tabular">5 kg</div></div>
      </div>
      <div id="exp-field-box" class="input-box" style="border-color:#D97706;background:#FFFBEB;">
        <div class="input-label" style="color:var(--kasbon);">Tanggal Kadaluarsa Batch Awal</div>
        <div class="input-val tabular" style="color:var(--kasbon);">+7 hari (Segera Exp)</div>
      </div>
      <div id="btn-save-bawang" class="btn-primary" style="margin-top:6px;">Simpan Produk</div>
    `;
    body.innerHTML = withSheet(kelolaProdukHtml({ totalCount: 11, hasKopi: true }), sheet, 85);
    if (t >= at(10, 0.62) && t < at(10, 0.88)) {
      pointToTarget('#exp-field-box', 'Pantau Kadaluarsa Batch', { side: 'top' });
    } else if (t >= at(10, 0.88)) {
      pointToTarget('#btn-save-bawang', 'Simpan Bawang Merah', { side: 'top', tap: t >= at(10, 0.93) });
    } else {
      hidePointer();
    }
    return;
  }

  // S11: Restock Batch Minyak Goreng 1L +18L FEFO
  if (t < S(12).start) {
    stepPill.textContent = '6. Restock Batch FEFO';
    const openRestock = t >= at(11, 0.45);
    const parent = kelolaProdukHtml({ totalCount: 12, expCount: 3, hasKopi: true, hasBawang: true });
    if (!openRestock) {
      body.innerHTML = parent;
      if (t >= at(11, 0.25)) {
        pointToTarget('#btn-restock-minyak', 'Ketuk Restock Batch', { side: 'bottom', tap: t >= at(11, 0.40) });
      } else {
        hidePointer();
      }
      return;
    }
    const sheet = `
      <div class="sheet-title-row">
        <div class="sheet-title">Restock Batch: Minyak Goreng 1L</div>
        <span class="badge badge-teal">FEFO</span>
      </div>
      <div class="strip" style="display:flex;justify-content:space-between;align-items:center;">
        <span style="font-size:15px;font-weight:700;color:var(--text-sec);">Batch Lama (Keluar Duluan)</span>
        <span class="tabular" style="font-size:15px;font-weight:800;">12 liter &bull; Exp +30 hr</span>
      </div>
      <div id="restock-qty-box" class="input-box focused">
        <div class="input-label">Tambah Stok Batch Baru (liter)</div>
        <div class="input-val tabular">+18 liter</div>
      </div>
      <div class="input-box">
        <div class="input-label">Tanggal Kadaluarsa Batch Baru</div>
        <div class="input-val tabular">+180 hari (Otomatis antre FEFO)</div>
      </div>
      <div id="btn-save-restock" class="btn-primary" style="margin-top:6px;">Simpan Batch (+18 liter)</div>
    `;
    body.innerHTML = withSheet(parent, sheet, 60);
    if (t >= at(11, 0.50) && t < at(11, 0.86)) {
      pointToTarget('#restock-qty-box', 'Stok Masuk +18L Otomatis FEFO', { side: 'top' });
    } else if (t >= at(11, 0.86)) {
      pointToTarget('#btn-save-restock', 'Simpan Batch', { side: 'top', tap: t >= at(11, 0.93) });
    } else {
      hidePointer();
    }
    return;
  }

  // S12: Final Kelola Produk updated
  stepPill.textContent = 'Katalog & Batch Siap Offline';
  body.innerHTML = kelolaProdukHtml({ totalCount: 12, expCount: 3, lowCount: 1, minyakStock: '30 liter', hasKopi: true, hasBawang: true });
  hidePointer();
}
"""


# ==============================================================================
# PART 2: Kasir Toko, Qty Pecahan + Input Custom, Uang Cepat, Sub-tab Riwayat (73.76s)
# ==============================================================================
PART2_JS = """
function kasirCatalogHtml(opts = {}) {
  const count = opts.count ?? 0;
  const total = opts.total ?? 'Rp0';
  const beras = opts.beras ?? 0;
  const minyak = opts.minyak ?? 0;
  const indomie = opts.indomie ?? 0;
  const bawang = opts.bawang ?? '';
  const kangkung = opts.kangkung ?? 0;
  return `
    <div class="subtab-bar">
      <div class="subtab-pill active">Katalog</div>
      <div class="subtab-pill" id="subtab-riwayat-kasir">Riwayat (${opts.historyCount ?? 0})</div>
    </div>
    <div style="padding:10px 16px 2px;">
      <div class="input-box" style="padding:9px 12px;"><span style="color:#94A3B8;font-size:15px;font-weight:600;">Cari nama produk atau scan barcode...</span></div>
    </div>
    <div class="prod-grid">
      <div class="prod-card ${beras ? 'in-cart' : ''}">
        <div class="prod-thumb" style="background:#ECFDF5;">
          <span style="font-size:32px;font-weight:800;color:#0F766E;">BRS</span>
          ${beras ? `<span class="prod-qty-pill">${beras}x</span>` : ''}
        </div>
        <div class="prod-info">
          <div class="prod-name">Beras Ramos 5kg</div>
          <div class="prod-stock">Stok 14 karung</div>
          <div class="prod-price tabular">Rp68.000</div>
        </div>
      </div>
      <div class="prod-card ${minyak ? 'in-cart' : ''}">
        <div class="prod-thumb" style="background:#FEF3C7;">
          <span style="font-size:32px;font-weight:800;color:#B45309;">MYK</span>
          ${minyak ? `<span class="prod-qty-pill">${minyak}x</span>` : ''}
        </div>
        <div class="prod-info">
          <div class="prod-name">Minyak Goreng 1L</div>
          <div class="prod-stock">Stok 30 liter</div>
          <div class="prod-price tabular">Rp18.000</div>
        </div>
      </div>
      <div class="prod-card ${indomie ? 'in-cart' : ''}">
        <div class="prod-thumb" style="background:#FEE2E2;">
          <span style="font-size:32px;font-weight:800;color:#B91C1C;">IND</span>
          ${indomie ? `<span class="prod-qty-pill">${indomie}x</span>` : ''}
        </div>
        <div class="prod-info">
          <div class="prod-name">Indomie Goreng</div>
          <div class="prod-stock">Stok 48 pcs</div>
          <div class="prod-price tabular">Rp3.500</div>
        </div>
      </div>
      <div id="card-bawang" class="prod-card ${bawang ? 'in-cart' : ''}">
        <div class="prod-thumb" style="background:#FCE7F3;">
          <span style="font-size:32px;font-weight:800;color:#9D174D;">BWG</span>
          ${bawang ? `<span class="prod-qty-pill">${bawang}</span>` : ''}
        </div>
        <div class="prod-info">
          <div class="prod-name">Bawang Merah</div>
          <div class="prod-stock">Timbangan &bull; 5 kg</div>
          <div class="prod-price tabular">Rp40.000/kg</div>
        </div>
      </div>
      <div id="card-kangkung" class="prod-card ${kangkung ? 'in-cart' : ''}">
        <div class="prod-thumb" style="background:#DCFCE7;">
          <span style="font-size:32px;font-weight:800;color:#15803D;">KNG</span>
          ${kangkung ? `<span class="prod-qty-pill">${kangkung}x</span>` : ''}
        </div>
        <div class="prod-info">
          <div class="prod-name">Kangkung Segar</div>
          <div class="prod-stock">Sayur &bull; 12 ikat</div>
          <div class="prod-price tabular">Rp5.000</div>
        </div>
      </div>
      <div class="prod-card">
        <div class="prod-thumb" style="background:#E0F2FE;">
          <span style="font-size:32px;font-weight:800;color:#0369A1;">KPI</span>
        </div>
        <div class="prod-info">
          <div class="prod-name">Kopi Kapal Api</div>
          <div class="prod-stock">Minuman &bull; pcs</div>
          <div class="prod-price tabular">Rp2.500</div>
        </div>
      </div>
    </div>
    <div class="cart-bar">
      <div>
        <div style="font-size:14px;color:var(--text-sec);font-weight:700;">${count} item di keranjang</div>
        <div class="tabular" style="font-size:24px;font-weight:800;color:var(--text);">${total}</div>
      </div>
      <div id="btn-bayar-bar" class="btn-primary" style="width:auto;padding:13px 24px;">Bayar Sekarang</div>
    </div>
  `;
}

function kasirRiwayatHtml() {
  return `
    <div class="subtab-bar">
      <div class="subtab-pill">Katalog</div>
      <div class="subtab-pill active">Riwayat (1)</div>
    </div>
    <div style="padding:14px 16px;display:flex;flex-direction:column;gap:12px;">
      <div class="strip" style="display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:700;">Omzet Toko Hari Ini</div>
          <div class="tabular" style="font-size:22px;font-weight:800;color:var(--primary);">Rp108.000</div>
        </div>
        <div style="text-align:right;">
          <div style="font-size:13px;color:var(--text-sec);font-weight:700;">Kas Tunai</div>
          <div class="tabular" style="font-size:22px;font-weight:800;color:var(--text);">Rp608.000</div>
        </div>
      </div>
      <div id="riwayat-tx-card" class="panel" style="border-color:var(--primary);display:flex;flex-direction:column;gap:10px;">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;">
          <div>
            <div style="font-size:17px;font-weight:800;">#TX-001 &bull; Tunai</div>
            <div style="font-size:13px;color:var(--text-sec);font-weight:600;">09:16 &bull; 5 item (Beras, Minyak, Indomie 2x, Bawang 1/4 kg, Kangkung)</div>
          </div>
          <div class="tabular" style="font-size:19px;font-weight:800;color:var(--primary);">Rp108.000</div>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;padding-top:8px;border-top:1px solid var(--border);">
          <span class="badge badge-teal">Tunai Rp150rb &bull; Kembali Rp42rb</span>
          <div style="display:flex;gap:8px;">
            <div id="btn-riwayat-struk" class="btn-teal-soft">Struk 58mm</div>
            <div id="btn-riwayat-void" class="btn-danger-soft">Batalkan</div>
          </div>
        </div>
      </div>
    </div>
  `;
}

function renderScene(t) {
  const bumper = document.getElementById('bumper-overlay');
  const body = document.getElementById('phone-body');
  const stepPill = document.getElementById('ep-step-pill');

  if (t < 2.0) {
    bumper.style.display = 'flex';
    bumper.style.opacity = t > 1.55 ? String(Math.max(0, 1 - (t - 1.55) / 0.45)) : '1';
    hidePointer();
    return;
  }
  bumper.style.display = 'none';
  setShell('kasir', 'Kasir Toko', 'Toko Syifa', '#0F766E', 'Online', false, false);

  // S1-S2: Katalog & Sub-tab Riwayat
  if (t < S(3).start) {
    stepPill.textContent = '1. Katalog & Sub-tab Riwayat';
    body.innerHTML = kasirCatalogHtml({ count: 0, total: 'Rp0' });
    if (t >= at(2, 0.35)) {
      pointToTarget('#subtab-riwayat-kasir', 'Sub-tab Riwayat Transaksi', { side: 'bottom' });
    } else {
      hidePointer();
    }
    return;
  }

  // S3-S5: Scan Beras, Minyak, Indomie x2, lalu ketuk Bawang Merah
  if (t < S(6).start) {
    stepPill.textContent = '2. Scan & Tambah Barang';
    const hasBeras = t >= at(3, 0.22);
    const hasMinyak = t >= at(3, 0.70);
    const hasIndomie = t >= at(4, 0.40);
    let total = 'Rp0';
    let cnt = 0;
    if (hasIndomie) { total = 'Rp93.000'; cnt = 4; }
    else if (hasMinyak) { total = 'Rp86.000'; cnt = 2; }
    else if (hasBeras) { total = 'Rp68.000'; cnt = 1; }
    body.innerHTML = kasirCatalogHtml({
      count: cnt, total,
      beras: hasBeras ? 1 : 0,
      minyak: hasMinyak ? 1 : 0,
      indomie: hasIndomie ? 2 : 0,
    });
    if (t >= at(5, 0.25)) {
      pointToTarget('#card-bawang', 'Ketuk Bawang Merah', { side: 'left', tap: t >= at(5, 0.85) });
    } else {
      hidePointer();
    }
    return;
  }

  // S6: Qty Pecahan Compact Sheet (preset 1/4 kg + input custom terbuka)
  if (t < S(7).start) {
    stepPill.textContent = '3. Qty Pecahan & Input Custom';
    const picked = t >= at(6, 0.38);
    const parent = kasirCatalogHtml({ count: 4, total: 'Rp93.000', beras: 1, minyak: 1, indomie: 2 });
    const sheet = `
      <div class="sheet-title-row">
        <div class="sheet-title">Bawang Merah (Rp40.000/kg)</div>
        <span class="badge badge-teal">kg</span>
      </div>
      <div style="font-size:14px;font-weight:700;color:var(--text-sec);">Pilih Cepat Berat / Qty</div>
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:8px;">
        <div id="preset-quarter" class="chip ${picked ? 'active-teal' : ''}" style="text-align:center;padding:12px 6px;">1/4 kg</div>
        <div class="chip" style="text-align:center;padding:12px 6px;">1/2 kg</div>
        <div class="chip" style="text-align:center;padding:12px 6px;">3/4 kg</div>
        <div class="chip" style="text-align:center;padding:12px 6px;">1 kg</div>
      </div>
      <div id="custom-qty-box" class="input-box focused">
        <div class="input-label">Berat / Qty Custom (Langsung Ketik, mis. 0.35 atau 1.5)</div>
        <div class="input-val tabular">0.25 <span style="font-size:15px;color:var(--text-sec);margin-left:8px;">kg</span></div>
      </div>
      <div class="strip" style="display:flex;justify-content:space-between;align-items:center;">
        <span style="font-size:15px;font-weight:700;">Subtotal Bawang Merah</span>
        <span class="tabular" style="font-size:21px;font-weight:800;color:var(--primary);">Rp10.000</span>
      </div>
      <div id="btn-add-bawang" class="btn-primary" style="margin-top:6px;">Tambah ke Keranjang (Rp10.000)</div>
    `;
    body.innerHTML = withSheet(parent, sheet, 58);
    if (t >= at(6, 0.22) && t < at(6, 0.52)) {
      pointToTarget('#preset-quarter', 'Preset 1/4 kg', { side: 'top', tap: t >= at(6, 0.38) });
    } else if (t >= at(6, 0.54) && t < at(6, 0.88)) {
      pointToTarget('#custom-qty-box', 'Input Berat Custom Terbuka', { side: 'top' });
    } else if (t >= at(6, 0.88)) {
      pointToTarget('#btn-add-bawang', 'Tambah ke Keranjang', { side: 'top', tap: t >= at(6, 0.93) });
    } else {
      hidePointer();
    }
    return;
  }

  // S7-S9: Tambah Kangkung -> Total Rp108.000 -> Ketuk Bayar Sekarang
  if (t < S(10).start) {
    stepPill.textContent = '4. Total Belanja Rp108.000';
    const hasKangkung = t >= at(7, 0.40);
    body.innerHTML = kasirCatalogHtml({
      count: hasKangkung ? 5 : 4,
      total: hasKangkung ? 'Rp108.000' : 'Rp103.000',
      beras: 1, minyak: 1, indomie: 2, bawang: '1/4 kg', kangkung: hasKangkung ? 1 : 0,
    });
    if (t >= S(9).start) {
      pointToTarget('#btn-bayar-bar', 'Ketuk Bayar Sekarang', { side: 'top', tap: t >= at(9, 0.55) });
    } else {
      hidePointer();
    }
    return;
  }

  // S10-S11: Checkout + Uang Cepat Rp150rb + Konfirmasi Bayar
  if (t < S(12).start) {
    stepPill.textContent = '5. Checkout & Uang Cepat Rp150rb';
    const tapped150 = t >= at(10, 0.42);
    const confirmed = t >= at(11, 0.65);
    const parent = kasirCatalogHtml({
      count: 5, total: 'Rp108.000',
      beras: 1, minyak: 1, indomie: 2, bawang: '1/4 kg', kangkung: 1,
    });
    const sheet = `
      <div class="sheet-title-row">
        <div class="sheet-title">Checkout Kasir Toko</div>
        <span class="badge badge-teal">5 Item</span>
      </div>
      <div class="strip" style="display:flex;flex-direction:column;gap:5px;font-size:14px;">
        <div style="display:flex;justify-content:space-between;"><span>Beras 5kg (1) + Minyak 1L (1)</span><span class="tabular" style="font-weight:700;">Rp86.000</span></div>
        <div style="display:flex;justify-content:space-between;"><span>Indomie (2) + Bawang (1/4 kg) + Kangkung (1)</span><span class="tabular" style="font-weight:700;">Rp22.000</span></div>
        <div style="display:flex;justify-content:space-between;padding-top:6px;border-top:1px solid var(--border);font-size:18px;font-weight:800;">
          <span>Total Bayar (Diskon Rp0)</span><span class="tabular" style="color:var(--primary);">Rp108.000</span>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">
        <div class="chip active-teal" style="text-align:center;">Tunai</div>
        <div class="chip" style="text-align:center;">Transfer</div>
        <div class="chip" style="text-align:center;">Kasbon</div>
      </div>
      <div style="font-size:13px;font-weight:700;color:var(--text-sec);">Tombol Uang Cepat</div>
      <div class="chip-row" style="gap:6px;">
        <div class="chip" style="padding:8px 10px;font-size:14px;">Uang Pas</div>
        <div class="chip" style="padding:8px 10px;font-size:14px;">Rp20rb</div>
        <div class="chip" style="padding:8px 10px;font-size:14px;">Rp50rb</div>
        <div class="chip" style="padding:8px 10px;font-size:14px;">Rp100rb</div>
        <div id="btn-cash-150" class="chip ${tapped150 ? 'active-teal' : ''}" style="padding:8px 10px;font-size:14px;">Rp150rb</div>
      </div>
      <div class="panel" style="display:flex;justify-content:space-between;align-items:center;background:#F0FDFA;border-color:var(--primary);">
        <div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:700;">Uang Diterima</div>
          <div class="tabular" style="font-size:21px;font-weight:800;">${tapped150 ? 'Rp150.000' : 'Rp0'}</div>
        </div>
        <div style="text-align:right;">
          <div style="font-size:13px;color:var(--primary);font-weight:700;">Kembalian</div>
          <div class="tabular" style="font-size:23px;font-weight:800;color:var(--primary);">${tapped150 ? 'Rp42.000' : 'Rp0'}</div>
        </div>
      </div>
      <div id="btn-confirm-pay" class="btn-primary" style="margin-top:6px;">${confirmed ? 'Transaksi Tersimpan!' : 'Konfirmasi Bayar'}</div>
    `;
    body.innerHTML = withSheet(parent, sheet, 85);
    if (t >= at(10, 0.16) && t < at(10, 0.60)) {
      pointToTarget('#btn-cash-150', 'Ketuk Uang Cepat Rp150rb', { side: 'top', tap: t >= at(10, 0.40) });
    } else if (t >= S(11).start) {
      pointToTarget('#btn-confirm-pay', 'Konfirmasi Bayar', { side: 'top', tap: t >= at(11, 0.62) });
    } else {
      hidePointer();
    }
    return;
  }

  // S12: Kas Tunai naik Rp608rb -> Buka sub-tab Riwayat (1)
  if (t < at(12, 0.34)) {
    stepPill.textContent = '6. Kas Tunai Rp608.000';
    body.innerHTML = kasirCatalogHtml({ count: 0, total: 'Rp0', historyCount: 1 });
    pointToTarget('#subtab-riwayat-kasir', 'Buka Sub-tab Riwayat (1)', { side: 'bottom', tap: t >= at(12, 0.28) });
    return;
  }
  stepPill.textContent = '6. Riwayat Kasir Toko (Struk & Void)';
  body.innerHTML = kasirRiwayatHtml();
  if (t >= at(12, 0.42)) {
    pointToTarget('#riwayat-tx-card', 'Transaksi Langsung Tampil + Void', { side: 'bottom' });
  } else {
    hidePointer();
  }
}
"""


# ==============================================================================
# PART 3: Jasa Saldo, Tombol Kelola Sumber, Top-Up & Tarik Tunai + Riwayat (78.03s)
# ==============================================================================
PART3_JS = """
function jasaSaldoHtml(opts = {}) {
  const mode = opts.mode || 'topup';
  const dana = opts.dana || 'Rp1.500.000';
  const bri = opts.bri || 'Rp2.000.000';
  const kas = opts.kas || 'Rp608.000';
  const laba = opts.laba || 'Rp0';
  const pokok = opts.pokok || '50.000';
  const admin = opts.admin || '2.000';
  const list = opts.list || [];

  const listHtml = list.length ? list.map((item, idx) => `
    <div class="panel" style="padding:11px 14px;display:flex;justify-content:space-between;align-items:center;">
      <div>
        <div style="font-size:15px;font-weight:800;">${item.title}</div>
        <div style="font-size:13px;color:var(--text-sec);font-weight:600;">${item.sub}</div>
      </div>
      <div style="display:flex;align-items:center;gap:8px;">
        <div style="text-align:right;">
          <div class="tabular" style="font-size:15px;font-weight:800;color:var(--jasa);">${item.amt}</div>
          <div style="font-size:12px;color:#15803D;font-weight:700;">Laba ${item.fee}</div>
        </div>
        <div class="btn-danger-soft">Batalkan</div>
      </div>
    </div>
  `).join('') : `<div class="strip" style="text-align:center;color:var(--text-sec);font-size:14px;font-weight:600;">Belum ada transaksi Jasa Saldo hari ini</div>`;

  return `
    <div style="padding:12px 16px;display:flex;flex-direction:column;gap:10px;">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div style="font-size:16px;font-weight:800;color:var(--text);">Pilih Sumber Saldo</div>
        <div id="btn-kelola-sumber" class="btn-outline" style="width:auto;padding:7px 14px;font-size:14px;border-color:var(--jasa);color:var(--jasa);background:var(--jasa-soft);">+ Kelola Sumber</div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="panel" style="border-color:var(--jasa);background:var(--jasa-soft);padding:12px;">
          <div style="font-size:13px;font-weight:800;color:var(--jasa);">DANA (Aktif)</div>
          <div class="tabular" style="font-size:21px;font-weight:800;color:var(--text);margin-top:2px;">${dana}</div>
        </div>
        <div class="panel" style="padding:12px;">
          <div style="font-size:13px;font-weight:700;color:var(--text-sec);">BRI</div>
          <div class="tabular" style="font-size:21px;font-weight:800;color:var(--text);margin-top:2px;">${bri}</div>
        </div>
      </div>

      <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
        <div id="tab-topup" class="chip ${mode === 'topup' ? 'active-sky' : ''}" style="text-align:center;">Top-Up / Transfer</div>
        <div id="tab-tarik" class="chip ${mode === 'tarik' ? 'active-sky' : ''}" style="text-align:center;">Tarik Tunai</div>
      </div>

      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="input-box focused"><div class="input-label">Nominal Pokok</div><div class="input-val tabular">Rp${pokok}</div></div>
        <div class="input-box"><div class="input-label">Biaya Admin (Laba)</div><div class="input-val tabular">Rp${admin}</div></div>
      </div>

      <div class="strip" style="display:flex;justify-content:space-between;align-items:center;font-size:14px;">
        <span>Kas Tunai: <strong class="tabular">${kas}</strong></span>
        <span>Laba Jasa: <strong class="tabular" style="color:var(--jasa);">${laba}</strong></span>
      </div>

      <div id="btn-simpan-jasa" class="btn-primary btn-sky">Simpan Transaksi Jasa</div>

      <div id="jasa-history-section" style="display:flex;flex-direction:column;gap:8px;margin-top:2px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <div style="font-size:15px;font-weight:800;">Transaksi Jasa Saldo Hari Ini (${list.length})</div>
          <span class="badge badge-sky">Tersimpan Lokal</span>
        </div>
        ${listHtml}
      </div>
    </div>
  `;
}

function renderScene(t) {
  const bumper = document.getElementById('bumper-overlay');
  const body = document.getElementById('phone-body');
  const stepPill = document.getElementById('ep-step-pill');

  if (t < 2.0) {
    bumper.style.display = 'flex';
    bumper.style.opacity = t > 1.55 ? String(Math.max(0, 1 - (t - 1.55) / 0.45)) : '1';
    hidePointer();
    return;
  }
  bumper.style.display = 'none';
  setShell('jasa', 'Jasa Saldo', 'Top-Up & Tarik Tunai', '#0369A1', 'Online', false, false);

  const tx1 = { title: 'Top-Up DANA • Tunai', sub: '09:18 • DANA berkurang Rp50.000', amt: 'Rp50.000', fee: '+Rp2.000' };
  const tx2 = { title: 'Tarik Tunai DANA • Tunai', sub: '09:20 • DANA bertambah Rp100.000', amt: 'Rp100.000', fee: '+Rp3.000' };

  // S1-S3: Sumber Saldo & tombol Kelola Sumber
  if (t < S(4).start) {
    stepPill.textContent = '1. Sumber Saldo & Kelola Sumber';
    body.innerHTML = jasaSaldoHtml({ mode: 'topup', dana: 'Rp1.500.000', kas: 'Rp608.000', laba: 'Rp0', pokok: '0', admin: '0', list: [] });
    if (t >= at(3, 0.28)) {
      pointToTarget('#btn-kelola-sumber', 'Tombol Kelola Sumber Jelas', { side: 'bottom', tap: t >= at(3, 0.55) && t < at(3, 0.72) });
    } else {
      hidePointer();
    }
    return;
  }

  // S4-S6: Top-Up DANA Rp50.000 + Admin Rp2.000 Tunai
  if (t < S(7).start) {
    stepPill.textContent = '2. Top-Up DANA Rp50rb + Rp2rb';
    const saved = t >= at(5, 0.86);
    body.innerHTML = jasaSaldoHtml({
      mode: 'topup',
      dana: saved ? 'Rp1.450.000' : 'Rp1.500.000',
      kas: saved ? 'Rp660.000' : 'Rp608.000',
      laba: saved ? 'Rp2.000' : 'Rp0',
      pokok: '50.000',
      admin: '2.000',
      list: saved ? [tx1] : [],
    });
    if (t >= at(5, 0.65) && t < at(5, 0.96)) {
      pointToTarget('#btn-simpan-jasa', 'Simpan Top-Up DANA', { side: 'top', tap: t >= at(5, 0.84) });
    } else {
      hidePointer();
    }
    return;
  }

  // S7-S8: Tarik Tunai DANA Rp100.000 + Admin Rp3.000
  if (t < S(9).start) {
    stepPill.textContent = '3. Tarik Tunai DANA Rp100rb + Rp3rb';
    const saved = t >= at(8, 0.12);
    body.innerHTML = jasaSaldoHtml({
      mode: 'tarik',
      dana: saved ? 'Rp1.550.000' : 'Rp1.450.000',
      kas: saved ? 'Rp563.000' : 'Rp660.000',
      laba: saved ? 'Rp5.000' : 'Rp2.000',
      pokok: '100.000',
      admin: '3.000',
      list: saved ? [tx2, tx1] : [tx1],
    });
    if (t >= at(7, 0.22) && t < at(7, 0.58)) {
      pointToTarget('#tab-tarik', 'Pilih Mode Tarik Tunai', { side: 'bottom', tap: t >= at(7, 0.34) });
    } else if (t >= at(7, 0.72) && t < at(8, 0.18)) {
      pointToTarget('#btn-simpan-jasa', 'Simpan Tarik Tunai', { side: 'top', tap: t >= at(8, 0.08) });
    } else {
      hidePointer();
    }
    return;
  }

  // S9: Highlight Daftar Transaksi Jasa Saldo Hari Ini + Batalkan
  stepPill.textContent = '4. Riwayat Jasa Saldo & Void';
  body.innerHTML = jasaSaldoHtml({
    mode: 'tarik',
    dana: 'Rp1.550.000',
    kas: 'Rp563.000',
    laba: 'Rp5.000',
    pokok: '100.000',
    admin: '3.000',
    list: [tx2, tx1],
  });
  pointToTarget('#jasa-history-section', 'Daftar Transaksi Hari Ini + Void', { side: 'top' });
}
"""


# ==============================================================================
# PART 4: Kasbon Bu Sari, Aktivitas Hari Ini, Pengingat WA, Cicilan (77.74s)
# ==============================================================================
PART4_JS = """
function kasbonTabHtml(opts = {}) {
  const sisa = opts.sisa || 'Rp97.000';
  const kas = opts.kas || 'Rp563.000';
  const hasCicil = opts.hasCicil || false;
  return `
    <div style="padding:14px 16px;display:flex;flex-direction:column;gap:11px;">
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="panel" style="background:var(--kasbon-soft);border-color:#FCD34D;">
          <div style="font-size:13px;font-weight:700;color:var(--kasbon);">Total Piutang Aktif</div>
          <div class="tabular" style="font-size:23px;font-weight:800;color:var(--kasbon);margin-top:2px;">${sisa}</div>
        </div>
        <div class="panel">
          <div style="font-size:13px;font-weight:700;color:var(--text-sec);">Kas Tunai Saat Ini</div>
          <div class="tabular" style="font-size:23px;font-weight:800;color:var(--primary);margin-top:2px;">${kas}</div>
        </div>
      </div>

      <div style="font-size:15px;font-weight:800;">Daftar Pelanggan Kasbon</div>
      <div id="card-bu-sari" class="panel" style="border-color:var(--kasbon);display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="font-size:18px;font-weight:800;">Bu Sari</div>
          <div style="font-size:13px;color:var(--text-sec);font-weight:600;">0813-8899-1122 &bull; 2 catatan kasbon</div>
        </div>
        <div style="text-align:right;">
          <div class="tabular" style="font-size:21px;font-weight:800;color:var(--kasbon);">${sisa}</div>
          <span class="badge badge-amber">Ketuk Detail</span>
        </div>
      </div>

      <div id="kasbon-activity-sec" style="display:flex;flex-direction:column;gap:8px;margin-top:4px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <div style="font-size:15px;font-weight:800;">Aktivitas Kasbon &amp; Cicilan Hari Ini</div>
          <span class="badge badge-neutral">${hasCicil ? '3' : '2'} aktivitas</span>
        </div>
        ${hasCicil ? `
        <div class="panel" style="padding:11px 14px;border-color:var(--primary);background:#F0FDFA;display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div style="font-size:15px;font-weight:800;color:var(--primary);">Cicilan Masuk &bull; Bu Sari</div>
            <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Tunai masuk laci &bull; Sisa Rp50.000</div>
          </div>
          <div class="tabular" style="font-size:16px;font-weight:800;color:var(--primary);">-Rp47.000</div>
        </div>
        ` : ''}
        <div class="panel" style="padding:11px 14px;display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div style="font-size:15px;font-weight:800;">Kasbon Jasa Saldo &bull; Bu Sari</div>
            <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Top-Up DANA Rp50.000 + Admin Rp2.000</div>
          </div>
          <div class="tabular" style="font-size:16px;font-weight:800;color:var(--kasbon);">+Rp52.000</div>
        </div>
        <div class="panel" style="padding:11px 14px;display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div style="font-size:15px;font-weight:800;">Kasbon Kasir Toko &bull; Bu Sari</div>
            <div style="font-size:13px;color:var(--text-sec);font-weight:600;">Lele 1kg + Minyak 1L (Diskon Rp1.000)</div>
          </div>
          <div class="tabular" style="font-size:16px;font-weight:800;color:var(--kasbon);">+Rp45.000</div>
        </div>
      </div>
    </div>
  `;
}

function renderScene(t) {
  const bumper = document.getElementById('bumper-overlay');
  const body = document.getElementById('phone-body');
  const stepPill = document.getElementById('ep-step-pill');

  if (t < 2.0) {
    bumper.style.display = 'flex';
    bumper.style.opacity = t > 1.55 ? String(Math.max(0, 1 - (t - 1.55) / 0.45)) : '1';
    hidePointer();
    return;
  }
  bumper.style.display = 'none';

  // S1-S2: Kasbon Kasir Toko Bu Sari Rp45.000
  if (t < S(3).start) {
    setShell('kasir', 'Kasir Toko', 'Toko Syifa', '#0F766E', 'Online', false, false);
    stepPill.textContent = '1. Kasbon Toko Bu Sari (Rp45rb)';
    const bg = `<div class="prod-grid"><div class="prod-card in-cart"><div class="prod-thumb" style="background:#DBEAFE;"><span style="font-size:28px;font-weight:800;color:#1D4ED8;">LELE</span></div><div class="prod-info"><div class="prod-name">Ikan Lele 1kg</div><div class="prod-price">Rp28.000</div></div></div><div class="prod-card in-cart"><div class="prod-thumb" style="background:#FEF3C7;"><span style="font-size:28px;font-weight:800;color:#B45309;">MYK</span></div><div class="prod-info"><div class="prod-name">Minyak Goreng 1L</div><div class="prod-price">Rp18.000</div></div></div></div>`;
    const sheet = `
      <div class="sheet-title-row">
        <div class="sheet-title">Checkout Kasbon Toko</div>
        <span class="badge badge-amber">Bu Sari</span>
      </div>
      <div class="strip" style="display:flex;flex-direction:column;gap:5px;font-size:15px;">
        <div style="display:flex;justify-content:space-between;"><span>Ikan Lele 1kg + Minyak 1L</span><span class="tabular" style="font-weight:700;">Rp46.000</span></div>
        <div style="display:flex;justify-content:space-between;color:var(--danger);"><span>Diskon Transaksi</span><span class="tabular" style="font-weight:700;">-Rp1.000</span></div>
        <div style="display:flex;justify-content:space-between;padding-top:6px;border-top:1px solid var(--border);font-size:19px;font-weight:800;">
          <span>Total Kasbon Toko</span><span class="tabular" style="color:var(--kasbon);">Rp45.000</span>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">
        <div class="chip" style="text-align:center;">Tunai</div>
        <div class="chip" style="text-align:center;">Transfer</div>
        <div class="chip active-amber" style="text-align:center;">Kasbon</div>
      </div>
      <div class="input-box focused"><div class="input-label">Pelanggan Kasbon</div><div class="input-val">Bu Sari (0813-8899-1122)</div></div>
      <div id="btn-save-kb-toko" class="btn-primary btn-amber" style="margin-top:6px;">Catat Kasbon Rp45.000</div>
    `;
    body.innerHTML = withSheet(bg, sheet, 85);
    if (t >= at(2, 0.78)) {
      pointToTarget('#btn-save-kb-toko', 'Simpan Kasbon Toko', { side: 'top', tap: t >= at(2, 0.89) });
    } else {
      hidePointer();
    }
    return;
  }

  // S3: Kasbon Jasa Saldo DANA Rp52.000 -> Total Rp97.000
  if (t < S(4).start) {
    setShell('jasa', 'Jasa Saldo', 'Kasbon Top-Up DANA', '#0369A1', 'Online', false, false);
    stepPill.textContent = '2. Kasbon Jasa Saldo (Rp52rb)';
    const saved = t >= at(3, 0.45);
    body.innerHTML = `
      <div style="padding:14px 16px;display:flex;flex-direction:column;gap:12px;">
        <div class="panel" style="border-color:var(--jasa);background:var(--jasa-soft);display:flex;justify-content:space-between;align-items:center;">
          <div><div style="font-size:13px;font-weight:800;color:var(--jasa);">DANA</div><div class="tabular" style="font-size:22px;font-weight:800;">${saved ? 'Rp1.500.000' : 'Rp1.550.000'}</div></div>
          <div style="text-align:right;"><div style="font-size:13px;font-weight:700;color:var(--text-sec);">Laba Jasa</div><div class="tabular" style="font-size:21px;font-weight:800;color:var(--jasa);">${saved ? 'Rp7.000' : 'Rp5.000'}</div></div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
          <div class="input-box"><div class="input-label">Top-Up Pokok</div><div class="input-val tabular">Rp50.000</div></div>
          <div class="input-box"><div class="input-label">Biaya Admin</div><div class="input-val tabular">Rp2.000</div></div>
        </div>
        <div class="panel" style="border-color:var(--kasbon);background:var(--kasbon-soft);">
          <div style="font-size:13px;font-weight:700;color:var(--kasbon);">Metode: Kasbon &bull; Pelanggan: Bu Sari</div>
          <div class="tabular" style="font-size:20px;font-weight:800;color:var(--kasbon);margin-top:4px;">Total Tagihan Bu Sari: ${saved ? 'Rp97.000' : 'Rp45.000 + Rp52.000'}</div>
        </div>
        <div id="btn-save-kb-jasa" class="btn-primary btn-sky">${saved ? 'Kasbon Jasa Tercatat!' : 'Simpan Kasbon Rp52.000'}</div>
      </div>
    `;
    if (t >= at(3, 0.30) && t < at(3, 0.55)) {
      pointToTarget('#btn-save-kb-jasa', 'Catat Kasbon DANA', { side: 'bottom', tap: t >= at(3, 0.43) });
    } else {
      hidePointer();
    }
    return;
  }

  // S4-S6: Tab Kasbon + Aktivitas Hari Ini + Ketuk Bu Sari
  setShell('kasbon', 'Kasbon Pelanggan', 'Piutang & Cicilan', '#92400E', 'Online', false, false);
  if (t < S(7).start) {
    stepPill.textContent = '3. Tab Kasbon & Aktivitas Hari Ini';
    body.innerHTML = kasbonTabHtml({ sisa: 'Rp97.000', kas: 'Rp563.000', hasCicil: false });
    if (t >= at(5, 0.42) && t < S(6).start) {
      pointToTarget('#kasbon-activity-sec', 'Aktivitas Kasbon Hari Ini', { side: 'top' });
    } else if (t >= S(6).start) {
      pointToTarget('#card-bu-sari', 'Ketuk Kartu Bu Sari', { side: 'bottom', tap: t >= at(6, 0.72) });
    } else {
      hidePointer();
    }
    return;
  }

  // S7-S8: Detail Kasbon Bu Sari + Pengingat WA + Bayar Cicil Rp47rb
  if (t < S(9).start) {
    stepPill.textContent = '4. Detail Kasbon, Pengingat WA & Cicil';
    const cicilMode = t >= S(8).start;
    const sheet = cicilMode ? `
      <div class="sheet-title-row">
        <div class="sheet-title">Bayar Cicilan: Bu Sari</div>
        <span class="badge badge-amber">Sisa Rp97.000</span>
      </div>
      <div class="input-box focused">
        <div class="input-label">Nominal Cicilan Tunai</div>
        <div class="input-val tabular">Rp47.000</div>
      </div>
      <div class="strip" style="display:flex;justify-content:space-between;font-size:15px;">
        <span>Sisa Tagihan Setelah Cicil</span>
        <strong class="tabular" style="color:var(--primary);font-size:18px;">Rp50.000</strong>
      </div>
      <div id="btn-confirm-cicil" class="btn-primary" style="margin-top:6px;">Simpan Cicilan Rp47.000</div>
    ` : `
      <div class="sheet-title-row">
        <div class="sheet-title">Rincian Kasbon: Bu Sari</div>
        <span class="badge badge-amber">Rp97.000</span>
      </div>
      <div class="panel" style="padding:11px 14px;display:flex;justify-content:space-between;">
        <div><span class="badge badge-teal">Kasir Toko</span><div style="font-size:14px;font-weight:700;margin-top:4px;">Lele 1kg + Minyak 1L (Diskon Rp1rb)</div></div>
        <div class="tabular" style="font-size:16px;font-weight:800;">Rp45.000</div>
      </div>
      <div class="panel" style="padding:11px 14px;display:flex;justify-content:space-between;">
        <div><span class="badge badge-sky">Jasa Saldo</span><div style="font-size:14px;font-weight:700;margin-top:4px;">Top-Up DANA Rp50.000 + Admin Rp2.000</div></div>
        <div class="tabular" style="font-size:16px;font-weight:800;">Rp52.000</div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:6px;">
        <div id="btn-wa-reminder" class="btn-primary btn-wa" style="font-size:15px;">Kirim Pengingat WA</div>
        <div id="btn-open-cicil" class="btn-primary btn-amber" style="font-size:15px;">Bayar Cicil</div>
      </div>
    `;
    body.innerHTML = withSheet(kasbonTabHtml({ sisa: 'Rp97.000', kas: 'Rp563.000', hasCicil: false }), sheet, 62);
    if (!cicilMode && t >= at(7, 0.14) && t < at(7, 0.74)) {
      pointToTarget('#btn-wa-reminder', 'Kirim Tagihan Rapi via WA', { side: 'top' });
    } else if (!cicilMode && t >= at(7, 0.74)) {
      pointToTarget('#btn-open-cicil', 'Bayar Cicil', { side: 'top', tap: t >= at(7, 0.88) });
    } else if (cicilMode) {
      pointToTarget('#btn-confirm-cicil', 'Simpan Cicilan Rp47rb', { side: 'top', tap: t >= at(8, 0.82) });
    } else {
      hidePointer();
    }
    return;
  }

  // S9: Tab Kasbon Updated (Sisa Rp50rb, Kas Rp610rb)
  stepPill.textContent = '5. Sisa Rp50rb & Kas Rp610rb';
  body.innerHTML = kasbonTabHtml({ sisa: 'Rp50.000', kas: 'Rp610.000', hasCicil: true });
  hidePointer();
}
"""


# ==============================================================================
# PART 5: 2 HP Offline->Online Sync (BOTH Lists Show BOTH Tx), Laporan Lengkap,
#         Tutup Kas, & Struk Thermal 58mm Operasional (ZERO "Simulasi") (100.80s)
# ==============================================================================
PART5_JS = """
function miniPhoneHtml(hpLabel, isOnline, showBoth) {
  const pillCls = isOnline ? 'conn-pill' : 'conn-pill offline';
  const pillTxt = isOnline ? 'Online • Tersinkron' : 'Offline • Lokal';
  const txHp1 = `
    <div class="panel" style="padding:10px 12px;border-color:var(--primary);">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <span class="badge badge-teal">HP 1 &bull; Kasir Toko</span>
        <span class="badge ${isOnline ? 'badge-teal' : 'badge-amber'}">${isOnline ? 'Tersinkron' : 'Tersimpan Lokal'}</span>
      </div>
      <div style="font-size:15px;font-weight:800;margin-top:6px;">Sembako Campuran (Tunai)</div>
      <div class="tabular" style="font-size:18px;font-weight:800;color:var(--primary);margin-top:2px;">Rp50.000</div>
    </div>
  `;
  const txHp2 = `
    <div class="panel" style="padding:10px 12px;border-color:var(--jasa);">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <span class="badge badge-sky">HP 2 &bull; Jasa Saldo</span>
        <span class="badge ${isOnline ? 'badge-teal' : 'badge-amber'}">${isOnline ? 'Tersinkron' : 'Tersimpan Lokal'}</span>
      </div>
      <div style="font-size:15px;font-weight:800;margin-top:6px;">Top-Up BRI + Admin Rp5.000</div>
      <div class="tabular" style="font-size:18px;font-weight:800;color:var(--jasa);margin-top:2px;">Rp105.000</div>
    </div>
  `;
  const listHtml = showBoth ? (txHp1 + txHp2) : (hpLabel === 'HP 1' ? txHp1 : txHp2);
  return `
    <div class="status-bar" style="height:36px;padding:0 16px;font-size:13px;"><span>09:24</span><span>${isOnline ? '5G' : 'No Signal'}</span></div>
    <div class="app-bar" style="padding:8px 14px;border-bottom-width:3px;">
      <div>
        <div style="font-size:19px;font-weight:800;">${hpLabel} &bull; Toko Syifa</div>
        <div style="font-size:12px;color:var(--text-sec);font-weight:600;">Daftar Transaksi</div>
      </div>
      <div class="${pillCls}" style="padding:5px 10px;font-size:12px;"><span class="conn-dot"></span><span>${pillTxt}</span></div>
    </div>
    <div style="padding:12px;display:flex;flex-direction:column;gap:10px;flex:1;background:var(--canvas);">
      <div class="strip" style="padding:10px 12px;font-size:13px;font-weight:700;display:flex;justify-content:space-between;">
        <span>Transaksi Terlihat:</span>
        <strong style="color:var(--primary);">${showBoth ? '2 Transaksi (HP 1 + HP 2)' : '1 Transaksi Lokal'}</strong>
      </div>
      ${listHtml}
      ${showBoth ? `
      <div class="panel" style="margin-top:auto;background:#F0FDFA;border-color:var(--primary);text-align:center;padding:12px;">
        <div style="font-size:14px;font-weight:800;color:var(--primary);">Sinkronisasi 2 Arah Selesai</div>
        <div style="font-size:12px;color:var(--text-sec);font-weight:600;margin-top:2px;">Semua kasir melihat transaksi terbaru</div>
      </div>
      ` : ''}
    </div>
  `;
}

function laporanTopHtml() {
  return `
    <div class="subtab-bar">
      <div class="subtab-pill active-slate">Laporan Harian</div>
      <div class="subtab-pill">Kelola Produk</div>
    </div>
    <div style="padding:12px 16px;display:flex;flex-direction:column;gap:10px;">
      <div id="period-pills" class="chip-row">
        <div class="chip active-slate">Hari Ini</div>
        <div class="chip">7 Hari</div>
        <div class="chip">Bulan Ini</div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:9px;">
        <div class="panel" style="padding:11px 13px;"><div style="font-size:12px;color:var(--text-sec);font-weight:700;">Omzet Toko</div><div class="tabular" style="font-size:20px;font-weight:800;color:var(--primary);">Rp203.000</div></div>
        <div class="panel" style="padding:11px 13px;background:#F0FDFA;border-color:var(--primary);"><div style="font-size:12px;color:var(--primary);font-weight:700;">Estimasi Laba Kotor</div><div class="tabular" style="font-size:20px;font-weight:800;color:var(--primary);">Rp38.500</div></div>
        <div class="panel" style="padding:11px 13px;"><div style="font-size:12px;color:var(--text-sec);font-weight:700;">Laba Jasa Saldo</div><div class="tabular" style="font-size:20px;font-weight:800;color:var(--jasa);">Rp12.000</div></div>
        <div class="panel" style="padding:11px 13px;"><div style="font-size:12px;color:var(--text-sec);font-weight:700;">Kas Tunai Laci</div><div class="tabular" style="font-size:20px;font-weight:800;color:var(--text);">Rp765.000</div></div>
        <div class="panel" style="padding:11px 13px;"><div style="font-size:12px;color:var(--text-sec);font-weight:700;">Piutang Kasbon</div><div class="tabular" style="font-size:20px;font-weight:800;color:var(--kasbon);">Rp50.000</div></div>
        <div class="panel" style="padding:11px 13px;"><div style="font-size:12px;color:var(--text-sec);font-weight:700;">Total Saldo Digital</div><div class="tabular" style="font-size:20px;font-weight:800;color:var(--jasa);">Rp3.400.000</div></div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div id="btn-kas-manual" class="btn-outline" style="padding:11px;font-size:15px;">+ Kas Masuk / Keluar</div>
        <div id="btn-tutup-kas" class="btn-primary" style="padding:11px;font-size:15px;">Tutup Kas</div>
      </div>
      <div class="panel" style="padding:11px 14px;">
        <div style="font-size:14px;font-weight:800;margin-bottom:6px;">Perlu Perhatian</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <span class="badge badge-amber">Bawang Merah (Exp +7 hr)</span>
          <span class="badge badge-red">Gula Pasir (Stok 2 kg)</span>
        </div>
      </div>
      <div class="panel" style="padding:11px 14px;">
        <div style="font-size:14px;font-weight:800;margin-bottom:6px;">Produk Terlaris Hari Ini</div>
        <div style="font-size:13px;font-weight:700;display:flex;justify-content:space-between;"><span>1. Minyak Goreng 1L (2)</span><span>2. Indomie (2)</span><span>3. Beras 5kg (1)</span></div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:2px;">
        <div style="font-size:15px;font-weight:800;">Daftar Transaksi Hari Ini (6)</div>
        <span class="badge badge-teal">Semua Tersinkron</span>
      </div>
      <div class="panel" style="padding:10px 13px;display:flex;justify-content:space-between;align-items:center;">
        <div><div style="font-size:14px;font-weight:800;">Top-Up BRI + Admin Rp5.000</div><div style="font-size:12px;color:var(--text-sec);font-weight:600;">HP 2 &bull; Jasa Saldo &bull; Tersinkron</div></div>
        <div class="tabular" style="font-size:15px;font-weight:800;color:var(--jasa);">Rp105.000</div>
      </div>
      <div class="panel" style="padding:10px 13px;display:flex;justify-content:space-between;align-items:center;">
        <div><div style="font-size:14px;font-weight:800;">Sembako Campuran (Tunai)</div><div style="font-size:12px;color:var(--text-sec);font-weight:600;">HP 1 &bull; Kasir Toko &bull; Tersinkron</div></div>
        <div class="tabular" style="font-size:15px;font-weight:800;color:var(--primary);">Rp50.000</div>
      </div>
      <div class="panel" style="padding:10px 13px;display:flex;justify-content:space-between;align-items:center;">
        <div><div style="font-size:14px;font-weight:800;">Cicilan Kasbon &bull; Bu Sari</div><div style="font-size:12px;color:var(--text-sec);font-weight:600;">HP 1 &bull; Kasbon &bull; Sisa Rp50.000</div></div>
        <div class="tabular" style="font-size:15px;font-weight:800;color:var(--primary);">Rp47.000</div>
      </div>
    </div>
  `;
}

function laporanDaftarTxHtml() {
  return `
    <div class="subtab-bar">
      <div class="subtab-pill active-slate">Laporan Harian</div>
      <div class="subtab-pill">Kelola Produk</div>
    </div>
    <div style="padding:12px 16px;display:flex;flex-direction:column;gap:10px;">
      <div style="font-size:17px;font-weight:800;">Daftar Transaksi Hari Ini</div>
      <div class="chip-row" style="gap:6px;">
        <div class="chip active-slate" style="padding:7px 11px;font-size:13px;">Semua</div>
        <div class="chip" style="padding:7px 11px;font-size:13px;">Kasir Toko</div>
        <div class="chip" style="padding:7px 11px;font-size:13px;">Jasa Saldo</div>
        <div class="chip" style="padding:7px 11px;font-size:13px;">Cicilan</div>
        <div class="chip" style="padding:7px 11px;font-size:13px;">Kas</div>
      </div>
      <div class="panel" style="padding:11px 13px;display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="display:flex;gap:6px;margin-bottom:4px;"><span class="badge badge-sky">HP 2</span><span class="badge badge-teal">Tersinkron</span></div>
          <div style="font-size:15px;font-weight:800;">Top-Up BRI + Admin Rp5.000</div>
        </div>
        <div class="tabular" style="font-size:16px;font-weight:800;color:var(--jasa);">Rp105.000</div>
      </div>
      <div class="panel" style="padding:11px 13px;display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="display:flex;gap:6px;margin-bottom:4px;"><span class="badge badge-teal">HP 1</span><span class="badge badge-teal">Tersinkron</span></div>
          <div style="font-size:15px;font-weight:800;">Sembako Campuran (Tunai)</div>
        </div>
        <div class="tabular" style="font-size:16px;font-weight:800;color:var(--primary);">Rp50.000</div>
      </div>
      <div class="panel" style="padding:11px 13px;display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="display:flex;gap:6px;margin-bottom:4px;"><span class="badge badge-amber">Cicilan</span><span class="badge badge-teal">Tersinkron</span></div>
          <div style="font-size:15px;font-weight:800;">Cicilan Kasbon &bull; Bu Sari</div>
        </div>
        <div class="tabular" style="font-size:16px;font-weight:800;color:var(--primary);">Rp47.000</div>
      </div>
      <div id="tx-row-cetak" class="panel" style="padding:11px 13px;border-color:var(--primary);display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="display:flex;gap:6px;margin-bottom:4px;"><span class="badge badge-teal">HP 1</span><span class="badge badge-teal">Tersinkron</span></div>
          <div style="font-size:15px;font-weight:800;">Kasir Toko #TX-001 (5 item)</div>
        </div>
        <div style="display:flex;align-items:center;gap:8px;">
          <div class="tabular" style="font-size:16px;font-weight:800;color:var(--primary);">Rp108.000</div>
          <div class="btn-teal-soft">Struk 58mm</div>
        </div>
      </div>
    </div>
  `;
}

function renderScene(t) {
  const bumper = document.getElementById('bumper-overlay');
  const singlePhone = document.getElementById('single-phone-wrap');
  const dualPhone = document.getElementById('dual-phone-wrap');
  const body = document.getElementById('phone-body');
  const stepPill = document.getElementById('ep-step-pill');

  if (t < 2.0) {
    bumper.style.display = 'flex';
    bumper.style.opacity = t > 1.55 ? String(Math.max(0, 1 - (t - 1.55) / 0.45)) : '1';
    hidePointer();
    return;
  }
  bumper.style.display = 'none';

  // S1-S5: Dual-Phone Offline (S1-S3) -> Online Sync (S4-S5)
  if (t < S(6).start) {
    singlePhone.style.display = 'none';
    dualPhone.style.display = 'flex';
    const isSynced = t >= at(4, 0.55);
    stepPill.textContent = isSynced ? '2. Sinkronisasi 2 HP Lengkap' : '1. Mode Offline 2 HP';
    document.getElementById('mini-hp1').innerHTML = miniPhoneHtml('HP 1', isSynced, isSynced);
    document.getElementById('mini-hp2').innerHTML = miniPhoneHtml('HP 2', isSynced, isSynced);
    if (isSynced && t >= S(5).start) {
      pointToTarget('#mini-hp2', 'Kedua HP Tampilkan 2 Transaksi', { side: 'bottom' });
    } else {
      hidePointer();
    }
    return;
  }

  singlePhone.style.display = 'block';
  dualPhone.style.display = 'none';
  setShell('laporan', 'Laporan & Kelola', 'Toko Syifa', '#0F172A', 'Online', false, true);

  // S6-S8: Laporan Harian + Periode + Ringkasan Metrik
  if (t < S(9).start) {
    stepPill.textContent = '3. Laporan Harian & Laba Kotor';
    body.innerHTML = laporanTopHtml();
    if (t >= S(7).start && t < S(8).start) {
      pointToTarget('#period-pills', 'Filter Periode Laporan', { side: 'bottom' });
    } else {
      hidePointer();
    }
    return;
  }

  // S9: Kas Masuk/Keluar -> Tutup Kas Modal -> Perlu Perhatian/Terlaris -> Daftar Transaksi
  if (t < S(10).start) {
    if (t < at(9, 0.26)) {
      stepPill.textContent = '4. Catat Kas Masuk / Keluar';
      body.innerHTML = laporanTopHtml();
      pointToTarget('#btn-kas-manual', 'Catat Kas Masuk / Keluar', { side: 'top' });
      return;
    }
    if (t < at(9, 0.58)) {
      stepPill.textContent = '4. Tutup Kas Fisik vs Sistem';
      const sheet = `
        <div class="sheet-title-row">
          <div class="sheet-title">Tutup Kas Shift Hari Ini</div>
          <span class="badge badge-teal">Cocok (Rp0)</span>
        </div>
        <div class="strip" style="display:flex;justify-content:space-between;font-size:15px;">
          <span>Kas Sistem Tercatat</span><strong class="tabular">Rp765.000</strong>
        </div>
        <div class="input-box focused">
          <div class="input-label">Uang Fisik di Laci (Hitung Manual)</div>
          <div class="input-val tabular">Rp765.000</div>
        </div>
        <div class="panel" style="background:#F0FDFA;border-color:var(--primary);display:flex;justify-content:space-between;align-items:center;">
          <span style="font-size:15px;font-weight:800;color:var(--primary);">Status Rekonsiliasi</span>
          <span class="tabular" style="font-size:18px;font-weight:800;color:var(--primary);">Cocok &bull; Selisih Rp0</span>
        </div>
        <div class="btn-primary" style="margin-top:6px;">Simpan Tutup Kas &amp; Cetak Rekap 58mm</div>
      `;
      body.innerHTML = withSheet(laporanTopHtml(), sheet, 60);
      hidePointer();
      return;
    }
    if (t < at(9, 0.80)) {
      stepPill.textContent = '5. Perlu Perhatian & Produk Terlaris';
      body.innerHTML = laporanTopHtml();
      hidePointer();
      return;
    }
    stepPill.textContent = '5. Daftar Transaksi & Filter';
    body.innerHTML = laporanDaftarTxHtml();
    pointToTarget('#tx-row-cetak', 'Daftar Transaksi + Cetak 58mm', { side: 'top', tap: t >= at(9, 0.94) });
    return;
  }

  // S10-S11: Pratinjau & Cetak Struk Thermal 58mm (Operasional)
  stepPill.textContent = '6. Cetak Struk Thermal 58mm';
  const printing = t >= at(10, 0.72) && t < at(10, 0.84);
  const printed = t >= at(10, 0.84);
  const sheet = `
    <div class="sheet-title-row">
      <div class="sheet-title">Pratinjau Struk Thermal 58mm</div>
      <span class="badge badge-teal">58mm</span>
    </div>
    <div id="printer-status-panel" class="panel" style="padding:10px 14px;border-color:var(--primary);background:var(--primary-soft);display:flex;justify-content:space-between;align-items:center;">
      <div>
        <div style="font-size:12px;font-weight:700;color:var(--primary);">Printer Thermal Bluetooth</div>
        <div style="font-size:15px;font-weight:800;color:var(--text);">RPP02N Thermal 58mm &bull; <span style="color:#15803D;">Terhubung</span></div>
      </div>
      <div class="btn-outline" style="width:auto;padding:6px 11px;font-size:13px;">Ganti Printer</div>
    </div>
    <div class="receipt-paper">
      <div style="text-align:center;font-weight:700;font-size:16px;">TOKO SYIFA</div>
      <div style="text-align:center;font-size:12px;color:#475569;">Jl. Raya Banjar No. 18 &bull; WA 0812-2345-6789</div>
      <div class="receipt-dash">--------------------------------</div>
      <div class="receipt-row"><span>Beras Ramos 5kg x1</span><span>68.000</span></div>
      <div class="receipt-row"><span>Minyak Goreng 1L x1</span><span>18.000</span></div>
      <div class="receipt-row"><span>Indomie Goreng x2</span><span>7.000</span></div>
      <div class="receipt-row"><span>Bawang Merah 1/4kg</span><span>10.000</span></div>
      <div class="receipt-row"><span>Kangkung Segar x1</span><span>5.000</span></div>
      <div class="receipt-dash">--------------------------------</div>
      <div class="receipt-row" style="font-weight:700;"><span>TOTAL</span><span>Rp108.000</span></div>
      <div class="receipt-row"><span>TUNAI</span><span>Rp150.000</span></div>
      <div class="receipt-row"><span>KEMBALI</span><span>Rp42.000</span></div>
      <div class="receipt-dash">--------------------------------</div>
      <div style="text-align:center;font-size:12px;">Terima kasih sudah berbelanja!</div>
    </div>
    ${printed ? `<div class="strip" style="background:#DCFCE7;border-color:#86EFAC;color:#166534;text-align:center;font-weight:800;font-size:15px;">Struk 58mm berhasil dicetak</div>` : ''}
    <div style="display:grid;grid-template-columns:1fr 1.6fr;gap:10px;margin-top:6px;">
      <div class="btn-outline" style="padding:13px 10px;font-size:15px;border-color:#15803D;color:#15803D;">Bagikan WA</div>
      <div id="btn-cetak-bt" class="btn-primary" style="padding:13px 10px;font-size:15px;">${printing ? 'Mengirim ke Printer Thermal 58mm...' : 'Cetak Struk Bluetooth (58mm)'}</div>
    </div>
  `;
  body.innerHTML = withSheet(laporanDaftarTxHtml(), sheet, 85);
  if (t >= at(10, 0.22) && t < at(10, 0.54)) {
    pointToTarget('#printer-status-panel', 'Printer Bluetooth RPP02N Terhubung', { side: 'top' });
  } else if (t >= at(10, 0.60) && t < at(10, 0.84)) {
    pointToTarget('#btn-cetak-bt', 'Cetak Struk Bluetooth (58mm)', { side: 'top', tap: t >= at(10, 0.72) });
  } else {
    hidePointer();
  }
}
"""


def main():
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    specs = [
        (
            1,
            "PART 1 / 5",
            "Identitas Toko, Printer &amp; Katalog",
            "Pengaturan toko, printer Bluetooth 58mm, ringkasan stok, produk timbangan, dan batch FEFO.",
            timings["part1"],
            PART1_JS,
            False,
        ),
        (
            2,
            "PART 2 / 5",
            "Kasir Toko, Qty Custom &amp; Riwayat",
            "Scan cepat, pilihan berat pecahan + input custom terbuka, uang cepat Rp150rb, dan riwayat transaksi.",
            timings["part2"],
            PART2_JS,
            False,
        ),
        (
            3,
            "PART 3 / 5",
            "Jasa Saldo &amp; Kelola Sumber",
            "Tombol Kelola Sumber jelas, Top-Up &amp; Tarik Tunai DANA, plus daftar transaksi hari ini dan void.",
            timings["part3"],
            PART3_JS,
            False,
        ),
        (
            4,
            "PART 4 / 5",
            "Kasbon, Pengingat WA &amp; Cicilan",
            "Kasbon toko + jasa saldo, aktivitas hari ini, kirim pengingat WhatsApp, dan cicilan tunai.",
            timings["part4"],
            PART4_JS,
            False,
        ),
        (
            5,
            "PART 5 / 5",
            "Sync 2 HP, Tutup Kas &amp; Struk 58mm",
            "Sinkronisasi 2 HP tampil lengkap di kedua layar, laporan laba kotor, tutup kas, dan cetak struk Bluetooth.",
            timings["part5"],
            PART5_JS,
            True,
        ),
    ]

    for num, badge, title, sub, t_entry, js_code, dual in specs:
        html = build_html(num, badge, title, sub, t_entry, js_code, dual_phone=dual)
        assert "simulasi" not in html.lower(), f"Found forbidden word 'simulasi' in Part {num}"
        assert "—" not in html, f"Found forbidden em-dash in Part {num}"
        out_path = COMP_DIR / f"{t_entry['slug']}.html"
        out_path.write_text(html, encoding="utf-8")
        print(f"WROTE {out_path.name} ({len(html):,} bytes, dur={t_entry['total_duration']:.2f}s)")


if __name__ == "__main__":
    main()
