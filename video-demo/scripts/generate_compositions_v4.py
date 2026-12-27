#!/usr/bin/env python3
"""
Generate 5 Hyperframes 9:16 vertical HTML compositions (1080x1920) for POS-Syifa V4:
- Soft-tactile Gen-Z aesthetic inspired by image_3b6d9d.jpg while preserving POS-Syifa's
  4 semantic accents (#0F766E Teal, #0369A1 Sky, #92400E Amber, #0F172A Slate).
- Crisp inline SVG icons on all bottom nav tabs, app bar badge, sub-tabs, chips, and buttons.
- 100% shared component builders across Parts 2, 3, and 4 for guaranteed UI consistency.
- Part 2: center SCAN tab tap -> live camera scanner -> smooth slide-up cart tween ->
  collapsible cart drawer with circular -/+ steppers -> Checkout Order Summary + always-visible
  Diskon Transaksi (Rp) input -> Riwayat with 6-attribute filter bar.
- Part 3: Dropdown Pilih Sumber Saldo + Kelola Sumber live-backdrop modal flow +
  Transaksi Jasa Saldo Hari Ini attribute filter bar.
- Part 4: Identical Kasir Toko & Jasa Saldo UI + paginated Daftar Piutang Pelanggan (3/hal) +
  filtered Aktivitas Kasbon & Cicilan Hari Ini + Detail Bu Sari WA & Cicilan.
- 100% DP silence-pause audio-visual sync via assets/timings_v4.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import generate_compositions_v3 as v3

ROOT = Path("/working_dir/c_c0433bea886374e9/POS-Syifa/video-demo")
COMP_DIR = ROOT / "compositions"
TIMINGS_PATH = ROOT / "assets" / "timings_v4.json"
COMP_DIR.mkdir(parents=True, exist_ok=True)


V4_SOFT_TACTILE_CSS = """
/* === V4 Soft-Tactile Gen-Z Upgrade (ADR-0005) === */
:root {
  --canvas: #F7F8FA;
  --surface: #FFFFFF;
  --surface-muted: #F1F5F9;
  --border: #E2E8F0;
  --shadow-card: 0 4px 18px rgba(15, 23, 42, 0.055);
  --shadow-float: 0 -6px 26px rgba(15, 23, 42, 0.12);
  --shadow-subtle: 0 2px 10px rgba(15, 23, 42, 0.04);
}

.phone-screen {
  background: var(--canvas);
}

