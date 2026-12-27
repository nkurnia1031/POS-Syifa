#!/usr/bin/env python3
"""Generate 6 standalone 1080x1920 60fps Hybrid 08+05 HTML compositions with smooth deterministic tweens."""
import json
from pathlib import Path

ROOT = Path("/working_dir/c_c0433bea886374e9/POS-Syifa")
TIMINGS = json.loads((ROOT / "video-demo/assets/timings_v5.json").read_text(encoding="utf-8"))
COMP_DIR = ROOT / "video-demo/compositions"
COMP_DIR.mkdir(parents=True, exist_ok=True)

EP_FILES = {
    "ep1": ("v5_ep1_profil_produk_restok_harga.html", "EP 1 / 6"),
    "ep2": ("v5_ep2_kasir_scan_nominal_bebas_struk.html", "EP 2 / 6"),
    "ep3": ("v5_ep3_jasa_saldo_dropdown_kelola_filter.html", "EP 3 / 6"),
    "ep4": ("v5_ep4_kasbon_pagination_wa_cicil.html", "EP 4 / 6"),
    "ep5": ("v5_ep5_produk_basi_kerugian_jejak.html", "EP 5 / 6"),
    "ep6": ("v5_ep6_laporan_grafis_top5_audit_cloud.html", "EP 6 / 6"),
}

BASE_CSS = """
:root {
  --teal: #0F766E;
  --teal-soft: #E6F4F2;
  --sky: #0369A1;
  --sky-soft: #E0F2FE;
  --amber: #92400E;
  --amber-soft: #FEF3C7;
  --slate: #0F172A;
  --ink: #0F172A;
  --muted: #64748B;
  --canvas: #F8FAFC;
  --white: #FFFFFF;
  --line: #E2E8F0;
  --danger: #DC2626;
  --danger-soft: #FEE2E2;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px; height: 1920px; overflow: hidden;
  font-family: -apple-system, BlinkMacSystemFont, "Plus Jakarta Sans", "Segoe UI", Roboto, sans-serif;
  background: radial-gradient(circle at 20% 10%, #132A2E 0%, #0B141A 55%, #070C10 100%);
  color: var(--ink);
  -webkit-font-smoothing: antialiased;
}
.stage {
  width: 1080px; height: 1920px; position: relative;
  display: flex; flex-direction: column; align-items: center;
  padding: 36px 40px 44px;
}
.progress-track {
  position: absolute; top: 0; left: 0; right: 0; height: 8px;
  background: rgba(255,255,255,0.10);
}
.progress-fill { height: 100%; width: 0%; background: #2DD4BF; }

.hud-top {
  width: 960px; display: flex; align-items: center; justify-content: space-between;
  margin-bottom: 22px;
}
.ep-pill {
  display: inline-flex; align-items: center; gap: 12px;
  padding: 12px 24px; border-radius: 999px;
  background: rgba(15, 23, 42, 0.78);
  border: 2px solid rgba(45, 212, 191, 0.45);
  color: #F8FAFC; font-size: 24px; font-weight: 800; letter-spacing: 0.04em;
}
.ep-dot { width: 14px; height: 14px; border-radius: 50%; background: #2DD4BF; }
.step-pill {
  padding: 12px 24px; border-radius: 999px;
  background: rgba(15, 23, 42, 0.78);
  border: 2px solid rgba(255,255,255,0.22);
  color: #E2E8F0; font-size: 23px; font-weight: 700;
}

/* Phone Frame (760 x 1460 crisp 9:16 inner device) */
.phone {
  width: 760px; height: 1460px;
  background: var(--canvas);
  border-radius: 62px;
  border: 14px solid #0F172A;
  box-shadow: 0 36px 90px rgba(0, 0, 0, 0.55), 0 0 0 2px rgba(255,255,255,0.12);
  overflow: hidden;
  display: flex; flex-direction: column;
  position: relative;
}
.statusbar {
  height: 54px; padding: 12px 34px 0;
  display: flex; align-items: center; justify-content: space-between;
  font-size: 22px; font-weight: 800; background: var(--white);
  flex-shrink: 0; z-index: 30;
}
.notch { width: 140px; height: 28px; border-radius: 999px; background: #0F172A; }

/* Top-Tab Hybrid 08+05 with sliding indicator */
.top-tabs {
  position: relative;
  display: grid; grid-template-columns: repeat(4, 1fr);
  background: var(--white); border-bottom: 3.5px solid var(--slate);
  padding: 10px 14px 0; flex-shrink: 0; z-index: 25;
}
.ttab {
  display: inline-flex; align-items: center; justify-content: center; gap: 9px;
  padding: 14px 6px 16px; font-size: 23px; font-weight: 800; color: var(--muted);
}
.ttab svg { width: 25px; height: 25px; flex-shrink: 0; }
.ttab.act-teal { color: var(--teal); }
.ttab.act-sky { color: var(--sky); }
.ttab.act-amber { color: var(--amber); }
.ttab.act-slate { color: var(--slate); }
.tab-slider {
  position: absolute; bottom: 0; left: 14px;
  width: calc((100% - 28px) / 4); height: 6px;
  border-radius: 6px 6px 0 0; background: var(--teal);
}

/* Viewport layers for smooth push/pop & modal tweens */
.viewport {
  flex: 1; position: relative; overflow: hidden;
  background: var(--canvas);
}
.layer {
  position: absolute; inset: 0;
  display: flex; flex-direction: column;
  background: var(--canvas);
  will-change: transform, opacity;
}
.scroll-area {
  flex: 1; padding: 20px 24px;
  display: flex; flex-direction: column; gap: 16px;
  overflow: hidden;
}
.thumb-dock {
  background: var(--white); border-top: 3.5px solid var(--slate);
  padding: 16px 22px 22px; display: flex; gap: 14px; align-items: center;
  flex-shrink: 0;
}

/* Hybrid 08+05 Neo-Brutalism Lite Primitives */
.card {
  background: var(--white); border: 3.5px solid var(--slate);
  border-radius: 24px; padding: 18px 20px;
  box-shadow: 6px 6px 0 var(--slate);
}
.card-flat {
  background: var(--white); border: 3px solid var(--slate);
  border-radius: 20px; padding: 14px 18px;
}
.inp {
  background: var(--white); border: 3.5px solid var(--slate);
  border-radius: 18px; padding: 13px 18px;
}
.pill {
  border: 3px solid var(--slate); background: var(--white);
  border-radius: 999px; padding: 7px 16px;
  font-size: 20px; font-weight: 800; color: var(--ink);
  box-shadow: 3px 3px 0 var(--slate);
  display: inline-flex; align-items: center; gap: 7px;
  white-space: nowrap; flex-shrink: 0;
}
.pill svg { width: 20px; height: 20px; flex-shrink: 0; }
.btn-solid {
  border: 3.5px solid var(--slate); border-radius: 20px;
  padding: 16px 22px; font-weight: 800; font-size: 22px;
  color: var(--white); text-align: center;
  box-shadow: 5px 5px 0 var(--slate);
  display: inline-flex; align-items: center; justify-content: center; gap: 10px;
  white-space: nowrap;
}
.btn-solid svg { width: 24px; height: 24px; flex-shrink: 0; }
.step {
  width: 44px; height: 44px; border-radius: 13px;
  border: 3px solid var(--slate); background: var(--white);
  display: inline-flex; align-items: center; justify-content: center;
  font-size: 26px; font-weight: 800;
  box-shadow: 3px 3px 0 var(--slate);
}
.step.plus { background: var(--teal); color: var(--white); }

/* Bottom Sheet Modal Layer */
.modal-scrim {
  position: absolute; inset: 0; z-index: 40;
  display: flex; flex-direction: column; justify-content: flex-end;
  pointer-events: none;
}
.sheet-modal {
  background: var(--white); border-top: 4.5px solid var(--slate);
  border-radius: 38px 38px 0 0; padding: 20px 26px 28px;
  display: flex; flex-direction: column; gap: 15px;
  box-shadow: 0 -16px 40px rgba(15, 23, 42, 0.22);
}
.drag-bar { width: 82px; height: 9px; border-radius: 999px; background: #94A3B8; margin: 0 auto 4px; }

/* Utilities */
.ic { width: 24px; height: 24px; display: inline-block; flex-shrink: 0; }
.ic-sm { width: 20px; height: 20px; display: inline-block; flex-shrink: 0; }
.row { display: flex; align-items: center; }
.between { display: flex; align-items: center; justify-content: space-between; }
.gap8 { gap: 8px; }
.gap12 { gap: 12px; }
.bold { font-weight: 800; }
.semi { font-weight: 700; }
.muted { color: var(--muted); font-size: 20px; }
.num { font-variant-numeric: tabular-nums; }
.teal { color: var(--teal); }
.sky { color: var(--sky); }
.amber { color: var(--amber); }
.danger { color: var(--danger); }

.receipt-paper {
  background: #FFFFFF; border: 3.5px dashed var(--slate);
  border-radius: 20px; padding: 18px 22px;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 20px; line-height: 1.5;
}

/* Bottom synced captions */
.caption-wrap {
  width: 960px; margin-top: 26px; min-height: 112px;
  display: flex; align-items: center; justify-content: center;
}
.caption-box {
  background: rgba(15, 23, 42, 0.90);
  border: 2.5px solid rgba(255,255,255,0.16);
  border-radius: 26px; padding: 18px 30px;
  color: #F8FAFC; font-size: 31px; font-weight: 800;
  text-align: center; line-height: 1.35;
  box-shadow: 0 14px 36px rgba(0,0,0,0.35);
}
.caption-box .hi { color: #FACC15; }
"""

