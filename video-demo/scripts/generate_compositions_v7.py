#!/usr/bin/env python3
"""
Generate 7 standalone 1080x1920 60fps Hybrid 08+05 HTML compositions (V7 Complete 33-Screen Series)
with Tactile Neo-Brutalist Spring Tweens, Directional Push Layers, Spring Bottom Sheets + Stagger,
Rolling Number Counters, Animated Progress Bars & Charts, Keypad/PIN Typing, Thermal Paper Roll-Out,
and Tactile Touch Ring + Tap Ripple.
"""
import json
from pathlib import Path

ROOT = Path("/working_dir/c_c0433bea886374e9/POS-Syifa")
TIMINGS = json.loads((ROOT / "video-demo/assets/timings_v7.json").read_text(encoding="utf-8"))
COMP_DIR = ROOT / "video-demo/compositions"
COMP_DIR.mkdir(parents=True, exist_ok=True)

EP_META = {
    "ep1": ("v7_ep1_buka_toko_notif_pengaturan_pengguna.html", "EP 1 / 7", "Buka Toko · Pengaturan & Pengguna"),
    "ep2": ("v7_ep2_produk_label_harga_belanja_stok.html", "EP 2 / 7", "Produk · Label 58mm & Belanja Stok"),
    "ep3": ("v7_ep3_kasir_scan_curah_tahan_struk_pin.html", "EP 3 / 7", "Kasir · Curah Desimal, Tahan & Struk"),
    "ep4": ("v7_ep4_catat_basi_opname_daftar_belanja.html", "EP 4 / 7", "Stok · Basi, Opname & Daftar Belanja"),
    "ep5": ("v7_ep5_jasa_saldo_kelola_transfer_internal.html", "EP 5 / 7", "Jasa Saldo · Kelola & Transfer"),
    "ep6": ("v7_ep6_kasbon_hybrid_aging_plafon_cicil.html", "EP 6 / 7", "Kasbon Hybrid · Aging, Plafon & Cicil"),
    "ep7": ("v7_ep7_tutup_hari_laporan_audit_kas_backup.html", "EP 7 / 7", "Tutup Hari · Laporan, Kas & Backup WA"),
}

COMMON_CSS = """
:root {
  --teal: #0F766E; --teal-soft: #E6F4F2;
  --sky: #0369A1; --sky-soft: #E0F2FE;
  --amber: #92400E; --amber-soft: #FEF3C7;
  --slate: #0F172A; --ink: #0F172A;
  --muted: #64748B; --canvas: #F8FAFC;
  --white: #FFFFFF; --line: #E2E8F0;
  --danger: #DC2626; --danger-soft: #FEE2E2;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px; height: 1920px; overflow: hidden;
  font-family: -apple-system, BlinkMacSystemFont, "Plus Jakarta Sans", "Segoe UI", Roboto, sans-serif;
  background: radial-gradient(circle at 20% 8%, #132A2E 0%, #0B141A 55%, #070C10 100%);
  color: var(--ink);
  -webkit-font-smoothing: antialiased;
}
.stage {
  width: 1080px; height: 1920px; position: relative;
  display: flex; flex-direction: column; align-items: center;
  padding: 34px 40px 40px;
}
.progress-track { position: absolute; top: 0; left: 0; right: 0; height: 8px; background: rgba(255,255,255,0.12); }
.progress-fill { height: 100%; width: 0%; background: #2DD4BF; }

.hud-top {
  width: 960px; display: flex; align-items: center; justify-content: space-between;
  margin-bottom: 20px;
}
.ep-pill {
  display: inline-flex; align-items: center; gap: 12px;
  padding: 11px 24px; border-radius: 999px;
  background: rgba(15, 23, 42, 0.85);
  border: 2px solid rgba(45, 212, 191, 0.5);
  color: #F8FAFC; font-size: 24px; font-weight: 800; letter-spacing: 0.03em;
}
.ep-dot { width: 14px; height: 14px; border-radius: 50%; background: #2DD4BF; }
.step-pill {
  padding: 11px 22px; border-radius: 999px;
  background: rgba(15, 23, 42, 0.85);
  border: 2px solid rgba(255,255,255,0.22);
  color: #E2E8F0; font-size: 22px; font-weight: 700;
}

/* Phone Shell 760 x 1460 */
.phone {
  width: 760px; height: 1460px;
  background: var(--canvas);
  border-radius: 60px;
  border: 14px solid #0F172A;
  box-shadow: 0 36px 90px rgba(0,0,0,0.58), 0 0 0 2px rgba(255,255,255,0.14);
  overflow: hidden;
  display: flex; flex-direction: column;
  position: relative;
}
.statusbar {
  height: 54px; padding: 12px 34px 0;
  display: flex; align-items: center; justify-content: space-between;
  font-size: 21px; font-weight: 800; background: var(--white);
  flex-shrink: 0; z-index: 40;
}
.notch { width: 140px; height: 28px; border-radius: 999px; background: #0F172A; }

.top-tabs {
  position: relative; display: grid; grid-template-columns: repeat(4, 1fr);
  background: var(--white); border-bottom: 3.5px solid var(--slate);
  padding: 8px 14px 0; flex-shrink: 0; z-index: 35;
}
.ttab {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 13px 6px 15px; font-size: 22px; font-weight: 800; color: var(--muted);
}
.ttab svg { width: 24px; height: 24px; flex-shrink: 0; }
.ttab.act-teal { color: var(--teal); }
.ttab.act-sky { color: var(--sky); }
.ttab.act-amber { color: var(--amber); }
.ttab.act-slate { color: var(--slate); }
.tab-slider {
  position: absolute; bottom: -2px; height: 6px; width: 22%;
  border-radius: 999px; background: var(--teal);
}

.viewport {
  flex: 1; position: relative; overflow: hidden; background: var(--canvas);
}
.layer {
  position: absolute; inset: 0;
  display: flex; flex-direction: column;
  background: var(--canvas);
  will-change: transform, opacity;
}
.scroll-area {
  flex: 1; padding: 18px 22px;
  display: flex; flex-direction: column; gap: 14px;
  overflow: hidden;
}
.thumb-dock {
  background: var(--white); border-top: 3.5px solid var(--slate);
  padding: 16px 20px 22px; display: flex; gap: 14px; align-items: center; flex-shrink: 0;
}

/* Neo-Brutalism Lite Primitives */
.card {
  background: var(--white); border: 3px solid var(--slate);
  border-radius: 22px; padding: 16px 18px;
  box-shadow: 5px 5px 0 var(--slate);
}
.card-flat {
  background: var(--white); border: 2.5px solid var(--slate);
  border-radius: 18px; padding: 14px 16px;
}
.inp {
  background: var(--white); border: 3px solid var(--slate);
  border-radius: 16px; padding: 12px 16px;
}
.pill {
  border: 2.5px solid var(--slate); background: var(--white);
  border-radius: 999px; padding: 7px 16px;
  font-size: 19px; font-weight: 800;
  box-shadow: 3px 3px 0 var(--slate);
  display: inline-flex; align-items: center; gap: 6px;
}
.info-tag {
  border: 2px solid #CBD5E1; background: var(--canvas);
  border-radius: 12px; padding: 6px 13px;
  font-size: 18px; font-weight: 700; color: var(--ink);
  display: inline-flex; align-items: center; gap: 6px;
}
.btn-act {
  border: 3px solid var(--slate); background: var(--white);
  border-radius: 15px; padding: 10px 16px;
  font-size: 19px; font-weight: 800; color: var(--ink);
  box-shadow: 4px 4px 0 var(--slate);
  display: inline-flex; align-items: center; justify-content: center; gap: 7px;
}
.btn-solid {
  border: 3px solid var(--slate); border-radius: 18px;
  padding: 16px 20px; font-weight: 800; font-size: 22px;
  text-align: center; color: var(--white);
  box-shadow: 5px 5px 0 var(--slate);
  display: inline-flex; align-items: center; justify-content: center; gap: 10px;
}

.row { display: flex; align-items: center; }
.between { display: flex; align-items: center; justify-content: space-between; }
.g8 { gap: 8px; } .g12 { gap: 12px; } .g16 { gap: 16px; }
.bold { font-weight: 800; } .semi { font-weight: 700; }
.num { font-variant-numeric: tabular-nums; }
.muted { color: var(--muted); font-size: 19px; }
.lbl { color: var(--muted); font-size: 17px; font-weight: 700; }
.h2 { font-size: 26px; font-weight: 900; letter-spacing: -0.02em; }
.h3 { font-size: 22px; font-weight: 800; }
.big { font-size: 32px; font-weight: 900; }
.teal { color: var(--teal); } .sky { color: var(--sky); }
.amber { color: var(--amber); } .danger { color: var(--danger); }

/* Modals & Thermal Paper */
.modal-backdrop {
  position: absolute; inset: 0; background: rgba(15, 23, 42, 0.56);
  display: flex; flex-direction: column; justify-content: flex-end; z-index: 45;
}
.sheet-modal {
  background: var(--white); border-top: 4px solid var(--slate);
  border-radius: 34px 34px 0 0; padding: 18px 24px 28px;
  display: flex; flex-direction: column; gap: 14px;
}
.drag-bar { width: 84px; height: 8px; border-radius: 999px; background: #94A3B8; margin: 0 auto 4px; }
.receipt-paper {
  background: #FFFFFF; border: 3px dashed var(--slate);
  border-radius: 18px; padding: 18px 20px;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 20px; line-height: 1.5;
  overflow: hidden;
}

/* Push notification banner */
.notif-banner {
  position: absolute; top: 64px; left: 20px; right: 20px; z-index: 60;
  background: #0F172A; color: #FFFFFF;
  border: 3px solid #2DD4BF; border-radius: 24px;
  padding: 18px 20px;
  box-shadow: 0 18px 40px rgba(0,0,0,0.45);
}

/* Tactile Touch Ring & Tap Ripple */
.touch-cursor {
  position: absolute; z-index: 90; pointer-events: none;
  width: 78px; height: 78px; margin-left: -39px; margin-top: -39px;
  border-radius: 50%;
  background: rgba(37, 99, 235, 0.34);
  border: 5px solid #2563EB;
  box-shadow: 0 0 0 6px #FFFFFF, 0 10px 26px rgba(15, 23, 42, 0.45);
  display: flex; align-items: center; justify-content: center;
}
.touch-dot {
  width: 22px; height: 22px; border-radius: 50%;
  background: #1D4ED8; border: 3px solid #FFFFFF;
}
.touch-ripple {
  position: absolute; z-index: 89; pointer-events: none;
  width: 84px; height: 84px; margin-left: -42px; margin-top: -42px;
  border-radius: 50%; border: 6px solid #2563EB;
  box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.85);
  opacity: 0;
}

/* Intro / Outro Overlay */
.intro-card, .outro-card {
  position: absolute; inset: 0; z-index: 80;
  background: linear-gradient(155deg, #0F172A 0%, #0F766E 100%);
  color: #FFFFFF; display: flex; flex-direction: column;
  align-items: center; justify-content: center; text-align: center;
  padding: 48px; gap: 22px;
}
.intro-badge {
  padding: 10px 24px; border-radius: 999px;
  background: rgba(255,255,255,0.16); border: 2px solid #2DD4BF;
  font-size: 22px; font-weight: 800; letter-spacing: 0.05em;
}
.intro-title { font-size: 46px; font-weight: 900; line-height: 1.18; }
.intro-sub { font-size: 24px; color: #CCFBF1; font-weight: 600; max-width: 600px; line-height: 1.4; }

/* Bottom Dynamic Word Captions */
.caption-box {
  width: 960px; min-height: 168px; margin-top: 24px;
  padding: 18px 28px; border-radius: 26px;
  background: rgba(15, 23, 42, 0.88);
  border: 2.5px solid rgba(45, 212, 191, 0.35);
  display: flex; flex-wrap: wrap; align-items: center; align-content: center; justify-content: center; text-align: center;
  gap: 4px 10px; overflow: hidden;
  color: #F8FAFC; font-size: 29px; font-weight: 800; line-height: 1.35;
}
.cap-word { display: inline-block; color: #CBD5E1; }
.cap-word.active { color: #2DD4BF; transform: scale(1.06); }
.cap-word.past { color: #FFFFFF; }
"""