.app-bar {
  padding: 12px 20px 14px;
  border-bottom: 3px solid var(--accent-active);
  box-shadow: var(--shadow-subtle);
}
.ab-left {
  display: flex;
  align-items: center;
  gap: 12px;
}
.ab-icon-box {
  width: 44px;
  height: 44px;
  border-radius: 14px;
  background: rgba(15, 118, 110, 0.11);
  color: var(--accent-active);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.ab-icon-box svg { width: 22px; height: 22px; }

.card, .prod-card, .tx-card, .kpi-card, .summary-box, .history-card {
  border-radius: 20px !important;
  box-shadow: var(--shadow-card) !important;
  border-color: #E8EDF3 !important;
}

.prod-thumb {
  border-radius: 16px !important;
}

.search-box, .v4-search-pill {
  display: flex;
  align-items: center;
  gap: 10px;
  background: #F1F5F9;
  border: 1.5px solid #E2E8F0;
  border-radius: 999px !important;
  padding: 11px 16px;
  font-size: 16px;
  color: var(--text-sec);
}
.v4-search-pill svg { width: 18px; height: 18px; flex-shrink: 0; color: #64748B; }
.v4-search-pill.typed { color: var(--text); font-weight: 700; background: #FFFFFF; border-color: var(--accent-active); }

.chip, .subtab, .v4-fchip {
  border-radius: 999px !important;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
}
.v4-fchip {
  padding: 7px 13px;
  font-size: 14px;
  font-weight: 700;
  background: #FFFFFF;
  color: var(--text);
  border: 1.5px solid #E2E8F0;
  white-space: nowrap;
  box-shadow: var(--shadow-subtle);
}
.v4-fchip svg { width: 15px; height: 15px; flex-shrink: 0; }
.v4-fchip.active { background: var(--primary); color: #FFFFFF; border-color: var(--primary); }
.v4-fchip.active.sky { background: var(--jasa); border-color: var(--jasa); }
.v4-fchip.active.amber { background: var(--kasbon); border-color: var(--kasbon); }

.subtab svg, .chip svg { width: 17px; height: 17px; flex-shrink: 0; }
.btn-primary, .btn-outline, .v4-pill-btn {
  border-radius: 999px !important;
}
.btn-outline {
  width: auto !important;
  white-space: nowrap;
  flex-shrink: 0;
}
.btn-outline svg, .btn-primary svg { width: 16px; height: 16px; flex-shrink: 0; }

/* Bottom nav with crisp icons */
.bottom-nav {
  height: 92px;
  padding: 6px 10px 10px;
  box-shadow: 0 -4px 18px rgba(15, 23, 42, 0.05);
}
.nav-item {
  gap: 3px;
  font-size: 13.5px;
}
.nav-icon-pill {
  width: 46px;
  height: 30px;
  border-radius: 999px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
}
.nav-item.active .nav-icon-pill {
  background: rgba(15, 118, 110, 0.13);
}
.nav-item.active.sky .nav-icon-pill {
  background: rgba(3, 105, 161, 0.13);
}
.nav-item.active.amber .nav-icon-pill {
  background: rgba(146, 64, 14, 0.13);
}
.nav-item.active.slate .nav-icon-pill {
  background: rgba(15, 23, 42, 0.10);
}
.nav-icon-pill svg { width: 21px; height: 21px; }
.nav-scan-btn {
  width: 78px;
  height: 58px;
  border-radius: 20px;
  background: var(--primary);
  color: #FFFFFF;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2px;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.5px;
  box-shadow: 0 8px 20px rgba(15, 118, 110, 0.34);
}
.nav-scan-btn svg { width: 22px; height: 22px; }
.nav-scan-btn.pulse {
  transform: scale(1.07);
  box-shadow: 0 0 0 8px rgba(20, 184, 166, 0.28), 0 10px 24px rgba(15, 118, 110, 0.45);
}

/* Collapsible bottom cart drawer with smooth slide-up tween */
.v4-cart-drawer {
  position: absolute;
  left: 0; right: 0; bottom: 0;
  background: #FFFFFF;
  border-top: 2px solid var(--primary);
  border-radius: 26px 26px 0 0;
  box-shadow: var(--shadow-float);
  z-index: 25;
  overflow: hidden;
}
.v4-cart-expanded {
  padding: 14px 18px 8px;
  border-bottom: 1.5px solid #E2E8F0;
  background: #FAFBFC;
}
.v4-cart-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid #EDF2F7;
  gap: 10px;
}
.v4-cart-row:last-child { border-bottom: none; }
.v4-stepper {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}
.circ-btn {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  font-weight: 800;
  line-height: 1;
}
.circ-btn.minus { background: #F1F5F9; color: #0F172A; border: 1px solid #CBD5E1; }
.circ-btn.plus { background: var(--primary); color: #FFFFFF; }
.circ-btn.active-pop { transform: scale(1.16); box-shadow: 0 0 0 5px rgba(15,118,110,0.22); }
.v4-cart-bar {
  padding: 14px 18px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

/* Scanner Camera Screen (Part 2) */
.v4-scanner-screen {
  position: relative;
  height: 100%;
  background: linear-gradient(170deg, #0B1514 0%, #102422 50%, #091312 100%);
  color: #FFFFFF;
  display: flex;
  flex-direction: column;
  padding: 20px;
}
.v4-scan-frame {
  margin: 28px auto 18px;
  width: 540px;
  height: 360px;
  border-radius: 28px;
  border: 3px solid rgba(20, 184, 166, 0.78);
  background: rgba(15, 23, 42, 0.55);
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  box-shadow: 0 0 0 6px rgba(20, 184, 166, 0.14);
}
.v4-scan-laser {
  position: absolute;
  left: 24px; right: 24px;
  height: 4px;
  border-radius: 99px;
  background: #2DD4BF;
  box-shadow: 0 0 18px #14B8A6;
}
.v4-barcode-bars {
  display: flex;
  align-items: flex-end;
  gap: 5px;
  height: 110px;
  padding: 16px 26px;
  background: #FFFFFF;
  border-radius: 16px;
}
.v4-barcode-bars span { display: block; background: #0F172A; height: 100%; }

/* Dropdown Sumber Saldo (Part 3 & 4) */
.v4-dropdown {
  background: #FFFFFF;
  border: 1.8px solid #CBD5E1;
  border-radius: 18px;
  padding: 14px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-shadow: var(--shadow-card);
}
.v4-dropdown.open {
  border-color: var(--jasa);
  box-shadow: 0 0 0 4px rgba(3, 105, 161, 0.12), var(--shadow-card);
}
.v4-dropdown-menu {
  margin-top: 6px;
  background: #FFFFFF;
  border: 1.5px solid #CBD5E1;
  border-radius: 18px;
  box-shadow: 0 12px 28px rgba(15,23,42,0.12);
  overflow: hidden;
}
.v4-dropdown-item {
  padding: 13px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 16px;
  font-weight: 700;
  border-bottom: 1px solid #F1F5F9;
}
.v4-dropdown-item:last-child { border-bottom: none; }
.v4-dropdown-item.selected { background: var(--jasa-soft); color: var(--jasa); }

/* Pagination Bar (Part 4 Kasbon) */
.v4-pager {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  background: #F8FAFC;
  border-top: 1px solid #E2E8F0;
}
.v4-page-btn {
  padding: 7px 14px;
  border-radius: 999px;
  background: #FFFFFF;
  border: 1.5px solid #CBD5E1;
  font-size: 14px;
  font-weight: 700;
  color: var(--text);
}
.v4-page-btn.disabled { opacity: 0.42; }
.v4-page-btn.active { border-color: var(--kasbon); color: var(--kasbon); background: var(--kasbon-soft); }

/* Filter Bar container */
.v4-filter-wrap {
  background: #FFFFFF;
  border-radius: 20px;
  padding: 12px 14px;
  border: 1px solid #E2E8F0;
  box-shadow: var(--shadow-subtle);
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.v4-chip-row {
  display: flex;
  gap: 7px;
  overflow: hidden;
  flex-wrap: nowrap;
}
"""


V4_SHARED_COMPONENTS_JS = """
// === V4 Shared Icon & Component Builders (100% Consistent across Parts 2, 3, 4) ===
// V4 clean helper wrappers over v3 COMMON_JS
function S_START(n) { return S(n).start; }
function S_END(n) { return S(n).end; }
function setStepPill(txt) {
  const el = document.getElementById('ep-step-pill');
  if (el) el.textContent = txt;
}
function clearFx() {
  hidePointer();
  const tap = document.getElementById('tap-ripple');
  if (tap) tap.style.display = 'none';
}
function showTap(x, y, t, tapT) {
  const tap = document.getElementById('tap-ripple');
  if (!tap) return;
  const dt = t - tapT;
  if (dt >= 0 && dt <= 0.65) {
    const p = dt / 0.65;
    tap.style.display = 'block';
    tap.style.left = (x - 36) + 'px';
    tap.style.top = (y - 36) + 'px';
    tap.style.opacity = String(1 - p);
    tap.style.transform = 'scale(' + (0.6 + p * 0.9).toFixed(2) + ')';
  } else {
    tap.style.display = 'none';
  }
}
function showCallout(x, y, text) {
  const pill = document.getElementById('callout-pill');
  if (!pill) return;
  pill.style.display = 'block';
  pill.textContent = text;
  pill.style.left = Math.max(40, Math.min(1040 - 460, x - 230)) + 'px';
  pill.style.top = y + 'px';
}
function setNav(tabKey) {
  document.querySelectorAll('.nav-item').forEach(el => {
    const isAct = el.dataset.tab === tabKey;
    el.classList.toggle('active', isAct);
    if (isAct && el.dataset.color) el.classList.add(el.dataset.color);
  });
}

const _origSeek = window.__HYPERFRAMES_SEEK__;
window.__HYPERFRAMES_SEEK__ = function(t) {
  const b = document.getElementById('bumper-overlay');
  if (b) {
    if (t < 1.65) {
      b.style.display = 'flex';
      b.style.opacity = '1';
    } else if (t < 2.05) {
      b.style.display = 'flex';
      b.style.opacity = String(Math.max(0, 1 - (t - 1.65) / 0.4));
    } else {
      b.style.display = 'none';
      b.style.opacity = '0';
    }
  }
  _origSeek(t);
};

function setAppBar(title, sub, accentHex, showGear = false) {
  document.getElementById('ab-title').textContent = title;
  document.getElementById('ab-sub').textContent = sub;
  document.documentElement.style.setProperty('--accent-active', accentHex);
  const g = document.getElementById('ab-gear');
  if (g) g.style.display = showGear ? 'flex' : 'none';
}

const V4_ICONS = {
  store: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l1.5-5h15L21 9"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v8h14v-8"/></svg>',
  wallet: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="M16 12h4"/><circle cx="16" cy="12" r="1"/></svg>',
  scan: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7V5a1 1 0 0 1 1-1h2"/><path d="M17 4h2a1 1 0 0 1 1 1v2"/><path d="M20 17v2a1 1 0 0 1-1 1h-2"/><path d="M7 20H5a1 1 0 0 1-1-1v-2"/><line x1="5" y1="12" x2="19" y2="12"/></svg>',
  receipt: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3v18l3-2 2 2 2-2 2 2 2-2 3 2V3z"/><line x1="9" y1="8" x2="15" y2="8"/><line x1="9" y1="12" x2="15" y2="12"/></svg>',
  chart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><rect x="7" y="12" width="3" height="6" rx="1"/><rect x="12" y="8" width="3" height="10" rx="1"/><rect x="17" y="5" width="3" height="13" rx="1"/></svg>',
  search: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.65" y2="16.65"/></svg>',
  grid: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
  history: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15 14"/></svg>',
  sliders: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="4" y1="7" x2="20" y2="7"/><circle cx="9" cy="7" r="2" fill="currentColor"/><line x1="4" y1="17" x2="20" y2="17"/><circle cx="15" cy="17" r="2" fill="currentColor"/></svg>',
  chevDown: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>',
  chevUp: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><polyline points="18 15 12 9 6 15"/></svg>',
  tag: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><circle cx="7" cy="7" r="1.5"/></svg>',
  calendar: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="3"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>',
  users: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
  whatsapp: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>',
};

function setAppBarV4(title, sub, tabKey, accentHex, showGear = false) {
  setAppBar(title, sub, accentHex, showGear);
  const iconBox = document.getElementById('ab-icon-box');
  if (iconBox) {
    const icMap = { kasir: V4_ICONS.store, jasa: V4_ICONS.wallet, kasbon: V4_ICONS.receipt, laporan: V4_ICONS.chart };
    iconBox.innerHTML = icMap[tabKey] || V4_ICONS.store;
    iconBox.style.color = accentHex;
    iconBox.style.background = accentHex + '1C';
  }
  const scanBtn = document.getElementById('nav-scan-btn');
  if (scanBtn) scanBtn.classList.remove('pulse');
}

function v4EaseOutCubic(x) {
  const c = Math.max(0, Math.min(1, x));
  return 1 - Math.pow(1 - c, 3);
}

// Shared Kasir Toko Catalog Screen (used identically in Part 2 and Part 4)
function v4KasirCatalogHtml(opts) {
  const subTab = opts.subTab || 'catalog';
  const histCount = opts.histCount || 0;
  const activeCat = opts.activeCat || 'Semua';
  const products = opts.products || [
    { id: 'beras', name: 'Beras 5 kg', price: 'Rp68.000/pcs', stock: 'Stok 12 pcs', tint: '#E6F4F1', ink: '#0F766E', qty: opts.qtyBeras || 0, tag: 'Sembako' },
    { id: 'minyak', name: 'Minyak Goreng 1L', price: 'Rp18.000/liter', stock: 'Stok 24 liter', tint: '#E0F2FE', ink: '#0369A1', qty: opts.qtyMinyak || 0, tag: 'FEFO +18L' },
    { id: 'indomie', name: 'Indomie Goreng', price: 'Rp3.500/pcs', stock: 'Stok 48 pcs', tint: '#FEF3C7', ink: '#92400E', qty: opts.qtyIndomie || 0, tag: 'Jajanan' },
    { id: 'bawang', name: 'Bawang Merah', price: 'Rp40.000/kg', stock: 'Stok 5 kg', tint: '#EAF5E4', ink: '#2F6B2F', qty: opts.qtyBawang || 0, tag: 'Exp +7h' },
    { id: 'lele', name: 'Ikan Lele Segar', price: 'Rp28.000/kg', stock: 'Stok 6 kg', tint: '#E0F2FE', ink: '#0369A1', qty: opts.qtyLele || 0, tag: 'Sayur/Ikan' },
    { id: 'kopi', name: 'Kopi Kapal Api', price: 'Rp2.500/pcs', stock: 'Stok 30 pcs', tint: '#F1F5F9', ink: '#334155', qty: opts.qtyKopi || 0, tag: 'Sembako' },
  ];

  const cartItems = opts.cartItems || [];
  const cartTotal = opts.cartTotal || 'Rp0';
  const cartSlide = opts.cartSlide !== undefined ? opts.cartSlide : (cartItems.length > 0 ? 1 : 0);
  const cartExpanded = !!opts.cartExpanded;
  const pulseStepper = opts.pulseStepper || '';

  const cartTranslate = (1 - v4EaseOutCubic(cartSlide)) * 115;

  const cardsHtml = products.map(p => `
    <div class="prod-card" style="background:#fff;padding:10px;border:${p.qty ? '2px solid #0F766E' : '1px solid #E2E8F0'};display:flex;flex-direction:column;gap:8px;position:relative;">
      <div class="prod-thumb" style="height:82px;background:${p.tint};display:flex;align-items:center;justify-content:center;position:relative;">
        <span style="font-size:15px;font-weight:800;color:${p.ink};background:#ffffffcc;padding:5px 12px;border-radius:999px;">${p.tag}</span>
        ${p.qty ? `<span style="position:absolute;top:7px;right:7px;background:#0F766E;color:#fff;font-size:13px;font-weight:800;padding:3px 9px;border-radius:999px;">x${p.qty}</span>` : ''}
      </div>
      <div style="font-size:17px;font-weight:800;color:#0F172A;line-height:1.2;">${p.name}</div>
      <div style="font-size:13.5px;color:#475569;">${p.stock}</div>
      <div style="font-size:16.5px;font-weight:800;color:#0F766E;">${p.price}</div>
    </div>
  `).join('');

  const expandedRows = cartItems.map(it => `
    <div class="v4-cart-row">
      <div style="flex:1;min-width:0;">
        <div style="font-size:16px;font-weight:800;color:#0F172A;">${it.name}</div>
        <div style="font-size:13.5px;color:#475569;">${it.detail} &bull; <strong style="color:#0F766E;">${it.sub}</strong></div>
      </div>
      <div class="v4-stepper">
        <span class="circ-btn minus ${pulseStepper === it.id + '-minus' ? 'active-pop' : ''}">&minus;</span>
        <span style="font-size:15px;font-weight:800;min-width:34px;text-align:center;">${it.qtyText}</span>
        <span class="circ-btn plus ${pulseStepper === it.id + '-plus' ? 'active-pop' : ''}">+</span>
      </div>
    </div>
  `).join('');

  const drawerHtml = cartItems.length > 0 ? `
    <div class="v4-cart-drawer" style="transform:translateY(${cartTranslate.toFixed(1)}%);opacity:${Math.min(1, cartSlide * 1.4).toFixed(2)};">
      ${cartExpanded ? `
        <div class="v4-cart-expanded">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
            <span style="font-size:15px;font-weight:800;color:#0F172A;">Rincian Keranjang (${cartItems.length})</span>
            <span style="font-size:13.5px;font-weight:700;color:#B91C1C;">Kosongkan</span>
          </div>
          ${expandedRows}
        </div>
      ` : ''}
      <div class="v4-cart-bar">
        <div>
          <div style="display:flex;align-items:center;gap:6px;font-size:14.5px;font-weight:700;color:#475569;">
            <span>${cartItems.length} item di keranjang</span>
            <span style="width:20px;height:20px;color:#0F766E;display:inline-flex;">${cartExpanded ? V4_ICONS.chevDown : V4_ICONS.chevUp}</span>
          </div>
          <div style="font-size:27px;font-weight:800;color:#0F766E;letter-spacing:-0.4px;">${cartTotal}</div>
        </div>
        <div class="btn-primary" style="padding:14px 26px;font-size:18px;font-weight:800;background:#0F766E;color:#fff;">Bayar</div>
      </div>
    </div>
  ` : '';

  return `
    <div style="position:relative;height:100%;display:flex;flex-direction:column;">
      <div style="padding:12px 18px 8px;display:flex;gap:10px;background:#F7F8FA;">
        <div class="subtab" style="flex:1;padding:11px;font-size:15.5px;font-weight:800;background:${subTab === 'catalog' ? '#0F766E' : '#fff'};color:${subTab === 'catalog' ? '#fff' : '#0F172A'};border:1.5px solid ${subTab === 'catalog' ? '#0F766E' : '#E2E8F0'};">${V4_ICONS.grid}<span>Katalog</span></div>
        <div class="subtab" style="flex:1;padding:11px;font-size:15.5px;font-weight:800;background:${subTab === 'history' ? '#0F766E' : '#fff'};color:${subTab === 'history' ? '#fff' : '#0F172A'};border:1.5px solid ${subTab === 'history' ? '#0F766E' : '#E2E8F0'};">${V4_ICONS.history}<span>Riwayat (${histCount})</span></div>
      </div>
      <div style="background:#fff;padding:10px 18px 12px;border-bottom:1px solid #E2E8F0;display:flex;flex-direction:column;gap:10px;">
        <div style="display:flex;gap:10px;align-items:center;">
          <div class="v4-search-pill" style="flex:1;">${V4_ICONS.search}<span>Cari produk atau barcode...</span></div>
          <div class="btn-outline" style="padding:11px 16px;font-size:15px;font-weight:800;color:#0F766E;border:1.8px solid #0F766E;background:#E6F4F1;white-space:nowrap;">+ Nominal Bebas</div>
        </div>
        <div class="v4-chip-row">
          ${['Semua', 'Sembako', 'Sayuran & Ikan', 'Jajanan'].map(c => `<div class="v4-fchip ${activeCat === c ? 'active' : ''}">${c}</div>`).join('')}
        </div>
      </div>
      <div style="flex:1;padding:14px 18px ${cartItems.length ? '130px' : '20px'};display:grid;grid-template-columns:1fr 1fr;gap:12px;align-content:start;overflow:hidden;">
        ${cardsHtml}
      </div>
      ${drawerHtml}
    </div>
  `;
}

// Shared Checkout Sheet (used identically in Part 2 and Part 4)
function v4CheckoutSheetHtml(opts) {
  const method = opts.method || 'cash';
  const items = opts.items || [];
  const subtotal = opts.subtotal || 'Rp108.000';
  const discount = opts.discount || '0';
  const discountDisp = opts.discountDisp || 'Rp0';
  const total = opts.total || 'Rp108.000';
  const quickCash = opts.quickCash || '';
  const change = opts.change || 'Rp0';
  const customer = opts.customer || 'Bu Sari';
  const highlightDiscount = !!opts.highlightDiscount;

  return `
    <div class="sheet-scrim">
      <div class="sheet-box" style="height:auto;max-height:86%;border-radius:28px 28px 0 0;padding:14px 20px 22px;">
        <div class="sheet-handle"></div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <div style="font-size:21px;font-weight:800;color:#0F172A;">Checkout Kasir Toko</div>
          <span style="font-size:14px;font-weight:700;color:#64748B;">Tutup</span>
        </div>
        <div class="card" style="background:#F8FAFC;padding:14px 16px;margin-bottom:12px;">
          <div style="font-size:13.5px;font-weight:800;color:#475569;margin-bottom:8px;">Ringkasan Pesanan</div>
          ${items.map(i => `
            <div style="display:flex;justify-content:space-between;font-size:15px;margin-bottom:5px;">
              <span style="color:#0F172A;font-weight:600;">${i.name} <span style="color:#64748B;font-weight:500;">(${i.detail})</span></span>
              <span style="font-weight:800;color:#0F172A;">${i.sub}</span>
            </div>
          `).join('')}
          <div style="border-top:1px solid #E2E8F0;margin:8px 0;padding-top:8px;display:flex;flex-direction:column;gap:4px;">
            <div style="display:flex;justify-content:space-between;font-size:15px;color:#475569;"><span>Subtotal (${items.length} baris)</span><strong>${subtotal}</strong></div>
            <div style="display:flex;justify-content:space-between;font-size:15px;color:${discount !== '0' ? '#B91C1C' : '#475569'};"><span>Diskon</span><strong>${discountDisp}</strong></div>
            <div style="display:flex;justify-content:space-between;font-size:20px;font-weight:800;color:#0F766E;margin-top:4px;"><span>Total Bayar</span><span>${total}</span></div>
          </div>
        </div>

        <div style="margin-bottom:12px;padding:11px 14px;border-radius:16px;background:${highlightDiscount ? '#FEF3C7' : '#FFFFFF'};border:2px solid ${highlightDiscount ? '#F59E0B' : '#CBD5E1'};display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div style="font-size:12.5px;font-weight:800;color:${highlightDiscount ? '#92400E' : '#64748B'};">Diskon Transaksi (Rp)</div>
            <div style="font-size:18px;font-weight:800;color:#0F172A;">Rp ${discount}</div>
          </div>
          <span style="font-size:12.5px;font-weight:800;color:#0F766E;background:#E6F4F1;padding:4px 10px;border-radius:999px;">Selalu Terlihat</span>
        </div>

        <div style="display:flex;gap:8px;margin-bottom:12px;">
          ${[['cash','Tunai','#0F766E'],['transfer','Transfer','#0369A1'],['kasbon','Kasbon','#92400E']].map(([k,lbl,col]) => `
            <div class="v4-fchip" style="flex:1;padding:10px;font-size:15px;background:${method===k ? col : '#fff'};color:${method===k ? '#fff' : '#0F172A'};border-color:${method===k ? col : '#CBD5E1'};">${lbl}</div>
          `).join('')}
        </div>

        ${method === 'cash' ? `
          <div style="display:flex;gap:8px;margin-bottom:10px;">
            ${['Rp108.000', 'Rp150.000', 'Rp200.000'].map(q => `
              <div class="v4-fchip" style="flex:1;padding:9px;background:${quickCash===q ? '#E6F4F1' : '#fff'};border-color:${quickCash===q ? '#0F766E' : '#CBD5E1'};color:${quickCash===q ? '#0F766E' : '#0F172A'};">${q}</div>
            `).join('')}
          </div>
          <div style="display:flex;justify-content:space-between;padding:10px 14px;border-radius:14px;background:#E6F4F1;color:#0F766E;font-size:16px;font-weight:800;margin-bottom:12px;">
            <span>Kembalian</span><span>${change}</span>
          </div>
        ` : `
          <div style="padding:12px 14px;border-radius:16px;background:#FEF3C7;border:1.5px solid #F59E0B;margin-bottom:12px;display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="font-size:12.5px;font-weight:700;color:#92400E;">Pelanggan Kasbon</div>
              <div style="font-size:17px;font-weight:800;color:#0F172A;">${customer}</div>
            </div>
            <span style="font-size:13px;font-weight:800;color:#92400E;">+ Pelanggan Baru</span>
          </div>
        `}

        <div class="btn-primary" style="width:100%;text-align:center;padding:15px;font-size:18px;font-weight:800;background:${method==='kasbon' ? '#92400E' : '#0F766E'};color:#fff;">
          ${method === 'kasbon' ? 'Simpan Kasbon Toko (' + total + ')' : 'Konfirmasi Bayar (' + total + ')'}
        </div>
      </div>
    </div>
  `;
}

// Shared Jasa Saldo Screen (used identically in Part 3 and Part 4)
function v4JasaSaldoHtml(opts) {
  const mode = opts.mode || 'topup';
  const selectedSrc = opts.selectedSrc || 'DANA';
  const danaBal = opts.danaBal || 'Rp1.500.000';
  const briBal = opts.briBal || 'Rp2.000.000';
  const dropdownOpen = !!opts.dropdownOpen;
  const principal = opts.principal || 'Rp50.000';
  const admin = opts.admin || 'Rp2.000';
  const payMethod = opts.payMethod || 'cash';
  const customer = opts.customer || 'Bu Sari';
  const cashAfter = opts.cashAfter || 'Rp660.000';
  const cashDelta = opts.cashDelta || '+Rp52.000';
  const srcAfter = opts.srcAfter || 'Rp1.450.000';
  const srcDelta = opts.srcDelta || '-Rp50.000';
  const labaDelta = opts.labaDelta || '+Rp2.000';
  const scrollHistory = !!opts.scrollHistory;
  const historyRows = opts.historyRows || [];
  const activeFilter = opts.activeFilter || 'Semua Sumber';

  if (scrollHistory) {
    return `
      <div style="padding:14px 18px;display:flex;flex-direction:column;gap:12px;">
        <div style="display:flex;align-items:center;gap:8px;">
          <span style="width:20px;height:20px;color:#0369A1;display:inline-flex;">${V4_ICONS.history}</span>
          <span style="font-size:19px;font-weight:800;color:#0F172A;">Transaksi Jasa Saldo Hari Ini (${historyRows.length})</span>
        </div>
        <div class="v4-filter-wrap">
          <div class="v4-search-pill">${V4_ICONS.search}<span>Cari sumber saldo, nominal, atau metode...</span></div>
          <div class="v4-chip-row">
            ${['Semua Sumber', 'DANA', 'BRI', 'Top-Up', 'Tarik Tunai'].map(c => `<div class="v4-fchip sky ${activeFilter===c ? 'active' : ''}">${c}</div>`).join('')}
          </div>
          <div class="v4-chip-row">
            ${['Semua Metode', 'Tunai', 'Kasbon', 'Hari Ini'].map((c, idx) => `<div class="v4-fchip sky ${idx===0 ? 'active' : ''}">${c}</div>`).join('')}
          </div>
        </div>
        ${historyRows.map(r => `
          <div class="card" style="background:#fff;padding:14px 16px;display:flex;align-items:center;gap:12px;">
            <div style="width:44px;height:44px;border-radius:14px;background:${r.type==='tarik' ? '#E6F4F1' : '#E0F2FE'};color:${r.type==='tarik' ? '#0F766E' : '#0369A1'};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px;">${r.type==='tarik' ? '&#8601;' : '&#8599;'}</div>
            <div style="flex:1;">
              <div style="font-size:17px;font-weight:800;color:#0F172A;">${r.title}</div>
              <div style="font-size:14px;color:#475569;">${r.sub}</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:16px;font-weight:800;color:#0369A1;">${r.fee}</div>
              <div style="font-size:13px;font-weight:700;color:#B91C1C;margin-top:2px;">Batalkan</div>
            </div>
          </div>
        `).join('')}
      </div>
    `;
  }

  return `
    <div style="padding:14px 18px;display:flex;flex-direction:column;gap:12px;">
      <div style="background:#fff;padding:5px;border-radius:999px;border:1.5px solid #E2E8F0;display:flex;gap:6px;box-shadow:var(--shadow-subtle);">
        <div class="v4-fchip sky ${mode==='topup' ? 'active' : ''}" style="flex:1;padding:11px;font-size:15.5px;border:none;box-shadow:none;">Top-Up / Transfer</div>
        <div class="v4-fchip sky ${mode==='tarik' ? 'active' : ''}" style="flex:1;padding:11px;font-size:15.5px;border:none;box-shadow:none;">Tarik Tunai</div>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div style="display:flex;align-items:center;gap:7px;font-size:17px;font-weight:800;color:#0F172A;">
          <span style="width:20px;height:20px;color:#0369A1;display:inline-flex;">${V4_ICONS.wallet}</span>
          <span>Pilih Sumber Saldo</span>
        </div>
        <div class="v4-fchip" style="background:#E0F2FE;border-color:#0284C7;color:#0369A1;padding:8px 14px;font-size:14px;">${V4_ICONS.sliders}<span>Kelola Sumber</span></div>
      </div>

      <div>
        <div class="v4-dropdown ${dropdownOpen ? 'open' : ''}">
          <div>
            <div style="font-size:12.5px;font-weight:700;color:#64748B;">Sumber Dana Aktif</div>
            <div style="font-size:18px;font-weight:800;color:#0F172A;">${selectedSrc} &bull; <span style="color:#0369A1;">${selectedSrc==='DANA' ? danaBal : briBal}</span></div>
          </div>
          <span style="width:22px;height:22px;color:#0369A1;display:inline-flex;">${V4_ICONS.chevDown}</span>
        </div>
        ${dropdownOpen ? `
          <div class="v4-dropdown-menu">
            <div class="v4-dropdown-item ${selectedSrc==='DANA' ? 'selected' : ''}"><span>DANA</span><span>${danaBal}</span></div>
            <div class="v4-dropdown-item ${selectedSrc==='BRI' ? 'selected' : ''}"><span>BRI (BRILink)</span><span>${briBal}</span></div>
          </div>
        ` : ''}
      </div>

      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <div class="card" style="background:#fff;padding:12px 14px;">
          <div style="font-size:12.5px;font-weight:700;color:#64748B;">Nominal Pokok</div>
          <div style="font-size:20px;font-weight:800;color:#0F172A;margin-top:2px;">${principal}</div>
        </div>
        <div class="card" style="background:#fff;padding:12px 14px;">
          <div style="font-size:12.5px;font-weight:700;color:#64748B;">Biaya Admin / Laba</div>
          <div style="font-size:20px;font-weight:800;color:#0369A1;margin-top:2px;">${admin}</div>
        </div>
      </div>

      ${mode === 'topup' ? `
        <div style="display:flex;gap:8px;">
          <div class="v4-fchip ${payMethod==='cash' ? 'active' : ''}" style="flex:1;padding:10px;font-size:15px;">Tunai</div>
          <div class="v4-fchip amber ${payMethod==='kasbon' ? 'active' : ''}" style="flex:1;padding:10px;font-size:15px;">Kasbon${payMethod==='kasbon' ? ' (' + customer + ')' : ''}</div>
        </div>
      ` : ''}

      <div class="card" style="background:#fff;padding:14px 16px;display:flex;flex-direction:column;gap:8px;">
        <div style="font-size:15.5px;font-weight:800;color:#0F172A;">Preview Dampak Transaksi</div>
        <div style="display:flex;justify-content:space-between;font-size:15px;">
          <span style="color:#475569;">Kas Tunai (akhir: ${cashAfter})</span>
          <strong style="color:${cashDelta.startsWith('-') ? '#B91C1C' : '#0F766E'};">${cashDelta}</strong>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:15px;">
          <span style="color:#475569;">Saldo ${selectedSrc} (akhir: ${srcAfter})</span>
          <strong style="color:${srcDelta.startsWith('-') ? '#B91C1C' : '#0369A1'};">${srcDelta}</strong>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:15px;">
          <span style="color:#475569;">Laba Jasa Saldo</span>
          <strong style="color:#0F766E;">${labaDelta}</strong>
        </div>
      </div>

      <div class="btn-primary" style="width:100%;text-align:center;padding:15px;font-size:17.5px;font-weight:800;background:${payMethod==='kasbon' ? '#92400E' : '#0369A1'};color:#fff;">
        ${payMethod === 'kasbon' ? 'Catat Jasa Saldo sebagai Kasbon' : 'Simpan Transaksi Jasa Saldo'}
      </div>
    </div>
  `;
}
"""


# ==============================================================================
# PART 2 V4: Center SCAN tab -> Slide-up Cart Tween -> Collapsible -/+ ->
# Checkout Diskon Transaksi -> Riwayat 6-Attribute Filter (11 sentences)
# ==============================================================================
PART2_V4_JS = """
const p2Items2 = [
  { id: 'beras', name: 'Beras 5 kg', detail: '1 pcs x Rp68.000', qtyText: '1', sub: 'Rp68.000' },
  { id: 'minyak', name: 'Minyak Goreng 1L', detail: '1 liter x Rp18.000', qtyText: '1', sub: 'Rp18.000' },
];
const p2Items4 = [
  ...p2Items2,
  { id: 'indomie', name: 'Indomie Goreng', detail: '2 pcs x Rp3.500', qtyText: '2', sub: 'Rp7.000' },
  { id: 'bawang', name: 'Bawang Merah', detail: '0.25 kg x Rp40.000', qtyText: '0.25', sub: 'Rp10.000' },
];
const p2Items5 = [
  ...p2Items4,
  { id: 'kangkung', name: 'Kangkung (Nominal Bebas)', detail: '1 ikat', qtyText: '1', sub: 'Rp5.000' },
];

function renderScene(t) {
  const body = document.getElementById('phone-body');
  setNav('kasir');
  setAppBarV4('Kasir Toko', 'Toko Syifa', 'kasir', '#0F766E', false);
  clearFx();
  setStepPill('Kasir Toko V4');

  // S01: Katalog soft-tactile intro
  if (t < S_START(2)) {
    body.innerHTML = v4KasirCatalogHtml({ histCount: 0, cartItems: [] });
    return;
  }

  // S02: Tap center SCAN tab -> transition to scanner
  if (t < S_START(3)) {
    const p = (t - S_START(2)) / Math.max(0.1, S_END(2) - S_START(2));
    if (p < 0.45) {
      body.innerHTML = v4KasirCatalogHtml({ histCount: 0, cartItems: [] });
      const scanBtn = document.getElementById('nav-scan-btn');
      if (scanBtn) scanBtn.classList.add('pulse');
      showTap(540, 1522, t, at(2, 0.25));
      showCallout(540, 1385, 'Ketuk tombol SCAN di tengah navigasi');
    } else {
      setStepPill('Kamera Scan Barcode');
      body.innerHTML = `
        <div class="v4-scanner-screen">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:20px;font-weight:800;">Scan Barcode Produk</span>
            <span style="padding:6px 14px;border-radius:999px;background:rgba(255,255,255,0.14);font-size:14px;font-weight:700;">Kamera Aktif</span>
          </div>
          <div class="v4-scan-frame">
            <div class="v4-scan-laser" style="top:${(30 + Math.sin(t * 7) * 26 + 26).toFixed(0)}%;"></div>
            <div class="v4-barcode-bars">
              <span style="width:6px"></span><span style="width:3px"></span><span style="width:10px"></span><span style="width:4px"></span><span style="width:8px"></span><span style="width:3px"></span><span style="width:12px"></span><span style="width:5px"></span><span style="width:9px"></span><span style="width:4px"></span><span style="width:7px"></span><span style="width:3px"></span>
            </div>
            <div style="margin-top:16px;font-size:15px;color:#CCFBF1;font-weight:700;">Arahkan barcode ke kotak pemindai</div>
          </div>
        </div>
      `;
    }
    return;
  }

  // S03: Scan Beras 5kg & Minyak Goreng 1L
  if (t < S_START(4)) {
    setStepPill('Scan Beras & Minyak');
    const scannedMinyak = t >= at(3, 0.58);
    body.innerHTML = `
      <div class="v4-scanner-screen">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-size:20px;font-weight:800;">Scan Barcode Produk</span>
          <span style="padding:6px 14px;border-radius:999px;background:#0F766E;font-size:14px;font-weight:800;">${scannedMinyak ? '2 item dipindai' : '1 item dipindai'}</span>
        </div>
        <div class="v4-scan-frame">
          <div class="v4-scan-laser" style="top:${(50 + Math.sin(t * 10) * 32).toFixed(0)}%;"></div>
          <div class="v4-barcode-bars">
            <span style="width:8px"></span><span style="width:4px"></span><span style="width:12px"></span><span style="width:3px"></span><span style="width:9px"></span><span style="width:5px"></span><span style="width:10px"></span><span style="width:4px"></span><span style="width:7px"></span><span style="width:6px"></span>
          </div>
          <div style="margin-top:14px;font-family:'JetBrains Mono',monospace;font-size:16px;color:#5EEAD4;font-weight:700;">
            ${scannedMinyak ? '8991002202025 &bull; Minyak Goreng 1L' : '8991002101001 &bull; Beras 5 kg'}
          </div>
        </div>
        <div style="display:flex;flex-direction:column;gap:10px;margin-top:8px;">
          <div style="background:rgba(15,118,110,0.28);border:1.5px solid #14B8A6;border-radius:18px;padding:12px 16px;display:flex;justify-content:space-between;">
            <span style="font-weight:800;">&#10003; Beras 5 kg (1 pcs)</span><strong style="color:#5EEAD4;">Rp68.000</strong>
          </div>
          ${scannedMinyak ? `
            <div style="background:rgba(15,118,110,0.28);border:1.5px solid #14B8A6;border-radius:18px;padding:12px 16px;display:flex;justify-content:space-between;">
              <span style="font-weight:800;">&#10003; Minyak Goreng 1L (1 liter)</span><strong style="color:#5EEAD4;">Rp18.000</strong>
            </div>
          ` : ''}
        </div>
      </div>
    `;
    return;
  }

  // S04: Return to Katalog -> Smooth Slide-Up Cart Drawer Tween!
  if (t < S_START(5)) {
    setStepPill('Keranjang Slide-Up Halus');
    const slideProg = Math.min(1, (t - S_START(4)) / 1.1);
    body.innerHTML = v4KasirCatalogHtml({
      histCount: 0,
      qtyBeras: 1,
      qtyMinyak: 1,
      cartItems: p2Items2,
      cartTotal: 'Rp86.000',
      cartSlide: slideProg,
      cartExpanded: false,
    });
    if (slideProg > 0.5) {
      showCallout(540, 1290, 'Panel keranjang muncul halus dari bawah');
    }
    return;
  }

  // S05: Indomie x2 + Bawang Merah 1/4 kg (presets + open custom input)
  if (t < S_START(6)) {
    const showBawangModal = t >= at(5, 0.45);
    setStepPill(showBawangModal ? 'Berat Pecahan + Custom' : 'Tambah Indomie x2');
    body.innerHTML = v4KasirCatalogHtml({
      histCount: 0,
      qtyBeras: 1,
      qtyMinyak: 1,
      qtyIndomie: 2,
      qtyBawang: showBawangModal ? 0.25 : 0,
      cartItems: showBawangModal ? p2Items4 : [...p2Items2, p2Items4[2]],
      cartTotal: showBawangModal ? 'Rp103.000' : 'Rp93.000',
      cartSlide: 1,
    }) + (showBawangModal ? `
      <div class="sheet-scrim">
        <div class="sheet-box" style="height:auto;max-height:60%;border-radius:28px 28px 0 0;padding:14px 20px 22px;">
          <div class="sheet-handle"></div>
          <div style="font-size:21px;font-weight:800;margin-bottom:4px;">Bawang Merah (Rp40.000/kg)</div>
          <div style="font-size:14.5px;color:#475569;margin-bottom:12px;">Pilih preset cepat atau ketik berat kustom langsung</div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px;">
            <div class="v4-fchip active" style="padding:12px;font-size:16px;">1/4 kg &bull; Rp10.000</div>
            <div class="v4-fchip" style="padding:12px;font-size:16px;">1/2 kg &bull; Rp20.000</div>
            <div class="v4-fchip" style="padding:12px;font-size:16px;">3/4 kg &bull; Rp30.000</div>
            <div class="v4-fchip" style="padding:12px;font-size:16px;">1 kg &bull; Rp40.000</div>
          </div>
          <div style="padding:11px 14px;border-radius:14px;background:#F8FAFC;border:1.5px solid #CBD5E1;margin-bottom:12px;">
            <div style="font-size:12px;font-weight:700;color:#64748B;">Input Berat Kustom (kg) &bull; Langsung Terbuka</div>
            <div style="font-size:17px;font-weight:800;color:#0F172A;">0.25 kg (Contoh: 0.35 atau 1.5)</div>
          </div>
          <div class="btn-primary" style="width:100%;text-align:center;padding:14px;background:#0F766E;color:#fff;font-size:17px;font-weight:800;">Masukkan ke Keranjang (Rp10.000)</div>
        </div>
      </div>
    ` : '');
    return;
  }

  // S06: Nominal Bebas Kangkung Rp5.000
  if (t < S_START(7)) {
    setStepPill('Nominal Bebas (Kangkung)');
    body.innerHTML = v4KasirCatalogHtml({
      histCount: 0,
      qtyBeras: 1, qtyMinyak: 1, qtyIndomie: 2, qtyBawang: 0.25,
      cartItems: p2Items5,
      cartTotal: 'Rp108.000',
      cartSlide: 1,
    }) + `
      <div class="sheet-scrim">
        <div class="sheet-box" style="height:auto;max-height:56%;border-radius:28px 28px 0 0;padding:14px 20px 22px;">
          <div class="sheet-handle"></div>
          <div style="font-size:21px;font-weight:800;margin-bottom:10px;">Input Nominal Bebas</div>
          <div class="card" style="background:#F8FAFC;padding:12px 14px;margin-bottom:10px;">
            <div style="font-size:12.5px;color:#64748B;font-weight:700;">Nama Barang</div>
            <div style="font-size:18px;font-weight:800;">Kangkung 1 ikat</div>
          </div>
          <div class="card" style="background:#F8FAFC;padding:12px 14px;margin-bottom:14px;">
            <div style="font-size:12.5px;color:#64748B;font-weight:700;">Harga Jual (Rp)</div>
            <div style="font-size:20px;font-weight:800;color:#0F766E;">Rp 5.000</div>
          </div>
          <div class="btn-primary" style="width:100%;text-align:center;padding:14px;background:#0F766E;color:#fff;font-size:17px;font-weight:800;">Tambahkan Rp5.000</div>
        </div>
      </div>
    `;
    return;
  }

  // S07: Expand collapsible cart drawer + circular -/+ steppers
  if (t < S_START(8)) {
    setStepPill('Keranjang Collapse & Stepper -/+');
    const pulse = t >= at(7, 0.55) ? 'indomie-plus' : '';
    body.innerHTML = v4KasirCatalogHtml({
      histCount: 0,
      qtyBeras: 1, qtyMinyak: 1, qtyIndomie: 2, qtyBawang: 0.25,
      cartItems: p2Items5,
      cartTotal: 'Rp108.000',
      cartSlide: 1,
      cartExpanded: true,
      pulseStepper: pulse,
    });
    showCallout(540, 760, 'Atur qty langsung lewat tombol - dan + melingkar');
    return;
  }

  // S08 & S09: Checkout with Order Summary + visible Diskon Transaksi (Rp) + Rp150rb quick cash
  if (t < S_START(10)) {
    const pickedCash = t >= at(9, 0.45);
    setStepPill(pickedCash ? 'Bayar Rp150rb & Kembalian' : 'Checkout & Diskon Transaksi');
    body.innerHTML = v4KasirCatalogHtml({
      histCount: 0,
      qtyBeras: 1, qtyMinyak: 1, qtyIndomie: 2, qtyBawang: 0.25,
      cartItems: p2Items5,
      cartTotal: 'Rp108.000',
      cartSlide: 1,
    }) + v4CheckoutSheetHtml({
      method: 'cash',
      items: p2Items5,
      subtotal: 'Rp108.000',
      discount: '0',
      discountDisp: 'Rp0',
      total: 'Rp108.000',
      quickCash: pickedCash ? 'Rp150.000' : '',
      change: pickedCash ? 'Rp42.000' : 'Rp0',
      highlightDiscount: !pickedCash,
    });
    return;
  }

  // S10: Saved + Kas Tunai Rp608.000
  if (t < S_START(11)) {
    setStepPill('Transaksi Tersimpan');
    body.innerHTML = v4KasirCatalogHtml({ histCount: 1, cartItems: [] }) + `
      <div style="position:absolute;left:22px;right:22px;bottom:24px;background:#0F172A;color:#fff;padding:16px 20px;border-radius:18px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 16px 34px rgba(0,0,0,0.28);">
        <div>
          <div style="font-size:16px;font-weight:800;color:#5EEAD4;">&#10003; Pembayaran Tunai Rp108.000 Tersimpan</div>
          <div style="font-size:14px;color:#CBD5E1;margin-top:2px;">Kas Tunai sekarang: <strong>Rp608.000</strong></div>
        </div>
      </div>
    `;
    return;
  }

  // S11: Sub-tab Riwayat (1) with 6-Attribute Filter Bar + Struk 58mm & Batalkan
  setStepPill('Riwayat + Filter 6 Atribut');
  body.innerHTML = `
    <div style="display:flex;flex-direction:column;height:100%;">
      <div style="padding:12px 18px 8px;display:flex;gap:10px;background:#F7F8FA;">
        <div class="subtab" style="flex:1;padding:11px;font-size:15.5px;font-weight:800;background:#fff;color:#0F172A;border:1.5px solid #E2E8F0;">${V4_ICONS.grid}<span>Katalog</span></div>
        <div class="subtab" style="flex:1;padding:11px;font-size:15.5px;font-weight:800;background:#0F766E;color:#fff;border:1.5px solid #0F766E;">${V4_ICONS.history}<span>Riwayat (1)</span></div>
      </div>
      <div style="padding:8px 18px 14px;display:flex;flex-direction:column;gap:12px;">
        <div class="v4-filter-wrap">
          <div class="v4-search-pill typed">${V4_ICONS.search}<span>Cari nama barang, pelanggan, atau nota...</span></div>
          <div class="v4-chip-row">
            <div class="v4-fchip active">${V4_ICONS.calendar}<span>Hari Ini</span></div>
            <div class="v4-fchip">7 Hari</div>
            <div class="v4-fchip">Pilih Tgl</div>
            <div class="v4-fchip">Sembako</div>
            <div class="v4-fchip">Sayuran</div>
          </div>
          <div class="v4-chip-row">
            <div class="v4-fchip active">Semua Status</div>
            <div class="v4-fchip">Tunai</div>
            <div class="v4-fchip">Transfer</div>
            <div class="v4-fchip">Kasbon</div>
            <div class="v4-fchip">Dibatalkan</div>
          </div>
        </div>

        <div class="card" style="background:#fff;padding:16px;display:flex;flex-direction:column;gap:8px;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:17px;font-weight:800;color:#0F172A;">Nota #SYF001 &bull; TUNAI</span>
            <span style="font-size:13px;font-weight:800;color:#0F766E;background:#E6F4F1;padding:4px 11px;border-radius:999px;">HP 1</span>
          </div>
          <div style="font-size:14.5px;color:#334155;">Beras 5kg, Minyak 1L, Indomie x2, Bawang 0.25kg, Kangkung</div>
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:13.5px;color:#64748B;">Hari ini 09:16 &bull; Diskon Rp0</span>
            <span style="font-size:20px;font-weight:800;color:#0F766E;">Rp108.000</span>
          </div>
          <div style="display:flex;gap:10px;margin-top:6px;">
            <div class="btn-outline" style="flex:1;text-align:center;padding:11px;font-size:15px;font-weight:800;border:1.5px solid #CBD5E1;color:#0F172A;">Struk 58mm</div>
            <div class="btn-outline" style="padding:11px 18px;font-size:15px;font-weight:800;border:1.5px solid #FECACA;color:#B91C1C;background:#FEF2F2;">Batalkan</div>
          </div>
        </div>
      </div>
    </div>
  `;
}
"""


# ==============================================================================
# PART 3 V4: Dropdown Sumber Saldo + Kelola Sumber Modal Flow +
# Top-Up & Tarik Tunai + Transaksi Jasa Saldo Hari Ini Filter (8 sentences)
# ==============================================================================
PART3_V4_JS = """
const p3Hist = [
  { type: 'tarik', title: 'Tarik Tunai DANA', sub: 'Pokok Rp100.000 + Admin Rp3.000 • TUNAI', fee: '+Rp3.000' },
  { type: 'topup', title: 'Top-Up DANA', sub: 'Pokok Rp50.000 + Admin Rp2.000 • TUNAI', fee: '+Rp2.000' },
];

function renderScene(t) {
  const body = document.getElementById('phone-body');
  setNav('jasa');
  setAppBarV4('Jasa Saldo', 'Toko Syifa', 'jasa', '#0369A1', false);
  clearFx();

  // S01 & S02: Dropdown Pilih Sumber Saldo
  if (t < S_START(3)) {
    const openDd = t >= at(2, 0.35);
    setStepPill(openDd ? 'Dropdown Sumber Saldo' : 'Jasa Saldo V4');
    body.innerHTML = v4JasaSaldoHtml({
      mode: 'topup',
      selectedSrc: 'DANA',
      danaBal: 'Rp1.500.000',
      briBal: 'Rp2.000.000',
      dropdownOpen: openDd,
      principal: 'Rp50.000',
      admin: 'Rp2.000',
      cashAfter: 'Rp660.000',
      cashDelta: '+Rp52.000',
      srcAfter: 'Rp1.450.000',
      srcDelta: '-Rp50.000',
      labaDelta: '+Rp2.000',
    });
    if (openDd) showCallout(540, 1260, 'Pilih DANA atau BRI cukup dari 1 dropdown');
    return;
  }

  // S03: Kelola Sumber Dana live-backdrop modal flow!
  if (t < S_START(4)) {
    setStepPill('Kelola Sumber Dana');
    body.innerHTML = v4JasaSaldoHtml({
      mode: 'topup', selectedSrc: 'DANA', danaBal: 'Rp1.500.000', briBal: 'Rp2.000.000',
    }) + `
      <div class="sheet-scrim">
        <div class="sheet-box" style="height:auto;max-height:62%;border-radius:28px 28px 0 0;padding:14px 20px 22px;">
          <div class="sheet-handle"></div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
            <div style="font-size:21px;font-weight:800;color:#0F172A;">Kelola Sumber Dana</div>
            <span style="font-size:13.5px;font-weight:800;color:#0369A1;background:#E0F2FE;padding:5px 12px;border-radius:999px;">2 Aktif</span>
          </div>
          <div class="card" style="background:#F8FAFC;padding:14px 16px;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="font-size:17px;font-weight:800;">DANA (E-Wallet)</div>
              <div style="font-size:13.5px;color:#475569;">Saldo aktif siap transaksi</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:18px;font-weight:800;color:#0369A1;">Rp1.500.000</div>
              <div style="font-size:13px;font-weight:700;color:#0F766E;">+ Top-Up Modal</div>
            </div>
          </div>
          <div class="card" style="background:#F8FAFC;padding:14px 16px;margin-bottom:14px;display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="font-size:17px;font-weight:800;">BRI (BRILink)</div>
              <div style="font-size:13.5px;color:#475569;">Rekening agen utama</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:18px;font-weight:800;color:#0369A1;">Rp2.000.000</div>
              <div style="font-size:13px;font-weight:700;color:#0F766E;">+ Top-Up Modal</div>
            </div>
          </div>
          <div class="btn-primary" style="width:100%;text-align:center;padding:14px;background:#0369A1;color:#fff;font-size:17px;font-weight:800;">+ Tambah Sumber Saldo Baru</div>
        </div>
      </div>
    `;
    return;
  }

  // S04 & S05: Top-Up DANA Rp50.000 + Rp2.000 Tunai -> Saved
  if (t < S_START(6)) {
    const saved = t >= at(5, 0.45);
    setStepPill(saved ? 'Top-Up DANA Tersimpan' : 'Top-Up DANA Rp50rb');
    body.innerHTML = v4JasaSaldoHtml({
      mode: 'topup',
      selectedSrc: 'DANA',
      danaBal: saved ? 'Rp1.450.000' : 'Rp1.500.000',
      briBal: 'Rp2.000.000',
      principal: 'Rp50.000',
      admin: 'Rp2.000',
      cashAfter: 'Rp660.000',
      cashDelta: '+Rp52.000',
      srcAfter: 'Rp1.450.000',
      srcDelta: '-Rp50.000',
      labaDelta: '+Rp2.000',
    }) + (saved ? `
      <div style="position:absolute;left:20px;right:20px;bottom:20px;background:#0F172A;color:#fff;padding:14px 18px;border-radius:18px;box-shadow:0 14px 30px rgba(0,0,0,0.28);">
        <div style="font-size:15.5px;font-weight:800;color:#38BDF8;">&#10003; Top-Up DANA Rp50.000 Tersimpan</div>
        <div style="font-size:13.5px;color:#CBD5E1;margin-top:2px;">Kas Rp660.000 &bull; DANA Rp1.450.000 &bull; Laba Rp2.000</div>
      </div>
    ` : '');
    return;
  }

  // S06 & S07: Tarik Tunai DANA Rp100.000 + Rp3.000 -> Saved
  if (t < S_START(8)) {
    const saved = t >= at(7, 0.15);
    setStepPill(saved ? 'Tarik Tunai Tersimpan' : 'Tarik Tunai Rp100rb');
    body.innerHTML = v4JasaSaldoHtml({
      mode: 'tarik',
      selectedSrc: 'DANA',
      danaBal: saved ? 'Rp1.550.000' : 'Rp1.450.000',
      briBal: 'Rp2.000.000',
      principal: 'Rp100.000',
      admin: 'Rp3.000',
      cashAfter: 'Rp563.000',
      cashDelta: '-Rp97.000',
      srcAfter: 'Rp1.550.000',
      srcDelta: '+Rp100.000',
      labaDelta: '+Rp3.000',
    }) + (saved ? `
      <div style="position:absolute;left:20px;right:20px;bottom:20px;background:#0F172A;color:#fff;padding:14px 18px;border-radius:18px;box-shadow:0 14px 30px rgba(0,0,0,0.28);">
        <div style="font-size:15.5px;font-weight:800;color:#38BDF8;">&#10003; Tarik Tunai DANA Rp100.000 Tersimpan</div>
        <div style="font-size:13.5px;color:#CBD5E1;margin-top:2px;">Kas Rp563.000 &bull; DANA Rp1.550.000 &bull; Laba Rp5.000</div>
      </div>
    ` : '');
    return;
  }

  // S08: Transaksi Jasa Saldo Hari Ini (2) + Attribute Filter Bar
  setStepPill('Riwayat Jasa Saldo + Filter');
  const activeF = t >= at(8, 0.45) ? 'DANA' : 'Semua Sumber';
  body.innerHTML = v4JasaSaldoHtml({
    scrollHistory: true,
    historyRows: p3Hist,
    activeFilter: activeF,
  });
}
"""


# ==============================================================================
# PART 4 V4: 100% Consistent Kasir & Jasa UI + Paginated Kasbon Customers (3/hal)
# + Filtered Daily Kasbon Activity + Detail Bu Sari WA & Cicilan (8 sentences)
# ==============================================================================
PART4_V4_JS = """
const p4StoreItems = [
  { id: 'lele', name: 'Ikan Lele Segar', detail: '1 kg x Rp28.000', qtyText: '1', sub: 'Rp28.000' },
  { id: 'minyak', name: 'Minyak Goreng 1L', detail: '1 liter x Rp18.000', qtyText: '1', sub: 'Rp18.000' },
];

function v4KasbonTabHtml(opts) {
  const totalKasbon = opts.totalKasbon || 'Rp97.000';
  const buSariRem = opts.buSariRem || 'Rp97.000';
  const buSariNote = opts.buSariNote || '2 catatan aktif';
  const page = opts.page || 1;
  const activeFilter = opts.activeFilter || 'Semua';

  const page1 = [
    { init: 'B', name: 'Bu Sari', sub: buSariNote, amt: buSariRem, active: true },
    { init: 'P', name: 'Pak Dedi', sub: '1 catatan aktif', amt: 'Rp35.000', active: true },
    { init: 'T', name: 'Bu Tini', sub: 'Lunas / tidak ada tagihan', amt: 'Rp0', active: false },
  ];
  const page2 = [
    { init: 'H', name: 'Pak Hendra', sub: '1 catatan aktif', amt: 'Rp20.000', active: true },
    { init: 'R', name: 'Bu Rina', sub: 'Lunas / tidak ada tagihan', amt: 'Rp0', active: false },
  ];
  const rows = page === 1 ? page1 : page2;

  return `
    <div style="padding:12px 18px;display:flex;flex-direction:column;gap:12px;">
      <div class="card" style="background:#FEF3C7;border:1.5px solid #F59E0B !important;padding:15px 16px;display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="font-size:14.5px;font-weight:800;color:#92400E;">Total Kasbon Aktif</div>
          <div style="font-size:28px;font-weight:800;color:#92400E;letter-spacing:-0.4px;">${totalKasbon}</div>
        </div>
        <div class="btn-outline" style="padding:10px 16px;background:#fff;border:1.5px solid #F59E0B;color:#92400E;font-size:14.5px;font-weight:800;">+ Pelanggan</div>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div style="display:flex;align-items:center;gap:7px;font-size:17px;font-weight:800;color:#0F172A;">
          <span style="width:19px;height:19px;color:#92400E;display:inline-flex;">${V4_ICONS.users}</span>
          <span>Daftar Piutang Pelanggan (5)</span>
        </div>
        <span style="font-size:13px;font-weight:800;color:#92400E;background:#FEF3C7;padding:4px 11px;border-radius:999px;">Hal ${page} / 2</span>
      </div>

      <div class="card" style="background:#fff;overflow:hidden;">
        ${rows.map((r, idx) => `
          <div style="padding:12px 14px;display:flex;align-items:center;gap:11px;${idx > 0 ? 'border-top:1px solid #E2E8F0;' : ''}">
            <div style="width:40px;height:40px;border-radius:50%;background:${r.active ? '#FEF3C7' : '#E6F4F1'};color:${r.active ? '#92400E' : '#0F766E'};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:16px;">${r.init}</div>
            <div style="flex:1;">
              <div style="font-size:16.5px;font-weight:800;color:#0F172A;">${r.name}</div>
              <div style="font-size:13.5px;color:#475569;">${r.sub}</div>
            </div>
            <div style="font-size:16.5px;font-weight:800;color:${r.active ? '#92400E' : '#0F766E'};">${r.amt}</div>
          </div>
        `).join('')}
        <div class="v4-pager">
          <span class="v4-page-btn ${page===1 ? 'disabled' : 'active'}">&lsaquo; Prev</span>
          <span style="font-size:13.5px;font-weight:800;color:#475569;">Hal ${page} / 2 (3/halaman)</span>
          <span class="v4-page-btn ${page===2 ? 'disabled' : 'active'}">Next &rsaquo;</span>
        </div>
      </div>

      <div style="display:flex;align-items:center;gap:7px;font-size:17px;font-weight:800;color:#0F172A;margin-top:2px;">
        <span style="width:19px;height:19px;color:#92400E;display:inline-flex;">${V4_ICONS.receipt}</span>
        <span>Aktivitas Kasbon &amp; Cicilan Hari Ini</span>
      </div>

      <div class="v4-filter-wrap">
        <div class="v4-search-pill">${V4_ICONS.search}<span>Cari nama pelanggan atau nomor WA...</span></div>
        <div class="v4-chip-row">
          ${['Semua', 'Kasbon Toko', 'Kasbon Jasa', 'Cicilan', 'Belum Lunas'].map(c => `<div class="v4-fchip amber ${activeFilter===c ? 'active' : ''}">${c}</div>`).join('')}
        </div>
      </div>

      <div class="card" style="background:#fff;padding:13px 15px;display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="font-size:16px;font-weight:800;color:#0F172A;">Bu Sari &bull; Toko + Jasa Saldo</div>
          <div style="font-size:13.5px;color:#475569;">${buSariNote} &bull; Ketuk untuk detail/WA</div>
        </div>
        <span style="font-size:15px;font-weight:800;color:#92400E;background:#FEF3C7;padding:5px 11px;border-radius:999px;">${buSariRem}</span>
      </div>
    </div>
  `;
}

function renderScene(t) {
  const body = document.getElementById('phone-body');
  clearFx();

  // S01 & S02: IDENTICAL Kasir Toko & Checkout UI as Part 2 (Kasbon Bu Sari Rp45.000)
  if (t < S_START(3)) {
    setNav('kasir');
    setAppBarV4('Kasir Toko', 'Toko Syifa', 'kasir', '#0F766E', false);
    const inCheckout = t >= at(2, 0.32);
    setStepPill(inCheckout ? 'Kasbon Toko Bu Sari Rp45rb' : 'Kasir Toko (UI Konsisten)');
    body.innerHTML = v4KasirCatalogHtml({
      histCount: 1,
      qtyLele: 1,
      qtyMinyak: 1,
      cartItems: p4StoreItems,
      cartTotal: 'Rp46.000',
      cartSlide: 1,
    }) + (inCheckout ? v4CheckoutSheetHtml({
      method: 'kasbon',
      items: p4StoreItems,
      subtotal: 'Rp46.000',
      discount: '1.000',
      discountDisp: '-Rp1.000',
      total: 'Rp45.000',
      customer: 'Bu Sari',
      highlightDiscount: true,
    }) : '');
    return;
  }

  // S03 & S04: IDENTICAL Jasa Saldo Dropdown UI as Part 3 (Kasbon DANA Rp52.000)
  if (t < S_START(5)) {
    setNav('jasa');
    setAppBarV4('Jasa Saldo', 'Toko Syifa', 'jasa', '#0369A1', false);
    const saved = t >= S_START(4);
    setStepPill(saved ? 'Total Kasbon Rp97rb' : 'Jasa Saldo (UI Konsisten)');
    body.innerHTML = v4JasaSaldoHtml({
      mode: 'topup',
      selectedSrc: 'DANA',
      danaBal: saved ? 'Rp1.500.000' : 'Rp1.550.000',
      briBal: 'Rp2.000.000',
      principal: 'Rp50.000',
      admin: 'Rp2.000',
      payMethod: 'kasbon',
      customer: 'Bu Sari',
      cashAfter: 'Rp563.000',
      cashDelta: 'Rp0',
      srcAfter: 'Rp1.500.000',
      srcDelta: '-Rp50.000',
      labaDelta: '+Rp2.000',
    }) + (saved ? `
      <div style="position:absolute;left:20px;right:20px;bottom:20px;background:#0F172A;color:#fff;padding:14px 18px;border-radius:18px;box-shadow:0 14px 30px rgba(0,0,0,0.28);">
        <div style="font-size:15.5px;font-weight:800;color:#FCD34D;">&#10003; Kasbon Jasa DANA Rp52.000 Tersimpan</div>
        <div style="font-size:13.5px;color:#CBD5E1;margin-top:2px;">Total Kasbon Bu Sari: <strong>Rp97.000</strong> &bull; Laba Jasa Rp7.000</div>
      </div>
    ` : '');
    return;
  }

  // S05 & S06: Tab Kasbon with Pagination (Hal 1 / 2) + Daily Activity Filter Bar
  setNav('kasbon');
  setAppBarV4('Kasbon', 'Toko Syifa', 'kasbon', '#92400E', false);
  if (t < S_START(7)) {
    const inFilter = t >= S_START(6);
    setStepPill(inFilter ? 'Filter Aktivitas Kasbon Harian' : 'Pagination Pelanggan (3/hal)');
    body.innerHTML = v4KasbonTabHtml({
      totalKasbon: 'Rp97.000',
      buSariRem: 'Rp97.000',
      page: 1,
      activeFilter: inFilter ? 'Belum Lunas' : 'Semua',
    });
    if (!inFilter) {
      showCallout(540, 1340, 'Pagination 3 pelanggan/hal agar aktivitas harian tetap terlihat');
    } else {
      showCallout(540, 1340, 'Filter pencarian, jenis, status lunas, dan tanggal');
    }
    return;
  }

  // S07: Detail Bu Sari + Kirim Pengingat WA
  if (t < S_START(8)) {
    const waSent = t >= at(7, 0.55);
    setStepPill(waSent ? 'Pengingat WA Siap Kirim' : 'Detail Kasbon Bu Sari');
    body.innerHTML = v4KasbonTabHtml({ totalKasbon: 'Rp97.000', buSariRem: 'Rp97.000' }) + `
      <div class="sheet-scrim">
        <div class="sheet-box" style="height:auto;max-height:66%;border-radius:28px 28px 0 0;padding:14px 20px 22px;">
          <div class="sheet-handle"></div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
            <div>
              <div style="font-size:21px;font-weight:800;color:#0F172A;">Detail Kasbon: Bu Sari</div>
              <div style="font-size:14px;color:#475569;">WA: 0812-3456-7890 &bull; Total Rp97.000</div>
            </div>
          </div>
          <div class="card" style="background:#F8FAFC;padding:12px 14px;margin-bottom:8px;display:flex;justify-content:space-between;">
            <div><strong>Kasbon Kasir Toko</strong><div style="font-size:13px;color:#64748B;">Lele 1kg, Minyak 1L (-Diskon Rp1rb)</div></div>
            <strong style="color:#92400E;">Rp45.000</strong>
          </div>
          <div class="card" style="background:#F8FAFC;padding:12px 14px;margin-bottom:14px;display:flex;justify-content:space-between;">
            <div><strong>Kasbon Jasa Saldo</strong><div style="font-size:13px;color:#64748B;">Top-Up DANA Rp50rb + Admin Rp2rb</div></div>
            <strong style="color:#92400E;">Rp52.000</strong>
          </div>
          <div style="display:flex;gap:10px;">
            <div class="btn-outline" style="flex:1;text-align:center;padding:13px;border:1.8px solid #16A34A;background:${waSent ? '#DCFCE7' : '#fff'};color:#15803D;font-size:15px;font-weight:800;">${waSent ? '&#10003; Pesan WA Dibuka' : 'Kirim Pengingat WA'}</div>
            <div class="btn-primary" style="flex:1;text-align:center;padding:13px;background:#92400E;color:#fff;font-size:15px;font-weight:800;">Bayar Cicil</div>
          </div>
        </div>
      </div>
    `;
    return;
  }

  // S08: Bayar Cicil Rp47.000 Tunai -> Sisa Rp50.000, Kas Tunai Rp610.000
  const paid = t >= at(8, 0.50);
  setStepPill(paid ? 'Sisa Rp50rb • Kas Rp610rb' : 'Bayar Cicilan Rp47.000');
  body.innerHTML = v4KasbonTabHtml({
    totalKasbon: paid ? 'Rp50.000' : 'Rp97.000',
    buSariRem: paid ? 'Rp50.000' : 'Rp97.000',
    buSariNote: paid ? 'Sisa Rp50.000 setelah cicil Rp47rb' : '2 catatan aktif',
  }) + (!paid ? `
    <div class="sheet-scrim">
      <div class="sheet-box" style="height:auto;max-height:56%;border-radius:28px 28px 0 0;padding:14px 20px 22px;">
        <div class="sheet-handle"></div>
        <div style="font-size:21px;font-weight:800;margin-bottom:10px;">Bayar Cicilan &bull; Bu Sari</div>
        <div class="card" style="background:#FEF3C7;padding:12px 14px;margin-bottom:10px;display:flex;justify-content:space-between;">
          <span style="color:#92400E;font-weight:700;">Total Tagihan</span><strong style="color:#92400E;font-size:18px;">Rp97.000</strong>
        </div>
        <div class="card" style="background:#F8FAFC;padding:12px 14px;margin-bottom:12px;">
          <div style="font-size:12.5px;color:#64748B;font-weight:700;">Nominal Cicilan (Tunai)</div>
          <div style="font-size:21px;font-weight:800;color:#0F766E;">Rp 47.000</div>
        </div>
        <div class="btn-primary" style="width:100%;text-align:center;padding:14px;background:#0F766E;color:#fff;font-size:17px;font-weight:800;">Simpan Cicilan Rp47.000</div>
      </div>
    </div>
  ` : `
    <div style="position:absolute;left:20px;right:20px;bottom:20px;background:#0F172A;color:#fff;padding:15px 18px;border-radius:18px;box-shadow:0 14px 30px rgba(0,0,0,0.28);">
      <div style="font-size:15.5px;font-weight:800;color:#5EEAD4;">&#10003; Cicilan Rp47.000 Tersimpan</div>
      <div style="font-size:13.5px;color:#CBD5E1;margin-top:2px;">Sisa Kasbon: <strong>Rp50.000</strong> &bull; Kas Tunai: <strong>Rp610.000</strong></div>
    </div>
  `);
}
"""


def build_v4_html(part_num, ep_badge, bumper_title, bumper_sub, timing_entry, scene_js, dual_phone=False):
    timing_json = json.dumps(
        {
            "duration": timing_entry["total_duration"],
            "words": timing_entry["word_timings"],
            "sentences": timing_entry["sentences"],
        },
        ensure_ascii=False,
    )
    js = v3.COMMON_JS.replace("__TIMING_JSON__", timing_json) + "\n" + V4_SHARED_COMPONENTS_JS + "\n" + scene_js

    dual_block = ""
    if dual_phone:
        dual_block = """
  <div id="dual-phone-wrap" class="dual-phone-wrap" style="display:none;">
    <div class="mini-phone"><div class="mini-screen" id="mini-hp1"></div></div>
    <div class="mini-phone"><div class="mini-screen" id="mini-hp2"></div></div>
  </div>
"""

    svg_store = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l1.5-5h15L21 9"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v8h14v-8"/></svg>'
    svg_wallet = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="M16 12h4"/><circle cx="16" cy="12" r="1"/></svg>'
    svg_scan = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7V5a1 1 0 0 1 1-1h2"/><path d="M17 4h2a1 1 0 0 1 1 1v2"/><path d="M20 17v2a1 1 0 0 1-1 1h-2"/><path d="M7 20H5a1 1 0 0 1-1-1v-2"/><line x1="5" y1="12" x2="19" y2="12"/></svg>'
    svg_receipt = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3v18l3-2 2 2 2-2 2 2 2-2 3 2V3z"/><line x1="9" y1="8" x2="15" y2="8"/><line x1="9" y1="12" x2="15" y2="12"/></svg>'
    svg_chart = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><rect x="7" y="12" width="3" height="6" rx="1"/><rect x="12" y="8" width="3" height="10" rx="1"/><rect x="17" y="5" width="3" height="13" rx="1"/></svg>'

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<title>POS-Syifa V4 Part {part_num}</title>
<style>{v3.BASE_CSS}\n{V4_SOFT_TACTILE_CSS}</style>
</head>
<body>
<div class="stage">
  <div class="top-progress-track"><div class="top-progress-fill" id="top-progress-fill"></div></div>

  <div class="episode-header">
    <div class="ep-badge"><span class="ep-dot"></span><span>{ep_badge}</span></div>
    <div class="ep-step-pill" id="ep-step-pill">POS-Syifa V4</div>
  </div>

  <div class="phone-wrap" id="single-phone-wrap">
    <div class="phone-screen">
      <div class="status-bar">
        <span>09:15</span>
        <span>5G &bull; 98%</span>
      </div>
      <div class="app-bar">
        <div class="ab-left">
          <div class="ab-icon-box" id="ab-icon-box">{svg_store}</div>
          <div>
            <div class="app-bar-title" id="ab-title">Kasir Toko</div>
            <div class="app-bar-sub" id="ab-sub">Toko Syifa</div>
          </div>
        </div>
        <div class="app-bar-actions">
          <div class="conn-pill" id="conn-pill"><span class="conn-dot"></span><span id="conn-text">Online</span></div>
          <div class="gear-btn" id="ab-gear" style="display:none;" title="Pengaturan Toko">&#9881;</div>
        </div>
      </div>

      <div class="phone-body" id="phone-body"></div>

      <div class="bottom-nav">
        <div class="nav-item active teal" data-tab="kasir" data-color="teal"><div class="nav-icon-pill">{svg_store}</div><span>Kasir Toko</span></div>
        <div class="nav-item" data-tab="jasa" data-color="sky"><div class="nav-icon-pill">{svg_wallet}</div><span>Jasa Saldo</span></div>
        <div class="nav-scan-btn" id="nav-scan-btn">{svg_scan}<span>SCAN</span></div>
        <div class="nav-item" data-tab="kasbon" data-color="amber"><div class="nav-icon-pill">{svg_receipt}</div><span>Kasbon</span></div>
        <div class="nav-item" data-tab="laporan" data-color="slate"><div class="nav-icon-pill">{svg_chart}</div><span>Laporan</span></div>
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


def main():
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    specs = [
        ("part1", 1, "PART 1 / 5", "Pengaturan Toko & Katalog", "Identitas Toko, Printer 58mm, Produk & FEFO", v3.PART1_JS, False),
        ("part2", 2, "PART 2 / 5", "Kasir Toko V4", "Scan Tengah, Keranjang Slide-Up, Diskon & Filter Riwayat", PART2_V4_JS, False),
        ("part3", 3, "PART 3 / 5", "Jasa Saldo V4", "Dropdown Sumber Dana, Kelola Sumber & Filter Riwayat", PART3_V4_JS, False),
        ("part4", 4, "PART 4 / 5", "Kasbon Terpadu V4", "Menu Konsisten, Pagination Pelanggan & Filter Harian", PART4_V4_JS, False),
        ("part5", 5, "PART 5 / 5", "Sync 2 HP, Laporan & Struk", "Offline ke Online, Tutup Kas & Printer Bluetooth 58mm", v3.PART5_JS, True),
    ]
    for key, num, badge, title, sub, js_code, dual in specs:
        entry = timings[key]
        html = build_v4_html(num, badge, title, sub, entry, js_code, dual_phone=dual)
        out = COMP_DIR / f"{entry['slug']}.html"
        out.write_text(html, encoding="utf-8")
        print(f"WROTE {out} ({len(html):,} bytes, dur={entry['total_duration']}s)")


if __name__ == "__main__":
    main()
