# Presentasi Proyek 2 - Coneckin

Presentasi Proyek 2 Sarjana Terapan Teknik Informatika ULBI menggunakan engine presentasi spatial 3D [crootss](https://crootss.if.co.id).

## Menjalankan Presentasi Secara Lokal

Karena `crootss` menggunakan JavaScript ES Module murni, browser tidak dapat membukanya secara langsung dari protokol `file://`. Jalankan web server lokal sederhana:

### Menggunakan Python
Buka terminal di dalam folder `presentasi/`, lalu jalankan:
```bash
python -m http.server 8080
```
Buka peramban di `http://localhost:8080`.

### Menggunakan PowerShell (Windows)
Jalankan perintah praktis bawaan crootss:
```powershell
irm https://crootss.if.co.id/serve.ps1 | iex
```

## Kontrol Navigasi
- **Panah Kanan / Spasi:** Pindah ke slide berikutnya.
- **Panah Kiri:** Pindah ke slide sebelumnya.
- **Esc:** Kembali ke Peta Konsep (Big Picture Overview).
- **Klik Elemen:** Kamera langsung terbang ke node/slide yang diklik.
- **Tombol Tema (HUD):** Mengganti tema visual (Poster, Gelap, Minimal).