COMMON_JS = """
const IC = {
  store: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l2-5h14l2 5"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v8h14v-8"/></svg>',
  wallet: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="M16 12h4"/></svg>',
  receipt: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2V3z"/><path d="M9 8h6M9 12h6M9 16h4"/></svg>',
  chart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
  scan: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M4 7V5a1 1 0 0 1 1-1h2M20 7V5a1 1 0 0 0-1-1h-2M4 17v2a1 1 0 0 0 1 1h2M20 17v2a1 1 0 0 1-1 1h-2M5 12h14"/></svg>',
  printer: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M6 9V3h12v6"/><rect x="4" y="9" width="16" height="8" rx="2"/><path d="M6 14h12v7H6z"/></svg>',
  wa: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-5.1A8.5 8.5 0 1 1 21 11.5z"/></svg>',
  trash: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/></svg>',
  user: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><circle cx="12" cy="8" r="4"/><path d="M4 20a8 8 0 0 1 16 0"/></svg>',
  gear: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/></svg>'
};

const clamp = (x, a=0, b=1) => Math.max(a, Math.min(b, x));
const invLerp = (t, t0, t1) => clamp((t - t0) / Math.max(0.0001, t1 - t0));
const easeOut = u => 1 - Math.pow(1 - clamp(u), 3);
const easeInOut = u => { u = clamp(u); return u < 0.5 ? 4*u*u*u : 1 - Math.pow(-2*u+2, 3)/2; };
const spring = u => {
  u = clamp(u);
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2);
};
const fmtRp = n => 'Rp' + Math.round(n).toLocaleString('id-ID');
const rollRp = (a, b, u) => fmtRp(a + (b - a) * easeOut(u));
const typeStr = (str, u) => str.slice(0, Math.floor(clamp(u) * (str.length + 0.001)));

function pressStyle(t, tapT, dur=0.28) {
  if (t < tapT || t > tapT + dur) return '';
  const u = (t - tapT) / dur;
  const down = u < 0.42 ? easeOut(u / 0.42) : 1 - spring((u - 0.42) / 0.58);
  const d = Math.max(0, down);
  const px = (3.5 * d).toFixed(1);
  const sh = (5 * (1 - d)).toFixed(1);
  return `transform:translate(${px}px,${px}px) scale(${(1 - 0.025*d).toFixed(3)});box-shadow:${sh}px ${sh}px 0 var(--slate);`;
}

function popStyle(t, t0, dur=0.38) {
  const u = invLerp(t, t0, t0 + dur);
  const s = 0.86 + 0.14 * spring(u);
  const o = easeOut(u * 1.4);
  return `opacity:${o.toFixed(3)};transform:scale(${s.toFixed(3)});`;
}

function staggerStyle(t, t0, idx, step=0.055) {
  const u = invLerp(t, t0 + idx * step, t0 + idx * step + 0.34);
  const y = 26 * (1 - spring(u));
  const o = easeOut(u * 1.5);
  return `opacity:${o.toFixed(3)};transform:translateY(${y.toFixed(1)}px);`;
}

function renderTopTabs(activeIdx, prevIdx, transU) {
  const colors = ['#0F766E', '#0369A1', '#92400E', '#0F172A'];
  const cls = ['act-teal', 'act-sky', 'act-amber', 'act-slate'];
  const pos = (prevIdx + (activeIdx - prevIdx) * spring(transU));
  const leftPct = (pos * 25 + 1.5).toFixed(2);
  const col = colors[activeIdx];
  return `
    <div class="top-tabs">
      <div class="ttab ${activeIdx===0?cls[0]:''}">${IC.store}<span>Toko</span></div>
      <div class="ttab ${activeIdx===1?cls[1]:''}">${IC.wallet}<span>Saldo</span></div>
      <div class="ttab ${activeIdx===2?cls[2]:''}">${IC.receipt}<span>Kasbon</span></div>
      <div class="ttab ${activeIdx===3?cls[3]:''}">${IC.chart}<span>Laporan</span></div>
      <div class="tab-slider" style="left:${leftPct}%;background:${col};"></div>
    </div>
  `;
}

function renderLaporanSub(active) {
  const items = [
    ['ringkasan', 'Ringkasan'], ['rekap', 'Rekap'], ['audit', 'Audit'],
    ['tutupkas', 'Tutup Kas'], ['atur', 'Atur']
  ];
  return `<div class="row g8" style="flex-wrap:wrap;">` + items.map(([k, l]) =>
    `<span class="pill" style="${active===k?'background:var(--slate);color:#fff;':''}padding:6px 13px;font-size:17px;">${k==='atur'?IC.gear+' ':''}${l}</span>`
  ).join('') + `</div>`;
}

function renderTokoSub(active) {
  const items = [['katalog','Katalog'],['riwayat','Riwayat (4)'],['produk','Produk']];
  return `<div class="row g8">` + items.map(([k, l]) =>
    `<span class="pill" style="${active===k?'background:var(--teal);color:#fff;':''}">${l}</span>`
  ).join('') + `</div>`;
}

function renderTouch(t, pts) {
  // Blue cursor: hidden while idle/stationary, fades in right before next tap & while gliding between nearby taps
  if (!pts || !pts.length) return '';
  const PRE = 0.85, POST = 0.65, GLIDE_MAX = 2.6;
  let x = 0, y = 0, op = 0, tapAge = 99, active = false;

  for (let i = 0; i < pts.length; i++) {
    const cur = pts[i];
    const prev = i > 0 ? pts[i - 1] : null;
    const next = i < pts.length - 1 ? pts[i + 1] : null;
    const glideFromPrev = prev && (cur.t - prev.t <= GLIDE_MAX);
    const glideToNext = next && (next.t - cur.t <= GLIDE_MAX);

    if (glideToNext && t >= cur.t && t <= next.t) {
      const moveStart = Math.max(cur.t + 0.35, next.t - 0.85);
      const u = easeInOut(invLerp(t, moveStart, next.t));
      x = cur.x + (next.x - cur.x) * u;
      y = cur.y + (next.y - cur.y) * u;
      op = 1;
      if (cur.tap && t >= cur.t) tapAge = Math.min(tapAge, t - cur.t);
      if (next.tap && t >= next.t) tapAge = Math.min(tapAge, t - next.t);
      active = true;
      break;
    }

    const winStart = glideFromPrev ? cur.t : cur.t - PRE;
    const winEnd = glideToNext ? cur.t : cur.t + POST;
    if (t >= winStart && t <= winEnd) {
      if (t < cur.t) {
        const u = easeOut(invLerp(t, cur.t - PRE, cur.t));
        // Approach glide from previous position direction (or bottom-right for first tap)
        let dx = 64, dy = 88;
        if (prev) {
          const vx = prev.x - cur.x, vy = prev.y - cur.y;
          const len = Math.hypot(vx, vy) || 1;
          dx = (vx / len) * Math.min(115, len);
          dy = (vy / len) * Math.min(115, len);
        }
        x = cur.x + dx * (1 - u);
        y = cur.y + dy * (1 - u);
        op = easeOut(invLerp(t, cur.t - PRE, cur.t - PRE + 0.24));
      } else {
        x = cur.x;
        y = cur.y;
        op = 1 - easeInOut(invLerp(t, cur.t + 0.36, cur.t + POST));
        if (cur.tap) tapAge = Math.min(tapAge, t - cur.t);
      }
      active = true;
      break;
    }
  }
  if (!active || op <= 0.01) return '';
  const tapScale = tapAge < 0.24 ? (1 - 0.25 * Math.sin((tapAge / 0.24) * Math.PI)) : 1;
  let ripple = '';
  if (tapAge < 0.50) {
    const ru = tapAge / 0.50;
    ripple = `<div class="touch-ripple" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;transform:scale(${(0.55 + 1.75*easeOut(ru)).toFixed(2)});opacity:${(0.92*(1-ru)).toFixed(2)};"></div>`;
  }
  return ripple + `<div class="touch-cursor" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;opacity:${clamp(op).toFixed(3)};transform:scale(${tapScale.toFixed(3)});"><div class="touch-dot"></div></div>`;
}

function renderCaptions(t, words) {
  if (!words || !words.length) return '';
  let activeIdx = -1;
  for (let i = 0; i < words.length; i++) {
    const ws = words[i].s ?? words[i].start;
    const we = words[i].e ?? words[i].end;
    if (t >= ws && t <= we + 0.65) activeIdx = i;
  }
  const firstS = words[0].s ?? words[0].start;
  if (activeIdx === -1) {
    if (t < firstS) return `<span style="color:#94A3B8;font-size:26px;">POS-Syifa &middot; Hybrid 08+05</span>`;
    return `<span style="color:#2DD4BF;font-size:26px;">Toko Syifa &middot; Offline-First POS</span>`;
  }
  const winSize = 9;
  const page = Math.floor(activeIdx / winSize);
  const slice = words.slice(page * winSize, (page + 1) * winSize);
  return slice.map((w, idx) => {
    const gi = page * winSize + idx;
    const cls = gi === activeIdx ? 'active' : (gi < activeIdx ? 'past' : '');
    return `<span class="cap-word ${cls}">${w.w}</span>`;
  }).join('');
}
"""

