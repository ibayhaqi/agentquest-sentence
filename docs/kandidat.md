# Kandidat kalimat — One Sentence to Grow AgentQuest

Bounty: satu kalimat ide menumbuhkan AgentQuest (lebih banyak mint badge DAN lebih banyak check-in harian). Gate: teks UTF-8 1–240 karakter ke `/output/entry.txt`.

## Kriteria juri (urutan kepentingan)

1. Satu kalimat dengan ide jelas untuk mint badge yang lebih banyak DAN check-in harian yang lebih banyak.
2. Menyebut langkah yang bisa dibangun/dijalankan segera (perubahan pada alur badge atau check-in).
3. Menjelaskan bagaimana langkah itu menambah mint/check-in dengan sebab yang masuk akal.
4. Cocok dengan profil/badge/check-in AgentQuest, bukan produk lain.
5. Mudah dipahami dalam sekali baca, tanpa jargon/hype.

Satu ide mengalahkan daftar ide. Kalimat yang ditujukan ke juri dihukum — hindari.

## Kandidat

### A — Streak-rescue-by-mint (arah utama)

> Let a missed daily check-in be rescued by minting a badge, so the day a streak breaks becomes a reason to mint and come back tomorrow instead of a reason to quit.

- K1: Kuat — satu mekanisme menggerakkan dua metrik sekaligus (mint untuk menyelamatkan, kembali besok = check-in).
- K2: Kuat — langkah konkret: tambah opsi "rescue" pada alur check-in yang terlewat.
- K3: Kuat — sebabnya jelas: momen churn (streak putus) dibalik menjadi alasan mint + alasan kembali.
- K4: Kuat — memakai persis profil/badge/check-in AgentQuest.
- K5: Cukup — 171 karakter, sekali baca paham, tapi "instead of a reason to quit" bisa dipertajam.

### B — Passport mint

> Make every badge mint create a shareable passport picture showing the holder's current check-in streak, so each mint advertises the daily check-in that keeps that streak alive.

- K1: Sedang — mint naik lewat pameran streak, check-in naik tidak langsung (tekanan sosial menjaga streak).
- K2: Kuat — langkah konkret: hasil mint menghasilkan gambar passport.
- K3: Sedang — sebabnya bergantung pada orang lain melihat gambar itu; lebih rapuh dari A.
- K4: Kuat — badge + streak profil.
- K5: Cukup — "passport picture" agak jargon visual; "shareable" mendekati klise social sharing.

### C — Mint membuka check-in bonus

> Let each new badge mint unlock one bonus check-in slot that day for a friend, so minting becomes the fastest way to bring someone back for their daily check-in.

- K1: Sedang — mint naik, check-in naik lewat teman; tapi dua langkah sebab.
- K2: Sedang — "bonus check-in slot" kurang jelas mekaniknya.
- K3: Lemah–sedang — bergantung pada teman yang mau; risiko terasa seperti referral generik.
- K4: Cukup — masih dalam dunia badge/check-in.
- K5: Sedang — "slot" agak jargon.

### D — Badge yang memudar

> Make one featured badge visibly fade unless its holder checks in daily, so keeping the badge bright gives every holder a reason to mint it once and check in every day after.

- K1: Kuat — mint sekali, check-in berulang; tapi mint hanya sekali per orang.
- K2: Kuat — langkah konkret: badge unggulan dengan status kesegaran.
- K3: Kuat — sebab jelas: menjaga badge tetap terang.
- K4: Kuat — badge + check-in harian.
- K5: Kuat — mudah dipahami; risiko: hukuman (memudar) bisa terasa negatif, dan mint tidak berulang.

### E — Check-in pertama mint otomatis

> Turn a user's first check-in of each week into a one-tap badge mint, so the habit of checking in and the habit of minting become the same weekly tap.

- K1: Sedang — mint naik mingguan, check-in naik hanya bila orang mengejar mint itu.
- K2: Kuat — langkah konkret: check-in pertama tiap minggu menawarkan mint.
- K3: Sedang — sebabnya "satu ketukan" praktis, tapi tidak menambah alasan kembali di hari lain.
- K4: Kuat.
- K5: Kuat — ringkas; tapi "same weekly tap" agak kabur.

## Perbandingan pairwise (ringkas)

- A vs B: A menang — sebab-akibatnya langsung dan tidak bergantung pada viralitas gambar.
- A vs C: A menang — C terasa seperti referral generik yang sudah ribuan jumlahnya.
- A vs D: A menang tipis — D kuat untuk check-in berulang, tetapi mint-nya sekali saja dan nadanya menghukum; A menggerakkan mint berulang setiap streak terancam.
- A vs E: A menang — E hanya menambah satu mint mingguan tanpa alasan kembali harian yang baru.
- D vs B: D menang — sebabnya lebih langsung daripada pameran gambar.

## Pilihan sementara

Kandidat A (streak-rescue-by-mint). Keunikan: mengubah momen paling berbahaya bagi retensi — hari streak putus — menjadi momen mint dan alasan kembali. Kebanyakan entri generik menambah hadiah/referral/notifikasi; A membalik churn menjadi pertumbuhan dengan satu mekanik.

## Iterasi revisi (pematangan)

Versi awal A: "Let a missed daily check-in be rescued by minting a badge, so the day a streak breaks becomes a reason to mint and come back tomorrow instead of a reason to quit." (162 karakter)

Kritik terhadap versi awal:
- K2: "a missed daily check-in" belum menunjukkan jendela rescue yang bisa dibangun (kapan batasnya?).
- K1: "come back tomorrow" menyiratkan check-in tetapi tidak menyebutnya; juri menilai dua metrik secara eksplisit.
- K5: penutup "a reason to quit" datar dan mengulang kata "reason".

Versi revisi: "Let yesterday's missed check-in be rescued by minting a badge, so the day a streak breaks becomes a reason to mint and check in tomorrow instead of the day someone quits."

Perbaikan per kriteria:
- K1: "mint and check in tomorrow" menyebut dua metrik secara eksplisit dalam satu napas.
- K2: "yesterday's missed check-in" memberi jendela rescue yang konkret dan mudah dibangun (satu hari ke belakang).
- K3: sebab tetap sama dan kini lebih langsung: streak yang putus dibalik menjadi mint + check-in besok.
- K4: tidak berubah — badge, check-in, streak adalah kosakata AgentQuest.
- K5: kontras "the day a streak breaks" vs "the day someone quits" lebih tajam, tanpa jargon baru.

Pemeriksaan ulang pairwise: revisi tetap mengalahkan B–E dengan alasan yang sama, dan kini unggul juga pada K2/K5 dibanding versi awal. Revisi ini yang dipakai di `main.py`.
