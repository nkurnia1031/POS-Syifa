#!/usr/bin/env python3
"""
Generate 5 Hyperframes 9:16 vertical HTML compositions (1080x1920)
with 1:1 Flutter POS-Syifa V2 Warm-Market Shop Ledger UI parity,
step-by-step typing/keyboard/tap animations, dynamic getBoundingClientRect()
SVG arrows, unified rupiah ledger across all 5 parts, and CapCut auto-captions.
"""

import json
from pathlib import Path

ROOT = Path("/working_dir/c_c0433bea886374e9/POS-Syifa/video-demo")
COMP_DIR = ROOT / "compositions"
TIMINGS_PATH = ROOT / "assets" / "timings_v2.json"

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

/* Top Progress & Episode Header */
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

/* Phone Mockup Frame (Single Phone Center) */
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

/* Status Bar inside Phone */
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

/* AppBar 1:1 Flutter PosShellScreen */
.app-bar {
  background: var(--surface);
  padding: 10px 20px 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 4px solid var(--accent-active);
  flex-shrink: 0;
}
.app-bar-title {
  font-size: 26px;
  font-weight: 800;
  color: var(--text);
  line-height: 1.15;
}
.app-bar-sub {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-sec);
  margin-top: 2px;
}
.app-bar-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}
.conn-pill {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 7px 14px;
  border-radius: 999px;
  font-size: 15px;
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
.conn-dot {
  width: 9px; height: 9px;
  border-radius: 50%;
  background: currentColor;
}

/* Main Content Area */
.phone-body {
  flex: 1;
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  background: var(--canvas);
}

/* Bottom Nav 1:1 Flutter PosShellScreen */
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
  position: relative;
  height: 100%;
}
.nav-item .nav-indicator {
  width: 34px;
  height: 4px;
  border-radius: 3px;
  background: transparent;
  margin-bottom: 4px;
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
  width: 82px;
  height: 56px;
  border-radius: 16px;
  background: var(--primary);
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  letter-spacing: 0.6px;
  font-weight: 800;
  box-shadow: 0 6px 16px rgba(15, 118, 110, 0.3);
}