SHARED_JS = r"""
const IC = {
  store: '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l2-5h14l2 5"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v8h14v-8"/></svg>',
  wallet: '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="M16 12h4"/></svg>',
  scan: '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 7V5a1 1 0 0 1 1-1h2M20 7V5a1 1 0 0 0-1-1h-2M4 17v2a1 1 0 0 0 1 1h2M20 17v2a1 1 0 0 1-1 1h-2M5 12h14"/></svg>',
  receipt: '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2V3z"/><path d="M9 8h6M9 12h6M9 16h4"/></svg>',
  chart: '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
  search: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>',
  chev: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 9l6 6 6-6"/></svg>',
  grid: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>',
  list: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>',
  trash: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/></svg>',
  printer: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M6 9V3h12v6"/><rect x="4" y="9" width="16" height="8" rx="2"/><path d="M6 14h12v7H6z"/></svg>',
  wa: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-5.1A8.5 8.5 0 1 1 21 11.5z"/></svg>',
  sliders: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M4 7h16M7 12h10M10 17h4"/></svg>',
  sync: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M20 11a8 8 0 0 0-14-5M4 5v4h4M4 13a8 8 0 0 0 14 5M20 19v-4h-4"/></svg>',
  user: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><circle cx="12" cy="8" r="4"/><path d="M4 20a8 8 0 0 1 16 0"/></svg>',
  phone: '<svg class="ic-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><rect x="6" y="2" width="12" height="20" rx="2"/><path d="M12 18h.01"/></svg>'
};

const clamp = (x, a=0, b=1) => Math.max(a, Math.min(b, x));
const easeOutCubic = x => 1 - Math.pow(1 - clamp(x), 3);
const easeInOutCubic = x => { const t = clamp(x); return t < 0.5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2; };
const easeOutBack = x => { const t = clamp(x), c1 = 1.70158, c3 = c1 + 1; return 1 + c3*Math.pow(t - 1, 3) + c1*Math.pow(t - 1, 2); };
const prog = (t, t0, dur) => clamp((t - t0) / Math.max(0.001, dur));
const tapScale = (t, tTap, dur=0.18) => {
  const p = prog(t, tTap, dur);
  if (p <= 0 || p >= 1) return 1;
  return 1 - 0.045 * Math.sin(p * Math.PI);
};

function setTopTab(tabPos, activeName) {
  const tabs = document.querySelectorAll('.ttab');
  const colors = ['#0F766E', '#0369A1', '#92400E', '#0F172A'];
  const cls = ['act-teal', 'act-sky', 'act-amber', 'act-slate'];
  const names = ['toko', 'saldo', 'kasbon', 'laporan'];
  tabs.forEach((el, idx) => {
    el.classList.remove('act-teal', 'act-sky', 'act-amber', 'act-slate');
    if (names[idx] === activeName) el.classList.add(cls[idx]);
  });
  const slider = document.getElementById('tabSlider');
  if (slider) {
    slider.style.transform = `translateX(${tabPos * 100}%)`;
    const ci = Math.round(clamp(tabPos, 0, 3));
    slider.style.background = colors[ci];
  }
}

function updateCaption(t) {
  const words = DATA.words || [];
  const box = document.getElementById('captionBox');
  if (!words.length) { box.style.opacity = '0'; return; }
  let activeIdx = -1;
  for (let i = 0; i < words.length; i++) {
    if (t >= words[i].s && t <= words[i].e + 0.12) { activeIdx = i; break; }
  }
  if (activeIdx < 0) {
    box.style.opacity = '0';
    return;
  }
  box.style.opacity = '1';
  const chunkSize = 7;
  const start = Math.floor(activeIdx / chunkSize) * chunkSize;
  const slice = words.slice(start, start + chunkSize);
  box.innerHTML = slice.map((w, j) =>
    (start + j === activeIdx) ? `<span class="hi">${w.w}</span>` : w.w
  ).join(' ');
}

function tokoSubTabs(active) {
  return `
    <div class="row gap8">
      <span class="pill" style="${active==='katalog'?'background:var(--teal);color:#fff;':''}">Katalog</span>
      <span class="pill" style="${active==='riwayat'?'background:var(--teal);color:#fff;':''}">Riwayat</span>
      <span class="pill" style="${active==='produk'?'background:var(--teal);color:#fff;':''}">Produk</span>
    </div>
  `;
}

function modalWrap(innerHtml, pOpen) {
  const e = easeOutCubic(pOpen);
  if (e <= 0.005) return '';
  const y = (1 - e) * 100;
  return `
    <div class="modal-scrim" style="background:rgba(15,23,42,${(0.52 * e).toFixed(3)});">
      <div class="sheet-modal" style="transform:translateY(${y.toFixed(2)}%);">
        <div class="drag-bar"></div>
        ${innerHtml}
      </div>
    </div>
  `;
}

function pushLayerWrap(baseHtml, pushHtml, pPush) {
  const e = easeOutCubic(pPush);
  if (e <= 0.005) return `<div class="layer">${baseHtml}</div>`;
  const xIn = (1 - e) * 100;
  const xOut = -18 * e;
  return `
    <div class="layer" style="transform:translateX(${xOut.toFixed(2)}%);opacity:${(1 - 0.25*e).toFixed(3)};">${baseHtml}</div>
    <div class="layer" style="transform:translateX(${xIn.toFixed(2)}%);box-shadow:-18px 0 40px rgba(15,23,42,0.25);">${pushHtml}</div>
  `;
}
"""

