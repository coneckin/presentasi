# Presentasi Proyek 2 - Coneckin

Presentasi sidang Proyek 2 (D4 Teknik Informatika ULBI), dibuat dengan engine presentasi spasial [crootss](https://crootss.if.co.id) v0.6.0.
Versi teknis (`index.html`): 12 slide utama (sekitar 11 menit), slide peta yang dibuka lewat Esc, dan 3 slide cadangan untuk tanya jawab. Naskah dua pembicara (Ridho dan Aris) tertanam di setiap slide dan bisa disembunyikan.

## Dua versi

| Halaman | Untuk | Isi |
|---|---|---|
| `http://localhost:8080/` (`index.html`) | Penguji teknis | 12 slide, istilah teknis, 3 slide cadangan, naskah teknis |
| `http://localhost:8080/awam.html` | Audiens umum | 9 slide, bahasa sehari-hari, analogi, naskah sendiri |

Keduanya memakai `site.css` dan `main.js` yang sama. Tambahkan `?sidang` (misalnya `awam.html?sidang`) untuk menyembunyikan naskah.

## Menjalankan

crootss memakai ES Module, jadi tidak bisa dibuka lewat `file://`. Jalankan server lokal dari folder ini:

```bash
python -m http.server 8080
```

Buka `http://localhost:8080`. Atau di PowerShell: `irm https://crootss.if.co.id/serve.ps1 | iex`.

## Kontrol

| Tombol | Fungsi |
|---|---|
| Panah kanan, Spasi | Slide berikutnya |
| Panah kiri | Slide sebelumnya |
| Esc | Peta presentasi (tidak masuk urutan panah) |
| Klik kotak, tombol, tab | Terbang ke slide atau mengubah isi slide |
| **N** | Tampilkan atau sembunyikan panel naskah |
| **P** | Jendela presenter crootss (catatan, slide berikutnya, timer) |
| Ctrl+P atau `?print` | Ekspor PDF cadangan |

Slide cadangan (`cad-skenario`, `cad-coverage`, `cad-kf`) tidak masuk urutan panah. Buka lewat tombol di slide Peta atau slide penutup.

## Naskah (script)

- Tersimpan di `<aside class="croot-notes">` pada tiap slide di `index.html`. Edit di sana.
- Panel muncul di bawah layar. Tombol **A-** dan **A+** mengubah ukuran huruf, **N** menyembunyikan. Pilihan diingat browser.
- Label **RIDHO** (biru) dan **ARIS** (kuning) menandai siapa yang bicara. Baris "aksi" menandai apa yang diklik. Baris "tanya" memuat kemungkinan pertanyaan penguji beserta jawabannya.
- **Hari H:** buka `http://localhost:8080/?sidang`. Panel naskah dan tombolnya hilang dari layar yang dilihat penguji.
- Latihan: buka tanpa `?sidang`, naskah tampil otomatis.

## Daftar periksa hari H

1. Buka sekali dengan internet untuk memastikan semua tampil. Jalankan `ambil-offline.ps1` agar engine tersimpan di `vendor/` dan tidak bergantung pada CDN.
2. Pakai `?sidang` pada layar proyektor, naskah dibaca dari laptop atau ponsel lewat jendela terpisah (tombol **P**).
3. Ekspor PDF cadangan (Ctrl+P) dan simpan di flashdisk.
4. Siapkan APK terpasang dan video demo singkat jika proyektor atau WiFi bermasalah.

## Struktur

```
index.html   versi teknis: semua slide, naskah, dan konten
awam.html    versi awam (dibuat oleh tools/build_awam.py, boleh diedit langsung)
main.js      interaksi, HUD, panel naskah, timer
site.css     tema deck
img/         tangkapan layar aplikasi dan diagram
tools/       pembuat diagram (gen_diagram.py) dan awam.html (build_awam.py)
vendor/      salinan offline engine (dibuat oleh ambil-offline.ps1)
```

Angka di slide diambil dari laporan v1.0.27 (CI run #27): 170 tes, coverage 97,25%, 10 skenario IS-01..IS-10.