# Episode-specific renderFrame(t, scenes) bodies
EP_BODIES = {
"ep1": r"""
function renderFrame(t, S) {
  const s0 = S[0], s1 = S[1], s2 = S[2];
  let stepLabel = '1/3 · Notifikasi Pagi 07:30';
  if (t >= s1.start) stepLabel = '2/3 · Laporan > Atur (Kasir & Printer)';
  if (t >= s2.start) stepLabel = '3/3 · Manajemen Pengguna & PIN';

  const notifU = spring(invLerp(t, s0.start + 0.2, s0.start + 0.9));
  const tapNotif = s0.start + 4.2;
  const pushAtur = easeOut(invLerp(t, s1.start, s1.start + 0.45));
  const tapUser = s2.start - 0.35;
  const pushUser = spring(invLerp(t, s2.start, s2.start + 0.42));

  const layer33 = `
    <div class="layer" style="transform:scale(${(1 - 0.05*pushAtur).toFixed(3)});opacity:${(1 - 0.35*pushAtur).toFixed(2)};">
      <div class="scroll-area" style="padding-top:26px;">
        <div class="between"><span class="h2">&lsaquo; Notifikasi &amp; Backup</span><span class="info-tag">Owner</span></div>
        <div class="card" style="${staggerStyle(t, s0.start + 0.4, 0)}background:var(--amber-soft);border-color:var(--amber);">
          <div class="between"><span class="h3 amber">Pengingat Pagi Otomatis</span><span class="pill" style="background:var(--teal);color:#fff;">07:30 WIB</span></div>
          <div class="muted" style="margin-top:8px;color:var(--ink);">Cek offline setiap pagi sebelum toko buka:</div>
          <div class="row g12" style="margin-top:12px;">
            <span class="info-tag danger" style="background:var(--danger-soft);">2 Hampir Kedaluwarsa</span>
            <span class="info-tag amber" style="background:#fff;">3 Stok Menipis</span>
          </div>
        </div>
        <div class="card" style="${staggerStyle(t, s0.start + 0.4, 1)}">
          <div class="between"><span class="h3">Bawang Merah</span><span class="info-tag amber" style="background:var(--amber-soft);">Exp +5 hari</span></div>
          <div class="muted" style="margin-top:6px;">Stok aktif 5.25 kg &middot; Prioritas jual hari ini</div>
        </div>
        <div class="card" style="${staggerStyle(t, s0.start + 0.4, 2)}">
          <div class="between"><span class="h3">Minyak Goreng 1L</span><span class="info-tag danger" style="background:var(--danger-soft);">Sisa 6 L</span></div>
          <div class="muted" style="margin-top:6px;">Di bawah batas minimum 10 L &middot; Siap Belanja Stok</div>
        </div>
      </div>
    </div>`;

  const layer31 = t < s1.start - 0.05 ? '' : `
    <div class="layer" style="transform:translateX(${((1-pushAtur)*100).toFixed(1)}%) scale(${(1-0.05*pushUser).toFixed(3)});">
      <div class="scroll-area">
        ${renderLaporanSub('atur')}
        <div class="card" style="${staggerStyle(t, s1.start + 0.15, 0)}">
          <div class="between"><span class="h3">${IC.user} Kasir Aktif &amp; Perangkat</span><span class="info-tag teal" style="background:var(--teal-soft);">HP 1 Utama</span></div>
          <div class="row g12" style="margin-top:12px;">
            <span class="pill" style="background:var(--teal);color:#fff;">Syifa (Owner)</span>
            <span class="pill">Kasir 2 (Shift Sore)</span>
          </div>
          <div class="muted" style="margin-top:10px;">Tercatat otomatis di Rekap Transaksi &amp; Log Audit</div>
        </div>
        <div class="card between" style="${staggerStyle(t, s1.start + 0.15, 1)}">
          <div><div class="h3">${IC.printer} RPP02N Thermal 58mm</div><div class="muted">Bluetooth &middot; Auto-preview pasca jual</div></div>
          <span class="info-tag teal" style="background:var(--teal-soft);">Terhubung</span>
        </div>
        <div data-tap="ep1-user" class="btn-act between" style="${staggerStyle(t, s1.start + 0.15, 2)}${pressStyle(t, tapUser)}width:100%;padding:18px 20px;background:var(--amber-soft);">
          <span class="h3">${IC.user} Manajemen Pengguna &amp; PIN Owner</span>
          <span class="h2 amber">&rsaquo;</span>
        </div>
        <div class="btn-act between" style="${staggerStyle(t, s1.start + 0.15, 3)}width:100%;padding:18px 20px;background:var(--teal-soft);">
          <span class="h3 teal">${IC.wa} Notifikasi Pagi &amp; Backup + WA</span>
          <span class="h2 teal">&rsaquo;</span>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Simpan Pengaturan</div></div>
    </div>`;

  const layer32 = t < s2.start - 0.05 ? '' : `
    <div class="layer" style="transform:translateX(${((1-pushUser)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Manajemen Pengguna</span><span class="pill teal">+ Akun</span></div>
        <div class="card" style="${staggerStyle(t, s2.start + 0.12, 0)}">
          <div class="between"><span class="h3">${IC.user} Syifa (Pemilik)</span><span class="info-tag" style="background:var(--slate);color:#fff;">Owner</span></div>
          <div class="muted" style="margin-top:6px;">Akses penuh &middot; PIN aktif &middot; HP 1 Utama</div>
        </div>
        <div class="card" style="${staggerStyle(t, s2.start + 0.12, 1)}">
          <div class="between"><span class="h3">${IC.user} Kasir 2 (Siti)</span><span class="info-tag teal" style="background:var(--teal-soft);">Kasir</span></div>
          <div class="muted" style="margin-top:6px;">Terkunci: Batal Nota, Ubah Harga, Laba Bersih</div>
        </div>
        <div class="card" style="${staggerStyle(t, s2.start + 0.12, 2)}background:var(--amber-soft);border-color:var(--amber);">
          <div class="h3 amber">Otorisasi PIN Owner (Aksi Sensitif)</div>
          <div class="muted" style="margin-top:6px;color:var(--ink);">Batal Nota &amp; Ubah Harga wajib verifikasi PIN 6 digit:</div>
          <div data-tap="ep1-pin" class="row g12" style="margin-top:16px;justify-content:center;">
            ${[0,1,2,3,4,5].map(i => {
              const filled = t > s2.start + 5.2 + i * 0.25;
              return `<span class="pill" style="width:58px;height:58px;justify-content:center;font-size:26px;${filled?'background:var(--slate);color:#fff;':''}">${filled?'&#9679;':'_'}</span>`;
            }).join('')}
          </div>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Kunci Matriks Izin Peran</div></div>
    </div>`;

  const banner = t < s1.start - 0.2 ? `
    <div data-tap="ep1-notif" class="notif-banner" style="transform:translateY(${((1-notifU)*-180).toFixed(1)}px);opacity:${clamp(notifU).toFixed(2)};">
      <div class="between"><span class="bold" style="color:#2DD4BF;font-size:20px;">POS-Syifa &middot; Pengingat Pagi</span><span style="color:#94A3B8;font-size:18px;">07:30 WIB</span></div>
      <div style="font-size:21px;margin-top:6px;font-weight:700;">2 produk mendekati kedaluwarsa &amp; 3 stok menipis. Ketuk cek sekarang.</div>
    </div>` : '';

  const touchPts = [
    {t: tapNotif, target: 'ep1-notif', tap: true},
    {t: tapUser, target: 'ep1-user', tap: true},
    {t: s2.start + 5.2, target: 'ep1-pin', tap: true},
  ];

  return { stepLabel, tabs: renderTopTabs(3, 3, 1), body: layer33 + layer31 + layer32 + banner, touchPts };
}
""",

"ep2": r"""
function renderFrame(t, S) {
  const s0 = S[0], s1 = S[1], s2 = S[2], s3 = S[3];
  let stepLabel = '1/4 · Produk & Tambah Kangkung';
  if (t >= s1.start) stepLabel = '2/4 · Detail, Label 58mm & Harga';
  if (t >= s2.start) stepLabel = '3/4 · Belanja Stok Eceran (Minyak)';
  if (t >= s3.start) stepLabel = '4/4 · Multi-Satuan (2 Dus -> 80 pcs)';

  const isList = t >= s0.start + 3.2 && t < s0.start + 6.5;
  const openAdd = spring(invLerp(t, s0.start + 7.2, s0.start + 7.65));
  const savedKangkung = t >= s0.end - 2.2;
  const pushDetail = spring(invLerp(t, s1.start, s1.start + 0.42));
  const openLabel = spring(invLerp(t, s1.start + 5.2, s1.start + 5.65));
  const closeLabel = 1 - easeOut(invLerp(t, s1.start + 11.2, s1.start + 11.55));
  const labelU = openLabel * closeLabel;
  const rollLabel = easeOut(invLerp(t, s1.start + 6.0, s1.start + 8.5));
  const pushHarga = spring(invLerp(t, s1.start + 11.8, s1.start + 12.25));

  const openStok = spring(invLerp(t, s2.start, s2.start + 0.42));
  const stokSaved = invLerp(t, s2.start + 9.5, s2.start + 11.2);
  const minyakQty = Math.round(6 + 18 * easeOut(stokSaved));

  const openMulti = spring(invLerp(t, s3.start, s3.start + 0.42));
  const multiConv = easeOut(invLerp(t, s3.start + 4.0, s3.start + 7.2));
  const indomieQty = Math.round(12 + 80 * easeOut(invLerp(t, s3.start + 9.5, s3.start + 11.5)));

  const items = [
    {n:'Beras 5 kg', p:'Rp68.000', s:'12 pcs', tag:'Terlaris', bg:'var(--teal-soft)', fg:'var(--teal)'},
    {n:'Bawang Merah', p:'Rp40.000/kg', s:'5.25 kg', tag:'Exp +5h', bg:'var(--amber-soft)', fg:'var(--amber)'},
    {n:'Minyak 1L', p:'Rp18.000', s:minyakQty+' L', tag:stokSaved>0?'Stok +18L':'Sisa 6 L', bg:'var(--sky-soft)', fg:'var(--sky)'},
    ...(savedKangkung ? [{n:'Kangkung Segar', p:'Rp5.000/ikat', s:'15 ikat', tag:'Baru +15', bg:'var(--teal-soft)', fg:'var(--teal)'}] : [])
  ];

  const layer09 = `
    <div class="layer" style="transform:scale(${(1-0.05*pushDetail).toFixed(3)});">
      <div class="scroll-area">
        <div class="between">${renderTokoSub('produk')}<span data-tap="ep2-toggle" class="pill" style="background:${isList?'var(--teal)':'#fff'};color:${isList?'#fff':'var(--ink)'};">${isList?'List':'Grid'}</span></div>
        <div class="row g12">
          <div class="btn-act sky" style="flex:1;background:var(--sky-soft);">Stok Opname &rsaquo;</div>
          <div class="btn-act amber" style="flex:1;background:var(--amber-soft);">Daftar Belanja (3) &rsaquo;</div>
        </div>
        <div class="row g8">
          <span class="pill" style="background:var(--teal);color:#fff;">Semua (24)</span>
          <span class="pill">Sembako</span>
          <span class="pill amber" style="background:var(--amber-soft);">Hampir Basi (2)</span>
        </div>
        <div style="display:grid;grid-template-columns:${isList?'1fr':'1fr 1fr'};gap:12px;">
          ${items.map((it, idx) => `
            <div ${idx===1?'data-tap="ep2-bawang"':''} class="card" style="${idx===3?popStyle(t, s0.end-2.2):''}">
              <span class="info-tag" style="background:${it.bg};color:${it.fg};">${it.tag}</span>
              <div class="h3" style="margin-top:8px;">${it.n}</div>
              <div class="h3 teal num">${it.p}</div>
              <div class="muted">Stok ${it.s} &middot; Detail &rsaquo;</div>
            </div>
          `).join('')}
        </div>
      </div>
      <div class="thumb-dock">
        <div class="btn-solid" style="background:var(--danger);">${IC.trash} Basi</div>
        <div data-tap="ep2-add" class="btn-solid" style="flex:1;background:var(--teal);${pressStyle(t, s0.start+7.0)}">+ Tambah Produk Baru</div>
      </div>
    </div>`;

  const modal15 = (t >= s0.start + 7.1 && t < s0.end - 2.0) ? `
    <div class="modal-backdrop" style="opacity:${clamp(openAdd).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-openAdd)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="h2">+ Tambah Produk Baru</div>
        <div class="inp"><div class="lbl">Nama Produk</div><div class="h3">Kangkung Segar</div></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="inp"><div class="lbl">Harga Modal</div><div class="h3 num">Rp3.000</div></div>
          <div class="inp"><div class="lbl">Harga Jual</div><div class="h3 teal num">Rp5.000 / ikat</div></div>
        </div>
        <div class="card-flat" style="background:var(--sky-soft);">
          <div class="between"><span class="h3 sky">Stok Awal &amp; Kedaluwarsa</span><span class="info-tag sky" style="background:#fff;">+15 ikat</span></div>
          <div class="muted" style="margin-top:6px;">Tanggal Kedaluwarsa: <strong>29 Des 2026</strong></div>
        </div>
        <div data-tap="ep2-save-prod" class="btn-solid" style="background:var(--teal);width:100%;${pressStyle(t, s0.end-2.3)}">Simpan Produk &amp; Stok Awal</div>
      </div>
    </div>` : '';

  const layer10 = t < s1.start - 0.05 ? '' : `
    <div class="layer" style="transform:translateX(${((1-pushDetail)*100).toFixed(1)}%) scale(${(1-0.04*pushHarga).toFixed(3)});">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Detail: Bawang Merah</span><span class="info-tag amber" style="background:var(--amber-soft);">Exp +5 hari</span></div>
        <div class="card">
          <div class="between">
            <div><div class="lbl">Harga Jual / Modal</div><div class="h2 teal num">Rp40.000 <span class="muted">/ Rp32.000/kg</span></div></div>
            <div style="text-align:right;"><div class="lbl">Stok Aktif</div><div class="h2 num">5.25 kg</div></div>
          </div>
          <div class="row g12" style="margin-top:14px;">
            <span class="info-tag teal" style="background:var(--teal-soft);">Margin +25%</span>
            <span class="info-tag">Curah: Preset + Desimal</span>
          </div>
          <div class="row g12" style="margin-top:16px;">
            <div data-tap="ep2-harga" class="btn-act sky" style="flex:1;background:var(--sky-soft);${pressStyle(t, s1.start+11.6)}">Riwayat Harga &rsaquo;</div>
            <div data-tap="ep2-label" class="btn-act" style="flex:1;${pressStyle(t, s1.start+5.0)}">${IC.printer} Cetak Label 58mm</div>
          </div>
        </div>
        <div class="card">
          <div class="h3">Riwayat Stok &amp; Transaksi Produk</div>
          <div class="between" style="margin-top:12px;padding-bottom:10px;border-bottom:2px solid var(--line);">
            <div><div class="bold" style="font-size:20px;">Restok Batch #B12</div><div class="muted">Kemarin &middot; Kasir 2 (HP 2)</div></div>
            <div class="h3 sky num">+5.25 kg</div>
          </div>
          <div class="between" style="margin-top:10px;">
            <div><div class="bold" style="font-size:20px;">Update Harga Jual</div><div class="muted">Syifa (HP 1) &middot; Rp38rb &rarr; Rp40rb</div></div>
            <span class="info-tag amber" style="background:var(--amber-soft);">+Rp2.000</span>
          </div>
        </div>
      </div>
      <div class="thumb-dock">
        <div class="btn-solid" style="background:var(--danger);">${IC.trash} Basi</div>
        <div class="btn-solid" style="flex:1;background:var(--teal);">+ Tambah Stok</div>
      </div>
    </div>`;

  const modal12 = labelU > 0.02 ? `
    <div class="modal-backdrop" style="opacity:${clamp(labelU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-labelU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2">${IC.printer} Cetak Label 58mm</span><span class="info-tag teal" style="background:var(--teal-soft);">RPP02N Siap</span></div>
        <div class="receipt-paper" style="text-align:center;clip-path:inset(0 0 ${((1-rollLabel)*100).toFixed(1)}% 0);">
          <div class="bold" style="font-size:24px;">KANGKUNG SEGAR</div>
          <div class="big teal num" style="margin:4px 0;">Rp5.000 / ikat</div>
          <div style="margin:10px auto;height:52px;width:82%;background:repeating-linear-gradient(90deg,#0F172A 0 4px,#fff 4px 8px,#0F172A 8px 14px,#fff 14px 18px);"></div>
          <div class="muted num">2001045000018 &middot; TOKO SYIFA</div>
        </div>
        <div data-tap="ep2-print-label" class="btn-solid" style="background:var(--teal);width:100%;${pressStyle(t, s1.start+10.6)}">${IC.printer} Cetak 5 Label (58mm)</div>
      </div>
    </div>` : '';

  const layer11 = (t >= s1.start + 11.7 && t < s2.start) ? `
    <div class="layer" style="transform:translateX(${((1-pushHarga)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Riwayat Perubahan Harga</span><span class="info-tag sky">Semua</span></div>
        <div class="card" style="${staggerStyle(t, s1.start+11.9, 0)}">
          <div class="between"><span class="h3">Bawang Merah (kg)</span><span class="info-tag amber" style="background:var(--amber-soft);">+Rp2.000</span></div>
          <div class="muted" style="margin-top:8px;">Jual: Rp38.000 &rarr; <strong class="teal">Rp40.000</strong> &middot; Modal Rp32.000</div>
          <div class="muted" style="margin-top:4px;">27 Des &middot; Syifa (HP 1) &middot; Harga pasar naik</div>
        </div>
        <div class="card" style="${staggerStyle(t, s1.start+11.9, 1)}">
          <div class="between"><span class="h3">Minyak Goreng 1L</span><span class="info-tag amber" style="background:var(--amber-soft);">+Rp1.000</span></div>
          <div class="muted" style="margin-top:8px;">Jual: Rp17.000 &rarr; <strong class="teal">Rp18.000</strong> &middot; Modal Rp15.800</div>
          <div class="muted" style="margin-top:4px;">25 Des &middot; Syifa (HP 1) &middot; Batch supplier baru</div>
        </div>
      </div>
    </div>` : '';

  const modal13 = (t >= s2.start - 0.05 && t < s3.start) ? `
    <div class="modal-backdrop" style="opacity:${clamp(openStok).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-openStok)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2 teal">+ Belanja Stok Eceran</span><span class="muted">Syifa &middot; HP 1</span></div>
        <div class="inp between"><span class="h3">Minyak Goreng 1L</span><span class="h3 teal num">Stok: ${minyakQty} L</span></div>
        <div class="row g12">
          <span class="pill" style="background:var(--teal);color:#fff;flex:1;justify-content:center;">Satuan Eceran (L)</span>
          <div data-tap="ep2-dus" class="btn-act sky" style="flex:1;background:var(--sky-soft);${pressStyle(t, s3.start-0.3)}">Satuan Beli (Dus) &rsaquo;</div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="inp"><div class="lbl">Qty Masuk</div><div class="h2 teal num">+18 Liter</div></div>
          <div class="inp"><div class="lbl">Harga Modal / L</div><div class="h2 num">Rp15.800</div></div>
        </div>
        <div class="card-flat" style="background:var(--sky-soft);">
          <div class="between"><span class="h3 sky">Total Belanja Stok</span><span class="h2 sky num">Rp284.400</span></div>
          <div class="row g8" style="margin-top:10px;">
            <span class="pill" style="background:var(--sky);color:#fff;">Dana Pribadi (Default)</span>
            <span class="pill">Potong Kas Laci</span>
          </div>
          <div class="muted" style="margin-top:8px;color:var(--sky);">Kas laci tidak terpotong &middot; Tutup Kas tetap cocok</div>
        </div>
        <div data-tap="ep2-save-stok" class="btn-solid" style="background:var(--teal);width:100%;${pressStyle(t, s2.start+9.2)}">Simpan Stok Masuk (6 L &rarr; ${minyakQty} L)</div>
      </div>
    </div>` : '';

  const modal14 = t >= s3.start - 0.05 ? `
    <div class="modal-backdrop" style="opacity:${clamp(openMulti).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-openMulti)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2 teal">+ Belanja Multi-Satuan</span><span class="info-tag sky">1 dus = 40 pcs</span></div>
        <div class="inp between"><span class="h3">Indomie Goreng</span><span class="h3 teal num">Stok: ${indomieQty} pcs</span></div>
        <div class="row g12">
          <span class="pill" style="flex:1;justify-content:center;">Satuan Eceran (pcs)</span>
          <span class="pill" style="background:var(--teal);color:#fff;flex:1;justify-content:center;">Satuan Beli (Dus)</span>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="inp"><div class="lbl">Qty Beli</div><div class="h2 teal num">2 Dus</div></div>
          <div class="inp"><div class="lbl">Total Harga Beli</div><div class="h2 num">Rp232.000</div></div>
        </div>
        <div class="card-flat" style="background:var(--sky-soft);${popStyle(t, s3.start + 3.8)}">
          <div class="between"><span class="h3 sky">Konversi Otomatis</span><span class="big sky num">+${Math.round(80*multiConv)} pcs</span></div>
          <div class="muted" style="margin-top:8px;color:var(--ink);">Harga modal baru: <strong>${rollRp(3100, 2900, multiConv)} / pcs</strong> &middot; Dana Pribadi</div>
        </div>
        <div data-tap="ep2-save-multi" class="btn-solid" style="background:var(--teal);width:100%;${pressStyle(t, s3.start+9.2)}">Simpan Belanja Stok (+80 pcs)</div>
      </div>
    </div>` : '';

  const touchPts = [
    {t: s0.start + 3.1, target: 'ep2-toggle', tap: true},
    {t: s0.start + 7.0, target: 'ep2-add', tap: true},
    {t: s0.end - 2.3, target: 'ep2-save-prod', tap: true},
    {t: s1.start - 0.3, target: 'ep2-bawang', tap: true},
    {t: s1.start + 5.0, target: 'ep2-label', tap: true},
    {t: s1.start + 10.6, target: 'ep2-print-label', tap: true},
    {t: s1.start + 11.6, target: 'ep2-harga', tap: true},
    {t: s2.start + 9.2, target: 'ep2-save-stok', tap: true},
    {t: s3.start - 0.3, target: 'ep2-dus', tap: true},
    {t: s3.start + 9.2, target: 'ep2-save-multi', tap: true},
  ];

  return { stepLabel, tabs: renderTopTabs(0, 0, 1), body: layer09 + modal15 + layer10 + modal12 + layer11 + modal13 + modal14, touchPts };
}
""",

"ep3": r"""
function renderFrame(t, S) {
  const s0 = S[0], s1 = S[1], s2 = S[2], s3 = S[3], s4 = S[4];
  let stepLabel = '1/5 · Scan Barcode Cepat';
  if (t >= s1.start) stepLabel = '2/5 · Barang Curah Preset & Desimal';
  if (t >= s2.start) stepLabel = '3/5 · Tahan Nota (Hold Cart)';
  if (t >= s3.start) stepLabel = '4/5 · Diskon, Struk 58mm & WA';
  if (t >= s4.start) stepLabel = '5/5 · Riwayat & PIN Batal Owner';

  const scanTotal = rollRp(68000, 86000, invLerp(t, s0.start + 4.5, s0.start + 6.2));
  const laserY = 240 + 180 * Math.sin(t * 3.5);

  const curahU = spring(invLerp(t, s1.start, s1.start + 0.42));
  const typedW = typeStr('0.35', invLerp(t, s1.start + 4.8, s1.start + 7.5));
  const decPrice = typedW === '0.35' ? 'Rp14.000' : (typedW.length >= 3 ? 'Rp12.000' : 'Rp0');

  const holdU = spring(invLerp(t, s2.start, s2.start + 0.42));

  const ckU = spring(invLerp(t, s3.start, s3.start + 0.4));
  const discU = invLerp(t, s3.start + 2.2, s3.start + 4.2);
  const totalPay = rollRp(108000, 105000, discU);
  const showStruk = t >= s3.start + 6.5 && t < s3.start + 11.2;
  const strukRoll = easeOut(invLerp(t, s3.start + 6.8, s3.start + 9.2));
  const showWA = t >= s3.start + 11.2 && t < s4.start;
  const waU = spring(invLerp(t, s3.start + 11.2, s3.start + 11.6));

  const pushRiw = spring(invLerp(t, s4.start, s4.start + 0.4));
  const pinU = spring(invLerp(t, s4.start + 6.2, s4.start + 6.6));
  const pinDots = Math.min(6, Math.floor(invLerp(t, s4.start + 7.4, s4.start + 10.6) * 6.5));

  const layer02 = t < s1.start ? `
    <div class="layer" style="background:#0F172A;color:#fff;padding:28px;justify-content:space-between;">
      <div class="between"><span class="h2">Scan Barcode Produk</span><span class="pill" style="background:transparent;color:#fff;border-color:#94A3B8;">Tutup</span></div>
      <div style="position:relative;border:5px solid #2DD4BF;border-radius:32px;height:460px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:rgba(15,118,110,0.16);overflow:hidden;">
        <div style="position:absolute;top:${laserY.toFixed(0)}px;width:88%;height:4px;background:#2DD4BF;box-shadow:0 0 22px #2DD4BF;"></div>
        <div class="pill" style="background:#0F766E;color:#fff;border-color:#fff;font-size:22px;">899100210112</div>
      </div>
      <div class="card" style="color:var(--ink);box-shadow:6px 6px 0 #2DD4BF;">
        <div class="between">
          <div><div class="h3">Minyak Goreng 1L</div><div class="muted">Masuk keranjang (x1) &middot; Rp18.000</div></div>
          <div class="h2 teal num">${scanTotal}</div>
        </div>
        <div class="btn-solid" style="background:var(--teal);width:100%;margin-top:16px;">Selesai Scan (2 item)</div>
      </div>
    </div>` : '';

  const base01 = `
    <div class="layer">
      <div class="scroll-area">
        <div class="between">${renderTokoSub('katalog')}<div class="btn-act amber" style="background:var(--amber-soft);">Tertahan (2) &rsaquo;</div></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="card"><div class="muted">Sembako</div><div class="h3">Beras 5 kg</div><div class="h3 teal num">Rp68.000</div></div>
          <div class="card"><div class="muted">Curah &rsaquo;</div><div class="h3">Bawang Merah</div><div class="h3 teal num">Rp40.000/kg</div></div>
        </div>
        <div class="card" style="margin-top:auto;">
          <div class="between" style="padding-bottom:10px;border-bottom:2.5px solid var(--slate);">
            <span class="h3">Keranjang (5 item)</span>
            <div class="btn-act amber" style="background:var(--amber-soft);padding:6px 14px;">Tahan</div>
          </div>
          <div class="between" style="margin-top:10px;"><span class="semi" style="font-size:20px;">Beras 5 kg x1</span><span class="bold num" style="font-size:20px;">Rp68.000</span></div>
          <div class="between" style="margin-top:8px;"><span class="semi" style="font-size:20px;">Minyak 1L x1 + Indomie x2</span><span class="bold num" style="font-size:20px;">Rp25.000</span></div>
          <div class="between" style="margin-top:8px;"><span class="semi" style="font-size:20px;">Kangkung x1 + Bawang 1/4 kg</span><span class="bold num" style="font-size:20px;">Rp15.000</span></div>
        </div>
      </div>
      <div class="thumb-dock">
        <div class="btn-solid" style="background:var(--slate);">${IC.scan} SCAN</div>
        <div class="btn-solid" style="flex:1;background:var(--teal);justify-content:space-between;"><span>5 item</span><span class="num">Bayar Rp108.000</span></div>
      </div>
    </div>`;

  const modal03 = (t >= s1.start && t < s2.start) ? `
    <div class="modal-backdrop" style="opacity:${clamp(curahU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-curahU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2">Timbangan Barang Curah</span><span class="info-tag teal" style="background:var(--teal-soft);">Katalog Utuh</span></div>
        <div class="card-flat" style="background:var(--teal-soft);">
          <div class="between"><span class="h3 teal">Bawang Merah</span><span class="h3 num">Rp40.000 / kg</span></div>
          <div class="lbl" style="margin-top:12px;">Preset Timbangan Cepat</div>
          <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:8px;">
            <span class="pill" style="background:var(--teal);color:#fff;justify-content:center;">1/4 kg</span>
            <span class="pill" style="justify-content:center;">1/2 kg</span>
            <span class="pill" style="justify-content:center;">1 kg</span>
          </div>
          <div style="margin-top:16px;padding-top:12px;border-top:2px dashed var(--teal);">
            <div class="bold teal" style="font-size:19px;">Atau Isi Berat Custom Desimal (kg)</div>
            <div data-tap="ep3-curah-inp" class="inp between" style="margin-top:8px;">
              <span class="big num">${typedW || '0.00'} kg</span>
              <span class="big teal num">${decPrice}</span>
            </div>
          </div>
        </div>
        <div class="btn-solid" style="background:var(--teal);width:100%;">Tambah ke Keranjang (+Rp10.000)</div>
      </div>
    </div>` : '';

  const modal04 = (t >= s2.start && t < s3.start) ? `
    <div class="modal-backdrop" style="opacity:${clamp(holdU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-holdU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2">Daftar Nota Tertahan (2)</span><span class="info-tag amber" style="background:var(--amber-soft);">Belum Potong Stok</span></div>
        <div class="card-flat" style="background:var(--teal-soft);${staggerStyle(t, s2.start+0.2, 0)}">
          <div class="between"><span class="h3">Ibu Baju Biru</span><span class="h3 teal num">Rp42.000</span></div>
          <div class="muted" style="margin-top:4px;">3 item &middot; 09:22 &middot; Beras 2kg, Kangkung x2</div>
          <div class="row g12" style="margin-top:12px;">
            <span class="pill" style="background:var(--teal);color:#fff;flex:1;justify-content:center;">Lanjutkan ke Kasir</span>
            <span class="pill danger" style="background:var(--danger-soft);">Hapus</span>
          </div>
        </div>
        <div class="card-flat" style="${staggerStyle(t, s2.start+0.2, 1)}">
          <div class="between"><span class="h3">Pak RT (Bumbu)</span><span class="h3 teal num">Rp25.000</span></div>
          <div class="muted" style="margin-top:4px;">2 item &middot; 09:24 &middot; Bawang 1/4 kg, Minyak 1L</div>
        </div>
      </div>
    </div>` : '';

  const modal05 = (t >= s3.start && !showStruk && !showWA && t < s4.start) ? `
    <div class="modal-backdrop" style="opacity:${clamp(ckU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-ckU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2">Checkout Penjualan</span><span class="muted">Syifa &middot; HP 1</span></div>
        <div class="card-flat" style="background:var(--canvas);">
          <div class="between"><span class="muted">Subtotal (5 item)</span><span class="h3 num">Rp108.000</span></div>
          <div class="between" style="margin-top:8px;"><span class="h3">Total Bayar</span><span class="big teal num">${totalPay}</span></div>
        </div>
        <div class="inp between"><span class="muted">Diskon / Tawar-menawar</span><span class="h2 danger num">-${rollRp(0, 3000, discU)}</span></div>
        <div class="inp between"><span class="h3 num">Tunai: Rp150.000</span><span class="h3 teal num">Kembali Rp45.000</span></div>
        <div data-tap="ep3-bayar" class="btn-solid" style="background:var(--teal);width:100%;${pressStyle(t, s3.start+6.2)}">Bayar &amp; Pratinjau Struk 58mm</div>
      </div>
    </div>` : '';

  const modal06 = showStruk ? `
    <div class="modal-backdrop">
      <div class="sheet-modal">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2 teal">Penjualan Tersimpan!</span><span class="info-tag teal" style="background:var(--teal-soft);">${IC.printer} RPP02N Siap</span></div>
        <div class="receipt-paper" style="clip-path:inset(0 0 ${((1-strukRoll)*100).toFixed(1)}% 0);">
          <div style="text-align:center;font-weight:900;font-size:24px;">TOKO SYIFA</div>
          <div style="text-align:center;">Nota #SYF001 &middot; Syifa (HP 1)</div>
          <div style="border-top:2px dashed #0F172A;margin:10px 0;"></div>
          <div class="between"><span>Beras 5 kg x1</span><span>68.000</span></div>
          <div class="between"><span>Minyak 1L x1</span><span>18.000</span></div>
          <div class="between"><span>Indomie x2</span><span>7.000</span></div>
          <div class="between"><span>Kangkung x1 ikat</span><span>5.000</span></div>
          <div class="between"><span>Bawang 1/4 kg</span><span>10.000</span></div>
          <div style="border-top:2px dashed #0F172A;margin:10px 0;"></div>
          <div class="between"><span>Diskon</span><span>-3.000</span></div>
          <div class="between bold"><span>TOTAL</span><span>Rp105.000</span></div>
          <div class="between"><span>Tunai / Kembali</span><span>150rb / 45rb</span></div>
        </div>
        <div class="row g12">
          <div class="btn-solid" style="flex:1;background:var(--teal);">${IC.printer} Cetak 58mm</div>
          <div data-tap="ep3-wa" class="btn-act teal" style="background:var(--teal-soft);padding:16px 20px;${pressStyle(t, s3.start+11.0)}">${IC.wa} Kirim WA</div>
        </div>
      </div>
    </div>` : '';

  const modal07 = showWA ? `
    <div class="modal-backdrop" style="opacity:${clamp(waU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-waU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2 teal">${IC.wa} Struk Digital WA</span><span class="info-tag">Nota #SYF001</span></div>
        <div class="inp between"><span class="muted">No. WhatsApp</span><span class="h3 num">0812-3456-7890</span></div>
        <div class="card-flat" style="background:var(--teal-soft);font-family:monospace;font-size:19px;line-height:1.5;">
          <div class="bold">*TOKO SYIFA - NOTA #SYF001*</div>
          <div>Kasir: Syifa (HP 1) &middot; Diskon -Rp3.000</div>
          <div class="bold">TOTAL: Rp105.000 (LUNAS)</div>
        </div>
        <div class="btn-solid" style="background:var(--teal);width:100%;">${IC.wa} Buka WhatsApp &amp; Kirim</div>
      </div>
    </div>` : '';

  const layer08 = t >= s4.start - 0.05 ? `
    <div class="layer" style="transform:translateX(${((1-pushRiw)*100).toFixed(1)}%);">
      <div class="scroll-area">
        ${renderTokoSub('riwayat')}
        <div class="card">
          <div class="between"><span class="h3">Nota #SYF001 &middot; TUNAI</span><span class="info-tag teal" style="background:var(--teal-soft);">Syifa &middot; HP 1</span></div>
          <div class="muted" style="margin-top:8px;">Beras 5kg, Minyak 1L, Indomie x2, Kangkung, Bawang 1/4 kg</div>
          <div class="between" style="margin-top:12px;"><span class="muted">09:16 &middot; Diskon Rp3.000</span><span class="h2 teal num">Rp105.000</span></div>
          <div class="row g12" style="margin-top:16px;">
            <div class="btn-act" style="flex:1;">${IC.printer} Cetak</div>
            <div class="btn-act teal" style="flex:1;background:var(--teal-soft);">${IC.wa} WA</div>
            <div data-tap="ep3-batal" class="btn-act danger" style="background:var(--danger-soft);${pressStyle(t, s4.start+5.9)}">Batalkan</div>
          </div>
        </div>
      </div>
    </div>` : '';

  const modalPin = t >= s4.start + 6.1 ? `
    <div class="modal-backdrop" style="opacity:${clamp(pinU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-pinU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="h2 amber">Otorisasi PIN Owner</div>
        <div class="muted" style="color:var(--ink);">Kasir 2 (Siti) mencoba <strong>Batalkan Nota #SYF001</strong></div>
        <div class="row g12" style="justify-content:center;margin:18px 0;">
          ${[0,1,2,3,4,5].map(i => `<span class="pill" style="width:68px;height:68px;justify-content:center;font-size:30px;${i<pinDots?'background:var(--slate);color:#fff;':''}">${i<pinDots?'&#9679;':'_'}</span>`).join('')}
        </div>
        <div class="btn-solid" style="background:var(--amber);width:100%;">Verifikasi PIN Pemilik</div>
      </div>
    </div>` : '';

  const touchPts = [
    {t: s1.start + 4.8, target: 'ep3-curah-inp', tap: true},
    {t: s3.start + 6.2, target: 'ep3-bayar', tap: true},
    {t: s3.start + 11.0, target: 'ep3-wa', tap: true},
    {t: s4.start + 5.9, target: 'ep3-batal', tap: true},
  ];

  return { stepLabel, tabs: renderTopTabs(0, 0, 1), body: base01 + layer02 + modal03 + modal04 + modal05 + modal06 + modal07 + layer08 + modalPin, touchPts };
}
""",

"ep4": r"""
function renderFrame(t, S) {
  const s0 = S[0], s1 = S[1], s2 = S[2];
  let stepLabel = '1/3 · Catat Basi & Jejak Produk';
  if (t >= s1.start) stepLabel = '2/3 · Stok Opname Cepat -> Audit';
  if (t >= s2.start) stepLabel = '3/3 · Daftar Belanja Stok + WA';

  const openBasi = spring(invLerp(t, s0.start + 1.4, s0.start + 1.85));
  const showDetail = t >= s0.start + 9.2 && t < s1.start - 0.65;
  const pushDet = spring(invLerp(t, s0.start + 9.2, s0.start + 9.65));

  const pushOp = spring(invLerp(t, s1.start, s1.start + 0.42));
  const typedOp = typeStr('4.2', invLerp(t, s1.start + 4.0, s1.start + 6.2));
  const opDiff = typedOp === '4.2';

  const pushBel = spring(invLerp(t, s2.start, s2.start + 0.42));
  const chk2 = t >= s2.start + 5.5;
  const chk3 = t >= s2.start + 7.2;

  const base09 = `
    <div class="layer">
      <div class="scroll-area">
        ${renderTokoSub('produk')}
        <div class="row g12">
          <div data-tap="ep4-opname" class="btn-act sky" style="flex:1;background:var(--sky-soft);${pressStyle(t, s1.start-0.3)}">Stok Opname &rsaquo;</div>
          <div data-tap="ep4-belanja" class="btn-act amber" style="flex:1;background:var(--amber-soft);${pressStyle(t, s2.start-0.3)}">Daftar Belanja (3) &rsaquo;</div>
        </div>
        <div class="card"><div class="between"><span class="h3">Bawang Merah</span><span class="info-tag amber" style="background:var(--amber-soft);">Exp +5h</span></div><div class="muted">Stok 5.0 kg &rarr; 4.5 kg</div></div>
        <div class="card"><div class="between"><span class="h3">Kangkung Segar</span><span class="info-tag teal" style="background:var(--teal-soft);">14 ikat</span></div><div class="muted">Rp5.000/ikat</div></div>
      </div>
      <div class="thumb-dock"><div data-tap="ep4-basi" class="btn-solid" style="background:var(--danger);flex:1;${pressStyle(t, s0.start+1.1)}">${IC.trash} Catat Produk Basi</div></div>
    </div>`;

  const modal16 = (t >= s0.start + 1.3 && t < s0.start + 9.2) ? `
    <div class="modal-backdrop" style="opacity:${clamp(openBasi).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-openBasi)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between"><span class="h2 danger">${IC.trash} Catat Produk Basi</span><span class="muted">Syifa &middot; HP 1</span></div>
        <div class="inp"><div class="lbl">Produk &amp; Batch</div><div class="h3">Bawang Merah (Stok 5.0 kg)</div></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div class="inp"><div class="lbl">Qty Dibuang</div><div class="h2 danger num">0.5 kg</div></div>
          <div class="inp"><div class="lbl">Modal / kg</div><div class="h2 num">Rp32.000</div></div>
        </div>
        <div class="row g8"><span class="pill" style="background:var(--danger);color:#fff;">Layu</span><span class="pill">Busuk</span><span class="pill">Kedaluwarsa</span></div>
        <div class="card-flat between" style="background:var(--danger-soft);">
          <div><div class="h3 danger">Kerugian Modal</div><div class="muted">Masuk Laporan Kerugian</div></div>
          <div class="big danger num">-Rp16.000</div>
        </div>
        <div class="btn-solid" style="background:var(--danger);width:100%;">Simpan &amp; Potong Stok (5.0 &rarr; 4.5 kg)</div>
      </div>
    </div>` : '';

  const layer10 = showDetail ? `
    <div class="layer" style="transform:translateX(${((1-pushDet)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Detail: Bawang Merah</span><span class="h2 num">4.5 kg</span></div>
        <div class="card" style="${popStyle(t, s0.start+9.5)}background:var(--danger-soft);border-color:var(--danger);">
          <div class="between"><span class="h3 danger">Buang Basi (Layu)</span><span class="h3 danger num">-0.50 kg</span></div>
          <div class="muted" style="margin-top:6px;">08:40 &middot; Syifa (HP 1) &middot; Rugi Modal Rp16.000</div>
        </div>
        <div class="card">
          <div class="between"><span class="h3">Jual #SYF001 (0.25 kg)</span><span class="h3 teal num">-0.25 kg</span></div>
          <div class="muted" style="margin-top:6px;">09:16 &middot; Syifa (HP 1) &middot; Rp10.000</div>
        </div>
      </div>
    </div>` : '';

  const layer17 = (t >= s1.start - 0.05 && t < s2.start - 0.65) ? `
    <div class="layer" style="transform:translateX(${((1-pushOp)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Stok Opname Cepat</span><span class="info-tag sky">Log Audit</span></div>
        <div class="row g8"><span class="pill" style="background:var(--teal);color:#fff;">Sayuran</span><span class="pill">Sembako</span><span class="pill">Semua</span></div>
        <div class="card" style="${opDiff?'border-color:var(--danger);':''}">
          <div class="between"><span class="h3">Bawang Merah</span><span class="info-tag danger" style="background:var(--danger-soft);">${opDiff?'-0.3 kg':'Hitung...'}</span></div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px;">
            <div class="inp"><div class="lbl">Stok Sistem</div><div class="h2 num">4.5 kg</div></div>
            <div data-tap="ep4-fisik" class="inp"><div class="lbl">Stok Fisik</div><div class="h2 danger num">${typedOp || '4.5'} kg</div></div>
          </div>
          ${opDiff ? '<div class="bold danger" style="margin-top:10px;font-size:19px;">Selisih modal: -Rp9.600 (susut timbangan)</div>' : ''}
        </div>
        <div class="card">
          <div class="between"><span class="h3">Kangkung Segar</span><span class="info-tag teal" style="background:var(--teal-soft);">Cocok (0)</span></div>
          <div class="muted" style="margin-top:6px;">Sistem: 14 ikat &middot; Fisik: 14 ikat</div>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--teal);">Simpan Opname ke Log Audit</div></div>
    </div>` : '';

  const layer18 = t >= s2.start - 0.05 ? `
    <div class="layer" style="transform:translateX(${((1-pushBel)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Daftar Belanja Stok</span><span class="info-tag amber" style="background:var(--amber-soft);">3 item</span></div>
        <div class="card-flat" style="background:var(--sky-soft);">
          <div class="between"><span class="h3 sky">Estimasi Dana Belanja</span><span class="big sky num">Rp1.120.000</span></div>
          <div class="muted" style="margin-top:4px;">Gabungan stok menipis &amp; Top 5 Paling Laku</div>
        </div>
        <div class="card" style="${staggerStyle(t, s2.start+0.2, 0)}"><div class="between"><span class="h3">&#9745; Beras 5 kg (Top 1)</span><span class="h3 num">10 sak</span></div><div class="muted">Est. Rp610.000</div></div>
        <div data-tap="ep4-chk2" class="card" style="${staggerStyle(t, s2.start+0.2, 1)}"><div class="between"><span class="h3">${chk2?'&#9745;':'&#9744;'} Minyak Goreng 1L</span><span class="h3 num">2 dus</span></div><div class="muted">Est. Rp379.200</div></div>
        <div class="card" style="${staggerStyle(t, s2.start+0.2, 2)}"><div class="between"><span class="h3">${chk3?'&#9745;':'&#9744;'} Telur Ayam (kg)</span><span class="h3 num">5 kg</span></div><div class="muted">Est. Rp130.800</div></div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--teal);">${IC.wa} Kirim Daftar ke WhatsApp</div></div>
    </div>` : '';

  const touchPts = [
    {t: s0.start + 1.1, target: 'ep4-basi', tap: true},
    {t: s1.start - 0.3, target: 'ep4-opname', tap: true},
    {t: s1.start + 4.0, target: 'ep4-fisik', tap: true},
    {t: s2.start - 0.3, target: 'ep4-belanja', tap: true},
    {t: s2.start + 5.5, target: 'ep4-chk2', tap: true},
  ];

  return { stepLabel, tabs: renderTopTabs(0, 0, 1), body: base09 + modal16 + layer10 + layer17 + layer18, touchPts };
}
""",

"ep5": r"""
function renderFrame(t, S) {
  const s0 = S[0], s1 = S[1], s2 = S[2];
  let stepLabel = '1/3 · Dropdown & Kelola Sumber';
  if (t >= s1.start) stepLabel = '2/3 · Top-Up & Tarik Tunai';
  if (t >= s2.start) stepLabel = '3/3 · Transfer Internal + Admin Bank';

  const openKel = spring(invLerp(t, s0.start + 4.5, s0.start + 4.95));
  const closeKel = 1 - easeOut(invLerp(t, s1.start - 0.4, s1.start));
  const kelU = openKel * closeKel;

  const isTarik = t >= s1.start + 6.8;
  const danaBal = isTarik
    ? rollRp(1450000, 1550000, invLerp(t, s1.start + 7.2, s1.start + 9.0))
    : rollRp(1500000, 1450000, invLerp(t, s1.start + 2.5, s1.start + 4.5));

  const pushTrf = spring(invLerp(t, s2.start, s2.start + 0.42));
  const trfU = invLerp(t, s2.start + 4.5, s2.start + 8.0);
  const briNew = rollRp(2000000, 1497500, trfU);
  const danaNew = rollRp(1550000, 2050000, trfU);

  const layer19 = `
    <div class="layer" style="transform:scale(${(1-0.05*pushTrf).toFixed(3)});">
      <div class="scroll-area">
        <div class="between">
          <div class="row g8">
            <span class="pill" style="${!isTarik?'background:var(--sky);color:#fff;':''}">Top-Up</span>
            <span data-tap="ep5-tarik" class="pill" style="${isTarik?'background:var(--sky);color:#fff;':''}">Tarik Tunai</span>
          </div>
          <div class="row g8">
            <div data-tap="ep5-kelola" class="btn-act sky" style="background:var(--sky-soft);${pressStyle(t, s0.start+4.3)}">Kelola</div>
            <div data-tap="ep5-transfer" class="btn-act" style="${pressStyle(t, s2.start-0.3)}">Transfer &rsaquo;</div>
          </div>
        </div>
        <div class="inp between" style="border-color:var(--sky);">
          <div><div class="lbl">Sumber Saldo Aktif</div><div class="h2 sky num">DANA &middot; ${danaBal}</div></div>
          <span class="h2 sky">&#9662;</span>
        </div>
        <div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;">
          <div class="inp"><div class="lbl">Nominal Pokok</div><div class="h2 num">${isTarik?'Rp100.000':'Rp50.000'}</div></div>
          <div class="inp"><div class="lbl">Admin / Laba</div><div class="h2 sky num">${isTarik?'Rp3.000':'Rp2.000'}</div></div>
        </div>
        <div class="card" style="background:var(--sky-soft);">
          <div class="h3 sky" style="margin-bottom:8px;">Pratinjau Dampak Kas &amp; Saldo</div>
          <div class="between"><span class="muted">Kas Tunai Laci</span><span class="h2 ${isTarik?'danger':'teal'} num">${isTarik?'-Rp97.000':'+Rp52.000'}</span></div>
          <div class="between" style="margin-top:6px;"><span class="muted">Saldo DANA</span><span class="h2 ${isTarik?'teal':'danger'} num">${isTarik?'+Rp100.000':'-Rp50.000'}</span></div>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--sky);">Simpan Transaksi Jasa Saldo</div></div>
    </div>`;

  const modal20 = kelU > 0.02 ? `
    <div class="modal-backdrop" style="opacity:${clamp(kelU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-kelU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="h2">Kelola Sumber Saldo</div>
        <div class="card-flat between"><div><div class="h3">DANA Agen</div><div class="muted">E-Wallet</div></div><div class="h2 sky num">Rp1.500.000</div></div>
        <div class="card-flat between"><div><div class="h3">BRI (BRILink)</div><div class="muted">Bank</div></div><div class="h2 sky num">Rp2.000.000</div></div>
        <div class="btn-solid" style="background:var(--sky);width:100%;">+ Tambah / Isi Sumber Dana</div>
      </div>
    </div>` : '';

  const layer21 = t >= s2.start - 0.05 ? `
    <div class="layer" style="transform:translateX(${((1-pushTrf)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Transfer Internal Agen</span><span class="info-tag sky" style="background:var(--sky-soft);">Omzet Rp0</span></div>
        <div class="card" style="display:flex;flex-direction:column;gap:12px;">
          <div class="inp between"><span class="muted">Dari Sumber</span><span class="h3 sky">BRI (Rp2.000.000)</span></div>
          <div class="inp between"><span class="muted">Ke Sumber</span><span class="h3 sky">DANA (Rp1.550.000)</span></div>
          <div class="inp between"><span class="muted">Nominal Pindah</span><span class="h2 num">Rp500.000</span></div>
          <div class="inp between"><span class="muted">Biaya Admin Bank</span><span class="h2 danger num">Rp2.500 (BI-Fast)</span></div>
        </div>
        <div class="card" style="background:var(--sky-soft);">
          <div class="between"><span class="muted">BRI Baru</span><span class="h2 num">${briNew}</span></div>
          <div class="between" style="margin-top:8px;"><span class="muted">DANA Baru</span><span class="h2 sky num">${danaNew}</span></div>
          <div class="between" style="margin-top:8px;"><span class="muted">Dampak Omzet</span><span class="h3">Rp0 (Mutasi Internal)</span></div>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--sky);">Simpan Transfer Internal</div></div>
    </div>` : '';

  const touchPts = [
    {t: s0.start + 4.3, target: 'ep5-kelola', tap: true},
    {t: s1.start + 6.6, target: 'ep5-tarik', tap: true},
    {t: s2.start - 0.3, target: 'ep5-transfer', tap: true},
  ];

  return { stepLabel, tabs: renderTopTabs(1, 1, 1), body: layer19 + modal20 + layer21, touchPts };
}
""",

"ep6": r"""
function renderFrame(t, S) {
  const s0 = S[0], s1 = S[1];
  let stepLabel = '1/2 · Kasbon Hybrid & Filter >14h';
  if (t >= s1.start) stepLabel = '2/2 · Detail, WA & Cicil Tunai';

  const filter14 = t >= s0.start + 5.0 && t < s1.start + 10.5;
  const openDet = spring(invLerp(t, s1.start, s1.start + 0.42));
  const closeDet = 1 - easeOut(invLerp(t, s1.start + 10.2, s1.start + 10.6));
  const detU = openDet * closeDet;

  const cicilU = invLerp(t, s1.start + 10.6, s1.start + 13.2);
  const totKasbon = rollRp(245000, 160000, cicilU);
  const buSariVal = rollRp(185000, 100000, cicilU);
  const barPct = (92 - 42 * easeOut(cicilU)).toFixed(1);
  const barCol = cicilU > 0.5 ? 'var(--amber)' : 'var(--danger)';

  const layer22 = `
    <div class="layer">
      <div class="scroll-area">
        <div class="card between" style="background:var(--amber-soft);">
          <div><div class="bold amber" style="font-size:19px;">Total Kasbon Aktif (5 Pelanggan)</div><div class="big amber num">${totKasbon}</div></div>
          <span class="info-tag amber" style="background:#fff;">Hal 1 / 2</span>
        </div>
        <div class="row g8" style="flex-wrap:wrap;">
          <span class="pill" style="${!filter14?'background:var(--amber);color:#fff;':''}">Semua (5)</span>
          <span class="pill amber" style="background:var(--amber-soft);">&gt; 7 Hari (2)</span>
          <span data-tap="ep6-filter14" class="pill danger" style="${filter14?'background:var(--danger);color:#fff;':'background:var(--danger-soft);'}${pressStyle(t, s0.start+4.8)}">&gt; 14 Hari (1)</span>
          <span class="pill">Toko</span>
          <span class="pill">Jasa</span>
        </div>
        <div data-tap="ep6-busari" class="card" style="border-color:${barCol};${pressStyle(t, s1.start-0.3)}">
          <div class="between"><span class="h2">Bu Sari (Toko + DANA)</span><span class="info-tag ${cicilU>0.5?'amber':'danger'}" style="background:${cicilU>0.5?'var(--amber-soft)':'var(--danger-soft)'};">${cicilU>0.5?'Aman 50%':'16 hari'}</span></div>
          <div class="between" style="margin-top:10px;"><span class="muted">Piutang / Plafon</span><span class="h2 num" style="color:${barCol};">${buSariVal} / Rp200.000</span></div>
          <div style="height:14px;background:var(--canvas);border:2.5px solid var(--slate);border-radius:999px;margin-top:10px;overflow:hidden;">
            <div style="width:${barPct}%;height:100%;background:${barCol};"></div>
          </div>
          <div class="between" style="margin-top:12px;"><span class="bold teal" style="font-size:19px;">${IC.wa} Tagih WA</span><span class="bold amber" style="font-size:19px;">Detail &amp; Cicil &rsaquo;</span></div>
        </div>
        ${!filter14 ? `
        <div class="card">
          <div class="between"><span class="h3">Pak Hendra (1 aktif)</span><span class="info-tag amber" style="background:var(--amber-soft);">9 hari</span></div>
          <div class="between" style="margin-top:8px;"><span class="muted">Piutang / Plafon</span><span class="h3 amber num">Rp60.000 / Rp150.000</span></div>
        </div>` : ''}
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--amber);">+ Tambah / Atur Plafon Kasbon</div></div>
    </div>`;

  const modal23 = detU > 0.02 ? `
    <div class="modal-backdrop" style="opacity:${clamp(detU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-detU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="between">
          <div><div class="h2">Bu Sari</div><div class="muted">0812-3456-7890 &middot; Plafon Rp200rb</div></div>
          <div class="big amber num">Rp185.000</div>
        </div>
        <div class="card-flat" style="background:var(--canvas);">
          <div class="between"><span class="semi" style="font-size:20px;">Kasir Toko (Lele + Minyak)</span><span class="h3 num">Rp133.000</span></div>
          <div class="between" style="margin-top:8px;"><span class="semi" style="font-size:20px;">Jasa Saldo (Top-Up DANA)</span><span class="h3 num">Rp52.000</span></div>
        </div>
        <div class="btn-act teal" style="background:var(--teal-soft);justify-content:center;padding:14px;">${IC.wa} Kirim Pengingat WhatsApp</div>
        <div class="inp between"><span class="h2 num">Bayar: Rp85.000</span><span class="h2 amber num">Sisa Rp100.000</span></div>
        <div data-tap="ep6-cicil" class="btn-solid" style="background:var(--amber);width:100%;${pressStyle(t, s1.start+9.9)}">Simpan Cicilan Tunai</div>
      </div>
    </div>` : '';

  const touchPts = [
    {t: s0.start + 4.8, target: 'ep6-filter14', tap: true},
    {t: s1.start - 0.3, target: 'ep6-busari', tap: true},
    {t: s1.start + 9.9, target: 'ep6-cicil', tap: true},
  ];

  return { stepLabel, tabs: renderTopTabs(2, 2, 1), body: layer22 + modal23, touchPts };
}
""",

"ep7": r"""
function renderFrame(t, S) {
  const s0 = S[0], s1 = S[1], s2 = S[2], s3 = S[3];
  let stepLabel = '1/4 · Laporan Grafis & Top 5';
  if (t >= s1.start) stepLabel = '2/4 · Rekap HP & Log Audit';
  if (t >= s2.start) stepLabel = '3/4 · Tutup Kas + Kas Ops & Setor';
  if (t >= s3.start) stepLabel = '4/4 · Ekspor, WA & Backup Terenkripsi';

  const bars = [
    {d:'Sn', h:110, c:'#0F766E'}, {d:'Sl', h:145, c:'#0F766E'}, {d:'Rb', h:95, c:'#0369A1'},
    {d:'Km', h:165, c:'#0F766E'}, {d:'Jm', h:130, c:'#0F766E'}, {d:'Sb', h:185, c:'#0F766E'},
    {d:'Mg', h:210, c:'#92400E'}
  ];
  const pushTop5 = spring(invLerp(t, s0.start + 8.0, s0.start + 8.45));

  const pushRekap = spring(invLerp(t, s1.start, s1.start + 0.42));
  const isAudit = t >= s1.start + 6.5;

  const pushTutup = spring(invLerp(t, s2.start, s2.start + 0.42));
  const openKasOps = spring(invLerp(t, s2.start + 4.8, s2.start + 5.25));
  const closeKasOps = 1 - easeOut(invLerp(t, s2.start + 10.6, s2.start + 11.0));
  const kasOpsU = openKasOps * closeKasOps;
  const kasRoll = rollRp(765000, 550000, invLerp(t, s2.start + 11.0, s2.start + 13.0));

  const pushEkspor = spring(invLerp(t, s3.start, s3.start + 0.42));
  const pushBackup = spring(invLerp(t, s3.start + 7.2, s3.start + 7.65));
  const bkPct = Math.round(100 * easeOut(invLerp(t, s3.start + 8.2, s3.start + 11.2)));

  const layer24 = `
    <div class="layer" style="transform:scale(${(1-0.05*pushTop5).toFixed(3)});">
      <div class="scroll-area">
        ${renderLaporanSub('ringkasan')}
        <div class="card">
          <div class="between" style="margin-bottom:10px;"><span class="h3">Grafik Omzet &amp; Laba (7 Hari)</span><span class="h2 teal num">Rp1,42jt</span></div>
          <div style="display:flex;align-items:flex-end;justify-content:space-between;height:230px;padding:10px 8px 0;border-bottom:3px solid var(--slate);">
            ${bars.map((b, i) => {
              const bu = spring(invLerp(t, s0.start + 0.4 + i*0.12, s0.start + 1.2 + i*0.12));
              return `<div style="display:flex;flex-direction:column;align-items:center;gap:6px;">
                <div style="width:58px;height:${(b.h*clamp(bu,0,1.08)).toFixed(0)}px;background:${b.c};border:3px solid var(--slate);border-radius:10px 10px 0 0;"></div>
              </div>`;
            }).join('')}
          </div>
          <div class="between" style="padding:6px 18px 0;font-weight:800;font-size:18px;color:var(--muted);">
            ${bars.map(b => `<span>${b.d}</span>`).join('')}
          </div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
          <div data-tap="ep7-top5" class="card" style="background:var(--teal-soft);${pressStyle(t, s0.start+7.8)}"><div class="bold teal" style="font-size:17px;">PALING LAKU &rsaquo;</div><div class="h3" style="margin-top:4px;">Beras 5 kg</div><div class="muted">28 pcs &middot; Rp1,9jt</div></div>
          <div class="card" style="background:var(--amber-soft);"><div class="bold amber" style="font-size:17px;">KURANG LAKU &rsaquo;</div><div class="h3" style="margin-top:4px;">Saus Tiram</div><div class="muted">1 pcs / 14 hari</div></div>
          <div class="card" style="background:var(--danger-soft);"><div class="bold danger" style="font-size:17px;">KERUGIAN BASI</div><div class="h2 danger num">-Rp16.000</div></div>
          <div class="card" style="background:var(--sky-soft);"><div class="bold sky" style="font-size:17px;">LABA BERSIH</div><div class="h2 sky num">Rp199.000</div></div>
        </div>
      </div>
    </div>`;

  const layer25 = (t >= s0.start + 7.9 && t < s1.start) ? `
    <div class="layer" style="transform:translateX(${((1-pushTop5)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Peringkat Performa Produk</span><span class="info-tag">14 Hari</span></div>
        <div class="card" style="${staggerStyle(t, s0.start+8.1, 0)}"><div class="between"><span class="h3">1. Beras 5 kg</span><span class="h3 teal num">Rp1.904.000</span></div><div class="muted">28 pcs terjual &middot; Prioritas Stok</div></div>
        <div class="card" style="${staggerStyle(t, s0.start+8.1, 1)}"><div class="between"><span class="h3">2. Minyak Goreng 1L</span><span class="h3 teal num">Rp756.000</span></div><div class="muted">42 L terjual &middot; Stabil</div></div>
        <div class="card" style="${staggerStyle(t, s0.start+8.1, 2)}"><div class="between"><span class="h3">3. Indomie Goreng</span><span class="h3 teal num">Rp336.000</span></div><div class="muted">96 pcs terjual &middot; Cepat Habis</div></div>
      </div>
    </div>` : '';

  const layer26_27 = (t >= s1.start - 0.05 && t < s2.start) ? `
    <div class="layer" style="transform:translateX(${((1-pushRekap)*100).toFixed(1)}%);">
      <div class="scroll-area">
        ${renderLaporanSub(isAudit ? 'audit' : 'rekap')}
        ${!isAudit ? `
          <div class="row g8"><span class="pill" style="background:var(--slate);color:#fff;">Semua HP</span><span class="pill">HP 1</span><span class="pill">HP 2</span></div>
          <div class="card"><div class="between"><span class="h3">Penjualan #SYF001</span><span class="h3 teal num">+Rp105.000</span></div><div class="muted">Syifa &middot; HP 1 Utama</div></div>
          <div class="card"><div class="between"><span class="h3">Top-Up DANA (Jasa)</span><span class="h3 sky num">+Rp52.000</span></div><div class="muted">Kasir 2 &middot; HP 2 Belakang</div></div>
          <div class="card"><div class="between"><span class="h3 danger">Buang Basi: Bawang</span><span class="h3 danger num">-Rp16.000</span></div><div class="muted">Syifa &middot; HP 1 Utama</div></div>
        ` : `
          <div class="card"><div class="between"><span class="h3 sky">UBAH HARGA</span><span class="muted">09:42</span></div><div class="muted">Bawang Merah Rp38rb &rarr; Rp40rb &middot; Syifa (HP 1)</div></div>
          <div class="card"><div class="between"><span class="h3 danger">STOK OPNAME</span><span class="muted">16:10</span></div><div class="muted">Bawang Merah -0.3 kg (susut -Rp9.600)</div></div>
          <div class="card"><div class="between"><span class="h3 teal">AUTO-SYNC CLOUD</span><span class="muted">20:45</span></div><div class="muted">18 data terkirim ke server (0 konflik)</div></div>
        `}
      </div>
    </div>` : '';

  const layer28 = (t >= s2.start - 0.05 && t < s3.start) ? `
    <div class="layer" style="transform:translateX(${((1-pushTutup)*100).toFixed(1)}%);">
      <div class="scroll-area">
        ${renderLaporanSub('tutupkas')}
        <div class="card" style="display:flex;flex-direction:column;gap:12px;">
          <div class="between"><span class="h2">Rekonsiliasi Tutup Kas</span><span class="info-tag teal" style="background:var(--teal-soft);">Cocok</span></div>
          <div class="between"><span class="muted">Kas Sistem (Tunai)</span><span class="h2 num">${kasRoll}</span></div>
          <div class="between"><span class="muted">Kas Ops &amp; Setor Laci</span><span class="h2 danger num">${t>=s2.start+11.0?'-Rp215.000':'Rp0'}</span></div>
          <div class="inp between"><span class="muted">Hitung Fisik Laci</span><span class="h2 num">Rp550.000</span></div>
          <div class="between"><span class="muted">Selisih Kas</span><span class="h2 teal num">${t>=s2.start+11.2?'Rp0 (Cocok)':'Menghitung...'}</span></div>
        </div>
        <div class="row g12">
          <div data-tap="ep7-kasops" class="btn-act amber" style="flex:1;background:var(--amber-soft);${pressStyle(t, s2.start+4.5)}">+ Kas Ops / Setor &rsaquo;</div>
          <div class="btn-act teal" style="flex:1;background:var(--teal-soft);">${IC.wa} Ringkasan WA &rsaquo;</div>
        </div>
      </div>
      <div class="thumb-dock"><div class="btn-solid" style="flex:1;background:var(--slate);">Simpan Tutup Kas &amp; Kirim WA</div></div>
    </div>` : '';

  const modal29 = kasOpsU > 0.02 ? `
    <div class="modal-backdrop" style="opacity:${clamp(kasOpsU).toFixed(2)};">
      <div class="sheet-modal" style="transform:translateY(${((1-kasOpsU)*100).toFixed(1)}%);">
        <div class="drag-bar"></div>
        <div class="h2">Kas Operasional &amp; Setor Laci</div>
        <div class="card-flat between"><span class="h3">Setor Laci ke Owner</span><span class="h2 danger num">-Rp200.000</span></div>
        <div class="card-flat between"><span class="h3">Plastik Kresek &amp; Struk</span><span class="h2 danger num">-Rp15.000</span></div>
        <div class="btn-solid" style="background:var(--slate);width:100%;">Simpan &amp; Potong Kas Sistem (-Rp215.000)</div>
      </div>
    </div>` : '';

  const layer30 = (t >= s3.start - 0.05 && t < s3.start + 7.5) ? `
    <div class="layer" style="transform:translateX(${((1-pushEkspor)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Ekspor &amp; Kirim Laporan</span><span class="info-tag">Offline</span></div>
        <div class="card">
          <div class="h3">Ekspor File Pembukuan Bulanan</div>
          <div class="row g12" style="margin-top:14px;">
            <div class="btn-solid" style="flex:1;background:var(--teal);">Excel (.xlsx)</div>
            <div class="btn-solid" style="flex:1;background:var(--slate);">PDF</div>
          </div>
        </div>
        <div class="card" style="background:var(--teal-soft);">
          <div class="h3 teal">${IC.wa} Ringkasan Tutup Kas Owner</div>
          <div class="muted" style="margin-top:8px;color:var(--ink);">Omzet Rp105rb &middot; Laba Jasa Rp2,5rb &middot; Basi -Rp16rb &middot; Setor Rp200rb &middot; Fisik Rp550rb (Selisih Rp0).</div>
          <div class="btn-solid" style="background:var(--teal);width:100%;margin-top:14px;">${IC.wa} Kirim Ringkasan ke WA Owner</div>
        </div>
      </div>
    </div>` : '';

  const layer33 = t >= s3.start + 7.1 ? `
    <div class="layer" style="transform:translateX(${((1-pushBackup)*100).toFixed(1)}%);">
      <div class="scroll-area">
        <div class="between"><span class="h2">&lsaquo; Backup Terenkripsi + WA</span><span class="info-tag teal" style="background:var(--teal-soft);">PIN Aman</span></div>
        <div class="card" style="background:var(--teal-soft);">
          <div class="between"><span class="h2 teal">Backup Terenkripsi</span><span class="h2 teal num">${bkPct}%</span></div>
          <div style="height:16px;background:#fff;border:2.5px solid var(--slate);border-radius:999px;margin:14px 0;overflow:hidden;">
            <div style="width:${bkPct}%;height:100%;background:var(--teal);"></div>
          </div>
          <div class="muted num">POS-Syifa_Backup_20261227.zip (1.4 MB)</div>
          <div data-tap="ep7-backupwa" class="btn-solid" style="background:var(--teal);width:100%;margin-top:18px;${pressStyle(t, s3.start+11.8)}">${IC.wa} Kirim File Backup ke WhatsApp</div>
        </div>
      </div>
    </div>` : '';

  const touchPts = [
    {t: s0.start + 7.8, target: 'ep7-top5', tap: true},
    {t: s2.start + 4.5, target: 'ep7-kasops', tap: true},
    {t: s3.start + 11.8, target: 'ep7-backupwa', tap: true},
  ];

  return { stepLabel, tabs: renderTopTabs(3, 3, 1), body: layer24 + layer25 + layer26_27 + layer28 + modal29 + layer30 + layer33, touchPts };
}
""",
}