EP_RENDERERS = {
"ep1": r"""
function renderScene(t) {
  const S = DATA.scenes;
  const s0 = S[0].start, s1 = S[1].start, s2 = S[2].start, s3 = S[3].start, s4 = S[4].start;
  const vp = document.getElementById('viewport');
  const pill = document.getElementById('stepPill');

  // Helper screens
  const settingsHtml = (pTap) => `
    <div class="scroll-area">
      <div class="between"><span class="bold" style="font-size:26px;">Profil Kasir &amp; Perangkat</span><span class="pill teal" style="background:var(--teal-soft);">Aktif</span></div>
      <div class="card" style="display:flex;flex-direction:column;gap:14px;">
        <div class="bold" style="font-size:22px;">${IC.user} Akun Kasir Aktif</div>
        <div class="row gap12">
          <span class="pill" style="background:var(--teal);color:#fff;transform:scale(${tapScale(t, s0+2.4).toFixed(3)});">Syifa (Pemilik)</span>
          <span class="pill">Kasir 2 (Shift Sore)</span>
        </div>
        <div class="inp between"><span class="muted">PIN Ganti Kasir</span><span class="bold num" style="font-size:24px;">&bull;&bull;&bull;&bull;</span></div>
      </div>
      <div class="card" style="display:flex;flex-direction:column;gap:12px;">
        <div class="bold" style="font-size:22px;">${IC.phone} Identitas Device (Cloud Sync)</div>
        <div class="inp between"><span class="bold" style="font-size:23px;">HP 1 Utama (Meja Depan)</span><span class="teal bold" style="font-size:20px;">Aktif</span></div>
        <div class="muted">Server POS-Syifa &middot; Auto-Sync otomatis saat online</div>
      </div>
      <div class="card between" style="margin-top:auto;background:var(--teal-soft);">
        <div><div class="bold" style="font-size:23px;">${IC.printer} RPP02N Thermal 58mm</div><div class="muted">Bluetooth &middot; Auto-preview pasca jual</div></div>
        <span class="pill teal" style="background:#fff;">Terhubung</span>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Pengaturan Siap Digunakan</div></div>
  `;

  const produkListHtml = (isList, filterBasi) => {
    const items = filterBasi
      ? [
          { n:'Kangkung Segar', p:'Rp5.000/ikat', s:'15 ikat', tag:'Exp +2h', bg:'var(--amber-soft)', fg:'var(--amber)' },
          { n:'Bawang Merah', p:'Rp40.000/kg', s:'5.0 kg', tag:'Exp +5h', bg:'var(--amber-soft)', fg:'var(--amber)' }
        ]
      : [
          { n:'Beras 5 kg', p:'Rp68.000', s:'12 pcs', tag:'Terlaris', bg:'var(--teal-soft)', fg:'var(--teal)' },
          { n:'Minyak Goreng 1L', p:'Rp17.000', s:'6 Liter', tag:'FEFO', bg:'var(--sky-soft)', fg:'var(--sky)' },
          { n:'Bawang Merah', p:'Rp40.000/kg', s:'5.0 kg', tag:'Exp +5h', bg:'var(--amber-soft)', fg:'var(--amber)' },
          { n:'Indomie Goreng', p:'Rp3.500', s:'48 pcs', tag:'Jajanan', bg:'#F1F5F9', fg:'var(--ink)' }
        ];
    const body = isList
      ? `<div style="display:flex;flex-direction:column;gap:14px;">${items.map(i=>`
          <div class="card between">
            <div><div class="bold" style="font-size:23px;">${i.n}</div><div class="muted">Stok ${i.s} &middot; ${i.tag}</div></div>
            <div class="bold teal num" style="font-size:23px;">${i.p}</div>
          </div>`).join('')}</div>`
      : `<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">${items.map(i=>`
          <div class="card">
            <span class="pill" style="background:${i.bg};color:${i.fg};font-size:17px;">${i.tag}</span>
            <div class="bold" style="font-size:23px;margin-top:10px;">${i.n}</div>
            <div class="bold teal num" style="font-size:22px;margin-top:4px;">${i.p}</div>
            <div class="muted" style="margin-top:4px;">Stok ${i.s}</div>
          </div>`).join('')}</div>`;
    return `
      <div class="scroll-area">
        <div class="between">
          ${tokoSubTabs('produk')}
          <div class="row gap8">
            <span class="pill" style="${!isList?'background:var(--teal);color:#fff;':''}">${IC.grid} Grid</span>
            <span class="pill" style="${isList?'background:var(--teal);color:#fff;':''}">${IC.list} List</span>
          </div>
        </div>
        <div class="inp row gap12">${IC.search}<span class="muted">Cari nama produk atau SKU...</span></div>
        <div class="row gap8">
          <span class="pill" style="${!filterBasi?'background:var(--teal);color:#fff;':''}">Semua (24)</span>
          <span class="pill">Sembako</span>
          <span class="pill" style="${filterBasi?'background:var(--amber);color:#fff;':'background:var(--amber-soft);color:var(--amber);'}">Hampir Basi (2)</span>
        </div>
        ${body}
      </div>
      <div class="thumb-dock">
        <div class="btn-solid" style="background:var(--danger);">${IC.trash} Catat Basi</div>
        <div class="btn-solid" style="flex:1;background:var(--teal);">+ Tambah Produk Baru</div>
      </div>
    `;
  };

  const formKangkungHtml = () => `
    <div class="scroll-area">
      <div class="bold" style="font-size:26px;">&lsaquo; Tambah Produk Baru</div>
      <div class="card" style="display:flex;flex-direction:column;gap:14px;">
        <div class="inp"><div class="muted" style="font-size:17px;">Nama Produk</div><div class="bold" style="font-size:24px;">Kangkung Segar</div></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="inp"><div class="muted" style="font-size:17px;">Harga Modal</div><div class="bold num" style="font-size:23px;">Rp3.000</div></div>
          <div class="inp"><div class="muted" style="font-size:17px;">Harga Jual</div><div class="bold teal num" style="font-size:23px;">Rp5.000</div></div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="inp"><div class="muted" style="font-size:17px;">Kategori</div><div class="bold" style="font-size:22px;">Sayuran</div></div>
          <div class="inp"><div class="muted" style="font-size:17px;">Satuan</div><div class="bold" style="font-size:22px;">ikat</div></div>
        </div>
        <div class="card-flat between" style="background:var(--teal-soft);">
          <span class="bold teal" style="font-size:21px;">Produk Segar &middot; Pantau FEFO</span>
          <span class="pill" style="background:var(--teal);color:#fff;">2 Hari</span>
        </div>
      </div>
      <div class="card" style="background:var(--sky-soft);">
        <div class="between"><span class="bold sky" style="font-size:22px;">Batch FEFO Awal</span><span class="pill sky">+15 ikat</span></div>
        <div class="inp between" style="margin-top:10px;"><span class="muted">Kedaluwarsa</span><span class="bold num" style="font-size:22px;">29 Des 2026</span></div>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--teal);">Simpan Produk &amp; Batch FEFO</div></div>
  `;

  const detailMinyakHtml = (stokL, sellPrice) => `
    <div class="scroll-area">
      <div class="between"><span class="bold" style="font-size:26px;">&lsaquo; Minyak Goreng 1L</span><span class="pill sky" style="background:var(--sky-soft);">FEFO Aktif</span></div>
      <div class="card">
        <div class="between">
          <div><div class="muted">Harga Jual / Modal</div><div class="bold teal num" style="font-size:27px;">${sellPrice} <span class="muted">/ Rp15.800</span></div></div>
          <div style="text-align:right;"><div class="muted">Stok Aktif</div><div class="bold num" style="font-size:28px;">${stokL}</div></div>
        </div>
        <div class="row gap8" style="margin-top:14px;">
          <span class="pill teal" style="background:var(--teal-soft);">Margin +14%</span>
          <span class="pill sky" style="background:var(--sky-soft);">Riwayat Harga &rsaquo;</span>
        </div>
      </div>
      <div class="card" style="flex:1;display:flex;flex-direction:column;gap:12px;">
        <div class="bold" style="font-size:22px;">Batch Stok FEFO</div>
        <div class="between" style="padding-bottom:10px;border-bottom:2px solid var(--line);">
          <div><div class="semi" style="font-size:21px;">Batch #B08 (Lama)</div><div class="muted">Exp: 12 Mar 2027</div></div>
          <span class="bold num" style="font-size:22px;">6 Liter</span>
        </div>
        ${stokL === '24 Liter' ? `<div class="between" style="background:var(--teal-soft);padding:12px;border-radius:14px;">
          <div><div class="bold teal" style="font-size:21px;">Batch #B14 (Baru Masuk)</div><div class="muted">Exp: 30 Jun 2027 &middot; Agen Jaya</div></div>
          <span class="bold teal num" style="font-size:22px;">+18 Liter</span>
        </div>` : ''}
      </div>
    </div>
    <div class="thumb-dock">
      <div class="btn-solid" style="background:var(--danger);">${IC.trash} Basi</div>
      <div class="btn-solid" style="flex:1;background:var(--teal);">+ Restok Batch FEFO</div>
    </div>
  `;

  const restokModalInner = `
    <div class="between"><span class="bold teal" style="font-size:25px;">+ Tambah Stok / Restok FEFO</span><span class="muted">Syifa &middot; HP 1</span></div>
    <div class="inp between"><div><div class="muted" style="font-size:17px;">Produk Dipilih</div><div class="bold" style="font-size:22px;">Minyak Goreng 1L (Stok: 6 L)</div></div>${IC.chev}</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
      <div class="inp"><div class="muted" style="font-size:17px;">Qty Masuk</div><div class="bold teal num" style="font-size:24px;">+18 Liter</div></div>
      <div class="inp"><div class="muted" style="font-size:17px;">Harga Modal / L</div><div class="bold num" style="font-size:24px;">Rp15.800</div></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
      <div class="inp"><div class="muted" style="font-size:17px;">Kedaluwarsa</div><div class="bold num" style="font-size:22px;">30 Jun 2027</div></div>
      <div class="inp"><div class="muted" style="font-size:17px;">Supplier</div><div class="bold" style="font-size:22px;">Agen Jaya</div></div>
    </div>
    <div class="card-flat" style="background:var(--sky-soft);">
      <div class="between"><span class="sky bold" style="font-size:20px;">Total Kulakan</span><span class="bold sky num" style="font-size:23px;">Rp284.400</span></div>
      <div class="row gap8" style="margin-top:8px;">
        <span class="pill" style="background:var(--sky);color:#fff;">Dana Pribadi (Default)</span>
        <span class="pill">Potong Kas Laci</span>
      </div>
      <div class="muted" style="margin-top:6px;color:var(--sky);font-size:18px;">Tidak memotong Kas Laci agar Tutup Kas akurat.</div>
    </div>
    <div class="btn-solid" style="background:var(--teal);width:100%;">Simpan Stok Masuk (+18 L &rarr; 24 L)</div>
  `;

  const priceHistoryHtml = () => `
    <div class="scroll-area">
      <div class="between"><span class="bold" style="font-size:26px;">&lsaquo; Riwayat Perubahan Harga</span><span class="pill sky">Otomatis</span></div>
      <div class="card" style="background:var(--teal-soft);">
        <div class="between"><span class="bold" style="font-size:24px;">Minyak Goreng 1L</span><span class="pill amber" style="background:var(--amber-soft);">+Rp1.000</span></div>
        <div class="between" style="margin-top:10px;font-size:22px;">
          <span>Jual: Rp17.000 &rarr; <strong class="teal">Rp18.000</strong></span>
          <span class="muted">Modal Rp15.800</span>
        </div>
        <div class="muted" style="margin-top:8px;">Hari ini 09:05 &middot; Syifa (HP 1) &middot; Harga modal kulakan naik</div>
      </div>
      <div class="card">
        <div class="between"><span class="bold" style="font-size:23px;">Bawang Merah (kg)</span><span class="pill amber" style="background:var(--amber-soft);">+Rp2.000</span></div>
        <div class="between" style="margin-top:10px;font-size:21px;">
          <span>Jual: Rp38.000 &rarr; <strong class="teal">Rp40.000</strong></span>
          <span class="muted">Modal Rp32.000</span>
        </div>
        <div class="muted" style="margin-top:8px;">Kemarin &middot; Syifa (HP 1) &middot; Harga pasar naik</div>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Tercatat Otomatis ke Log Audit</div></div>
  `;

  // Timeline routing with smooth tweens
  if (t < s1) {
    pill.textContent = 'Profil Kasir, Device & Printer';
    setTopTab(3, 'laporan');
    const e = easeOutCubic(prog(t, 0, 0.45));
    vp.innerHTML = `<div class="layer" style="opacity:${e.toFixed(3)};transform:translateY(${((1-e)*24).toFixed(1)}px);">${settingsHtml()}</div>`;
  } else if (t < s2) {
    pill.textContent = 'Tab Toko > Produk (Grid / List)';
    const pTab = easeInOutCubic(prog(t, s1, 0.35));
    setTopTab(3 * (1 - pTab), 'toko');
    const filterBasi = t > s1 + 4.2 && t < s1 + 7.5;
    const isList = t >= s1 + 7.5 && t < s1 + 11.0;
    const x = (1 - pTab) * 36;
    vp.innerHTML = `<div class="layer" style="transform:translateX(${x.toFixed(1)}px);opacity:${(0.3+0.7*pTab).toFixed(3)};">${produkListHtml(isList, filterBasi)}</div>`;
  } else if (t < s3) {
    pill.textContent = 'Tambah Kangkung ke Katalog';
    setTopTab(0, 'toko');
    const pPush = prog(t, s2, 0.38);
    vp.innerHTML = pushLayerWrap(produkListHtml(false, false), formKangkungHtml(), pPush);
  } else if (t < s4) {
    pill.textContent = 'Form Tambah Stok / Restok FEFO';
    setTopTab(0, 'toko');
    const pPush = prog(t, s3, 0.36);
    const saved = t >= s4 - 2.6;
    const pOpen = saved ? 1 - prog(t, s4 - 2.6, 0.32) : prog(t, s3 + 3.2, 0.38);
    const base = pushLayerWrap(produkListHtml(false, false), detailMinyakHtml(saved ? '24 Liter' : '6 Liter', 'Rp17.000'), pPush);
    vp.innerHTML = base + modalWrap(restokModalInner, pOpen);
  } else {
    pill.textContent = 'Ubah Harga & Riwayat Perubahan Harga';
    setTopTab(0, 'toko');
    const pPush = prog(t, s4 + 4.8, 0.38);
    vp.innerHTML = pushLayerWrap(detailMinyakHtml('24 Liter', 'Rp18.000'), priceHistoryHtml(), pPush);
  }
}
""",

"ep2": r"""
function renderScene(t) {
  const S = DATA.scenes;
  const s0 = S[0].start, s1 = S[1].start, s2 = S[2].start, s3 = S[3].start, s4 = S[4].start, s5 = S[5].start;
  const vp = document.getElementById('viewport');
  const pill = document.getElementById('stepPill');
  setTopTab(0, 'toko');

  const katalogHtml = (opts) => {
    const { cartSlide=0, cartExp=0, total='Rp86.000', count=2, items=[] } = opts;
    const eSlide = easeOutCubic(cartSlide);
    const eExp = easeInOutCubic(cartExp);
    const cartHtml = eSlide > 0.01 ? `
      <div class="card" style="margin-top:auto;transform:translateY(${((1-eSlide)*110).toFixed(1)}%);padding:14px 18px;">
        <div class="between" style="padding-bottom:${eExp>0.05?'10px':'0'};border-bottom:${eExp>0.05?'2.5px solid var(--slate)':'none'};">
          <span class="bold" style="font-size:21px;">Keranjang (${count} item) ${eExp>0.5?'&#9660;':'&#9650;'}</span>
          <span class="bold teal num" style="font-size:23px;">${total}</span>
        </div>
        <div style="overflow:hidden;max-height:${(eExp * 340).toFixed(0)}px;opacity:${eExp.toFixed(2)};display:flex;flex-direction:column;gap:10px;padding-top:${eExp>0.05?'10px':'0'};">
          ${items.map(it=>`
            <div class="between">
              <div><div class="semi" style="font-size:20px;">${it.n}</div><div class="muted" style="font-size:17px;">${it.sub}</div></div>
              <div class="row gap8"><span class="step">-</span><span class="bold num" style="font-size:20px;min-width:44px;text-align:center;">${it.q}</span><span class="step plus">+</span></div>
            </div>
          `).join('')}
        </div>
      </div>
    ` : '';
    return `
      <div class="scroll-area">
        <div>${tokoSubTabs('katalog')}</div>
        <div class="inp row gap12">${IC.search}<span class="muted">Cari produk atau barcode...</span></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
          <div class="card"><div class="between"><span class="muted">Sembako</span><span class="bold teal" style="font-size:20px;">x1</span></div><div class="bold" style="font-size:23px;margin-top:6px;">Beras 5 kg</div><div class="bold teal num" style="font-size:22px;">Rp68.000</div></div>
          <div class="card"><div class="between"><span class="muted">FEFO +18L</span><span class="bold teal" style="font-size:20px;">x1</span></div><div class="bold" style="font-size:23px;margin-top:6px;">Minyak 1L</div><div class="bold teal num" style="font-size:22px;">Rp18.000</div></div>
          <div class="card"><div class="between"><span class="muted">Sayuran</span><span class="bold teal" style="font-size:20px;">x1</span></div><div class="bold" style="font-size:23px;margin-top:6px;">Kangkung</div><div class="bold teal num" style="font-size:22px;">Rp5.000/ikat</div></div>
          <div class="card"><div class="between"><span class="muted">Jajanan</span><span class="bold teal" style="font-size:20px;">x2</span></div><div class="bold" style="font-size:23px;margin-top:6px;">Indomie Goreng</div><div class="bold teal num" style="font-size:22px;">Rp3.500</div></div>
        </div>
        ${cartHtml}
      </div>
      <div class="thumb-dock">
        <div class="btn-solid" style="background:var(--slate);">${IC.scan} SCAN</div>
        <div class="btn-solid" style="flex:1;background:var(--teal);justify-content:space-between;"><span>${count} item</span><span class="num">Bayar ${total}</span></div>
      </div>
    `;
  };

  const scannerOverlay = (pOpen) => {
    const e = easeOutCubic(pOpen);
    if (e <= 0.01) return '';
    const laserY = 40 + 180 * (0.5 + 0.5 * Math.sin(t * 4.2));
    return `
      <div class="layer" style="z-index:35;background:#0F172A;color:#fff;padding:28px;transform:translateY(${((1-e)*100).toFixed(1)}%);justify-content:space-between;">
        <div class="between"><span class="bold" style="font-size:26px;">Scan Barcode Produk</span><span class="pill" style="background:rgba(255,255,255,0.14);color:#fff;border-color:#94A3B8;">Tutup</span></div>
        <div style="border:4px solid #2DD4BF;border-radius:30px;height:420px;position:relative;background:rgba(15,118,110,0.18);display:flex;align-items:center;justify-content:center;">
          <div style="position:absolute;left:28px;right:28px;top:${laserY.toFixed(0)}px;height:4px;background:#2DD4BF;box-shadow:0 0 18px #2DD4BF;"></div>
          <div style="background:#0F766E;color:#fff;padding:10px 22px;border-radius:999px;font-size:21px;font-weight:800;border:2.5px solid #fff;">Terbaca: Beras 5kg &amp; Minyak 1L</div>
        </div>
        <div class="card" style="color:var(--ink);box-shadow:6px 6px 0 #2DD4BF;">
          <div class="between"><div><div class="bold" style="font-size:24px;">2 Produk Masuk Keranjang</div><div class="muted">Beras 5 kg (68rb) + Minyak 1L (18rb)</div></div><span class="bold teal num" style="font-size:26px;">Rp86.000</span></div>
          <div class="btn-solid" style="background:var(--teal);width:100%;margin-top:16px;">Selesai Scan (2 item)</div>
        </div>
      </div>
    `;
  };

  const presetTimbanganInner = `
    <div class="between"><span class="bold" style="font-size:25px;">Preset Timbangan</span><span class="pill teal">Katalog</span></div>
    <div class="card-flat" style="background:var(--teal-soft);">
      <div class="between"><span class="bold teal" style="font-size:23px;">Bawang Merah</span><span class="muted num">Rp40.000/kg</span></div>
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:14px;">
        <div class="pill" style="background:var(--teal);color:#fff;justify-content:center;padding:12px 8px;">1/4 kg</div>
        <div class="pill" style="justify-content:center;padding:12px 8px;">1/2 kg</div>
        <div class="pill" style="justify-content:center;padding:12px 8px;">1 kg</div>
      </div>
      <div class="inp between" style="margin-top:12px;"><span class="muted">Harga Katalog (0.25 kg)</span><span class="bold teal num" style="font-size:26px;">Rp10.000</span></div>
      <div class="teal semi" style="font-size:18px;margin-top:10px;">Harga asli katalog terjaga &middot; Potong stok otomatis 0.25 kg</div>
    </div>
    <div class="btn-solid" style="background:var(--teal);width:100%;">Tambah ke Keranjang (+Rp10.000)</div>
  `;

  const checkoutInner = `
    <div class="between"><span class="bold" style="font-size:25px;">Checkout Penjualan</span><span class="muted">Syifa &middot; HP 1</span></div>
    <div class="card-flat" style="background:var(--canvas);">
      <div class="between"><span class="muted">Subtotal (5 item)</span><span class="semi num" style="font-size:22px;">Rp108.000</span></div>
      <div class="between" style="margin-top:6px;"><span class="bold" style="font-size:23px;">Total Tagihan</span><span class="bold teal num" style="font-size:27px;">Rp105.000</span></div>
    </div>
    <div>
      <div class="semi" style="font-size:20px;margin-bottom:6px;">Diskon / Tawar-menawar (Rp)</div>
      <div class="inp between"><span class="bold num" style="font-size:24px;">Rp3.000</span><span class="muted">Harga katalog utuh</span></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;">
      <div class="pill" style="background:var(--teal);color:#fff;justify-content:center;">Tunai</div>
      <div class="pill" style="justify-content:center;">Transfer</div>
      <div class="pill" style="justify-content:center;">Kasbon</div>
    </div>
    <div>
      <div class="semi" style="font-size:20px;margin-bottom:6px;">Uang Diterima</div>
      <div class="inp between"><span class="bold num" style="font-size:25px;">Rp150.000</span><span class="teal bold num" style="font-size:23px;">Kembali Rp45.000</span></div>
      <div class="row gap8" style="margin-top:10px;"><span class="pill">Uang Pas</span><span class="pill">Rp110rb</span><span class="pill" style="background:var(--teal-soft);color:var(--teal);">Rp150rb</span></div>
    </div>
    <div class="btn-solid" style="background:var(--teal);width:100%;">Bayar &amp; Pratinjau Struk 58mm</div>
  `;

  const strukInner = `
    <div class="between"><span class="bold teal" style="font-size:25px;">Penjualan Tersimpan!</span><span class="pill teal" style="background:var(--teal-soft);">${IC.printer} RPP02N Siap</span></div>
    <div class="receipt-paper">
      <div style="text-align:center;font-weight:800;font-size:22px;">TOKO SYIFA</div>
      <div style="text-align:center;">Nota #SYF001 &middot; Syifa (HP 1)</div>
      <div style="border-top:2px dashed #0F172A;margin:8px 0;"></div>
      <div class="between"><span>Beras 5 kg x1</span><span>68.000</span></div>
      <div class="between"><span>Minyak 1L x1</span><span>18.000</span></div>
      <div class="between"><span>Indomie x2</span><span>7.000</span></div>
      <div class="between"><span>Kangkung x1 ikat</span><span>5.000</span></div>
      <div class="between"><span>Bawang Merah 1/4 kg</span><span>10.000</span></div>
      <div style="border-top:2px dashed #0F172A;margin:8px 0;"></div>
      <div class="between"><span>Diskon</span><span>-3.000</span></div>
      <div class="between bold"><span>TOTAL</span><span>Rp105.000</span></div>
      <div class="between"><span>Tunai / Kembali</span><span>150.000 / 45.000</span></div>
    </div>
    <div class="row gap12">
      <div class="btn-solid" style="flex:1;background:var(--teal);">${IC.printer} Cetak Struk 58mm</div>
      <div class="btn-solid" style="background:var(--slate);">Selesai</div>
    </div>
  `;

  const riwayatHtml = (pIn) => `
    <div class="layer" style="transform:translateX(${((1-easeOutCubic(pIn))*30).toFixed(1)}px);opacity:${(0.3+0.7*easeOutCubic(pIn)).toFixed(3)};">
      <div class="scroll-area">
        ${tokoSubTabs('riwayat')}
        <div class="card" style="display:flex;flex-direction:column;gap:12px;">
          <div class="inp row gap12">${IC.search}<span class="muted">Cari barang, pelanggan, nota...</span></div>
          <div class="row gap8" style="flex-wrap:wrap;">
            <span class="pill" style="background:var(--teal);color:#fff;">Hari Ini</span>
            <span class="pill">7 Hari</span>
            <span class="pill">Sembako</span>
            <span class="pill">Sayuran</span>
            <span class="pill" style="background:var(--teal);color:#fff;">Tunai</span>
            <span class="pill">Kasbon</span>
          </div>
        </div>
        <div class="card">
          <div class="between"><span class="bold" style="font-size:23px;">Nota #SYF001 &middot; TUNAI</span><span class="pill teal" style="background:var(--teal-soft);">Syifa &middot; HP 1</span></div>
          <div class="muted" style="margin-top:8px;">Beras 5kg, Minyak 1L, Indomie x2, Kangkung x1, Bawang 1/4 kg</div>
          <div class="between" style="margin-top:10px;"><span class="muted">09:16 &middot; Diskon Rp3.000</span><span class="bold teal num" style="font-size:26px;">Rp105.000</span></div>
          <div class="row gap12" style="margin-top:14px;">
            <div class="pill" style="flex:1;justify-content:center;padding:10px;">${IC.printer} Cetak Ulang</div>
            <div class="pill danger" style="background:var(--danger-soft);padding:10px 20px;transform:scale(${tapScale(t, s5+5.5).toFixed(3)});">Batalkan</div>
          </div>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--teal);">Kas Tunai Laci: Rp605.000</div></div>
    </div>
  `;

  const items4 = [
    { n:'Beras 5 kg', sub:'1 pcs x Rp68.000', q:'1' },
    { n:'Minyak Goreng 1L', sub:'1 L x Rp18.000', q:'1' },
    { n:'Indomie Goreng', sub:'2 pcs x Rp3.500', q:'2' },
    { n:'Kangkung Segar', sub:'1 ikat x Rp5.000', q:'1' }
  ];
  const items5 = [
    ...items4,
    { n:'Bawang Merah', sub:'Preset 1/4 kg x Rp40.000', q:'1/4' }
  ];

  if (t < s1) {
    pill.textContent = 'Scan Barcode dari Thumb Dock';
    const pScan = t > s1 - 1.2 ? 1 - prog(t, s1 - 1.2, 0.35) : prog(t, s0 + 1.8, 0.36);
    vp.innerHTML = `<div class="layer">${katalogHtml({ cartSlide: 0 })}</div>` + scannerOverlay(pScan);
  } else if (t < s2) {
    pill.textContent = 'Keranjang Slide-Up & Stepper -/+';
    const pSlide = prog(t, s1, 0.38);
    const pExp = prog(t, s1 + 4.0, 0.36);
    vp.innerHTML = `<div class="layer">${katalogHtml({ cartSlide: pSlide, cartExp: pExp, total: 'Rp98.000', count: 4, items: items4 })}</div>`;
  } else if (t < s3) {
    pill.textContent = 'Preset Timbangan (1/4, 1/2, 1 kg)';
    const pOpen = t > s3 - 1.4 ? 1 - prog(t, s3 - 1.4, 0.30) : prog(t, s2 + 1.2, 0.36);
    vp.innerHTML = `<div class="layer">${katalogHtml({ cartSlide: 1, cartExp: 0, total: 'Rp108.000', count: 5, items: items5 })}</div>` + modalWrap(presetTimbanganInner, pOpen);
  } else if (t < s4) {
    pill.textContent = 'Checkout, Diskon Tawar & Uang Cepat';
    const pOpen = prog(t, s3, 0.36);
    vp.innerHTML = `<div class="layer">${katalogHtml({ cartSlide: 1, cartExp: 0, total: 'Rp108.000', count: 5, items: items5 })}</div>` + modalWrap(checkoutInner, pOpen);
  } else if (t < s5) {
    pill.textContent = 'Pratinjau Cetak Struk 58mm Otomatis';
    const pOpen = t > s5 - 1.0 ? 1 - prog(t, s5 - 1.0, 0.30) : prog(t, s4, 0.32);
    vp.innerHTML = `<div class="layer">${katalogHtml({ cartSlide: 0, count: 0, total: 'Rp0' })}</div>` + modalWrap(strukInner, pOpen);
  } else {
    pill.textContent = 'Riwayat Kasir + Filter 6 Atribut';
    vp.innerHTML = riwayatHtml(prog(t, s5, 0.34));
  }
}
""",

"ep3": r"""
function renderScene(t) {
  const S = DATA.scenes;
  const s0 = S[0].start, s1 = S[1].start, s2 = S[2].start, s3 = S[3].start;
  const vp = document.getElementById('viewport');
  const pill = document.getElementById('stepPill');
  setTopTab(1, 'saldo');

  const jasaMain = (opts) => {
    const { openDd=false, mode='topup', nom='Rp50.000', adm='Rp2.000', kasD='+Rp52.000', srcD='-Rp50.000', filterDana=false, histCount=0 } = opts;
    return `
      <div class="scroll-area">
        <div class="between">
          <div class="row gap8">
            <span class="pill" style="${mode==='topup'?'background:var(--sky);color:#fff;':''}">Top-Up / Transfer</span>
            <span class="pill" style="${mode==='tarik'?'background:var(--sky);color:#fff;':''}">Tarik Tunai</span>
          </div>
          <span class="pill sky" style="background:var(--sky-soft);">Kelola Sumber</span>
        </div>
        <div class="inp between" style="border-color:var(--sky);">
          <div><div class="muted" style="font-size:17px;">Pilih Sumber Saldo (Dropdown)</div><div class="bold sky num" style="font-size:24px;">DANA &middot; ${mode==='tarik'?'Rp1.450.000':'Rp1.500.000'}</div></div>
          <span class="sky">${IC.chev}</span>
        </div>
        ${openDd ? `
          <div class="card" style="padding:12px 16px;display:flex;flex-direction:column;gap:10px;">
            <div class="between" style="background:var(--sky-soft);padding:10px 12px;border-radius:12px;"><span class="bold sky" style="font-size:21px;">DANA Agen</span><span class="bold sky num" style="font-size:21px;">Rp1.500.000</span></div>
            <div class="between" style="padding:8px 12px;"><span class="bold" style="font-size:21px;">BRI (BRILink)</span><span class="bold num" style="font-size:21px;">Rp2.000.000</span></div>
          </div>
        ` : `
          <div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;">
            <div class="inp"><div class="muted" style="font-size:17px;">Nominal Pokok</div><div class="bold num" style="font-size:25px;">${nom}</div></div>
            <div class="inp"><div class="muted" style="font-size:17px;">Admin / Laba</div><div class="bold sky num" style="font-size:25px;">${adm}</div></div>
          </div>
          <div class="card" style="background:var(--sky-soft);">
            <div class="between"><span class="muted">Dampak Kas Tunai</span><span class="bold teal num" style="font-size:23px;">${kasD}</span></div>
            <div class="between" style="margin-top:6px;"><span class="muted">Dampak Saldo DANA</span><span class="bold ${srcD.startsWith('+')?'teal':'danger'} num" style="font-size:23px;">${srcD}</span></div>
          </div>
        `}
        <div class="card" style="margin-top:auto;">
          <div class="between" style="margin-bottom:10px;"><span class="bold" style="font-size:21px;">Riwayat Jasa Hari Ini (${histCount})</span><span class="sky bold" style="font-size:19px;">${IC.sliders} Filter</span></div>
          <div class="row gap8" style="margin-bottom:10px;">
            <span class="pill" style="${!filterDana?'background:var(--sky);color:#fff;':''}">Semua</span>
            <span class="pill" style="${filterDana?'background:var(--sky);color:#fff;':''}">DANA</span>
            <span class="pill">BRI</span>
            <span class="pill">Top-Up</span>
          </div>
          ${histCount > 0 ? `
            <div class="between" style="padding-top:8px;border-top:2px solid var(--line);">
              <div><div class="semi" style="font-size:20px;">Top-Up DANA (Tunai)</div><div class="muted">Syifa &middot; HP 1 &middot; Laba +Rp2.000</div></div>
              <span class="bold sky num" style="font-size:22px;">Rp52.000</span>
            </div>
            ${histCount > 1 ? `<div class="between" style="padding-top:8px;margin-top:8px;border-top:2px solid var(--line);">
              <div><div class="semi" style="font-size:20px;">Tarik Tunai DANA</div><div class="muted">Syifa &middot; HP 1 &middot; Laba +Rp3.000</div></div>
              <span class="bold sky num" style="font-size:22px;">Rp103.000</span>
            </div>` : ''}
          ` : `<div class="muted">Belum ada transaksi jasa saldo hari ini.</div>`}
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--sky);">Simpan Transaksi Jasa Saldo</div></div>
    `;
  };

  const kelolaModalInner = `
    <div class="between"><span class="bold" style="font-size:25px;">Kelola Sumber Saldo</span><span class="muted">2 aktif</span></div>
    <div class="card-flat between"><div><div class="bold" style="font-size:22px;">DANA Agen</div><div class="muted">E-Wallet</div></div><div class="bold sky num" style="font-size:23px;">Rp1.500.000</div></div>
    <div class="card-flat between"><div><div class="bold" style="font-size:22px;">BRI (BRILink)</div><div class="muted">Bank</div></div><div class="bold sky num" style="font-size:23px;">Rp2.000.000</div></div>
    <div class="card-flat" style="background:var(--canvas);display:flex;flex-direction:column;gap:10px;">
      <div class="bold" style="font-size:20px;">+ Tambah / Isi Saldo Sumber</div>
      <div class="inp"><span class="semi" style="font-size:21px;">SeaBank / OVO</span></div>
      <div class="inp between"><span class="muted">Saldo Awal</span><span class="bold num" style="font-size:22px;">Rp1.000.000</span></div>
    </div>
    <div class="btn-solid" style="background:var(--sky);width:100%;">Simpan Sumber Dana</div>
  `;

  if (t < s1) {
    pill.textContent = 'Dropdown Pilih Sumber Saldo';
    const openDd = t > s0 + 3.2;
    vp.innerHTML = `<div class="layer">${jasaMain({ openDd })}</div>`;
  } else if (t < s2) {
    pill.textContent = 'Modal Kelola Sumber Saldo';
    const pOpen = t > s2 - 1.2 ? 1 - prog(t, s2 - 1.2, 0.30) : prog(t, s1, 0.36);
    vp.innerHTML = `<div class="layer">${jasaMain({})}</div>` + modalWrap(kelolaModalInner, pOpen);
  } else if (t < s3) {
    pill.textContent = 'Top-Up DANA & Tarik Tunai';
    const isTarik = t >= s2 + 8.5;
    vp.innerHTML = `<div class="layer">${jasaMain({
      mode: isTarik ? 'tarik' : 'topup',
      nom: isTarik ? 'Rp100.000' : 'Rp50.000',
      adm: isTarik ? 'Rp3.000' : 'Rp2.000',
      kasD: isTarik ? '-Rp97.000' : '+Rp52.000',
      srcD: isTarik ? '+Rp100.000' : '-Rp50.000',
      histCount: isTarik ? 1 : 0
    })}</div>`;
  } else {
    pill.textContent = 'Filter Riwayat Jasa Hari Ini';
    vp.innerHTML = `<div class="layer">${jasaMain({ mode:'tarik', nom:'Rp100.000', adm:'Rp3.000', kasD:'-Rp97.000', srcD:'+Rp100.000', filterDana: t > s3 + 2.5, histCount: 2 })}</div>`;
  }
}
""",

"ep4": r"""
function renderScene(t) {
  const S = DATA.scenes;
  const s0 = S[0].start, s1 = S[1].start, s2 = S[2].start;
  const vp = document.getElementById('viewport');
  const pill = document.getElementById('stepPill');

  const kasbonBase = (page2, filterUnpaid, remTotal) => `
    <div class="scroll-area">
      <div class="card between" style="background:var(--amber-soft);">
        <div><div class="amber bold" style="font-size:19px;">Total Kasbon Aktif</div><div class="bold amber num" style="font-size:32px;">${remTotal}</div></div>
        <span class="pill amber">${page2?'Hal 2 / 2':'Hal 1 / 2'}</span>
      </div>
      <div class="card">
        <div class="between" style="margin-bottom:10px;"><span class="bold" style="font-size:22px;">Piutang Pelanggan (5)</span><span class="muted">3 / hal</span></div>
        ${page2 ? `
          <div class="between" style="padding:10px 0;border-bottom:2px solid var(--line);"><span class="semi" style="font-size:21px;">Pak Hendra (1 aktif)</span><span class="bold amber num" style="font-size:22px;">Rp20.000</span></div>
          <div class="between" style="padding:10px 0;"><span class="semi" style="font-size:21px;">Bu Rina (Lunas)</span><span class="bold teal num" style="font-size:22px;">Rp0</span></div>
        ` : `
          <div class="between" style="padding:10px 0;border-bottom:2px solid var(--line);"><span class="bold" style="font-size:22px;">Bu Sari (2 aktif)</span><span class="bold amber num" style="font-size:23px;">${remTotal}</span></div>
          <div class="between" style="padding:10px 0;border-bottom:2px solid var(--line);"><span class="semi" style="font-size:21px;">Pak Dedi (1 aktif)</span><span class="bold amber num" style="font-size:22px;">Rp35.000</span></div>
          <div class="between" style="padding:10px 0;"><span class="semi" style="font-size:21px;">Bu Tini (Lunas)</span><span class="bold teal num" style="font-size:22px;">Rp0</span></div>
        `}
        <div class="between" style="margin-top:12px;padding-top:10px;border-top:2.5px solid var(--slate);font-size:20px;font-weight:800;">
          <span class="${page2?'amber':'muted'}">&lsaquo; Prev</span>
          <span>${page2?'Hal 2 / 2':'Hal 1 / 2'}</span>
          <span class="${page2?'muted':'amber'}">Next &rsaquo;</span>
        </div>
      </div>
      <div class="card" style="margin-top:auto;">
        <div class="bold" style="font-size:21px;margin-bottom:10px;">Aktivitas Kasbon Hari Ini</div>
        <div class="row gap8" style="margin-bottom:12px;">
          <span class="pill" style="${!filterUnpaid?'background:var(--amber);color:#fff;':''}">Semua</span>
          <span class="pill">Toko</span>
          <span class="pill">Jasa</span>
          <span class="pill" style="${filterUnpaid?'background:var(--amber);color:#fff;':''}">Belum Lunas</span>
        </div>
        <div class="between"><div><div class="semi" style="font-size:21px;">Bu Sari &middot; Toko + DANA</div><div class="muted">Syifa &middot; HP 1 &middot; Ketuk detail / WA</div></div><span class="bold amber num" style="font-size:23px;">${remTotal}</span></div>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--amber);">+ Tambah Pelanggan Kasbon</div></div>
  `;

  const detailBuSariInner = (waSent, paid) => `
    <div class="between"><div><div class="bold" style="font-size:26px;">Bu Sari</div><div class="muted">0812-3456-7890</div></div><span class="bold amber num" style="font-size:28px;">${paid?'Rp50.000':'Rp97.000'}</span></div>
    <div class="card-flat" style="background:var(--canvas);display:flex;flex-direction:column;gap:8px;">
      <div class="between"><span class="semi" style="font-size:21px;">Kasir Toko (Lele + Minyak)</span><span class="bold num" style="font-size:21px;">Rp45.000</span></div>
      <div class="between"><span class="semi" style="font-size:21px;">Jasa Saldo (Top-Up DANA)</span><span class="bold num" style="font-size:21px;">Rp52.000</span></div>
    </div>
    <div class="pill teal" style="background:${waSent?'var(--teal)':'var(--teal-soft)'};color:${waSent?'#fff':'var(--teal)'};justify-content:center;padding:12px;">${IC.wa} ${waSent?'Pengingat WhatsApp Terkirim!':'Kirim Pengingat Tagihan WhatsApp'}</div>
    <div>
      <div class="semi" style="font-size:20px;margin-bottom:6px;">Bayar Cicilan Tunai</div>
      <div class="inp between"><span class="bold num" style="font-size:24px;">Rp47.000</span><span class="amber bold num" style="font-size:22px;">Sisa Rp50.000</span></div>
    </div>
    <div class="btn-solid" style="background:var(--amber);width:100%;">${paid?'Cicilan Tersimpan (Kas Rp607.000)':'Simpan Pembayaran Cicilan'}</div>
  `;

  if (t < s1) {
    pill.textContent = 'Kasbon Konsisten dari Toko & Saldo';
    const inSaldo = t >= s0 + 7.2;
    const pSlide = easeInOutCubic(prog(t, s0 + 7.2, 0.35));
    setTopTab(inSaldo ? pSlide : 0, inSaldo ? 'saldo' : 'toko');
    vp.innerHTML = `<div class="layer"><div class="scroll-area">
      <div class="card" style="background:${inSaldo?'var(--sky-soft)':'var(--teal-soft)'};">
        <div class="bold ${inSaldo?'sky':'teal'}" style="font-size:24px;">${inSaldo?'Jasa Saldo: Top-Up DANA (Kasbon)':'Kasir Toko: Checkout Kasbon'}</div>
        <div class="muted" style="margin-top:6px;">Pelanggan: Bu Sari</div>
        <div class="bold num" style="font-size:34px;margin-top:10px;">${inSaldo?'Rp52.000':'Rp45.000'}</div>
      </div>
      <div class="card" style="margin-top:auto;background:var(--amber-soft);">
        <div class="amber bold" style="font-size:21px;">Total Piutang Gabungan Bu Sari</div>
        <div class="bold amber num" style="font-size:34px;margin-top:6px;">${inSaldo?'Rp97.000':'Rp45.000'}</div>
      </div>
    </div><div class="thumb-dock"><div class="btn-solid" style="flex:1;background:${inSaldo?'var(--sky)':'var(--teal)'};">Catat ke Kasbon Bu Sari</div></div></div>`;
  } else if (t < s2) {
    pill.textContent = 'Pagination 3/hal & Filter Kasbon';
    const pTab = easeInOutCubic(prog(t, s1, 0.35));
    setTopTab(1 + pTab, 'kasbon');
    const page2 = t >= s1 + 3.5 && t < s1 + 7.0;
    const filterUnpaid = t >= s1 + 7.2;
    vp.innerHTML = `<div class="layer">${kasbonBase(page2, filterUnpaid, 'Rp97.000')}</div>`;
  } else {
    pill.textContent = 'Detail Bu Sari, WA & Bayar Cicilan';
    setTopTab(2, 'kasbon');
    const pOpen = prog(t, s2, 0.36);
    const waSent = t >= s2 + 5.0;
    const paid = t >= s2 + 11.5;
    vp.innerHTML = `<div class="layer">${kasbonBase(false, false, paid ? 'Rp50.000' : 'Rp97.000')}</div>` + modalWrap(detailBuSariInner(waSent, paid), pOpen);
  }
}
""",

"ep5": r"""
function renderScene(t) {
  const S = DATA.scenes;
  const s0 = S[0].start, s1 = S[1].start, s2 = S[2].start;
  const vp = document.getElementById('viewport');
  const pill = document.getElementById('stepPill');
  setTopTab(0, 'toko');

  const produkBasiFilter = `
    <div class="scroll-area">
      ${tokoSubTabs('produk')}
      <div class="row gap8">
        <span class="pill">Semua (24)</span>
        <span class="pill" style="background:var(--amber);color:#fff;">Hampir Basi (2)</span>
      </div>
      <div class="card between">
        <div><div class="bold" style="font-size:24px;">Bawang Merah</div><div class="muted">Stok 5.0 kg &middot; Exp +5 hari</div></div>
        <span class="bold teal num" style="font-size:24px;">Rp40.000/kg</span>
      </div>
      <div class="card between">
        <div><div class="bold" style="font-size:24px;">Kangkung Segar</div><div class="muted">Stok 15 ikat &middot; Exp +2 hari</div></div>
        <span class="bold teal num" style="font-size:24px;">Rp5.000/ikat</span>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="background:var(--danger);">${IC.trash} Catat Basi</div><div class="btn-solid" style="flex:1;background:var(--teal);">+ Tambah Produk</div></div>
  `;

  const detailBawang = (afterWaste) => `
    <div class="scroll-area">
      <div class="between"><span class="bold" style="font-size:26px;">&lsaquo; Bawang Merah</span><span class="pill amber" style="background:var(--amber-soft);">Exp +5 hari</span></div>
      <div class="card">
        <div class="between">
          <div><div class="muted">Harga Jual / Modal</div><div class="bold teal num" style="font-size:26px;">Rp40.000 <span class="muted">/ Rp32.000</span></div></div>
          <div style="text-align:right;"><div class="muted">Stok Aktif</div><div class="bold num" style="font-size:28px;">${afterWaste?'4.5 kg':'5.0 kg'}</div></div>
        </div>
      </div>
      <div class="card" style="flex:1;display:flex;flex-direction:column;gap:12px;">
        <div class="between"><span class="bold" style="font-size:22px;">Transaksi Terkait Produk Ini (${afterWaste?3:2})</span><span class="muted">Semua jenis</span></div>
        ${afterWaste ? `
          <div class="between" style="background:var(--danger-soft);padding:12px;border-radius:14px;">
            <div><div class="bold danger" style="font-size:21px;">Buang Basi (Basi / Busuk)</div><div class="muted">08:40 &middot; Syifa (HP 1)</div></div>
            <div style="text-align:right;"><div class="bold danger num" style="font-size:21px;">-0.50 kg</div><div class="danger bold num" style="font-size:19px;">Rugi Rp16.000</div></div>
          </div>
        ` : ''}
        <div class="between" style="padding:8px 0;border-bottom:2px solid var(--line);">
          <div><div class="semi" style="font-size:21px;">Jual #SYF001 (1/4 kg)</div><div class="muted">09:16 &middot; Syifa (HP 1)</div></div>
          <div style="text-align:right;"><div class="bold teal num" style="font-size:21px;">-0.25 kg</div><div class="muted num">Rp10.000</div></div>
        </div>
        <div class="between" style="padding:8px 0;">
          <div><div class="semi sky" style="font-size:21px;">Restok Batch #B12</div><div class="muted">Kemarin &middot; Kasir 2 (HP 2)</div></div>
          <div style="text-align:right;"><div class="bold sky num" style="font-size:21px;">+5.0 kg</div><div class="muted">Exp 01 Jan</div></div>
        </div>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="background:var(--danger);">${IC.trash} Basi</div><div class="btn-solid" style="flex:1;background:var(--teal);">+ Restok Batch FEFO</div></div>
  `;

  const basiModalInner = `
    <div class="between"><span class="bold danger" style="font-size:25px;">${IC.trash} Catat Produk Basi / Dibuang</span><span class="muted">Syifa &middot; HP 1</span></div>
    <div class="inp between"><div><div class="muted" style="font-size:17px;">Produk &amp; Batch</div><div class="bold" style="font-size:22px;">Bawang Merah (Batch #B12)</div></div>${IC.chev}</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
      <div class="inp"><div class="muted" style="font-size:17px;">Qty Dibuang</div><div class="bold danger num" style="font-size:24px;">0.5 kg</div></div>
      <div class="inp"><div class="muted" style="font-size:17px;">Modal / kg</div><div class="bold num" style="font-size:24px;">Rp32.000</div></div>
    </div>
    <div class="row gap8"><span class="pill" style="background:var(--danger);color:#fff;">Basi / Busuk</span><span class="pill">Layu</span><span class="pill">Kedaluwarsa</span></div>
    <div class="card-flat between" style="background:var(--danger-soft);">
      <div><div class="danger bold" style="font-size:21px;">Kerugian Modal</div><div class="muted">Masuk Laporan Rugi Basi</div></div>
      <div class="bold danger num" style="font-size:28px;">-Rp16.000</div>
    </div>
    <div class="btn-solid" style="background:var(--danger);width:100%;">Simpan &amp; Potong Stok</div>
  `;

  if (t < s1) {
    pill.textContent = 'Filter Hampir Basi & Detail Produk';
    const pPush = prog(t, s0 + 5.8, 0.36);
    vp.innerHTML = pushLayerWrap(produkBasiFilter, detailBawang(false), pPush);
  } else if (t < s2) {
    pill.textContent = 'Catat Produk Basi & Kerugian Modal';
    const pOpen = t > s2 - 1.0 ? 1 - prog(t, s2 - 1.0, 0.30) : prog(t, s1, 0.36);
    vp.innerHTML = `<div class="layer">${detailBawang(false)}</div>` + modalWrap(basiModalInner, pOpen);
  } else {
    pill.textContent = 'Jejak Transaksi Terkait Produk';
    vp.innerHTML = `<div class="layer">${detailBawang(true)}</div>`;
  }
}
""",

"ep6": r"""
function renderScene(t) {
  const S = DATA.scenes;
  const s0 = S[0].start, s1 = S[1].start, s2 = S[2].start, s3 = S[3].start, s4 = S[4].start;
  const vp = document.getElementById('viewport');
  const pill = document.getElementById('stepPill');
  setTopTab(3, 'laporan');

  const lapSubTabs = (active) => `
    <div class="row gap8">
      <span class="pill" style="${active==='ringkasan'?'background:var(--slate);color:#fff;':''}">Ringkasan</span>
      <span class="pill" style="${active==='rekap'?'background:var(--slate);color:#fff;':''}">Rekap</span>
      <span class="pill" style="${active==='audit'?'background:var(--slate);color:#fff;':''}">Log Audit</span>
      <span class="pill" style="${active==='tutup'?'background:var(--slate);color:#fff;':''}">Tutup Kas</span>
    </div>
  `;

  const ringkasanHtml = () => {
    const bars = [
      { l:'Sn', h:105, c:'#0F766E' }, { l:'Sl', h:130, c:'#0F766E' },
      { l:'Rb', h:88,  c:'#0369A1' }, { l:'Km', h:148, c:'#0F766E' },
      { l:'Jm', h:118, c:'#0F766E' }, { l:'Sb', h:162, c:'#0F766E' },
      { l:'Mg', h:185, c:'#92400E' }
    ];
    const barSvgs = bars.map((b, i) => {
      const p = easeOutCubic(prog(t, s0 + 0.4 + i*0.08, 0.45));
      const bh = Math.max(4, b.h * p);
      const y = 200 - bh;
      const x = 22 + i * 88;
      return `<rect x="${x}" y="${y.toFixed(1)}" width="54" height="${bh.toFixed(1)}" rx="10" fill="${b.c}" stroke="#0F172A" stroke-width="3.5"/><text x="${x+12}" y="226" font-size="20" font-weight="800" fill="#64748B">${b.l}</text>`;
    }).join('');
    return `
      <div class="scroll-area">
        <div class="between">${lapSubTabs('ringkasan')}<span class="pill teal" style="background:var(--teal-soft);">7 Hari</span></div>
        <div class="card">
          <div class="between" style="margin-bottom:10px;"><span class="bold" style="font-size:22px;">Grafik Omzet &amp; Laba (7 Hari)</span><span class="teal bold num" style="font-size:24px;">Rp1,42jt</span></div>
          <svg viewBox="0 0 650 236" style="width:100%;height:230px;display:block;">
            <line x1="0" y1="200" x2="650" y2="200" stroke="#0F172A" stroke-width="3.5"/>
            ${barSvgs}
          </svg>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">
          <div class="card" style="background:var(--teal-soft);">
            <div class="between"><span class="teal bold" style="font-size:17px;">PALING LAKU</span><span class="teal bold" style="font-size:17px;">5 &rsaquo;</span></div>
            <div class="bold" style="font-size:23px;margin-top:6px;">Beras 5 kg</div>
            <div class="muted num">28 pcs &middot; Rp1,9jt</div>
          </div>
          <div class="card" style="background:var(--amber-soft);">
            <div class="between"><span class="amber bold" style="font-size:17px;">KURANG LAKU</span><span class="amber bold" style="font-size:17px;">5 &rsaquo;</span></div>
            <div class="bold" style="font-size:23px;margin-top:6px;">Saus Tiram</div>
            <div class="muted num">1 pcs / 14 hari</div>
          </div>
          <div class="card" style="background:var(--danger-soft);">
            <div class="danger bold" style="font-size:17px;">KERUGIAN BASI</div>
            <div class="bold danger num" style="font-size:27px;margin-top:6px;">-Rp16.000</div>
            <div class="muted">Bawang 0.5kg</div>
          </div>
          <div class="card" style="background:var(--sky-soft);">
            <div class="sky bold" style="font-size:17px;">LABA BERSIH (7H)</div>
            <div class="bold sky num" style="font-size:27px;margin-top:6px;">Rp199.000</div>
            <div class="muted">Setelah rugi basi</div>
          </div>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Ketuk Kartu untuk Drill-Down Top 5</div></div>
    `;
  };

  const top5Html = (slowMode) => `
    <div class="scroll-area">
      <div class="between"><span class="bold" style="font-size:25px;">&lsaquo; Peringkat Performa Produk</span><span class="muted">7-14 Hari</span></div>
      <div class="row gap8">
        <span class="pill" style="${!slowMode?'background:var(--teal);color:#fff;':''}">Top 5 Terlaris</span>
        <span class="pill" style="${slowMode?'background:var(--amber);color:#fff;':'background:var(--amber-soft);color:var(--amber);'}">Top 5 Kurang Laku</span>
      </div>
      <div class="card" style="display:flex;flex-direction:column;gap:14px;">
        ${(slowMode ? [
          ['1. Saus Tiram 135ml', '1 pcs / 14h', 'Kurangi Stok'],
          ['2. Tepung Tapioka', '2 pcs / 14h', 'Bundling'],
          ['3. Kecap Inggris', '2 pcs / 14h', 'Tahan Restok'],
          ['4. Cuka Makan', '3 pcs / 14h', 'Normal'],
          ['5. Merica Bubuk', '4 pcs / 14h', 'Normal']
        ] : [
          ['1. Beras 5 kg', '28 pcs &middot; Rp1,9jt', 'Prioritas Stok'],
          ['2. Minyak Goreng 1L', '42 L &middot; Rp756rb', 'Stabil'],
          ['3. Indomie Goreng', '96 pcs &middot; Rp336rb', 'Cepat Habis'],
          ['4. Bawang Merah', '6.5 kg &middot; 0.5 basi', 'Pantau FEFO'],
          ['5. Kangkung Segar', '34 ikat &middot; Harian', 'Lancar']
        ]).map(([n, sub, tag]) => `
          <div class="between" style="padding-bottom:12px;border-bottom:2px solid var(--line);">
            <div><div class="bold" style="font-size:22px;">${n}</div><div class="muted">${sub}</div></div>
            <span class="pill ${slowMode?'amber':'teal'}" style="font-size:17px;">${tag}</span>
          </div>
        `).join('')}
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Kembali ke Ringkasan Laporan</div></div>
  `;

  const cloudSyncHtml = (synced) => `
    <div class="scroll-area">
      ${lapSubTabs('tutup')}
      <div class="card" style="background:${synced?'var(--teal-soft)':'var(--amber-soft)'};display:flex;flex-direction:column;gap:10px;">
        <div class="between">
          <div class="row gap12">
            <span class="${synced?'teal':'amber'}" style="display:inline-block;transform:rotate(${synced?0:(t*360)%360}deg);">${IC.sync}</span>
            <span class="bold ${synced?'teal':'amber'}" style="font-size:23px;">${synced?'Auto-Sync Cloud Aktif (0 Antrean)':'Auto-Sync Cloud (3 Antrean Lokal)'}</span>
          </div>
          <span class="pill ${synced?'teal':'amber'}" style="background:#fff;">Sync Manual</span>
        </div>
        <div class="muted" style="color:${synced?'var(--teal)':'var(--amber)'};">${synced?'Terakhir sync: 09:40 WIB &middot; Data Syifa &amp; Kasir 2 cocok.':'Mengirim antrean lokal ke server POS-Syifa...'}</div>
      </div>
      <div class="card" style="display:flex;flex-direction:column;gap:12px;">
        <div class="bold" style="font-size:23px;">Rekonsiliasi Tutup Kas Harian</div>
        <div class="between"><span class="muted">Kas Sistem (Tunai)</span><span class="bold num" style="font-size:23px;">Rp607.000</span></div>
        <div class="inp between"><span class="muted">Hitung Fisik Laci</span><span class="bold num" style="font-size:24px;">Rp607.000</span></div>
        <div class="between"><span class="muted">Selisih Kas</span><span class="bold teal num" style="font-size:23px;">Rp0 (Cocok)</span></div>
      </div>
      <div class="card between" style="margin-top:auto;">
        <div><div class="bold" style="font-size:22px;">${IC.printer} RPP02N Thermal 58mm</div><div class="muted">Bluetooth &middot; Terhubung</div></div>
        <span class="pill teal" style="background:var(--teal-soft);">Siap Cetak</span>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Simpan Tutup Kas Harian</div></div>
  `;

  const rekapHtml = () => `
    <div class="scroll-area">
      ${lapSubTabs('rekap')}
      <div class="row gap8" style="flex-wrap:wrap;">
        <span class="pill" style="background:var(--slate);color:#fff;">Semua HP</span>
        <span class="pill">${IC.phone} HP 1</span>
        <span class="pill">${IC.phone} HP 2</span>
        <span class="pill">${IC.user} Syifa</span>
        <span class="pill">${IC.user} Kasir 2</span>
      </div>
      <div class="card">
        <div class="between"><span class="bold" style="font-size:22px;">Penjualan #SYF001</span><span class="bold teal num" style="font-size:23px;">+Rp105.000</span></div>
        <div class="between" style="margin-top:10px;"><span class="pill teal" style="background:var(--teal-soft);">${IC.user} Syifa &middot; ${IC.phone} HP 1</span><span class="muted">09:16</span></div>
      </div>
      <div class="card">
        <div class="between"><span class="bold" style="font-size:22px;">Top-Up DANA (Jasa)</span><span class="bold sky num" style="font-size:23px;">+Rp52.000</span></div>
        <div class="between" style="margin-top:10px;"><span class="pill sky" style="background:var(--sky-soft);">${IC.user} Kasir 2 &middot; ${IC.phone} HP 2</span><span class="muted">09:20</span></div>
      </div>
      <div class="card">
        <div class="between"><span class="bold danger" style="font-size:22px;">Buang Basi: Bawang</span><span class="bold danger num" style="font-size:23px;">-Rp16.000</span></div>
        <div class="between" style="margin-top:10px;"><span class="pill danger" style="background:var(--danger-soft);">${IC.user} Syifa &middot; ${IC.phone} HP 1</span><span class="muted">08:40</span></div>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">${IC.sync} Sync Cloud Manual (09:40)</div></div>
  `;

  const auditHtml = () => `
    <div class="scroll-area">
      ${lapSubTabs('audit')}
      <div class="row gap8"><span class="pill" style="background:var(--slate);color:#fff;">Semua</span><span class="pill">Ubah Harga</span><span class="pill">Batal/Basi</span><span class="pill">Cloud</span></div>
      <div class="card">
        <div class="between"><span class="bold sky" style="font-size:21px;">UBAH HARGA &rsaquo; Riwayat Harga</span><span class="muted">09:05</span></div>
        <div class="semi" style="font-size:21px;margin-top:6px;">Minyak 1L: Rp17.000 &rarr; Rp18.000</div>
        <div class="muted">${IC.user} Syifa &middot; ${IC.phone} HP 1 Utama</div>
      </div>
      <div class="card">
        <div class="between"><span class="bold teal" style="font-size:21px;">AUTO-SYNC CLOUD</span><span class="muted">09:40</span></div>
        <div class="semi" style="font-size:21px;margin-top:6px;">12 data terkirim ke server (0 konflik)</div>
        <div class="muted">Server POS-Syifa &middot; Otomatis Online</div>
      </div>
      <div class="card">
        <div class="between"><span class="bold danger" style="font-size:21px;">CATAT PRODUK BASI</span><span class="muted">08:40</span></div>
        <div class="semi" style="font-size:21px;margin-top:6px;">Bawang Merah -0.5 kg (Rugi Rp16.000)</div>
        <div class="muted">${IC.user} Syifa &middot; ${IC.phone} HP 1 Utama</div>
      </div>
    </div>
    <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Lanjut Tutup Kas Harian</div></div>
  `;

  if (t < s1) {
    pill.textContent = 'Laporan Grafis 7 Hari & Decision Cards';
    vp.innerHTML = `<div class="layer">${ringkasanHtml()}</div>`;
  } else if (t < s2) {
    pill.textContent = 'Drill-Down Top 5 Laku & Kurang Laku';
    const pPush = prog(t, s1, 0.36);
    const slowMode = t >= s1 + 5.8;
    vp.innerHTML = pushLayerWrap(ringkasanHtml(), top5Html(slowMode), pPush);
  } else if (t < s3) {
    pill.textContent = 'Auto-Sync Cloud & Antrean Offline';
    const synced = t >= s2 + 4.8;
    vp.innerHTML = `<div class="layer">${cloudSyncHtml(synced)}</div>`;
  } else if (t < s4) {
    pill.textContent = 'Rekap Transaksi (Kasir & Device)';
    const pIn = easeOutCubic(prog(t, s3, 0.32));
    vp.innerHTML = `<div class="layer" style="transform:translateX(${((1-pIn)*28).toFixed(1)}px);opacity:${(0.3+0.7*pIn).toFixed(3)};">${rekapHtml()}</div>`;
  } else {
    pill.textContent = 'Log Audit & Tutup Kas Harian';
    const inTutup = t >= s4 + 9.2;
    const pPush = prog(t, s4 + 9.2, 0.34);
    vp.innerHTML = inTutup ? pushLayerWrap(auditHtml(), cloudSyncHtml(true), pPush) : `<div class="layer">${auditHtml()}</div>`;
  }
}
"""
}


