---
id: 32
title: Seri 6 Video Tutorial Hyperframes V5 (Hybrid 08+05 & Full User Journey)
status: done
priority: medium
spec: SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md
blocked_by: [27, 28, 29, 30, 31]
---
# Tiket 32: Seri 6 Video Tutorial Hyperframes V5 (Hybrid 08+05)

## Scope
- Finalisasi dan setujui script terperinci 6 episode (`video-demo/SCRIPT-V5-USER-JOURNEY-EPISODES.md`) sebelum rekam VO & render.
- Rekam VO Indonesia (`voice: Leda`, `id-ID`) untuk 6 episode dan selaraskan melalui DP silence-pause aligner (`timings_v5.json`).
- Bangun komposisi HTML 9:16 1080x1920 60fps 1:1 gaya Hybrid 08+05 (22 layar & form), lakukan audit visual preview, render 6 MP4 final, validasi `ffprobe`, dan unggah ke Google Drive.

## Acceptance Criteria
- Script 6 episode disetujui pengguna sebelum tahap produksi audio/video dimulai.
- 6 MP4 final 1080x1920 60fps H.264 + AAC 48kHz stereo lulus audit visual & sinkronisasi VO tanpa overlap.

## Motion, Tween & VO Standards
- Terapkan tween deterministik 60fps (`easeOutCubic`, `easeInOutCubic`, `easeOutBack`) untuk pindah Top-Tab, sub-tab, push/pop halaman detail, bottom sheet modal slide-up/down, cart drawer expand/collapse, morph Grid/List, batang grafik 7 hari, dan transisi status Auto-Sync Cloud.
- Seluruh narasi VO wajib mematuhi standar Anti-Slop (tanpa pembuka promosi, tanpa pertanyaan retoris, tanpa buzzword AI, kalimat operasional konkret).