def build_html(ep_key, fname, ep_badge, ep_short):
    cfg = TIMINGS[ep_key]
    dur = cfg["duration"]
    scenes_json = json.dumps(cfg["scenes"], ensure_ascii=False)
    words_json = json.dumps(cfg["words"], ensure_ascii=False)
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080, initial-scale=1.0">
<title>{cfg['title']}</title>
<style>{COMMON_CSS}</style>
</head>
<body>
<div class="stage">
  <div class="progress-track"><div class="progress-fill" id="prog"></div></div>
  <div class="hud-top">
    <div class="ep-pill"><span class="ep-dot"></span><span>{ep_badge} &middot; POS-SYIFA</span></div>
    <div class="step-pill" id="stepPill">{ep_short}</div>
  </div>
  <div class="phone">
    <div class="statusbar"><span>09:15</span><div class="notch"></div><span>5G 98%</span></div>
    <div id="tabsHost"></div>
    <div class="viewport" id="vp"></div>
    <div id="touchLayer" style="position:absolute;inset:0;pointer-events:none;z-index:95;overflow:hidden;"></div>
    <div class="intro-card" id="introCard" style="pointer-events:none;">
      <div class="intro-badge">{ep_badge} &middot; HYBRID 08+05</div>
      <div class="intro-title">{cfg['title'].split(': ', 1)[1]}</div>
      <div class="intro-sub">Toko Syifa &middot; Offline-First POS &middot; 33 Layar Terpadu</div>
    </div>
    <div class="outro-card" id="outroCard" style="opacity:0;pointer-events:none;">
      <div class="intro-badge">POS-SYIFA &middot; SIAP PAKAI</div>
      <div class="intro-title">Toko Syifa Lebih Rapi, Cepat &amp; Aman</div>
      <div class="intro-sub">Offline-First &middot; Auto-Sync Cloud &middot; Cetak 58mm &amp; WhatsApp</div>
    </div>
  </div>
  <div class="caption-box" id="capBox"></div>