/* Shared Flutter UI Primitives */
.tabular { font-variant-numeric: tabular-nums; }
.panel {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  padding: 16px;
}
.strip {
  background: var(--surface-muted);
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 14px 16px;
}
.chip-row {
  display: flex;
  gap: 8px;
  flex-wrap: nowrap;
  overflow: hidden;
}
.chip {
  padding: 9px 16px;
  border-radius: 12px;
  background: var(--canvas);
  border: 1.5px solid var(--border);
  font-size: 16px;
  font-weight: 700;
  color: var(--text);
  white-space: nowrap;
}
.chip.active-teal { background: var(--primary); border-color: var(--primary); color: #FFF; }
.chip.active-sky { background: var(--jasa); border-color: var(--jasa); color: #FFF; }
.chip.active-amber { background: var(--kasbon); border-color: var(--kasbon); color: #FFF; }

.badge {
  display: inline-flex;
  align-items: center;
  padding: 4px 10px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 700;
}
.badge-teal { background: var(--primary-soft); color: var(--primary); }
.badge-sky { background: var(--jasa-soft); color: var(--jasa); }
.badge-amber { background: var(--kasbon-soft); color: var(--kasbon); }
.badge-red { background: var(--danger-soft); color: var(--danger); }
.badge-neutral { background: var(--surface-muted); color: var(--text-sec); }

.btn-primary {
  width: 100%;
  padding: 16px 20px;
  border-radius: 14px;
  background: var(--primary);
  color: #FFF;
  font-size: 19px;
  font-weight: 800;
  text-align: center;
}
.btn-sky { background: var(--jasa); }
.btn-amber { background: var(--kasbon); }
.btn-outline {
  width: 100%;
  padding: 14px 18px;
  border-radius: 14px;
  background: var(--surface);
  border: 1.5px solid var(--border);
  color: var(--text);
  font-size: 18px;
  font-weight: 700;
  text-align: center;
}

.input-box {
  background: var(--surface);
  border: 1.8px solid var(--border);
  border-radius: 13px;
  padding: 12px 14px;
}
.input-box.focused {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14);
}
.input-label {
  font-size: 13px;
  font-weight: 700;
  color: var(--text-sec);
  margin-bottom: 4px;
}
.input-val {
  font-size: 20px;
  font-weight: 700;
  color: var(--text);
  min-height: 28px;
  display: flex;
  align-items: center;
}
.input-val.placeholder { color: #94A3B8; font-weight: 500; }
.cursor-blink {
  display: inline-block;
  width: 2.5px;
  height: 22px;
  background: var(--primary);
  margin-left: 2px;
  vertical-align: middle;
}

/* Product Grid 1:1 Flutter */
.prod-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  padding: 14px 16px;
}
.prod-card {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}
.prod-card.in-cart {
  border-color: var(--primary);
  border-width: 2.2px;
}
.prod-thumb {
  height: 94px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}
.prod-qty-pill {
  position: absolute;
  top: 8px; right: 8px;
  background: var(--primary);
  color: #FFF;
  font-size: 14px;
  font-weight: 800;
  padding: 3px 9px;
  border-radius: 8px;
}
.prod-info {
  padding: 10px 12px 12px;
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.prod-name { font-size: 17px; font-weight: 800; color: var(--text); line-height: 1.2; }
.prod-stock { font-size: 14px; font-weight: 600; color: var(--text-sec); }
.prod-price { font-size: 18px; font-weight: 800; color: var(--primary); }

/* Sticky Cart Bar */
.cart-bar {
  margin-top: auto;
  background: var(--surface);
  border-top: 2px solid var(--primary);
  padding: 14px 18px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

/* Modal Bottom Sheet inside Phone */
.sheet-scrim {
  position: absolute;
  inset: 0;
  background: rgba(15, 23, 42, 0.48);
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  z-index: 25;
}
.sheet-box {
  background: var(--surface);
  border-radius: 28px 28px 0 0;
  padding: 20px 20px 24px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-height: 92%;
  overflow: hidden;
}
.sheet-title-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.sheet-title {
  font-size: 24px;
  font-weight: 800;
  color: var(--text);
}

/* Virtual Keyboard / Numpad inside Phone */
.vk-tray {
  background: #E2E8F0;
  padding: 10px 8px 14px;
  border-top: 1px solid #CBD5E1;
  display: flex;
  flex-direction: column;
  gap: 7px;
  flex-shrink: 0;
}
.vk-row {
  display: flex;
  justify-content: center;
  gap: 6px;
}
.vk-key {
  min-width: 56px;
  height: 44px;
  border-radius: 8px;
  background: #FFFFFF;
  color: var(--text);
  font-size: 18px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 0 rgba(15, 23, 42, 0.16);
}
.vk-key.wide { min-width: 112px; background: #CBD5E1; font-size: 15px; }
.vk-key.pressed {
  background: var(--primary);
  color: #FFFFFF;
  transform: scale(0.95);
}

/* Splash Screen Overlay inside Phone */
.splash-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(160deg, #0F766E 0%, #0B5550 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 18px;
  color: #FFF;
  z-index: 40;
}
.splash-icon {
  width: 112px; height: 112px;
  border-radius: 28px;
  background: rgba(255,255,255,0.16);
  border: 2px solid rgba(255,255,255,0.35);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 52px;
  font-weight: 800;
}

/* Scanner Overlay inside Phone */
.scanner-overlay {
  position: absolute;
  inset: 0;
  background: #0F172A;
  color: #FFF;
  display: flex;
  flex-direction: column;
  z-index: 35;
}
.scanner-viewfinder {
  flex: 1;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(circle at center, #1E293B 0%, #090D16 75%);
}
.scan-frame {
  width: 440px;
  height: 250px;
  border: 4px solid #14B8A6;
  border-radius: 22px;
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: rgba(20, 184, 166, 0.08);
}
.scan-laser {
  position: absolute;
  left: 16px; right: 16px;
  height: 4px;
  background: #2DD4BF;
  box-shadow: 0 0 14px #2DD4BF;
}
.barcode-bars {
  font-family: 'JetBrains Mono', monospace;
  font-size: 20px;
  letter-spacing: 3px;
  color: #E2E8F0;
  margin-top: 10px;
}

/* Thermal 58mm Paper */
.receipt-paper {
  background: #FFFDF9;
  border: 1.5px solid #CBD5E1;
  border-radius: 10px;
  padding: 18px 18px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 15px;
  line-height: 1.48;
  color: #0F172A;
  width: 100%;
  max-width: 480px;
  margin: 0 auto;
}
.receipt-dash {
  text-align: center;
  color: #64748B;
  letter-spacing: 1px;
  margin: 4px 0;
}
.receipt-row {
  display: flex;
  justify-content: space-between;
  gap: 8px;
}

/* Dual Phone Layout (Part 5 Offline Split Screen) */
.dual-phone-wrap {
  position: absolute;
  top: 168px;
  left: 34px;
  right: 34px;
  display: flex;
  gap: 24px;
  z-index: 10;
}
.mini-phone {
  flex: 1;
  height: 1280px;
  border-radius: 40px;
  background: #0B0F10;
  padding: 12px;
  box-shadow: 0 24px 60px rgba(0,0,0,0.48), 0 0 0 2px rgba(255,255,255,0.14);
}
.mini-screen {
  width: 100%;
  height: 100%;
  border-radius: 30px;
  background: var(--canvas);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

/* Dynamic Pointer / Spotlight / Arrow Layer (Full 1080x1920) */
.fx-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 45;
}
.spotlight-ring {
  position: absolute;
  border-radius: 18px;
  border: 5px solid #FACC15;
  box-shadow: 0 0 0 6px rgba(250, 204, 21, 0.25), 0 0 28px rgba(250, 204, 21, 0.55);
  display: none;
}
.tap-ripple {
  position: absolute;
  width: 68px;
  height: 68px;
  margin-left: -34px;
  margin-top: -34px;
  border-radius: 50%;
  background: rgba(250, 204, 21, 0.35);
  border: 4px solid #FACC15;
  display: none;
}
.callout-pill {
  position: absolute;
  padding: 12px 20px;
  border-radius: 14px;
  background: #0F172A;
  color: #FEF08A;
  border: 2px solid #FACC15;
  font-size: 22px;
  font-weight: 800;
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45);
  max-width: 420px;
  line-height: 1.25;
  display: none;
}

/* Intro Bumper Overlay */
.bumper-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(155deg, #0D1B1A 0%, #0F766E 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px;
  text-align: center;
  color: #FFF;
  z-index: 55;
}
.bumper-ep {
  padding: 10px 24px;
  border-radius: 999px;
  background: rgba(255,255,255,0.16);
  border: 1.5px solid rgba(255,255,255,0.3);
  font-size: 24px;
  font-weight: 800;
  letter-spacing: 0.6px;
  margin-bottom: 24px;
}
.bumper-title {
  font-size: 62px;
  font-weight: 800;
  line-height: 1.12;
  margin-bottom: 20px;
}
.bumper-sub {
  font-size: 28px;
  font-weight: 600;
  color: #CCFBF1;
  line-height: 1.38;
}

/* CapCut Auto-Caption Bar */
.caption-wrap {
  position: absolute;
  left: 48px;
  right: 48px;
  bottom: 52px;
  display: flex;
  justify-content: center;
  z-index: 50;
}
.caption-box {
  background: rgba(15, 23, 42, 0.9);
  border: 1.5px solid rgba(255, 255, 255, 0.16);
  border-radius: 20px;
  padding: 18px 26px;
  text-align: center;
  max-width: 980px;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
  min-height: 92px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  gap: 8px 10px;
}
.cap-word {
  font-size: 32px;
  font-weight: 800;
  color: #F8FAFC;
  line-height: 1.24;
  transition: none;
}
.cap-word.active {
  color: #FACC15;
  transform: scale(1.06);
}
"""


COMMON_JS = """
const TIMING_DATA = __TIMING_JSON__;
window.__HYPERFRAMES_DURATION__ = TIMING_DATA.duration;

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
  const ph = pillRect.height || 56;

  // Position callout cleanly in open left/right margin or above/below target
  const targetCx = rect.left + rect.width / 2;
  const targetCy = rect.top + rect.height / 2;
  const preferSide = opts.side || (targetCy > 1250 ? 'top' : (targetCx > 540 ? 'left' : 'right'));

  let px, py, sx, sy, ex, ey, cx1, cy1;
  if (preferSide === 'top') {
    px = Math.max(36, Math.min(1044 - pw, targetCx - pw / 2));
    py = Math.max(126, rect.top - ph - (opts.gap ?? 76));
    sx = px + pw / 2; sy = py + ph;
    ex = targetCx; ey = rect.top - pad - 4;
    cx1 = (sx + ex) / 2 + 24; cy1 = (sy + ey) / 2;
  } else if (preferSide === 'bottom') {
    px = Math.max(36, Math.min(1044 - pw, targetCx - pw / 2));
    py = Math.min(1640 - ph, rect.bottom + (opts.gap ?? 70));
    sx = px + pw / 2; sy = py;
    ex = targetCx; ey = rect.bottom + pad + 4;
    cx1 = (sx + ex) / 2 - 24; cy1 = (sy + ey) / 2;
  } else if (preferSide === 'left') {
    px = 28;
    py = Math.max(140, Math.min(1600 - ph, targetCy - ph / 2 - 44));
    sx = px + pw; sy = py + ph / 2;
    ex = rect.left - pad - 4; ey = targetCy;
    cx1 = (sx + ex) / 2; cy1 = sy - 28;
  } else {
    px = Math.max(1052 - pw, 620);
    py = Math.max(140, Math.min(1600 - ph, targetCy - ph / 2 - 44));
    sx = px; sy = py + ph / 2;
    ex = rect.right + pad + 4; ey = targetCy;
    cx1 = (sx + ex) / 2; cy1 = sy - 28;
  }

  pill.style.left = px + 'px';
  pill.style.top = py + 'px';
  arrowPath.setAttribute('d', `M ${sx.toFixed(1)} ${sy.toFixed(1)} Q ${cx1.toFixed(1)} ${cy1.toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}`);
  arrowHead.style.display = 'block';
  const ang = Math.atan2(ey - cy1, ex - cx1) * 180 / Math.PI;
  arrowHead.setAttribute('transform', `translate(${ex.toFixed(1)}, ${ey.toFixed(1)}) rotate(${ang.toFixed(1)})`);
}

function buildQwerty(pressedChar) {
  const rows = [
    ['Q','W','E','R','T','Y','U','I','O','P'],
    ['A','S','D','F','G','H','J','K','L'],
    ['Z','X','C','V','B','N','M','DEL'],
  ];
  const p = (pressedChar || '').toUpperCase();
  return `<div class="vk-tray">` + rows.map(r =>
    `<div class="vk-row">` + r.map(k =>
      `<div class="vk-key ${k === 'DEL' ? 'wide' : ''} ${k === p ? 'pressed' : ''}">${k === 'DEL' ? 'Hapus' : k}</div>`
    ).join('') + `</div>`
  ).join('') + `</div>`;
}

function buildNumpad(pressedDigit) {
  const rows = [['1','2','3'], ['4','5','6'], ['7','8','9'], ['000','0','OK']];
  return `<div class="vk-tray">` + rows.map(r =>
    `<div class="vk-row">` + r.map(k =>
      `<div class="vk-key wide ${k === pressedDigit ? 'pressed' : ''}">${k}</div>`
    ).join('') + `</div>`
  ).join('') + `</div>`;
}

function bottomNavHtml(activeTab) {
  const cls = (id, tone) => activeTab === id ? `active ${tone}` : '';
  return `
  <div class="bottom-nav">
    <div id="nav-kasir" class="nav-item ${cls('kasir','teal')}"><div class="nav-indicator"></div><div>Kasir Toko</div></div>
    <div id="nav-jasa" class="nav-item ${cls('jasa','sky')}"><div class="nav-indicator"></div><div>Jasa Saldo</div></div>
    <div id="nav-scan" class="nav-scan-btn">SCAN</div>
    <div id="nav-kasbon" class="nav-item ${cls('kasbon','amber')}"><div class="nav-indicator"></div><div>Kasbon</div></div>
    <div id="nav-laporan" class="nav-item ${cls('laporan','slate')}"><div class="nav-indicator"></div><div>Laporan</div></div>
  </div>`;
}

function thumbSvg(kind) {
  const map = {
    beras: ['#E6F4F1', '#0F766E', 'BERAS'],
    minyak: ['#FEF3C7', '#92400E', 'MINYAK'],
    indomie: ['#FEE2E2', '#B91C1C', 'MIE'],
    bawang: ['#FCE7F3', '#9D174D', 'BAWANG'],
    kangkung: ['#DCFCE7', '#166534', 'SAYUR'],
    lele: ['#E0F2FE', '#0369A1', 'IKAN'],
    kopi: ['#F1F5F9', '#334155', 'KOPI'],
  };
  const [bg, fg, lbl] = map[kind] || ['#EFF2EE', '#0F766E', 'ITEM'];
  return `<div class="prod-thumb" style="background:${bg};">
    <div style="width:54px;height:54px;border-radius:14px;background:#FFF;border:2px solid ${fg};display:flex;align-items:center;justify-content:center;color:${fg};font-size:11px;font-weight:800;letter-spacing:0.4px;">${lbl}</div>
  </div>`;
}
"""


def build_html(title: str, ep_label: str, bumper_title: str, bumper_sub: str, timing: dict, scene_js: str) -> str:
    timing_json = json.dumps(timing, ensure_ascii=False)
    js_common = COMMON_JS.replace("__TIMING_JSON__", timing_json)
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, initial-scale=1.0" />
<title>{title}</title>
<style>{BASE_CSS}</style>
</head>
<body>
<div class="stage">
  <div class="top-progress-track"><div id="top-progress" class="top-progress-fill"></div></div>
  <div class="episode-header">
    <div class="ep-badge"><span class="ep-dot"></span><span>{ep_label}</span></div>
    <div id="ep-step-pill" class="ep-step-pill">POS-Syifa V2</div>
  </div>

  <div id="stage-content"></div>

  <div class="fx-layer">
    <div id="spotlight-ring" class="spotlight-ring"></div>
    <div id="tap-ripple" class="tap-ripple"></div>
    <div id="callout-pill" class="callout-pill"></div>
    <svg width="1080" height="1920" style="position:absolute;inset:0;overflow:visible;">
      <path id="arrow-path" d="" fill="none" stroke="#FACC15" stroke-width="6" stroke-linecap="round" />
      <polygon id="arrow-head" points="0,0 -18,-10 -14,0 -18,10" fill="#FACC15" style="display:none;" />
    </svg>
  </div>

  <div id="bumper" class="bumper-overlay">
    <div class="bumper-ep">{ep_label}</div>
    <div class="bumper-title">{bumper_title}</div>
    <div class="bumper-sub">{bumper_sub}</div>
  </div>

  <div class="caption-wrap">
    <div id="caption-box" class="caption-box"></div>
  </div>
</div>

<script>
{js_common}
{scene_js}

window.__HYPERFRAMES_SEEK__ = function(t) {{
  const dur = TIMING_DATA.duration || 75;
  document.getElementById('top-progress').style.width = Math.min(100, (t / dur) * 100).toFixed(2) + '%';
  const bumper = document.getElementById('bumper');
  if (t < 2.2) {{
    bumper.style.display = 'flex';
    bumper.style.opacity = t > 1.85 ? String(Math.max(0, (2.2 - t) / 0.35)) : '1';
    hidePointer();
  }} else {{
    bumper.style.display = 'none';
    renderScene(t);
  }}
  renderCaption(t);
}};

window.__HYPERFRAMES_SEEK__(0);
</script>
</body>
</html>
"""


PART1_JS = """
function renderScene(t) {
  const root = document.getElementById('stage-content');
  const stepPill = document.getElementById('ep-step-pill');

  // 2.2 - 5.2: Splash -> Home
  if (t < 5.2) {
    stepPill.textContent = '1. Buka Aplikasi';
    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen">
      <div class="splash-overlay">
        <div class="splash-icon">PS</div>
        <div style="font-size:38px;font-weight:800;">POS-Syifa</div>
        <div style="font-size:20px;color:#CCFBF1;font-weight:600;">Kasir Toko, Jasa Saldo &amp; Kasbon</div>
      </div>
    </div></div>`;
    hidePointer();
    return;
  }

  // 5.2 - 12.0: Kasir -> Tab Laporan/Kelola -> Kelola Produk
  if (t < 12.0) {
    const inLaporan = t >= 8.2;
    stepPill.textContent = inLaporan ? '2. Menu Kelola Produk' : '1. Pindah ke Laporan/Kelola';
    const accent = inLaporan ? '#0F172A' : '#0F766E';
    const title = inLaporan ? 'Laporan/Kelola' : 'Kasir Toko';
    const body = !inLaporan
      ? `<div style="padding:20px;display:flex;flex-direction:column;gap:14px;">
          <div class="strip">Keranjang kosong. Siap pilih produk atau kelola katalog.</div>
          <div class="prod-grid" style="padding:0;">
            <div class="prod-card">${thumbSvg('beras')}<div class="prod-info"><div class="prod-name">Beras Ramos 5kg</div><div class="prod-price tabular">Rp68.000/pcs</div></div></div>
            <div class="prod-card">${thumbSvg('minyak')}<div class="prod-info"><div class="prod-name">Minyak Goreng 1L</div><div class="prod-price tabular">Rp18.000/liter</div></div></div>
          </div>
        </div>`
      : `<div style="padding:16px;display:flex;flex-direction:column;gap:14px;">
          <div class="chip-row">
            <div class="chip">Laporan Harian</div>
            <div id="tab-kelola-produk" class="chip active-teal">Kelola Produk</div>
            <div class="chip">Sumber Saldo</div>
          </div>
          <div id="btn-tambah-produk" class="btn-primary">+ Tambah Produk Katalog</div>
          <div class="panel" style="display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="font-size:18px;font-weight:800;">Beras Ramos 5kg</div>
              <div style="font-size:14px;color:var(--text-sec);">Sembako | Stok: 18 pcs</div>
            </div>
            <span class="badge badge-neutral">Aman</span>
          </div>
          <div class="panel" style="display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="font-size:18px;font-weight:800;">Minyak Goreng 1L</div>
              <div style="font-size:14px;color:var(--text-sec);">Sembako | Stok: 6 liter</div>
            </div>
            <span class="badge badge-amber">Segera Exp</span>
          </div>
        </div>`;

    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:${accent};">
      <div class="status-bar"><span>09:15</span><span>5G  98%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">${title}</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body">${body}</div>
      ${bottomNavHtml(inLaporan ? 'laporan' : 'kasir')}
    </div></div>`;

    if (!inLaporan) pointToTarget('#nav-laporan', 'Ketuk tab Laporan/Kelola', { side: 'top', tap: t > 7.2 });
    else if (t < 10.2) pointToTarget('#tab-kelola-produk', 'Pilih Kelola Produk', { side: 'bottom', tap: t > 9.0 });
    else pointToTarget('#btn-tambah-produk', 'Ketuk Tambah Produk', { side: 'bottom', tap: t > 11.1 });
    return;
  }

  // 12.0 - 30.0: Tambah Produk Ber-barcode (Kopi Kapal Api) via Scan Kamera di form CRUD
  if (t < 30.0) {
    stepPill.textContent = '3. Tambah Produk Ber-Barcode';
    const isScanning = t >= 16.8 && t < 20.4;
    const barcodeVal = t >= 20.4 ? '8991002101012' : '';
    const nameVal = typedSlice('Kopi Kapal Api', t, 21.2, 24.4);
    const priceVal = typedSlice('2500', t, 25.4, 27.2);
    const typingName = t >= 21.0 && t < 24.8;
    const typingPrice = t >= 25.2 && t < 27.6;

    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F172A;">
      <div class="status-bar"><span>09:16</span><span>5G  98%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Laporan/Kelola</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body">
        <div class="sheet-scrim">
          <div class="sheet-box">
            <div class="sheet-title-row"><div class="sheet-title">Tambah Produk Baru</div><div style="font-size:22px;color:var(--text-sec);">X</div></div>
            <div style="display:flex;gap:10px;align-items:stretch;">
              <div id="crud-barcode" class="input-box" style="flex:1;">
                <div class="input-label">Barcode Produk (Opsional)</div>
                <div class="input-val ${barcodeVal ? '' : 'placeholder'} tabular">${barcodeVal || 'Kosong / tekan Scan'}</div>
              </div>
              <div id="btn-crud-scan" style="width:118px;border-radius:13px;background:var(--primary);color:#FFF;font-size:17px;font-weight:800;display:flex;align-items:center;justify-content:center;">SCAN</div>
            </div>
            <div id="crud-name" class="input-box ${typingName ? 'focused' : ''}">
              <div class="input-label">Nama Produk</div>
              <div class="input-val ${nameVal ? '' : 'placeholder'}">${nameVal || 'Ketik nama produk'}${typingName ? '<span class="cursor-blink"></span>' : ''}</div>
            </div>
            <div style="display:flex;gap:10px;">
              <div class="input-box" style="flex:1;"><div class="input-label">Kategori</div><div class="input-val">Minuman</div></div>
              <div class="input-box" style="width:160px;"><div class="input-label">Satuan</div><div class="input-val">pcs</div></div>
            </div>
            <div id="crud-price" class="input-box ${typingPrice ? 'focused' : ''}">
              <div class="input-label">Harga Jual (Rp)</div>
              <div class="input-val ${priceVal ? '' : 'placeholder'} tabular">${priceVal ? 'Rp' + Number(priceVal).toLocaleString('id-ID') : '0'}${typingPrice ? '<span class="cursor-blink"></span>' : ''}</div>
            </div>
            <div id="btn-save-kopi" class="btn-primary">Simpan Produk</div>
          </div>
          ${typingName ? buildQwerty(nameVal.slice(-1)) : (typingPrice ? buildNumpad(priceVal.slice(-1)) : '')}
        </div>
        ${isScanning ? `<div class="scanner-overlay">
          <div style="padding:18px 20px;font-size:22px;font-weight:800;">Scan Barcode untuk Form Produk</div>
          <div class="scanner-viewfinder">
            <div class="scan-frame">
              <div class="scan-laser" style="top:${(30 + ((t * 140) % 180)).toFixed(0)}px;"></div>
              <div style="font-size:20px;font-weight:800;color:#CCFBF1;">Mendeteksi Barcode...</div>
              <div class="barcode-bars">${t > 19.0 ? '8991002101012' : '|||| ||| || ||||'}</div>
            </div>
          </div>
          <div style="padding:20px;text-align:center;color:#94A3B8;font-size:17px;">Kode langsung terisi otomatis ke form</div>
        </div>` : ''}
      </div>
      ${bottomNavHtml('laporan')}
    </div></div>`;

    if (t < 16.8) pointToTarget('#btn-crud-scan', 'Tekan Scan di form CRUD', { side: 'left', tap: t > 15.8 });
    else if (isScanning) hidePointer();
    else if (t < 21.0) pointToTarget('#crud-barcode', 'Barcode terisi otomatis!', { side: 'bottom' });
    else if (typingName) pointToTarget('#crud-name', 'Ketik Kopi Kapal Api', { side: 'top' });
    else if (typingPrice) pointToTarget('#crud-price', 'Isi harga Rp2.500', { side: 'top' });
    else pointToTarget('#btn-save-kopi', 'Simpan ke Katalog', { side: 'top', tap: t > 28.8 });
    return;
  }

  // 30.0 - 52.0: Tambah Produk Tanpa Barcode (Bawang Merah, kg, Rp40.000, Foto, Batch 5 kg Exp +7h)
  if (t < 52.0) {
    stepPill.textContent = '4. Produk Tanpa Barcode + Exp';
    const nameVal = typedSlice('Bawang Merah', t, 33.5, 36.8);
    const typingName = t >= 33.2 && t < 37.2;
    const unitSelected = t >= 38.5;
    const priceVal = typedSlice('40000', t, 39.5, 41.5);
    const hasPhoto = t >= 42.5;
    const hasExpiry = t >= 44.5;
    const savedList = t >= 47.8;

    if (!savedList) {
      root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F172A;">
        <div class="status-bar"><span>09:17</span><span>5G  98%</span></div>
        <div class="app-bar"><div><div class="app-bar-title">Laporan/Kelola</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
        <div class="phone-body">
          <div class="sheet-scrim">
            <div class="sheet-box">
              <div class="sheet-title-row"><div class="sheet-title">Tambah Produk (Tanpa Barcode)</div></div>
              <div style="display:flex;gap:12px;align-items:center;">
                <div id="crud-photo" style="width:82px;height:82px;border-radius:14px;overflow:hidden;border:1.5px solid var(--border);background:var(--surface-muted);display:flex;align-items:center;justify-content:center;">
                  ${hasPhoto ? thumbSvg('bawang') : '<span style="font-size:13px;font-weight:700;color:var(--text-sec);">+ Foto</span>'}
                </div>
                <div id="crud-bawang-name" class="input-box ${typingName ? 'focused' : ''}" style="flex:1;">
                  <div class="input-label">Nama Produk (Barcode kosong)</div>
                  <div class="input-val ${nameVal ? '' : 'placeholder'}">${nameVal || 'Ketik nama produk'}${typingName ? '<span class="cursor-blink"></span>' : ''}</div>
                </div>
              </div>
              <div class="chip-row" id="unit-chips">
                <div class="chip ${!unitSelected ? 'active-teal' : ''}">pcs</div>
                <div id="chip-kg" class="chip ${unitSelected ? 'active-teal' : ''}">kg</div>
                <div class="chip">ikat</div>
                <div class="chip">liter</div>
              </div>
              <div style="display:flex;gap:10px;">
                <div class="input-box" style="flex:1;"><div class="input-label">Harga / kg</div><div class="input-val tabular">${priceVal ? 'Rp' + Number(priceVal).toLocaleString('id-ID') : '0'}</div></div>
                <div class="input-box" style="width:150px;"><div class="input-label">Stok Awal</div><div class="input-val tabular">5 kg</div></div>
              </div>
              <div id="crud-expiry" class="strip" style="display:flex;justify-content:space-between;align-items:center;">
                <div><div class="input-label">Kadaluarsa Batch Awal</div><div style="font-size:17px;font-weight:800;">${hasExpiry ? '2 Jan 2027 (+7 hari)' : 'Pilih tanggal'}</div></div>
                ${hasExpiry ? '<span class="badge badge-amber">Segera Exp</span>' : ''}
              </div>
              <div id="btn-save-bawang" class="btn-primary">Simpan Produk</div>
            </div>
            ${typingName ? buildQwerty(nameVal.slice(-1)) : ''}
          </div>
        </div>
        ${bottomNavHtml('laporan')}
      </div></div>`;

      if (typingName) pointToTarget('#crud-bawang-name', 'Ketik Bawang Merah', { side: 'top' });
      else if (t >= 37.2 && t < 39.5) pointToTarget('#chip-kg', 'Pilih satuan kg (pecahan)', { side: 'top', gap: 118, tap: t > 38.2 });
      else if (t >= 42.0 && t < 44.5) pointToTarget('#crud-photo', 'Foto produk terpasang', { side: 'right' });
      else if (t >= 44.5 && t < 46.5) pointToTarget('#crud-expiry', 'Batch awal exp +7 hari', { side: 'top' });
      else if (t >= 46.5) pointToTarget('#btn-save-bawang', 'Simpan Bawang Merah', { side: 'top', tap: t > 47.0 });
      else hidePointer();
      return;
    }

    // Show saved catalog list with Bawang Merah badge Segera Exp
    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F172A;">
      <div class="status-bar"><span>09:18</span><span>5G  98%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Laporan/Kelola</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body" style="padding:16px;gap:12px;">
        <div class="chip-row"><div class="chip">Laporan Harian</div><div class="chip active-teal">Kelola Produk</div><div class="chip">Sumber Saldo</div></div>
        <div id="row-bawang-saved" class="panel" style="display:flex;gap:12px;align-items:center;">
          <div style="width:68px;height:68px;border-radius:12px;overflow:hidden;">${thumbSvg('bawang')}</div>
          <div style="flex:1;">
            <div style="font-size:18px;font-weight:800;">Bawang Merah <span class="badge badge-amber">Segera Exp</span></div>
            <div style="font-size:14px;color:var(--text-sec);">Sayuran &amp; Ikan | Stok: 5 kg | Tanpa barcode</div>
            <div style="font-size:17px;font-weight:800;color:var(--primary);" class="tabular">Rp40.000/kg</div>
          </div>
        </div>
        <div class="panel" style="display:flex;gap:12px;align-items:center;">
          <div style="width:68px;height:68px;border-radius:12px;overflow:hidden;">${thumbSvg('kopi')}</div>
          <div style="flex:1;">
            <div style="font-size:18px;font-weight:800;">Kopi Kapal Api</div>
            <div style="font-size:14px;color:var(--text-sec);">Minuman | 8991002101012 | pcs</div>
            <div style="font-size:17px;font-weight:800;color:var(--primary);" class="tabular">Rp2.500/pcs</div>
          </div>
        </div>
      </div>
      ${bottomNavHtml('laporan')}
    </div></div>`;
    pointToTarget('#row-bawang-saved', 'Foto + Badge Segera Exp aktif!', { side: 'bottom' });
    return;
  }

  // 52.0 - end: Form Input Stok Kulakan FEFO (Minyak Goreng 1L: +18 liter) + Edit/Hapus cepat
  stepPill.textContent = t < 66.0 ? '5. Input Stok Batch FEFO' : '6. Edit & Hapus Produk';
  const addedBatch = t >= 62.5;
  const qtyTyped = typedSlice('18', t, 56.5, 58.2);
  root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F172A;">
    <div class="status-bar"><span>09:19</span><span>5G  98%</span></div>
    <div class="app-bar"><div><div class="app-bar-title">Laporan/Kelola</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
    <div class="phone-body">
      <div class="sheet-scrim">
        <div class="sheet-box">
          <div class="sheet-title-row"><div class="sheet-title">Input Stok Kulakan (FEFO)</div></div>
          <div class="strip">
            <div style="font-size:18px;font-weight:800;">Minyak Goreng 1L</div>
            <div style="font-size:15px;color:var(--text-sec);">Stok aktif: <b class="tabular">${addedBatch ? '24 liter' : '6 liter'}</b> (potong kadaluarsa terdekat duluan)</div>
          </div>
          <div style="display:flex;gap:10px;">
            <div id="restock-qty" class="input-box focused" style="flex:1;">
              <div class="input-label">Jumlah Stok Masuk (liter)</div>
              <div class="input-val tabular">${qtyTyped || '0'} liter</div>
            </div>
            <div id="restock-exp" class="input-box" style="flex:1;">
              <div class="input-label">Tgl Kadaluarsa Batch</div>
              <div class="input-val">26 Mar 2027</div>
            </div>
          </div>
          <div id="fefo-batch-list" class="panel" style="display:flex;flex-direction:column;gap:8px;">
            <div style="font-size:15px;font-weight:800;">Daftar Batch Aktif (Urut FEFO)</div>
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <span class="tabular" style="font-weight:700;">Batch 1: 6 liter (Exp 5 Jan 2027)</span>
              <span class="badge badge-amber">Segera Exp</span>
            </div>
            ${addedBatch ? `<div style="display:flex;justify-content:space-between;align-items:center;">
              <span class="tabular" style="font-weight:700;">Batch 2: 18 liter (Exp 26 Mar 2027)</span>
              <span class="badge badge-neutral">Aman</span>
            </div>` : ''}
          </div>
          <div id="btn-restock-save" class="btn-primary">${addedBatch ? 'Batch Tersimpan (Total 24 liter)' : 'Tambah Batch Stok'}</div>
        </div>
      </div>
    </div>
    ${bottomNavHtml('laporan')}
  </div></div>`;

  if (t < 58.5) pointToTarget('#restock-qty', 'Isi 18 liter kulakan baru', { side: 'top' });
  else if (t < 62.5) pointToTarget('#btn-restock-save', 'Simpan Batch FEFO', { side: 'top', tap: t > 61.8 });
  else pointToTarget('#fefo-batch-list', '2 Batch urut kadaluarsa terdekat!', { side: 'top' });
}
"""


PART2_JS = """
function renderScene(t) {
  const root = document.getElementById('stage-content');
  const stepPill = document.getElementById('ep-step-pill');

  // 2.2 - 10.0: Layar awal Kasir Toko keranjang kosong -> tap Scan Barcode
  if (t < 10.0) {
    stepPill.textContent = '1. Keranjang Kosong -> Scan';
    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F766E;">
      <div class="status-bar"><span>09:25</span><span>5G  97%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Kasir Toko</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body">
        <div style="padding:14px 16px;background:var(--surface);border-bottom:1.5px solid var(--border);display:flex;flex-direction:column;gap:10px;">
          <div style="display:flex;gap:8px;">
            <div class="input-box" style="flex:1;padding:10px 14px;"><div class="input-val placeholder" style="font-size:16px;">Cari produk atau barcode...</div></div>
            <div class="chip" style="border-color:var(--primary);color:var(--primary);">Nominal Bebas</div>
          </div>
          <div class="chip-row">
            <div class="chip active-teal">Semua</div><div class="chip">Sembako</div><div class="chip">Sayuran &amp; Ikan</div>
          </div>
        </div>
        <div class="prod-grid">
          <div class="prod-card">${thumbSvg('beras')}<div class="prod-info"><div class="prod-name">Beras Ramos 5kg</div><div class="prod-stock">Stok: 18 pcs</div><div class="prod-price tabular">Rp68.000/pcs</div></div></div>
          <div class="prod-card">${thumbSvg('minyak')}<div class="prod-info"><div class="prod-name">Minyak Goreng 1L</div><div class="prod-stock">Stok: 24 liter</div><div class="prod-price tabular">Rp18.000/liter</div></div></div>
          <div class="prod-card">${thumbSvg('bawang')}<div class="prod-info"><div class="prod-name">Bawang Merah</div><div class="prod-stock">Stok: 5 kg</div><div class="prod-price tabular">Rp40.000/kg</div></div></div>
          <div class="prod-card">${thumbSvg('kangkung')}<div class="prod-info"><div class="prod-name">Kangkung Segar</div><div class="prod-stock">Stok: 12 ikat</div><div class="prod-price tabular">Rp5.000/ikat</div></div></div>
        </div>
      </div>
      ${bottomNavHtml('kasir')}
    </div></div>`;
    pointToTarget('#nav-scan', 'Mulai Scan Barcode', { side: 'top', tap: t > 8.8 });
    return;
  }

  // 10.0 - 21.5: Scan 3 produk (Beras, Minyak, Indomie x2)
  if (t < 21.5) {
    stepPill.textContent = '2. Scan 3 Produk (Indomie x2)';
    const scanned = [];
    if (t >= 12.0) scanned.push({ n: 'Beras Ramos 5kg', q: 'x1', p: 'Rp68.000' });
    if (t >= 14.8) scanned.push({ n: 'Minyak Goreng 1L', q: 'x1', p: 'Rp18.000' });
    if (t >= 17.2) scanned.push({ n: 'Indomie Goreng', q: t >= 18.6 ? 'x2' : 'x1', p: t >= 18.6 ? 'Rp7.000' : 'Rp3.500' });
    const sub = (t >= 12.0 ? 68000 : 0) + (t >= 14.8 ? 18000 : 0) + (t >= 18.6 ? 7000 : (t >= 17.2 ? 3500 : 0));

    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F766E;">
      <div class="status-bar"><span>09:25</span><span>5G  97%</span></div>
      <div class="phone-body">
        <div class="scanner-overlay">
          <div style="padding:18px 20px;display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:22px;font-weight:800;">Scan Barcode Kasir</span>
            <span class="badge badge-teal">Auto-Increment</span>
          </div>
          <div class="scanner-viewfinder">
            <div id="scan-box-active" class="scan-frame">
              <div class="scan-laser" style="top:${(30 + ((t * 160) % 180)).toFixed(0)}px;"></div>
              <div style="font-size:22px;font-weight:800;color:#CCFBF1;">${scanned.length ? scanned[scanned.length - 1].n + ' ' + scanned[scanned.length - 1].q : 'Arahkan ke Barcode'}</div>
            </div>
          </div>
          <div style="background:#FFFFFF;color:var(--text);padding:16px 20px;display:flex;flex-direction:column;gap:8px;">
            <div style="font-size:15px;font-weight:700;color:var(--text-sec);">Terpindai (${scanned.length} produk)</div>
            ${scanned.map(s => `<div style="display:flex;justify-content:space-between;font-size:17px;font-weight:700;"><span>${s.n} (${s.q})</span><span class="tabular" style="color:var(--primary);">${s.p}</span></div>`).join('')}
            <div style="border-top:1px solid var(--border);padding-top:8px;display:flex;justify-content:space-between;font-size:20px;font-weight:800;">
              <span>Subtotal Sementara</span><span class="tabular" style="color:var(--primary);">Rp${sub.toLocaleString('id-ID')}</span>
            </div>
          </div>
        </div>
      </div>
    </div></div>`;
    if (t >= 18.6) pointToTarget('#scan-box-active', 'Indomie x2 otomatis!', { side: 'top' });
    else hidePointer();
    return;
  }

  // 21.5 - 41.5: Pencarian "Bawang" -> Bawang Merah -> Pilih Berat 1/4 kg (Rp10.000)
  if (t < 41.5) {
    const qVal = typedSlice('Bawang', t, 25.0, 28.2);
    const typingSearch = t >= 24.5 && t < 29.0;
    const sheetOpen = t >= 30.8;
    const quarterSelected = t >= 34.0;
    stepPill.textContent = sheetOpen ? '4. Pilih Berat 1/4 kg' : '3. Cari Produk Tanpa Barcode';

    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F766E;">
      <div class="status-bar"><span>09:26</span><span>5G  97%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Kasir Toko</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body">
        <div style="padding:14px 16px;background:var(--surface);border-bottom:1.5px solid var(--border);">
          <div id="kasir-search" class="input-box ${typingSearch ? 'focused' : ''}">
            <div class="input-val ${qVal ? '' : 'placeholder'}">${qVal || 'Cari produk atau barcode...'}${typingSearch ? '<span class="cursor-blink"></span>' : ''}</div>
          </div>
        </div>
        <div class="prod-grid">
          <div id="tile-bawang" class="prod-card">
            ${thumbSvg('bawang')}
            <div class="prod-info">
              <div class="prod-name">Bawang Merah</div>
              <span class="badge badge-amber" style="align-self:flex-start;">Segera Exp</span>
              <div class="prod-stock">Stok: 5 kg</div>
              <div class="prod-price tabular">Rp40.000/kg</div>
            </div>
          </div>
        </div>
        ${typingSearch ? `<div style="margin-top:auto;">${buildQwerty(qVal.slice(-1))}</div>` : ''}
        ${sheetOpen ? `<div class="sheet-scrim">
          <div class="sheet-box">
            <div class="sheet-title-row"><div class="sheet-title">Pilih Berat / Qty</div><div>X</div></div>
            <div class="strip" style="display:flex;justify-content:space-between;align-items:center;">
              <div><div style="font-size:19px;font-weight:800;">Bawang Merah</div><div style="font-size:15px;color:var(--primary);font-weight:800;" class="tabular">Rp40.000/kg</div></div>
              <div style="font-size:14px;color:var(--text-sec);">Tersedia: 5 kg</div>
            </div>
            <div style="display:flex;gap:8px;">
              <div id="btn-quarter" class="chip ${quarterSelected ? 'active-teal' : ''}" style="flex:1;text-align:center;padding:12px 6px;">1/4 kg<div style="font-size:12px;margin-top:2px;">Rp10.000</div></div>
              <div class="chip" style="flex:1;text-align:center;padding:12px 6px;">1/2 kg<div style="font-size:12px;margin-top:2px;">Rp20.000</div></div>
              <div class="chip" style="flex:1;text-align:center;padding:12px 6px;">3/4 kg<div style="font-size:12px;margin-top:2px;">Rp30.000</div></div>
              <div class="chip" style="flex:1;text-align:center;padding:12px 6px;">1 kg<div style="font-size:12px;margin-top:2px;">Rp40.000</div></div>
            </div>
            <div id="preview-quarter" class="strip" style="display:flex;justify-content:space-between;align-items:center;">
              <div><div style="font-size:14px;color:var(--text-sec);">Preview Subtotal</div><div class="tabular" style="font-size:16px;font-weight:700;">0,25 kg x Rp40.000</div></div>
              <div class="tabular" style="font-size:26px;font-weight:800;color:var(--primary);">Rp10.000</div>
            </div>
            <div id="btn-add-quarter" class="btn-primary">Tambah ke Keranjang (Rp10.000)</div>
          </div>
        </div>` : ''}
      </div>
      ${bottomNavHtml('kasir')}
    </div></div>`;

    if (typingSearch) pointToTarget('#kasir-search', 'Ketik "Bawang" (tanpa barcode)', { side: 'bottom' });
    else if (!sheetOpen) pointToTarget('#tile-bawang', 'Ketuk Bawang Merah', { side: 'right', tap: t > 29.8 });
    else if (t < 37.5) pointToTarget('#btn-quarter', 'Pilih 1/4 kg = Rp10.000', { side: 'top', gap: 108, tap: t > 34.0 && t < 35.2 });
    else pointToTarget('#btn-add-quarter', 'Masukkan ke Keranjang', { side: 'top', tap: t > 40.0 });
    return;
  }

  // 41.5 - 48.0: Tambah Kangkung 1 ikat (Rp5.000) -> Keranjang total Rp108.000 -> Bayar
  if (t < 48.0) {
    stepPill.textContent = '5. Tambah Kangkung & Bayar';
    const hasKangkung = t >= 44.2;
    const total = hasKangkung ? 108000 : 103000;
    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F766E;">
      <div class="status-bar"><span>09:27</span><span>5G  97%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Kasir Toko</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body">
        <div class="prod-grid">
          <div class="prod-card in-cart">${thumbSvg('bawang')}<div class="prod-qty-pill">x0,25</div><div class="prod-info"><div class="prod-name">Bawang Merah</div><div class="prod-price tabular">Rp40.000/kg</div></div></div>
          <div id="tile-kangkung" class="prod-card ${hasKangkung ? 'in-cart' : ''}">${thumbSvg('kangkung')}${hasKangkung ? '<div class="prod-qty-pill">x1</div>' : ''}<div class="prod-info"><div class="prod-name">Kangkung Segar</div><div class="prod-price tabular">Rp5.000/ikat</div></div></div>
        </div>
        <div class="cart-bar">
          <div>
            <div style="font-size:15px;color:var(--text-sec);font-weight:600;">${hasKangkung ? '5 baris di keranjang' : '4 baris di keranjang'}</div>
            <div class="tabular" style="font-size:28px;font-weight:800;">Rp${total.toLocaleString('id-ID')}</div>
          </div>
          <div id="btn-bayar-p2" class="btn-primary" style="width:180px;">Bayar</div>
        </div>
      </div>
      ${bottomNavHtml('kasir')}
    </div></div>`;
    if (!hasKangkung) pointToTarget('#tile-kangkung', 'Ketuk Kangkung 1 ikat (Rp5.000)', { side: 'left', tap: t > 43.4 });
    else pointToTarget('#btn-bayar-p2', 'Ketuk Bayar (Total Rp108.000)', { side: 'top', tap: t > 47.0 });
    return;
  }

  // 48.0 - end: CheckoutSheet lengkap (item pecahan, Diskon, Tunai/Transfer/Kasbon, bayar Rp150.000, kembalian Rp42.000) -> Sukses
  const paidDone = t >= 69.2;
  stepPill.textContent = paidDone ? '7. Transaksi Tersimpan' : '6. Checkout Tunai (Kembalian)';
  root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F766E;">
    <div class="status-bar"><span>09:28</span><span>5G  97%</span></div>
    <div class="app-bar"><div><div class="app-bar-title">Kasir Toko</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
    <div class="phone-body">
      <div class="sheet-scrim">
        <div class="sheet-box">
          ${!paidDone ? `
            <div class="sheet-title-row"><div class="sheet-title">Checkout Kasir Toko</div></div>
            <div class="strip" style="display:flex;flex-direction:column;gap:5px;font-size:15px;">
              <div style="display:flex;justify-content:space-between;"><span>Beras 5kg + Minyak 1L + Indomie x2</span><b class="tabular">Rp93.000</b></div>
              <div id="row-bawang-checkout" style="display:flex;justify-content:space-between;"><span>Bawang Merah (0,25 kg x Rp40.000)</span><b class="tabular">Rp10.000</b></div>
              <div style="display:flex;justify-content:space-between;"><span>Kangkung Segar (1 ikat)</span><b class="tabular">Rp5.000</b></div>
              <div style="border-top:1px solid var(--border);margin-top:4px;padding-top:6px;display:flex;justify-content:space-between;"><span>Subtotal</span><b class="tabular">Rp108.000</b></div>
              <div style="display:flex;justify-content:space-between;color:var(--text-sec);"><span>Diskon</span><b class="tabular">Rp0</b></div>
              <div style="display:flex;justify-content:space-between;font-size:20px;font-weight:800;"><span>Total Bayar</span><span class="tabular" style="color:var(--primary);">Rp108.000</span></div>
            </div>
            <div id="p2-discount-box" class="input-box" style="padding:10px 14px;">
              <div class="input-label">Diskon Transaksi (Rp)</div>
              <div class="input-val placeholder tabular" style="font-size:17px;">Rp 0</div>
            </div>
            <div id="p2-methods" style="display:flex;gap:8px;">
              <div class="chip active-teal" style="flex:1;text-align:center;">Tunai</div>
              <div class="chip" style="flex:1;text-align:center;">Transfer</div>
              <div class="chip" style="flex:1;text-align:center;">Kasbon</div>
            </div>
            <div id="p2-cash-box" class="input-box focused" style="padding:10px 14px;">
              <div class="input-label">Uang Tunai Diterima (Rp)</div>
              <div class="input-val tabular">${t >= 62.5 ? 'Rp150.000' : 'Rp108.000'}</div>
            </div>
            <div id="p2-change" style="background:var(--primary-soft);border-radius:12px;padding:12px 14px;display:flex;justify-content:space-between;align-items:center;color:var(--primary);font-weight:800;">
              <span>Kembalian</span><span class="tabular" style="font-size:22px;">${t >= 62.5 ? 'Rp42.000' : 'Rp0'}</span>
            </div>
            <div id="btn-p2-submit" class="btn-primary">Selesaikan Transaksi</div>
          ` : `
            <div style="text-align:center;padding:14px 0;">
              <div style="width:74px;height:74px;border-radius:50%;background:var(--primary-soft);color:var(--primary);font-size:36px;font-weight:800;display:inline-flex;align-items:center;justify-content:center;">OK</div>
              <div style="font-size:28px;font-weight:800;margin-top:12px;">Transaksi Tersimpan</div>
            </div>
            <div class="panel" style="display:flex;flex-direction:column;gap:8px;font-size:17px;">
              <div style="display:flex;justify-content:space-between;"><span>Omzet Toko</span><b class="tabular">Rp108.000</b></div>
              <div style="display:flex;justify-content:space-between;"><span>Diterima (Tunai)</span><b class="tabular">Rp150.000</b></div>
              <div style="display:flex;justify-content:space-between;color:var(--primary);"><span>Kembalian</span><b class="tabular">Rp42.000</b></div>
              <div style="border-top:1px solid var(--border);padding-top:8px;display:flex;justify-content:space-between;"><span>Kas Tunai Sekarang</span><b class="tabular" style="color:var(--primary);">Rp608.000</b></div>
            </div>
            <div class="btn-outline">Cetak Struk Bluetooth (58mm)</div>
            <div class="btn-primary">Transaksi Baru</div>
          `}
        </div>
      </div>
    </div>
    ${bottomNavHtml('kasir')}
  </div></div>`;

  if (!paidDone) {
    if (t < 55.0) pointToTarget('#row-bawang-checkout', 'Qty pecahan 0,25 kg jelas', { side: 'top' });
    else if (t < 61.0) pointToTarget('#p2-methods', 'Semua opsi tampil lengkap', { side: 'top' });
    else if (t < 66.5) pointToTarget('#p2-change', 'Bayar Rp150rb -> Kembali Rp42rb', { side: 'top' });
    else pointToTarget('#btn-p2-submit', 'Simpan Transaksi', { side: 'top', tap: t > 68.4 });
  } else {
    hidePointer();
  }
}
"""


PART3_JS = """
function renderScene(t) {
  const root = document.getElementById('stage-content');
  const stepPill = document.getElementById('ep-step-pill');

  // 2.2 - 12.0: Transisi tab Kasir Toko -> Jasa Saldo (accent biru)
  if (t < 12.0) {
    const switched = t >= 9.5;
    stepPill.textContent = '1. Transisi ke Tab Jasa Saldo';
    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:${switched ? '#0369A1' : '#0F766E'};">
      <div class="status-bar"><span>09:32</span><span>5G  96%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">${switched ? 'Jasa Saldo' : 'Kasir Toko'}</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body" style="padding:16px;gap:14px;">
        <div class="strip">
          <div style="font-size:18px;font-weight:800;">${switched ? 'Menu Jasa Saldo Aktif' : 'Posisi Awal Setelah Part 2'}</div>
          <div style="font-size:15px;color:var(--text-sec);margin-top:4px;" class="tabular">Kas Tunai: Rp608.000 | DANA: Rp1.500.000 | BRI: Rp2.000.000</div>
        </div>
      </div>
      ${bottomNavHtml(switched ? 'jasa' : 'kasir')}
    </div></div>`;
    pointToTarget('#nav-jasa', 'Ketuk tab Jasa Saldo (Biru)', { side: 'top', tap: t > 8.6 && t < 9.6 });
    return;
  }

  // 12.0 - 50.5: Top-Up DANA Rp50.000 + Admin Rp2.000 (Tunai)
  if (t < 50.5) {
    const saved = t >= 48.0;
    const pVal = typedSlice('50000', t, 24.5, 27.5);
    const aVal = typedSlice('2000', t, 28.0, 29.8);
    stepPill.textContent = saved ? '2. Top-Up DANA Tersimpan' : '2. Top-Up DANA Rp50.000 + Rp2.000';

    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0369A1;">
      <div class="status-bar"><span>09:33</span><span>5G  96%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Jasa Saldo</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body" style="padding:14px 16px;gap:12px;">
        <div style="display:flex;gap:8px;background:var(--surface-muted);padding:6px;border-radius:14px;border:1.5px solid var(--border);">
          <div class="chip active-sky" style="flex:1;text-align:center;">Top-Up / Transfer</div>
          <div class="chip" style="flex:1;text-align:center;background:transparent;border:none;">Tarik Tunai</div>
        </div>
        <div id="src-dana-card" class="panel" style="border-color:var(--jasa);background:var(--jasa-soft);display:flex;justify-content:space-between;align-items:center;">
          <span style="font-size:18px;font-weight:800;">DANA</span>
          <span class="tabular" style="font-size:19px;font-weight:800;color:var(--jasa);">${saved ? 'Rp1.450.000' : 'Rp1.500.000'}</span>
        </div>
        <div style="display:flex;gap:10px;">
          <div id="jasa-pokok" class="input-box" style="flex:1;"><div class="input-label">Nominal Pokok (Rp)</div><div class="input-val tabular">${pVal ? 'Rp' + Number(pVal).toLocaleString('id-ID') : '0'}</div></div>
          <div id="jasa-admin" class="input-box" style="width:220px;"><div class="input-label">Biaya Admin (Rp)</div><div class="input-val tabular">${aVal ? 'Rp' + Number(aVal).toLocaleString('id-ID') : '0'}</div></div>
        </div>
        <div id="jasa-pay-row" style="display:flex;gap:8px;">
          <div class="chip active-teal" style="flex:1;text-align:center;">Tunai</div>
          <div class="chip" style="flex:1;text-align:center;">Kasbon</div>
        </div>
        <div id="jasa-preview-topup" class="strip" style="display:flex;flex-direction:column;gap:8px;">
          <div style="font-size:16px;font-weight:800;">Preview Dampak Transaksi</div>
          <div style="display:flex;justify-content:space-between;font-size:16px;"><span>Kas Tunai (akhir Rp660.000)</span><b class="tabular" style="color:var(--primary);">+Rp52.000</b></div>
          <div style="display:flex;justify-content:space-between;font-size:16px;"><span>Saldo DANA (akhir Rp1.450.000)</span><b class="tabular" style="color:var(--danger);">-Rp50.000</b></div>
          <div style="display:flex;justify-content:space-between;font-size:16px;"><span>Laba Jasa Saldo</span><b class="tabular" style="color:var(--primary);">+Rp2.000</b></div>
        </div>
        <div id="btn-jasa-save-1" class="btn-primary btn-sky">${saved ? 'Tersimpan! Laba Jasa +Rp2.000' : 'Simpan Transaksi Jasa Saldo'}</div>
      </div>
      ${bottomNavHtml('jasa')}
    </div></div>`;

    if (t < 24.0) pointToTarget('#src-dana-card', 'Pilih Sumber Saldo DANA', { side: 'bottom', tap: t > 22.0 });
    else if (t < 31.0) pointToTarget('#jasa-pokok', 'Pokok Rp50.000 + Admin Rp2.000', { side: 'bottom' });
    else if (t < 36.0) pointToTarget('#jasa-pay-row', 'Tunai dipilih (Kasbon juga siap)', { side: 'top', gap: 44 });
    else if (t < 46.5) pointToTarget('#jasa-preview-topup', 'Kas +Rp52rb, DANA -Rp50rb', { side: 'top' });
    else if (!saved) pointToTarget('#btn-jasa-save-1', 'Simpan Top-Up DANA', { side: 'top', tap: t > 47.4 });
    else hidePointer();
    return;
  }

  // 50.5 - end: Tarik Tunai DANA Rp100.000 + Admin Rp3.000 -> Kas Tunai Rp563.000, DANA Rp1.550.000, Laba Rp5.000
  const saved2 = t >= 70.0;
  stepPill.textContent = saved2 ? '4. Semua Saldo Cocok!' : '3. Tarik Tunai Rp100.000 + Rp3.000';
  root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0369A1;">
    <div class="status-bar"><span>09:34</span><span>5G  96%</span></div>
    <div class="app-bar"><div><div class="app-bar-title">Jasa Saldo</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
    <div class="phone-body" style="padding:14px 16px;gap:12px;">
      <div style="display:flex;gap:8px;background:var(--surface-muted);padding:6px;border-radius:14px;border:1.5px solid var(--border);">
        <div class="chip" style="flex:1;text-align:center;background:transparent;border:none;">Top-Up / Transfer</div>
        <div id="tab-tarik-tunai" class="chip active-sky" style="flex:1;text-align:center;">Tarik Tunai</div>
      </div>
      <div class="panel" style="border-color:var(--jasa);background:var(--jasa-soft);display:flex;justify-content:space-between;align-items:center;">
        <span style="font-size:18px;font-weight:800;">DANA</span>
        <span class="tabular" style="font-size:19px;font-weight:800;color:var(--jasa);">${saved2 ? 'Rp1.550.000' : 'Rp1.450.000'}</span>
      </div>
      <div style="display:flex;gap:10px;">
        <div class="input-box" style="flex:1;"><div class="input-label">Nominal Tarik Tunai</div><div class="input-val tabular">Rp100.000</div></div>
        <div class="input-box" style="width:220px;"><div class="input-label">Biaya Admin</div><div class="input-val tabular">Rp3.000</div></div>
      </div>
      <div id="jasa-preview-tarik" class="strip" style="display:flex;flex-direction:column;gap:8px;">
        <div style="font-size:16px;font-weight:800;">Preview Dampak (Aliran Terbalik)</div>
        <div style="display:flex;justify-content:space-between;font-size:16px;"><span>Saldo DANA (akhir Rp1.550.000)</span><b class="tabular" style="color:var(--jasa);">+Rp100.000</b></div>
        <div style="display:flex;justify-content:space-between;font-size:16px;"><span>Kas Tunai (akhir Rp563.000)</span><b class="tabular" style="color:var(--danger);">-Rp97.000</b></div>
        <div style="display:flex;justify-content:space-between;font-size:16px;"><span>Total Laba Jasa Hari Ini</span><b class="tabular" style="color:var(--primary);">Rp5.000</b></div>
      </div>
      <div id="btn-jasa-save-2" class="btn-primary btn-sky">${saved2 ? 'Tersimpan! Kas Rp563.000 | DANA Rp1.550.000' : 'Simpan Tarik Tunai'}</div>
    </div>
    ${bottomNavHtml('jasa')}
  </div></div>`;

  if (t < 55.5) pointToTarget('#tab-tarik-tunai', 'Ganti ke Tarik Tunai', { side: 'bottom', tap: t < 53.0 });
  else if (t < 68.5) pointToTarget('#jasa-preview-tarik', 'DANA +Rp100rb, Kas -Rp97rb', { side: 'top' });
  else if (!saved2) pointToTarget('#btn-jasa-save-2', 'Simpan Tarik Tunai', { side: 'top', tap: true });
  else hidePointer();
}
"""


PART4_JS = """
function renderScene(t) {
  const root = document.getElementById('stage-content');
  const stepPill = document.getElementById('ep-step-pill');

  // 2.2 - 28.0: Kasir Toko Bu Sari (Rp46.000 - Diskon Rp1.000 = Rp45.000) -> Kasbon
  if (t < 28.0) {
    stepPill.textContent = '1. Kasbon Kasir Toko + Diskon';
    const discVal = typedSlice('1000', t, 16.0, 18.8);
    const typingDisc = t >= 15.5 && t < 19.2;
    const discNum = Number(discVal || 0);
    const finalTotal = 46000 - discNum;
    const pickedKasbon = t >= 21.0;

    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F766E;">
      <div class="status-bar"><span>10:05</span><span>5G  95%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Kasir Toko</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body">
        <div class="sheet-scrim">
          <div class="sheet-box">
            <div class="sheet-title-row"><div class="sheet-title">Checkout Kasir Toko</div></div>
            <div class="strip" style="display:flex;flex-direction:column;gap:4px;font-size:15px;">
              <div style="display:flex;justify-content:space-between;"><span>Ikan Lele Segar (1 kg)</span><b class="tabular">Rp28.000</b></div>
              <div style="display:flex;justify-content:space-between;"><span>Minyak Goreng 1L (1 liter)</span><b class="tabular">Rp18.000</b></div>
              <div style="border-top:1px solid var(--border);margin-top:4px;padding-top:5px;display:flex;justify-content:space-between;"><span>Subtotal</span><b class="tabular">Rp46.000</b></div>
              <div style="display:flex;justify-content:space-between;color:var(--danger);"><span>Diskon</span><b class="tabular">${discNum > 0 ? '-Rp' + discNum.toLocaleString('id-ID') : 'Rp0'}</b></div>
              <div id="p4-final-total" style="display:flex;justify-content:space-between;font-size:20px;font-weight:800;"><span>Total Bayar</span><span class="tabular" style="color:var(--primary);">Rp${finalTotal.toLocaleString('id-ID')}</span></div>
            </div>
            <div id="p4-disc-input" class="input-box ${typingDisc ? 'focused' : ''}">
              <div class="input-label">Diskon Transaksi (Rp)</div>
              <div class="input-val tabular">${discVal ? 'Rp ' + Number(discVal).toLocaleString('id-ID') : 'Rp 0'}${typingDisc ? '<span class="cursor-blink"></span>' : ''}</div>
            </div>
            <div style="display:flex;gap:8px;">
              <div class="chip ${!pickedKasbon ? 'active-teal' : ''}" style="flex:1;text-align:center;">Tunai</div>
              <div class="chip" style="flex:1;text-align:center;">Transfer</div>
              <div id="p4-chip-kasbon" class="chip ${pickedKasbon ? 'active-amber' : ''}" style="flex:1;text-align:center;">Kasbon</div>
            </div>
            ${pickedKasbon ? `<div class="panel" style="border-color:var(--kasbon);background:var(--kasbon-soft);display:flex;justify-content:space-between;"><b>Bu Sari</b><span>0812-xxxx</span></div>` : ''}
            <div id="p4-btn-kasbon-store" class="btn-primary ${pickedKasbon ? 'btn-amber' : ''}">${pickedKasbon ? 'Catat sebagai Kasbon (Rp45.000)' : 'Selesaikan Transaksi'}</div>
          </div>
          ${typingDisc ? buildNumpad(discVal.slice(-1)) : ''}
        </div>
      </div>
      ${bottomNavHtml('kasir')}
    </div></div>`;

    if (typingDisc) pointToTarget('#p4-disc-input', 'Ketik Diskon Rp1.000', { side: 'top' });
    else if (t >= 19.2 && t < 21.2) pointToTarget('#p4-final-total', 'Total turun jadi Rp45.000', { side: 'top' });
    else if (t >= 21.2 && t < 25.0) pointToTarget('#p4-chip-kasbon', 'Pilih Kasbon -> Bu Sari', { side: 'top', tap: t < 22.5 });
    else if (t >= 25.0) pointToTarget('#p4-btn-kasbon-store', 'Catat Kasbon Rp45.000', { side: 'top', tap: t > 26.2 });
    else hidePointer();
    return;
  }

  // 28.0 - 43.0: Jasa Saldo Top-Up DANA Bu Sari Rp50.000 + Admin Rp2.000 = Rp52.000 (Kasbon)
  if (t < 43.0) {
    stepPill.textContent = '2. Kasbon Jasa Saldo (DANA)';
    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0369A1;">
      <div class="status-bar"><span>10:06</span><span>5G  95%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Jasa Saldo</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body" style="padding:14px 16px;gap:12px;">
        <div class="panel" style="border-color:var(--jasa);background:var(--jasa-soft);display:flex;justify-content:space-between;"><b>Top-Up DANA</b><b class="tabular" style="color:var(--jasa);">Rp50.000 + Admin Rp2.000</b></div>
        <div style="display:flex;gap:8px;">
          <div class="chip" style="flex:1;text-align:center;">Tunai</div>
          <div id="p4-jasa-kasbon" class="chip active-amber" style="flex:1;text-align:center;">Kasbon</div>
        </div>
        <div class="panel" style="border-color:var(--kasbon);background:var(--kasbon-soft);display:flex;justify-content:space-between;"><b>Pelanggan: Bu Sari</b><span>Tagihan +Rp52.000</span></div>
        <div class="strip" style="display:flex;flex-direction:column;gap:6px;font-size:16px;">
          <div style="display:flex;justify-content:space-between;"><span>Saldo DANA akhir</span><b class="tabular" style="color:var(--jasa);">Rp1.500.000</b></div>
          <div style="display:flex;justify-content:space-between;"><span>Total Kasbon Bu Sari</span><b class="tabular" style="color:var(--kasbon);">Rp97.000</b></div>
          <div style="display:flex;justify-content:space-between;"><span>Total Laba Jasa</span><b class="tabular" style="color:var(--primary);">Rp7.000</b></div>
        </div>
        <div id="p4-btn-save-jasa" class="btn-primary btn-amber">Catat Jasa Saldo sebagai Kasbon</div>
      </div>
      ${bottomNavHtml('jasa')}
    </div></div>`;
    if (t < 36.0) pointToTarget('#p4-jasa-kasbon', 'Top-Up DANA Rp52.000 Kasbon', { side: 'bottom' });
    else pointToTarget('#p4-btn-save-jasa', 'Simpan Kasbon Jasa Saldo', { side: 'bottom', gap: 52, tap: t > 38.5 });
    return;
  }

  // 43.0 - 65.0: Tab Kasbon -> Bu Sari -> Callback Detail Transaksi (Kasir Toko & Jasa Saldo)
  if (t < 65.0) {
    const inBuSari = t >= 47.0;
    const detailStore = t >= 53.0 && t < 59.5;
    const detailJasa = t >= 59.5;
    stepPill.textContent = detailStore ? '4. Callback Detail Kasir Toko' : (detailJasa ? '5. Callback Detail Jasa Saldo' : '3. Tab Kasbon -> Bu Sari');

    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#92400E;">
      <div class="status-bar"><span>10:08</span><span>5G  95%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Kasbon</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body">
        <div style="padding:16px;background:var(--kasbon-soft);border-bottom:2px solid var(--kasbon);">
          <div style="font-size:15px;font-weight:700;color:var(--kasbon);">Total Kasbon Aktif</div>
          <div class="tabular" style="font-size:32px;font-weight:800;color:var(--kasbon);">Rp97.000</div>
        </div>
        <div style="padding:16px;">
          <div id="row-bu-sari" class="panel" style="display:flex;justify-content:space-between;align-items:center;">
            <div><div style="font-size:19px;font-weight:800;">Bu Sari</div><div style="font-size:14px;color:var(--text-sec);">2 catatan aktif</div></div>
            <div class="tabular" style="font-size:20px;font-weight:800;color:var(--kasbon);">Rp97.000</div>
          </div>
        </div>
        ${inBuSari ? `<div class="sheet-scrim">
          <div class="sheet-box">
            ${(!detailStore && !detailJasa) ? `
              <div class="sheet-title-row"><div class="sheet-title">Bu Sari (Sisa Rp97.000)</div></div>
              <div class="panel" style="display:flex;flex-direction:column;gap:8px;">
                <div style="display:flex;justify-content:space-between;align-items:center;"><span class="badge badge-teal">Kasir Toko</span><b class="tabular" style="color:var(--kasbon);">Rp45.000</b></div>
                <div style="font-size:15px;color:var(--text-sec);">Belanja Kasir Toko (Diskon Rp1.000)</div>
                <div id="btn-cb-store" class="btn-outline" style="padding:10px;font-size:16px;">Lihat Detail Transaksi</div>
              </div>
              <div class="panel" style="display:flex;flex-direction:column;gap:8px;">
                <div style="display:flex;justify-content:space-between;align-items:center;"><span class="badge badge-sky">Jasa Saldo</span><b class="tabular" style="color:var(--kasbon);">Rp52.000</b></div>
                <div style="font-size:15px;color:var(--text-sec);">Top-Up DANA Rp50.000 + Admin Rp2.000</div>
                <div id="btn-cb-jasa" class="btn-outline" style="padding:10px;font-size:16px;">Lihat Detail Transaksi</div>
              </div>
            ` : (detailStore ? `
              <div class="sheet-title-row"><div class="sheet-title">Detail Kasbon Kasir Toko</div></div>
              <div id="cb-store-card" class="strip" style="display:flex;flex-direction:column;gap:6px;font-size:16px;">
                <div style="display:flex;justify-content:space-between;"><span>Ikan Lele Segar (1 kg)</span><b class="tabular">Rp28.000</b></div>
                <div style="display:flex;justify-content:space-between;"><span>Minyak Goreng 1L (1 liter)</span><b class="tabular">Rp18.000</b></div>
                <div style="border-top:1px solid var(--border);padding-top:6px;display:flex;justify-content:space-between;"><span>Subtotal</span><b class="tabular">Rp46.000</b></div>
                <div style="display:flex;justify-content:space-between;color:var(--danger);"><span>Diskon</span><b class="tabular">-Rp1.000</b></div>
                <div style="display:flex;justify-content:space-between;font-weight:800;"><span>Total Tagihan</span><b class="tabular">Rp45.000</b></div>
              </div>
              <div class="btn-outline">Cetak Struk Bluetooth (58mm)</div>
            ` : `
              <div class="sheet-title-row"><div class="sheet-title">Detail Kasbon Jasa Saldo</div></div>
              <div id="cb-jasa-card" class="strip" style="display:flex;flex-direction:column;gap:6px;font-size:16px;">
                <div style="display:flex;justify-content:space-between;"><span>Jenis Layanan</span><b>Top-Up / Transfer</b></div>
                <div style="display:flex;justify-content:space-between;"><span>Sumber Saldo</span><b style="color:var(--jasa);">DANA</b></div>
                <div style="display:flex;justify-content:space-between;"><span>Nominal Pokok</span><b class="tabular">Rp50.000</b></div>
                <div style="display:flex;justify-content:space-between;"><span>Biaya Admin</span><b class="tabular">Rp2.000</b></div>
                <div style="border-top:1px solid var(--border);padding-top:6px;display:flex;justify-content:space-between;font-weight:800;"><span>Total Tagihan</span><b class="tabular" style="color:var(--kasbon);">Rp52.000</b></div>
              </div>
            `)}
          </div>
        </div>` : ''}
      </div>
      ${bottomNavHtml('kasbon')}
    </div></div>`;

    if (!inBuSari) pointToTarget('#row-bu-sari', 'Ketuk nama Bu Sari', { side: 'bottom', tap: t > 46.2 });
    else if (!detailStore && !detailJasa) pointToTarget('#btn-cb-store', 'Buka Callback Detail Transaksi', { side: 'top', tap: t > 52.0 });
    else if (detailStore) pointToTarget('#cb-store-card', 'Rincian item + diskon tercatat', { side: 'top' });
    else pointToTarget('#cb-jasa-card', 'Rincian DANA + admin tercatat', { side: 'top' });
    return;
  }

  // 65.0 - end: Bayar Cicil Rp47.000 masuk Kas Tunai -> Sisa Rp50.000, Kas Tunai Rp610.000
  const paidCicil = t >= 70.5;
  stepPill.textContent = '6. Bayar Cicil Rp47.000';
  root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#92400E;">
    <div class="status-bar"><span>10:10</span><span>5G  95%</span></div>
    <div class="app-bar"><div><div class="app-bar-title">Kasbon</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
    <div class="phone-body">
      <div class="sheet-scrim">
        <div class="sheet-box">
          <div class="sheet-title-row"><div class="sheet-title">${paidCicil ? 'Cicilan Tersimpan!' : 'Bayar Cicil Kasbon'}</div></div>
          <div class="input-box"><div class="input-label">Nominal Bayar (Rp)</div><div class="input-val tabular">Rp47.000</div></div>
          <div style="display:flex;gap:8px;">
            <div class="chip active-teal" style="flex:1;text-align:center;">Masuk Kas Tunai</div>
            <div class="chip" style="flex:1;text-align:center;">Sumber Saldo</div>
          </div>
          <div id="p4-cicil-result" class="strip" style="display:flex;flex-direction:column;gap:6px;font-size:17px;">
            <div style="display:flex;justify-content:space-between;"><span>Sisa Tagihan Bu Sari</span><b class="tabular" style="color:var(--kasbon);">${paidCicil ? 'Rp50.000' : 'Rp97.000 -> Rp50.000'}</b></div>
            <div style="display:flex;justify-content:space-between;"><span>Kas Tunai Sekarang</span><b class="tabular" style="color:var(--primary);">Rp610.000</b></div>
          </div>
          <div id="p4-btn-cicil" class="btn-primary">${paidCicil ? 'Sisa Kasbon Rp50.000 | Kas Rp610.000' : 'Simpan Pembayaran Rp47.000'}</div>
        </div>
      </div>
    </div>
    ${bottomNavHtml('kasbon')}
  </div></div>`;
  if (!paidCicil) pointToTarget('#p4-btn-cicil', 'Simpan cicilan Rp47.000', { side: 'top', tap: t > 69.5 });
  else pointToTarget('#p4-cicil-result', 'Sisa Rp50rb | Kas Rp610rb', { side: 'top' });
}
"""


PART5_JS = """
function renderScene(t) {
  const root = document.getElementById('stage-content');
  const stepPill = document.getElementById('ep-step-pill');

  // 2.2 - 33.0: Split-Screen 2 HP Offline -> Online Sync
  if (t < 33.0) {
    const isOnline = t >= 24.5;
    const synced = t >= 28.0;
    const hp1Done = t >= 12.8;
    const hp2Done = t >= 18.2;
    stepPill.textContent = isOnline ? '2. Sinkron Otomatis Multi-HP' : '1. Offline-First 2 HP Kasir';

    root.innerHTML = `<div class="dual-phone-wrap">
      <div class="mini-phone"><div class="mini-screen" style="--accent-active:#0F766E;">
        <div class="status-bar" style="font-size:14px;"><span>HP 1 (Kasir)</span><span>${isOnline ? '4G' : 'No Net'}</span></div>
        <div class="app-bar" style="padding:10px 14px;">
          <div><div style="font-size:20px;font-weight:800;">Kasir Toko</div><div style="font-size:13px;color:var(--text-sec);">Toko Syifa</div></div>
          <div class="conn-pill ${isOnline ? '' : 'offline'}" style="font-size:13px;padding:5px 10px;"><span class="conn-dot"></span>${isOnline ? 'Online' : 'Offline'}</div>
        </div>
        <div style="padding:14px;display:flex;flex-direction:column;gap:12px;flex:1;">
          <div id="hp1-card" class="panel">
            <div style="font-size:16px;font-weight:800;">Penjualan Sembako</div>
            <div class="tabular" style="font-size:26px;font-weight:800;color:var(--primary);margin-top:4px;">Rp50.000</div>
            <div style="margin-top:8px;"><span class="badge ${synced ? 'badge-teal' : 'badge-amber'}">${synced ? 'Tersinkron UUID' : (hp1Done ? 'Tersimpan Lokal' : 'Menyiapkan...')}</span></div>
          </div>
          <div class="strip" style="font-size:14px;">
            <div>Kas Tunai: <b class="tabular">+Rp50.000</b></div>
            <div style="margin-top:4px;">Omzet Toko: <b class="tabular">+Rp50.000</b></div>
          </div>
        </div>
      </div></div>

      <div class="mini-phone"><div class="mini-screen" style="--accent-active:#0369A1;">
        <div class="status-bar" style="font-size:14px;"><span>HP 2 (Pemilik)</span><span>${isOnline ? '4G' : 'No Net'}</span></div>
        <div class="app-bar" style="padding:10px 14px;">
          <div><div style="font-size:20px;font-weight:800;">Jasa Saldo</div><div style="font-size:13px;color:var(--text-sec);">Toko Syifa</div></div>
          <div class="conn-pill ${isOnline ? '' : 'offline'}" style="font-size:13px;padding:5px 10px;"><span class="conn-dot"></span>${isOnline ? 'Online' : 'Offline'}</div>
        </div>
        <div style="padding:14px;display:flex;flex-direction:column;gap:12px;flex:1;">
          <div id="hp2-card" class="panel">
            <div style="font-size:16px;font-weight:800;">Top-Up BRI (Tunai)</div>
            <div class="tabular" style="font-size:24px;font-weight:800;color:var(--jasa);margin-top:4px;">Rp100.000 + Rp5.000</div>
            <div style="margin-top:8px;"><span class="badge ${synced ? 'badge-teal' : 'badge-amber'}">${synced ? 'Tersinkron UUID' : (hp2Done ? 'Tersimpan Lokal' : 'Menyiapkan...')}</span></div>
          </div>
          <div class="strip" style="font-size:14px;">
            <div>Kas Tunai: <b class="tabular">+Rp105.000</b></div>
            <div style="margin-top:4px;">BRI: <b class="tabular">Rp1.900.000</b> | Laba: <b class="tabular">+Rp5.000</b></div>
          </div>
        </div>
      </div></div>
    </div>`;

    if (hp1Done && !hp2Done) pointToTarget('#hp1-card', 'HP 1 simpan offline Rp50.000', { side: 'bottom' });
    else if (hp2Done && !isOnline) pointToTarget('#hp2-card', 'HP 2 simpan offline BRI', { side: 'bottom' });
    else if (synced) pointToTarget('#hp1-card', 'Sinkron saling melengkapi!', { side: 'bottom' });
    else hidePointer();
    return;
  }

  // 33.0 - 61.0: Laporan Harian Pemilik (100% rekonsiliasi Part 1-5)
  if (t < 61.0) {
    stepPill.textContent = '3. Laporan Harian 100% Cocok';
    root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F172A;">
      <div class="status-bar"><span>17:00</span><span>5G  92%</span></div>
      <div class="app-bar"><div><div class="app-bar-title">Laporan/Kelola</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
      <div class="phone-body" style="padding:14px 16px;gap:12px;">
        <div class="chip-row"><div class="chip active-teal">Laporan Harian</div><div class="chip">Kelola Produk</div><div class="chip">Sumber Saldo</div></div>
        <div id="kpi-omzet" class="panel" style="display:flex;justify-content:space-between;align-items:center;border-left:5px solid var(--primary);">
          <div><div style="font-size:15px;color:var(--text-sec);font-weight:700;">Omzet Kasir Toko</div><div style="font-size:13px;color:var(--text-sec);">108rb + 45rb + 50rb</div></div>
          <div class="tabular" style="font-size:28px;font-weight:800;color:var(--primary);">Rp203.000</div>
        </div>
        <div id="kpi-laba" class="panel" style="display:flex;justify-content:space-between;align-items:center;border-left:5px solid var(--jasa);">
          <div><div style="font-size:15px;color:var(--text-sec);font-weight:700;">Laba Jasa Saldo</div><div style="font-size:13px;color:var(--text-sec);">2rb + 3rb + 2rb + 5rb</div></div>
          <div class="tabular" style="font-size:26px;font-weight:800;color:var(--jasa);">Rp12.000</div>
        </div>
        <div style="display:flex;gap:10px;">
          <div id="kpi-kas" class="strip" style="flex:1;"><div style="font-size:14px;color:var(--text-sec);font-weight:700;">Kas Tunai</div><div class="tabular" style="font-size:23px;font-weight:800;color:var(--primary);margin-top:4px;">Rp765.000</div></div>
          <div id="kpi-kasbon" class="strip" style="flex:1;"><div style="font-size:14px;color:var(--text-sec);font-weight:700;">Kasbon Aktif</div><div class="tabular" style="font-size:23px;font-weight:800;color:var(--kasbon);margin-top:4px;">Rp50.000</div></div>
        </div>
        <div id="kpi-digital" class="panel" style="display:flex;flex-direction:column;gap:6px;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:16px;font-weight:800;">Total Saldo Digital</span>
            <span class="tabular" style="font-size:22px;font-weight:800;color:var(--jasa);">Rp3.400.000</span>
          </div>
          <div style="display:flex;justify-content:space-between;font-size:15px;color:var(--text-sec);"><span>DANA</span><b class="tabular">Rp1.500.000</b></div>
          <div style="display:flex;justify-content:space-between;font-size:15px;color:var(--text-sec);"><span>BRI / Transfer</span><b class="tabular">Rp1.900.000</b></div>
        </div>
        <div id="btn-open-struk58" class="btn-outline" style="border-color:var(--primary);color:var(--primary);">Cetak Struk Bluetooth (58mm)</div>
      </div>
      ${bottomNavHtml('laporan')}
    </div></div>`;

    if (t < 46.0) pointToTarget('#kpi-omzet', 'Omzet Rp203.000 (100% cocok)', { side: 'bottom' });
    else if (t < 52.0) pointToTarget('#kpi-kas', 'Kas Rp765rb | Kasbon Rp50rb', { side: 'top' });
    else if (t < 58.0) pointToTarget('#kpi-digital', 'DANA 1,5jt + BRI 1,9jt = 3,4jt', { side: 'bottom', gap: 96 });
    else pointToTarget('#btn-open-struk58', 'Buka Pratinjau Struk 58mm', { side: 'top', tap: t > 60.0 });
    return;
  }

  // 61.0 - end: Pratinjau & Simulasi Cetak Struk Thermal 58mm (TOKO SYIFA)
  const printed = t >= 73.0;
  stepPill.textContent = printed ? '5. Struk 58mm Tercetak!' : '4. Pratinjau & Simulasi Cetak 58mm';
  root.innerHTML = `<div class="phone-wrap"><div class="phone-screen" style="--accent-active:#0F766E;">
    <div class="status-bar"><span>17:01</span><span>5G  92%</span></div>
    <div class="app-bar"><div><div class="app-bar-title">Pratinjau Struk 58mm</div><div class="app-bar-sub">Toko Syifa</div></div><div class="conn-pill"><span class="conn-dot"></span>Online</div></div>
    <div class="phone-body" style="padding:14px 16px;gap:12px;">
      <div id="struk-58-paper" class="receipt-paper">
        <div style="text-align:center;font-size:19px;font-weight:800;">TOKO SYIFA</div>
        <div style="text-align:center;font-size:13px;color:#475569;">Sembako, Sayur &amp; Jasa Saldo</div>
        <div class="receipt-dash">------------------------------</div>
        <div class="receipt-row"><span>Waktu</span><span>26 Des 2026, 09:28</span></div>
        <div class="receipt-row"><span>No. Ref</span><span>#SYF-2026</span></div>
        <div class="receipt-dash">------------------------------</div>
        <div style="font-weight:700;">Beras Ramos 5kg</div>
        <div class="receipt-row"><span>1 pcs x Rp68.000</span><span>Rp68.000</span></div>
        <div style="font-weight:700;margin-top:3px;">Bawang Merah</div>
        <div class="receipt-row"><span>0,25 kg x Rp40.000</span><span>Rp10.000</span></div>
        <div style="font-weight:700;margin-top:3px;">Minyak + Indomie x2 + Kangkung</div>
        <div class="receipt-row"><span>3 item lainnya</span><span>Rp30.000</span></div>
        <div class="receipt-dash">------------------------------</div>
        <div class="receipt-row"><span>Subtotal</span><span>Rp108.000</span></div>
        <div class="receipt-row"><span>Diskon</span><span>Rp0</span></div>
        <div class="receipt-row" style="font-size:17px;font-weight:800;"><span>TOTAL</span><span>Rp108.000</span></div>
        <div class="receipt-row"><span>Tunai / Kembali</span><span>Rp150rb / Rp42rb</span></div>
        <div class="receipt-dash">------------------------------</div>
        <div style="text-align:center;font-size:13px;color:#475569;">Terima kasih sudah berbelanja</div>
      </div>
      <div id="print-sim-status" class="strip" style="background:${printed ? 'var(--primary-soft)' : 'var(--surface-muted)'};border-color:${printed ? 'var(--primary)' : 'var(--border)'};color:${printed ? 'var(--primary)' : 'var(--text)'};font-size:15px;font-weight:700;">
        ${printed ? 'Simulasi cetak struk 58mm selesai (Mode Simulasi).' : 'Siap dicetak ke printer thermal 58mm (Mode Simulasi).'}
      </div>
      <div id="btn-sim-print" class="btn-primary">${printed ? 'Cetak Ulang Struk 58mm' : 'Simulasi Cetak Bluetooth (58mm)'}</div>
    </div>
    ${bottomNavHtml('laporan')}
  </div></div>`;

  if (t < 70.0) pointToTarget('#struk-58-paper', 'Contoh output kertas struk 58mm', { side: 'top' });
  else if (!printed) pointToTarget('#btn-sim-print', 'Ketuk Simulasi Cetak Bluetooth', { side: 'top', tap: t > 71.8 });
  else pointToTarget('#print-sim-status', 'Struk 58mm siap cetak rapi!', { side: 'bottom', gap: 96 });
}
"""


def main():
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    specs = [
        ("part1", "POS-Syifa V2 Part 1/5", "PART 1 / 5", "Kelola Katalog &amp; Stok FEFO", "Foto Produk, Scan Barcode CRUD &amp; Batch Kadaluarsa", PART1_JS),
        ("part2", "POS-Syifa V2 Part 2/5", "PART 2 / 5", "Kasir Toko &amp; Qty Pecahan", "Scan Multi-Produk, Bawang 1/4 kg &amp; Checkout Tunai", PART2_JS),
        ("part3", "POS-Syifa V2 Part 3/5", "PART 3 / 5", "Jasa Saldo Multi-Sumber", "Top-Up &amp; Tarik Tunai DANA Terpisah dari Omzet", PART3_JS),
        ("part4", "POS-Syifa V2 Part 4/5", "PART 4 / 5", "Kasbon, Diskon &amp; Callback", "Diskon Transaksi, Detail Asal &amp; Bayar Cicil Bu Sari", PART4_JS),
        ("part5", "POS-Syifa V2 Part 5/5", "PART 5 / 5", "Offline, Laporan &amp; Struk 58mm", "Multi-HP Sinkron, Rekonsiliasi 100% &amp; Cetak Struk", PART5_JS),
    ]
    for key, title, ep_label, b_title, b_sub, js_code in specs:
        t_data = timings[key]
        out_path = COMP_DIR / f"{t_data['slug']}.html"
        html = build_html(title, ep_label, b_title, b_sub, t_data, js_code)
        assert "\u2014" not in html, f"Em-dash found in {out_path}"
        out_path.write_text(html, encoding="utf-8")
        print(f"Wrote {out_path.name} ({len(html)} bytes, dur={t_data['duration']}s)")


if __name__ == "__main__":
    main()
