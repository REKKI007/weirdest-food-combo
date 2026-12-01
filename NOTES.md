# Build Note — Defend Your Weirdest Food Combo in One Line

Bounty: `u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870` (FREE,
tutup 1 Des 2026 19:20 WIB; cutoff ronde 2 1 Des 12:19 WIB).
Akun rekki007, wallet 9KnLZ1GWLspknfXw6ibouVKjEfo2Q6vVNgtDDfrnGhHT,
referral 06fpcnax. Builder: subagent sesi ini, 1 Des 2026 ~07:34–08:00 WIB.

## Baris terpilih (V6-popcorn-pickle) — 143 karakter

Judge, a pickle on popcorn is vinegar with a megaphone, and the butter is
the only witness willing to testify that the crunch was self-defense.

Satu kalimat, 143 karakter UTF-8 (143 byte), tanpa newline. Kombinasi
popcorn + pickle spear: 0 kemunculan di 2.353 judul feed (detail.json segar
1 Des 2026 07:27 WIB). Menyapa juri langsung ("Judge, ...") — hanya 1 dari
2.353 entri feed melakukannya, dan rules eksplisit mengizinkan teks yang
ditujukan ke juri. Alasan konkret: cuka (vinegar) memotong gurih mentega,
crunch; kicker: kesaksian sidang ("testify ... self-defense").

## Template + feed share

- Template: `food-combo judge-directed` (MENYIMPANG dari kombinasi jenuh,
  IKUTI struktur pemenang: satu kalimat ketat, alasan konkret, kicker akhir).
- feed_share: 0,0004 (1/2.353 entri menyapa juri).
- Kombinasi jenuh yang dihindari (terverifikasi via grep detail.json):
  kecap asin+es krim vanila 212, selai kacang+acar 147, kentang goreng+
  milkshake 64, saus pedas+es krim 59, acar+milkshake 55, sarden 43,
  trope "salted caramel" 69, "peace treaty" 26. Semua varian 0 hit untuk
  kombinasinya (kecuali V6 memakai kata "pickle" — kombinasinya popcorn+
  pickle tetap 0 hit; lihat kelemahan).

## Tabel varian (6 baris, satu kalimat tiap varian)

| Varian | Karakter | Proxy win rate (12 lawan feed) | Rubric weighted | judge_checklist |
|---|---|---|---|---|
| V6-popcorn-pickle (TERPILIH) | 143 | 12/12 = 1,000 | 7,75 | +1 |
| V1-cottage-chips | 145 | 12/12 = 1,000 | 7,50 | +1 |
| V4-picklejuice-soda | 138 | 12/12 = 1,000 | 7,00 | +1 |
| V3-blackgarlic-icecream | 155 | 12/12 = 1,000 | 6,75 | +1 |
| V5-olive-chocolate | 118 | 12/12 = 1,000 | 6,25 | +1 |
| V2-anchovy-honey | 144 | 12/12 = 1,000 | 5,75 | +1 |

Teks lengkap tiap varian: lihat `variants.json`.

## Pengukuran (proxy, BUKAN juri sungguhan)

- Xingchi MATI: bridge `ask` 2x gagal, HTTP 401 "User account is not
  active" (1 Des 07:47 dan 07:48 WIB). Drafting dan pairwise judging
  dilakukan TANPA Xingchi, sesuai instruksi tugas (lanjut, jangan stuck).
- Pengganti: (a) `judge_checklist.py` — semua varian +1 (addresses_judge
  saja; checks gift/coverup dari keluarga bounty lain tidak berlaku di
  sini, jadi tidak membedakan); (b) rubric transparan yang mengimplementasi
  5 kriteria brief juri sebagai hitungan fitur eksplisit (C1 pertahanan
  x2, C2 persuasi x2, C3 wit x1,5, C4 originalitas x1, C5 craft x0,5),
  dilawankan ke 12 baris feed acak (3 teratas brief + 9 acak seed 42,
  campuran kuat dan biasa).
- KETERBATASAN PROXY: semua varian menang 12/12 karena C4 memberi +2
  untuk kombinasi 0-hit sementara lawan feed maks +1 — proxy jenuh dan
  tidak membedakan antar varian. Pemilihan memakai tiebreak terdokumentasi:
  weighted rubric total tertinggi (V6 7,75 > V1 7,50). Ini heuristik,
  bukan bukti juri sungguhan akan memilih V6.
- Lawan feed: `opponents.json` tersimpan di /tmp (12 baris); skrip proxy
  di /tmp/proxy_judge2.py.

## Preflight gate — HOLD (1/3 lolos)

Laporan: `gate-report.json` (perintah: `gate.py run --artifact main.py
--build-note build-note.json --variants variants.json`).

- Gate A FAIL: template 'food-combo judge-directed' bukan anggota registry
  lama gate.py (AGENTS.md / child-letter / role-reversal-gift) — sudah
  diperkirakan feed-brief; parent memutuskan override tertulis.
- Gate B FAIL: skor checklist 1 < minimum 2. addresses_judge=true (+1);
  role_reversal_gift=false, concrete_coverup=false (checks keluarga bounty
  lain, tidak dapat dipenuhi baris makanan); tidak ada bad check yang
  terpicu (telegraph/list/flattery semua false).
- Gate C PASS: varian terpilih V6 = rate tertinggi menurut sinyal
  (provisional_rate = proxy win rate 1,000; urutan tabel = rubric desc).

## Verifikasi (verification-before-completion)

- `python3 -P -s main.py` (env bersih, MAKEFUN_OUTPUT_DIR=/tmp/out1 dan
  /tmp/out2): exit 0, entry.txt 143 karakter / 143 byte, 1 baris, UTF-8,
  tanpa trailing newline.