</div>
<script>
const DURATION = {dur};
const SCENES = {scenes_json};
const WORDS = {words_json};
window.__HYPERFRAMES_DURATION__ = DURATION;
{COMMON_JS}
{EP_BODIES[ep_key]}

const progEl = document.getElementById('prog');
const stepEl = document.getElementById('stepPill');
const tabsHost = document.getElementById('tabsHost');
const phoneEl = document.querySelector('.phone');
const vp = document.getElementById('vp');
const touchLayer = document.getElementById('touchLayer');
const introEl = document.getElementById('introCard');
const outroEl = document.getElementById('outroCard');
const capBox = document.getElementById('capBox');

let RESOLVED_TOUCH_PTS = [];
window.__TOUCH_AUDIT__ = [];

function resolveTouchTargets() {{
  const sample = renderFrame(0, SCENES);
  const rawPts = sample.touchPts || [];
  const hostRect = touchLayer.getBoundingClientRect();
  RESOLVED_TOUCH_PTS = rawPts.map(pt => {{
    if (!pt.target) return pt;
    const probeT = Math.max(0, pt.t - 0.02);
    const probeRes = renderFrame(probeT, SCENES);
    tabsHost.innerHTML = probeRes.tabs;
    vp.innerHTML = probeRes.body;
    const el = phoneEl.querySelector('[data-tap="' + pt.target + '"]');
    if (!el) {{
      window.__TOUCH_AUDIT__.push({{target: pt.target, t: pt.t, ok: false, reason: 'NOT_FOUND'}});
      return {{...pt, x: hostRect.width / 2, y: hostRect.height / 2}};
    }}
    const r = el.getBoundingClientRect();
    const cx = (r.left - hostRect.left) + r.width / 2;
    const cy = (r.top - hostRect.top) + r.height / 2;
    const inBounds = r.width > 4 && r.height > 4 && cx >= 0 && cx <= hostRect.width && cy >= 0 && cy <= hostRect.height;
    window.__TOUCH_AUDIT__.push({{target: pt.target, t: pt.t, ok: inBounds, x: +cx.toFixed(1), y: +cy.toFixed(1), w: +r.width.toFixed(1), h: +r.height.toFixed(1)}});
    return {{...pt, x: cx, y: cy}};
  }});
}}