def build_html(ep_id: str) -> str:
    cfg = TIMINGS[ep_id]
    _, ep_badge = EP_FILES[ep_id]
    data_json = json.dumps(cfg, ensure_ascii=False)
    renderer_js = EP_RENDERERS[ep_id]
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<title>POS-Syifa V5 {ep_id}</title>
<style>{BASE_CSS}</style>
</head>
<body>
<div class="stage">
  <div class="progress-track"><div id="progFill" class="progress-fill"></div></div>
  <div class="hud-top">
    <div class="ep-pill"><span class="ep-dot"></span><span>{ep_badge}</span></div>
    <div id="stepPill" class="step-pill">{cfg['title']}</div>
  </div>
  <div class="phone">
    <div class="statusbar"><span>09:15</span><div class="notch"></div><span>5G &middot; 98%</span></div>
    <div class="top-tabs">
      <div class="ttab act-teal" data-t="0"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M3 9l2-5h14l2 5"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v8h14v-8"/></svg><span>Toko</span></div>
      <div class="ttab" data-t="1"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="M16 12h4"/></svg><span>Saldo</span></div>
      <div class="ttab" data-t="2"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2V3z"/><path d="M9 8h6M9 12h6M9 16h4"/></svg><span>Kasbon</span></div>
      <div class="ttab" data-t="3"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg><span>Laporan</span></div>
      <div id="tabSlider" class="tab-slider"></div>
    </div>
    <div id="viewport" class="viewport"></div>
  </div>
  <div class="caption-wrap"><div id="captionBox" class="caption-box"></div></div>
</div>
<script>
const DATA = {data_json};
{SHARED_JS}
{renderer_js}
window.__renderAt = function(t) {{
  const pct = clamp(t / DATA.duration) * 100;
  document.getElementById('progFill').style.width = pct.toFixed(2) + '%';
  renderScene(t);
  updateCaption(t);
}};
window.__HYPERFRAMES_SEEK__ = window.__renderAt;
window.__HYPERFRAMES_DURATION__ = DATA.duration;
window.__renderAt(1.6);
</script>
</body>
</html>
"""


def main():
    for ep_id, (fn, _) in EP_FILES.items():
        out = COMP_DIR / fn
        html = build_html(ep_id)
        out.write_text(html, encoding="utf-8")
        print(f"WROTE {out} ({len(html):,} bytes, dur={TIMINGS[ep_id]['duration']}s)")


if __name__ == "__main__":
    main()