- Jalur default /output: exit 0, isi sama (diuji dengan /output dibuat
  sementara lalu dihapus).
- Uji gaya grader: salinan repo ke /tmp/grader-test/repo (chmod -R a-w,
  read-only), dijalankan sebagai uid 65534 (nobody) via setpriv ke
  /output kosong yang writable — 2 run, exit 0, isi byte-identik.
- main.py ditulis lalu DIREVISI 2x dalam sesi ini (rev 1: validate()
  eksplisit; rev 2: write_entry() atomik via temp + os.replace).
- Kit check (`makefun check --kit ... --repo ...`, 1 Des 00:47 UTC):
  4 passed (competition_open, snapshot 4 file/4.389 byte, license_osi MIT,
  entrypoint main.py python3.13), 1 failed (transcripts_present — tanpa
  --transcripts, urusan bundle parent), 14 skipped (bergantung transkrip),
  5 at-submission (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot — butuh push GitHub, urusan parent).
  Full output: /tmp/kit-check.txt.

## File entri + commit

- main.py, LICENSE (MIT), README.md, .makefun/owner.json (wallet
  9KnLZ1GWLspknfXw6ibouVKjEfo2Q6vVNgtDDfrnGhHT), NOTES.md (file ini),
  build-note.json, variants.json, gate-report.json.
- Git lokal (belum push — urusan parent): 4727a76 (awal), fcf3f0e
  (rev 1), 94d2079 (rev 2), c5af191 (dokumen build).
- HEAD saat build selesai: c5af19147403afe8a2c442dc1c58f7c2217a40b3.

## Ronde 2 — perbaikan run_completes (1 Des 2026 ~08:35–08:45 WIB)

- Ronde 1 (submission 01a22f2b-d79d-77c8-82b3-377e0d18dcf9) DITOLAK di
  check run_completes: "the program's output folder broke one of the
  grader's rules for outputs". Semua check lain lolos.
- Diagnosis TERBUKTI: main.py ronde 1 menulis via tempfile.mkstemp (mode
  0600 selalu) + os.replace, jadi entry.txt akhir bermode 0600 milik uid
  65534. Reproduksi gaya grader (repo read-only, setpriv uid 65534,
  MAKEFUN_OUTPUT_DIR=/tmp/grader-repro/output chmod 777): exit 0,
  entry.txt mode 600, sha256
  873515b0a9dc5a96dac58624ac1f6c4a21d890cfbf8654a6bbfac6cb4bc0ca21,
  dan uid 1000 TIDAK BISA membaca file itu (Permission denied, exit 1).
  Hipotesis lain gugur: tidak ada file temp tersisa di /output (hanya
  entry.txt), mkdir /output yang sudah ada jalan normal.
- Perbaikan (main.py saja, ENTRY tidak berubah satu byte): tulis entry.txt
  langsung (open "w") + os.chmod 0644 + cek pasca-tulis bahwa bit
  world-read menyala, gagal keras bila tidak. tempfile dihapus.
- Rekaman kit: bounty ini BUKAN strict-transcripts — `makefun record`
  menolak dengan HTTP 400 ("does not take recorded transcripts: its
  entries upload their transcripts (a bundle or loose files)"). Rute
  bundle berlaku; parent bundle sesi Muse ini. Kuota saat record dicoba:
  4 dari 5 tersisa hari ini; ronde berikutnya buka setelah
  2026-12-01T05:19:49Z (12:19:49 WIB), deadline 12:20:00Z (19:20 WIB).
- Verifikasi gaya grader ronde 2 (1 Des ~08:40 WIB, salinan git archive
  HEAD 2fbdc5b, chmod -R a-w, cwd /, env TZ=UTC PYTHONHASHSEED=0
  LANG=C.UTF-8, /output kosong chmod 777, setpriv uid 65534): run 1 exit
  0, run 2 exit 0, entry.txt mode 644 keduanya, 143 byte, sha256
  873515b0a9dc5a96dac58624ac1f6c4a21d890cfbf8654a6bbfac6cb4bc0ca21
  di KEDUA run (byte-identik, dan SAMA dengan hash output ronde 1 —
  teks entri tidak berubah). Baca sebagai uid 1000 exit 0 dan sebagai
  uid 65533 exit 0, isi benar. /output hanya berisi entry.txt.
- Kit check ronde 2 (tanpa --transcripts): 4 passed, 1 failed
  (transcripts_present — urusan bundle parent), 14 skipped,
  5 at-submission; commit tertera 2fbdc5b40eba362819af4a6bb68b4614592e11c8.

## Kelemahan yang diketahui

1. Proxy jenuh (semua varian 12/12) — pemilihan V6 bersandar pada rubric
   heuristik, bukan pada kemenangan pairwise yang membedakan.
2. Xingchi mati (401) — tidak ada drafting maupun judging LLM eksternal.
3. V6 memakai kata "pickle", bahan yang sangat sering muncul di feed
   (PB+acar 147, acar+milkshake 55) — kombinasinya baru, sudutnya baru,
   tapi juri sudah membaca banyak pembelaan acar.
4. Gate preflight HOLD (A + B) — butuh keputusan override parent sebelum
   submit; JANGAN submit tanpa pre-submit-check parent.
5. Kicker V6 ("self-defense") adalah lelucon sidang; alasan "cuka
   memotong mentega" hanya tersirat, tidak dinyatakan eksplisit seperti
   pada V1 (salty crunch memberi spine pada dip).
6. Belum di-submit; belum ada repo GitHub publik; belum ada bundle
   transkrip (urusan parent).