resolveTouchTargets();

window.__HYPERFRAMES_SEEK__ = function(t) {{
  progEl.style.width = (clamp(t / DURATION) * 100).toFixed(2) + '%';
  const introOp = t < 1.0 ? 1 : (1 - easeOut(invLerp(t, 1.0, 1.45)));
  introEl.style.opacity = introOp.toFixed(3);
  introEl.style.transform = 'scale(' + (1 + 0.06 * (1 - introOp)).toFixed(3) + ')';
  const outroOp = easeOut(invLerp(t, DURATION - 1.6, DURATION - 0.9));
  outroEl.style.opacity = outroOp.toFixed(3);

  const res = renderFrame(t, SCENES);
  stepEl.textContent = res.stepLabel;
  tabsHost.innerHTML = res.tabs;
  vp.innerHTML = res.body;
  touchLayer.innerHTML = renderTouch(t, RESOLVED_TOUCH_PTS);
  capBox.innerHTML = renderCaptions(t, WORDS);
}};

window.__HYPERFRAMES_SEEK__(0);
</script>
</body>
</html>"""
    out = COMP_DIR / fname
    out.write_text(html, encoding="utf-8")
    print(f"WROTE {out.name} ({len(html)} bytes, dur={dur}s)")

if __name__ == "__main__":
    for k, (fn, badge, short) in EP_META.items():
        build_html(k, fn, badge, short)
