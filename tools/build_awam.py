# Membuat awam.html (versi bahasa sehari-hari) dari index.html (versi teknis): kerangka, HUD, dan slide masalah dipakai ulang.
import re, sys
D = sys.argv[1]
h = open(f"{D}/index.html", encoding="utf-8").read()

def section(i):
    a = h.index(f'id="{i}"'); a = h.rfind("<section", 0, a); b = h.index("</section>", a) + 10
    return h[a:b]

POS = [(0, 0, 0), (1700, -240, -8), (3400, 40, 8), (5100, -260, -8), (6800, 40, 8), (8500, -260, -8), (10200, 40, 8), (11900, -260, 8), (13600, 0, 0)]
def tag(i, n, label, cls="croot-node slide", extra=""):
    x, y, ry = POS[n - 1]
    pos = "" if n == 1 else f' data-croot-x="{x}" data-croot-y="{y}"' + (f' data-croot-ry="{ry}"' if ry else "")
    return f'<section class="{cls}" id="{i}" aria-label="{label}" data-croot-step="{n}"{pos}{extra}>'

head = h[:h.index("<main")]
head = head.replace("<title>Coneckin | Presentasi Proyek 2 D4 Teknik Informatika ULBI</title>", "<title>Coneckin | Presentasi Proyek 2 (versi awam)</title>")
head = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Presentasi Proyek 2 versi bahasa sehari-hari: Coneckin, aplikasi Android untuk login WiFi kampus dengan satu ketukan.">', head)
head = head.replace("</head>", '''  <script>
    /* Teks versi awam untuk simulasi interaktif (dibaca main.js). */
    window.TXT = {
      SC: {
        sukses: { upto: 5, exit: 'end', cls: 'ok', label: 'berhasil', txt: '<b>Berhasil.</b> Aplikasi mengisi login, lalu internet terbuka. Anda tidak perlu membuka browser sama sekali.' },
        online: { upto: 2, exit: 'online', txt: '<b>Sudah online.</b> Internet sudah terbuka, jadi aplikasi tidak melakukan apa-apa.' },
        unknown: { upto: 3, exit: 'unknown', txt: '<b>WiFi tidak dikenal.</b> Ini bukan WiFi kampus yang Anda simpan, jadi aplikasi berhenti dan tidak mengisi apa pun.' },
        mismatch: { upto: 4, exit: 'mismatch', txt: '<b>Dibatalkan demi keamanan.</b> Halaman login ada di alamat yang berbeda dari yang Anda daftarkan. Password tidak diisikan, jadi tidak sampai ke halaman yang salah.' },
        timeout: { upto: 5, exit: 'end', cls: 'bad', label: 'gagal: waktu habis', txt: '<b>Gagal: waktu habis.</b> Setelah sekitar 20 detik internet belum terbuka. Aplikasi berhenti dan menawarkan pengiriman laporan masalah.' }
      },
      DF: {
        kred: { on: ['hp', 'portal'], d: { hp: 'tersimpan terkunci', portal: 'diisikan saat login', server: 'tidak dikirim', gh: 'tidak dikirim' },
          txt: '<b>Username dan password</b> hanya disimpan di HP Anda dalam keadaan terkunci, dan hanya dipakai untuk login di halaman WiFi kampus. <b>Tidak pernah dikirim ke server Coneckin.</b>' },
        cad: { on: ['hp'], d: { hp: 'berkas terkunci', portal: 'tidak dikirim', server: 'tidak dikirim', gh: 'tidak dikirim' },
          txt: '<b>Cadangan akun</b> berupa berkas yang dikunci dengan kata sandi buatan Anda. Berkasnya Anda simpan sendiri, tidak lewat server kami.' },
        lap: { on: ['server'], d: { hp: 'dibuat di HP', portal: 'tidak dikirim', server: 'hanya bila diizinkan', gh: 'tidak dikirim' },
          txt: '<b>Laporan masalah</b> bawaannya mati. Kalau Anda nyalakan, yang dikirim hanya kode kesalahan dan jenis HP. Tidak ada username atau password.' },
        upd: { on: ['server', 'gh'], d: { hp: 'dipasang di HP', portal: 'tidak dikirim', server: 'cek versi', gh: 'unduh aplikasi' },
          txt: '<b>Pembaruan</b> mengecek versi terbaru, lalu mengunduh aplikasi dari GitHub. Aplikasi baru dipasang hanya kalau tanda tangannya cocok.' }
      },
      TN: {
        j: 'Pemeriksaan otomatis untuk logika inti: tambah, ubah, hapus akun, PIN, dan cadangan. Berjalan di komputer dalam hitungan detik.',
        i: 'Pemeriksaan langsung di HP asli (Infinix, Android 16), terutama fitur penguncian dan penyimpanan data. Dijalankan manual.',
        s: 'Pemeriksaan untuk server: apakah daftar portal, pengaturan, dan laporan bekerja dengan benar. Berjalan otomatis di GitHub.'
      }
    };
  </script>
</head>''')
head = head.replace('<main class="croot-viewport" data-croot data-croot-overview="#peta">', '<main class="croot-viewport" data-croot>')
tail = h[h.index("</main>"):].replace("1 / 12", "1 / 9")
open("/tmp/awam_head_check.txt", "w").write(h[h.index("<main"):h.index("<main") + 200])
S = []

# ---------- 1. sampul
S.append(tag("mulai", 1, "Sampul Coneckin", "croot-node slide cover") + '''
      <div class="sl">
        <p class="tag rv">Proyek 2 · D4 Teknik Informatika · STI ULBI · 2026</p>
        <h1 class="rv" style="--i:1">Coneckin</h1>
        <p class="lead rv" style="--i:2">Login WiFi kampus cukup <span class="hl">satu ketukan</span>. Akun Anda tersimpan terkunci di HP sendiri.</p>
        <div class="who rv" style="--i:3">
          <span><b>Muhamad Ridho Ichsani</b> (714250002) &amp; <b>Muhammad Aris Ashidiqi</b> (714250042)</span>
          <span>Pembimbing: Rolly Maulana Awangga, S.T., M.T., CAIP</span>
        </div>
        <div class="acts rv" style="--i:4"><button class="btn" data-croot-target="#masalah">Mulai →</button></div>
        <div class="icon-wrap pp" style="--i:2">
          <img class="app-icon" src="img/ikon-coneckin.png" alt="Ikon aplikasi Coneckin">
          <div class="chip c1">Versi 1.0.27<small>rilis terbaru</small></div>
          <div class="chip c2"><b data-count="170">170</b> pemeriksaan lulus<small>otomatis dan di HP asli</small></div>
          <div class="chip c3"><b data-count="97.25" data-dec="2">97,25</b>% logika teruji<small>bagian inti aplikasi</small></div>
        </div>
        <aside class="croot-notes" data-detik="20">
          <p><b class="r">RIDHO</b> Assalamualaikum warahmatullahi wabarakatuh. Selamat pagi, Bapak dan Ibu. Saya Muhamad Ridho Ichsani.</p>
          <p><b class="a">ARIS</b> Saya Muhammad Aris Ashidiqi. Kami akan memperkenalkan Coneckin, aplikasi Android yang membuat login WiFi kampus cukup dengan satu ketukan.</p>
          <p class="act">Layar: sampul. Tekan Spasi atau panah kanan untuk lanjut.</p>
        </aside>
      </div>
    </section>''')

# ---------- 2. masalah (dipakai ulang dari versi teknis, naskah diganti)
m = section("masalah")
m = re.sub(r"<section[^>]*>", tag("masalah", 2, "Masalah dan solusi"), m, 1)
m = re.sub(r"<aside.*?</aside>", '''<aside class="croot-notes" data-detik="55">
          <p><b class="r">RIDHO</b> Mungkin kita semua pernah mengalaminya. Pindah gedung atau sinyal sempat putus, lalu internet mati. Kita harus membuka browser, menunggu halaman login WiFi kampus, mengetik username dan password lagi, lalu menekan login. Itu bisa terjadi berkali-kali dalam sehari.</p>
          <p><b class="r">RIDHO</b> Coneckin menghilangkan pengulangan itu. Akun kita simpan sekali di HP. Setelah itu cukup satu ketukan, dan aplikasi yang mengurus sisanya.</p>
          <p><b class="a">ARIS</b> Silakan lihat tombol biru di layar. Kalau kami ketuk, aplikasi menyambung sendiri. Ukuran aplikasinya juga kecil, sekitar 2,4 megabita.</p>
          <p class="act">Layar: klik tombol "Login WiFi" biru di kanan, lalu tunggu hasilnya.</p>
          <p class="q"><b>Kemungkinan tanya:</b> Kenapa tidak simpan password di browser saja? Jawab: browser hanya menyimpan password. Browser tidak mengecek apakah kita sudah online, tidak mengenali halaman login kampus, dan tidak menolak halaman yang alamatnya salah. Coneckin mengurus semua itu.</p>
        </aside>''', m, 1, flags=re.S)
for a, b in [("Buka browser, tunggu halaman portal", "Buka browser, tunggu halaman login"), ("terenkripsi di HP", "terkunci di HP"), ("Deteksi portal, isi login, dan cek koneksi dikerjakan aplikasi.", "Cek WiFi, isi login, dan cek koneksi dikerjakan aplikasi.")]:
    assert a in m, a
    m = m.replace(a, b)
S.append(m)

# ---------- 3. cara pakai
S.append(tag("cara", 3, "Cara memakai") + '''
      <div class="sl">
        <p class="eyebrow rv"><b>02</b> Cara memakai</p>
        <h2 class="rv" style="--i:1">Tiga langkah, lalu selesai</h2>
        <div class="steps3">
          <div class="step3 pp" style="--i:2"><img src="img/app-tambah-akun.jpg" alt="Layar tambah akun"><div class="tx"><span class="no">1</span><h3>Simpan akun sekali</h3><p>Isi nama akun, username, password, dan alamat login WiFi kampus.</p></div></div>
          <div class="step3 pp" style="--i:3"><img src="img/app-pin-setup.jpg" alt="Layar membuat PIN"><div class="tx"><span class="no">2</span><h3>Buat PIN</h3><p>Seperti gembok tambahan. Tanpa PIN, akun tidak bisa diubah atau dihapus.</p></div></div>
          <div class="step3 pp" style="--i:4"><img src="img/app-home.jpg" alt="Beranda dengan tombol Login WiFi"><div class="tx"><span class="no">3</span><h3>Ketuk Login WiFi</h3><p>Selesai. Tombolnya juga ada di panel notifikasi HP.</p></div></div>
        </div>
        <div class="foot"><span>Coneckin · Proyek 2</span><span>tampilan asli aplikasi</span></div>
        <aside class="croot-notes" data-detik="45">
          <p><b class="a">ARIS</b> Cara memakainya hanya tiga langkah. Pertama, simpan akun WiFi kampus sekali saja: nama akun, username, password, dan alamat halaman login.</p>
          <p><b class="a">ARIS</b> Kedua, buat PIN. PIN ini seperti gembok tambahan. Kalau ada orang lain memegang HP kita, dia tidak bisa mengubah atau menghapus akun begitu saja.</p>
          <p><b class="a">ARIS</b> Ketiga, ketuk Login WiFi. Selesai. Tombol yang sama juga ada di panel notifikasi HP, jadi kita tidak perlu membuka aplikasinya dulu.</p>
          <p class="q"><b>Kemungkinan tanya:</b> Bagaimana kalau lupa PIN? Jawab: PIN bisa diatur ulang dengan memasukkan kunci layar HP (pola, PIN, atau sidik jari).</p>
        </aside>
      </div>
    </section>''')

# ---------- 4. alur login
S.append(tag("alur", 4, "Cara aplikasi bekerja") + '''
      <div class="sl">
        <p class="eyebrow rv"><b>03</b> Cara aplikasi bekerja</p>
        <h2 class="rv" style="--i:1">Pilih kejadian, lihat yang dilakukan aplikasi</h2>
        <div class="flow rv" style="--i:2">
          <div class="fl" id="fl">
            <div class="fl-row"><div class="fl-step" data-s="1"><i>1</i>Anda ketuk <b>Login WiFi</b></div><div class="fl-exit nop"></div></div>
            <div class="fl-row"><div class="fl-step" data-s="2"><i>2</i>Cek: internet sudah terbuka?</div><div class="fl-exit ok" data-x="online">sudah online</div></div>
            <div class="fl-row"><div class="fl-step" data-s="3"><i>3</i>Kenali WiFi kampus yang disimpan</div><div class="fl-exit warn" data-x="unknown">WiFi tidak dikenal</div></div>
            <div class="fl-row"><div class="fl-step" data-s="4"><i>4</i>Buka halaman login, alamatnya benar?</div><div class="fl-exit bad" data-x="mismatch">batal: alamat beda</div></div>
            <div class="fl-row"><div class="fl-step" data-s="5"><i>5</i>Isi login, tunggu internet terbuka</div><div class="fl-exit" data-x="end">hasil akhir</div></div>
          </div>
          <div class="fl-side">
            <div class="chips" id="fl-chips">
              <button class="chip-b on" data-sc="sukses" type="button">Berhasil</button>
              <button class="chip-b" data-sc="online" type="button">Sudah online</button>
              <button class="chip-b" data-sc="unknown" type="button">WiFi tidak dikenal</button>
              <button class="chip-b" data-sc="mismatch" type="button">Halaman mencurigakan</button>
              <button class="chip-b" data-sc="timeout" type="button">Waktu habis</button>
            </div>
            <div class="result" id="fl-result">Pilih kejadian untuk memutar ulang.</div>
          </div>
        </div>
        <div class="foot"><span>Coneckin · Proyek 2</span><span>disederhanakan dari alur login di aplikasi</span></div>
        <aside class="croot-notes" data-detik="65">
          <p><b class="r">RIDHO</b> Bagaimana aplikasi mengurus sisanya? Kami buat simulasinya. Ini langkah yang dikerjakan aplikasi setelah tombol diketuk: cek apakah internet sudah terbuka, kenali WiFi kampus, buka halaman login, isi username dan password, lalu tunggu sampai internet terbuka.</p>
          <p class="act">Layar: klik tombol kejadian di kanan satu per satu.</p>
          <p><b class="r">RIDHO</b> Kejadian pertama berhasil. Kalau internet sudah terbuka, aplikasi tidak melakukan apa-apa. Kalau WiFi bukan milik kampus yang kami simpan, aplikasi berhenti.</p>
          <p><b class="r">RIDHO</b> Yang paling penting adalah halaman mencurigakan. Kalau halaman login ada di alamat yang berbeda dari yang terdaftar, misalnya halaman palsu, aplikasi membatalkan dan tidak mengisi password. Jadi password tidak pernah sampai ke halaman yang salah. Terakhir, kalau sekitar dua puluh detik internet belum terbuka, aplikasi berhenti dan menawarkan laporan masalah.</p>
          <p class="q"><b>Kemungkinan tanya:</b> Apakah bisa tertipu WiFi palsu yang meniru kampus? Jawab jujur: sebagian. Aplikasi memeriksa alamat halaman login. Namun WiFi palsu yang memakai alamat yang sama persis belum bisa dideteksi. Ini kami catat sebagai keterbatasan.</p>
        </aside>
      </div>
    </section>''')

# ---------- 5. keamanan
S.append(tag("keamanan", 5, "Keamanan") + '''
      <div class="sl">
        <p class="eyebrow rv"><b>04</b> Keamanan</p>
        <h2 class="rv" style="--i:1">Password Anda tetap di HP Anda</h2>
        <div class="sec">
          <div class="lay">
            <div class="pp" style="--i:2"><b>Dikunci di HP</b><span>Seperti disimpan di brankas. Orang yang mengambil berkasnya tidak bisa membaca isinya.</span></div>
            <div class="pp" style="--i:3"><b>PIN dan kunci layar</b><span>Ubah, hapus, atau ekspor akun harus pakai PIN. Salah 5 kali, terkunci 30 detik.</span></div>
            <div class="pp" style="--i:4"><b>Hanya di alamat yang benar</b><span>Password hanya diisi di halaman yang alamatnya sama persis dengan yang Anda daftarkan.</span></div>
            <div class="pp" style="--i:5"><b>Cadangan terkunci</b><span>Berkas cadangan dikunci dengan kata sandi buatan Anda sendiri.</span></div>
          </div>
          <div class="dfl rv" style="--i:3">
            <h3>Ke mana data pergi?</h3>
            <div class="chips" id="df-chips">
              <button class="chip-b on" data-df="kred" type="button">Username dan password</button>
              <button class="chip-b" data-df="cad" type="button">Cadangan akun</button>
              <button class="chip-b" data-df="lap" type="button">Laporan masalah</button>
              <button class="chip-b" data-df="upd" type="button">Pembaruan aplikasi</button>
            </div>
            <div class="dests" id="df-dests">
              <div class="dest" data-d="hp"><b>HP Anda</b><small></small></div>
              <div class="dest" data-d="portal"><b>WiFi kampus</b><small></small></div>
              <div class="dest" data-d="server"><b>Server Coneckin</b><small></small></div>
              <div class="dest" data-d="gh"><b>GitHub</b><small></small></div>
            </div>
            <div class="dnote" id="df-note"></div>
          </div>
        </div>
        <div class="foot"><span>Coneckin · Proyek 2</span><span>detail teknis ada di versi teknis dan laporan Bab III</span></div>
        <aside class="croot-notes" data-detik="75">
          <p><b class="a">ARIS</b> Karena aplikasi ini menyimpan password, keamanan adalah hal utama. Ada empat lapis. Pertama, data dikunci di HP, seperti disimpan di brankas. Orang yang mengambil berkasnya tidak bisa membaca isinya.</p>
          <p><b class="a">ARIS</b> Kedua, PIN dan kunci layar. Mengubah, menghapus, atau mengekspor akun harus memasukkan PIN. Kalau salah lima kali, aplikasi terkunci tiga puluh detik.</p>
          <p><b class="a">ARIS</b> Ketiga, kunci alamat: password hanya diisi di halaman yang alamatnya sama persis dengan yang terdaftar. Keempat, cadangan akun dikunci dengan kata sandi buatan pengguna.</p>
          <p class="act">Layar: klik keempat tombol di kanan. Pada "Username dan password", hanya HP dan WiFi kampus yang terlibat.</p>
          <p><b class="a">ARIS</b> Di kanan ada simulasi: ke mana data pergi. Untuk username dan password, hanya HP dan WiFi kampus yang terlibat. Server Coneckin dan GitHub tidak menerima password sama sekali.</p>
          <p class="q"><b>Kemungkinan tanya:</b> Apakah ada data yang dikirim ke server? Jawab: hanya bila pengguna mengizinkan laporan masalah (isinya kode kesalahan dan jenis HP), dan pengecekan versi saat pembaruan. Username dan password tidak pernah dikirim.</p>
        </aside>
      </div>
    </section>''')

# ---------- 6. pengujian
S.append(tag("pengujian", 6, "Pengujian") + '''
      <div class="sl">
        <p class="eyebrow rv"><b>05</b> Pengujian</p>
        <h2 class="rv" style="--i:1">Sudah diperiksa 170 kali, semuanya lulus</h2>
        <div class="row fill" style="margin-top:6px">
          <div class="col rv" style="--i:2">
            <div class="big"><span data-count="170">170</span><small>pemeriksaan lulus</small></div>
            <div class="stack"><div class="s-jvm" style="flex:117">117</div><div class="s-ins" style="flex:11">11</div><div class="s-srv" style="flex:42">42</div></div>
            <div class="tcards" id="tcards">
              <button class="tcard j on" data-t="j" type="button"><div class="n">117</div><div class="t">logika inti</div></button>
              <button class="tcard i" data-t="i" type="button"><div class="n">11</div><div class="t">di HP asli</div></button>
              <button class="tcard s" data-t="s" type="button"><div class="n">42</div><div class="t">server</div></button>
            </div>
            <div class="tnote" id="tnote"></div>
          </div>
          <div class="kpis rv" style="--i:4; width:380px; flex:none; align-content:start">
            <div class="kpi"><b>10/10</b><span>skenario pemakaian nyata lulus, dari login otomatis sampai cadangan</span></div>
            <div class="kpi"><b>13</b><span>uji langsung di HP fisik, lengkap dengan bukti layar</span></div>
            <div class="kpi"><b>34</b><span>fungsi inti dicek satu per satu: apa masukannya, apa hasilnya</span></div>
          </div>
        </div>
        <div class="foot"><span>Coneckin · Proyek 2</span><span>Bab IV laporan</span></div>
        <aside class="croot-notes" data-detik="55">
          <p><b class="r">RIDHO</b> Bagaimana kami tahu aplikasinya bekerja? Kami mengujinya. Totalnya ada seratus tujuh puluh pemeriksaan otomatis, dan semuanya lulus. Ini seperti ceklis sebelum pesawat lepas landas: setiap fungsi dicek satu per satu.</p>
          <p class="act">Layar: klik kartu 117, 11, dan 42 untuk melihat penjelasannya.</p>
          <p><b class="r">RIDHO</b> Ada tiga jenis. Seratus tujuh belas untuk logika inti, yang dijalankan di komputer. Sebelas langsung di HP asli. Dan empat puluh dua untuk server.</p>
          <p><b class="r">RIDHO</b> Selain itu ada sepuluh skenario pemakaian nyata, misalnya login otomatis, PIN, dan cadangan. Sepuluh dari sepuluh lulus.</p>
          <p class="q"><b>Kemungkinan tanya:</b> Apakah semua 170 dijalankan ulang untuk versi terbaru? Jawab: tes logika dijalankan otomatis setiap rilis (CI run 27). Tes di HP asli dijalankan manual pada perangkat Infinix, dan tes server berjalan otomatis saat folder server berubah.</p>
        </aside>
      </div>
    </section>''')

# ---------- 7. coverage
S.append(tag("coverage", 7, "Seberapa banyak program yang diperiksa") + '''
      <div class="sl">
        <p class="eyebrow rv"><b>06</b> Cakupan pemeriksaan</p>
        <h2 class="rv" style="--i:1">97 dari 100 baris logika sudah dicoba</h2>
        <div class="cov rv" style="--i:2">
          <div class="donut">
            <svg viewBox="0 0 240 240" aria-hidden="true"><defs><linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5aa2ff"/><stop offset="1" stop-color="#3ddc97"/></linearGradient></defs>
              <circle class="trk" cx="120" cy="120" r="100"/><circle class="val" id="dn" cx="120" cy="120" r="100" data-pct="97.25"/></svg>
            <div class="mid"><b><span data-count="97.25" data-dec="2">97,25</span>%</b><span>602 dari 619 baris<br>logika inti</span></div>
          </div>
          <div class="cov-plain">
            <div class="card"><h3>Seperti buku resep</h3><p>Bayangkan 619 baris langkah memasak. Penguji otomatis kami sudah mencoba 602 baris di antaranya.</p></div>
            <div class="card"><h3>Batas minimum 80%</h3><p>Kami menetapkan syarat: rilis berhenti kalau di bawah 80%. Hasilnya jauh di atas itu.</p></div>
            <div class="card"><h3>Yang belum diukur</h3><p>Tampilan layar belum diuji otomatis. Kalau seluruh program dihitung, angkanya sekitar 20%. Itu bahan pengembangan berikutnya.</p></div>
          </div>
        </div>
        <div class="foot"><span>Coneckin · Proyek 2</span><span>diukur dengan JaCoCo, Lampiran 1 laporan</span></div>
        <aside class="croot-notes" data-detik="45">
          <p><b class="a">ARIS</b> Satu ukuran lagi: cakupan pemeriksaan, yaitu seberapa banyak isi program yang benar-benar dijalankan saat pengujian. Bayangkan buku resep dengan enam ratus sembilan belas baris langkah. Penguji otomatis kami sudah mencoba enam ratus dua baris, atau sembilan puluh tujuh koma dua lima persen.</p>
          <p><b class="a">ARIS</b> Ini hanya untuk bagian logika, yaitu otak aplikasi. Kami menetapkan batas minimum delapan puluh persen, dan hasilnya jauh di atas itu.</p>
          <p><b class="a">ARIS</b> Secara jujur, kalau seluruh program termasuk tampilan layar dihitung, angkanya sekitar dua puluh persen, karena tampilan belum diuji otomatis. Itu bahan pengembangan berikutnya.</p>
          <p class="q"><b>Kemungkinan tanya:</b> Kenapa tampilan tidak dihitung? Jawab: menguji tampilan butuh alat khusus di HP, sedangkan fokus Proyek 2 adalah logika CRUD. Tampilan kami cek manual lewat 13 uji di HP fisik.</p>
        </aside>
      </div>
    </section>''')

# ---------- 8. rilis otomatis
S.append(tag("cicd", 8, "Rilis otomatis") + '''
      <div class="sl">
        <p class="eyebrow rv"><b>07</b> Rilis otomatis</p>
        <h2 class="rv" style="--i:1">Rilis hanya jika semua pemeriksaan lulus</h2>
        <div class="ci rv" style="--i:2">
          <div class="pipe" id="pipe">
            <div class="stage" data-d="1"><i>1</i><div><b>Perubahan diunggah</b><small>digabung ke cabang utama di GitHub</small></div><time>run #27</time></div>
            <div class="stage" data-d="3"><i>2</i><div><b>Pemeriksaan otomatis jalan</b><small>semua tes dan pengukur cakupan</small></div><time>44 dtk</time></div>
            <div class="stage" data-d="1"><i>3</i><div><b>Cukup teruji? Minimal 80%</b><small>kalau kurang, rilis berhenti di sini</small></div><time>lulus</time></div>
            <div class="stage" data-d="4"><i>4</i><div><b>Aplikasi dibuat</b><small>dibungkus menjadi berkas yang bisa dipasang</small></div><time>1 mnt 34 dtk</time></div>
            <div class="stage" data-d="1"><i>5</i><div><b>Dirilis ke pengguna</b><small>unduhan sekitar 2,4 MB</small></div><time>v1.0.27</time></div>
            <div><button class="btn sm ghost" id="pipe-replay" type="button">↻ Putar ulang</button> <span class="pill g" style="margin-left:8px">berhasil · 3 mnt 2 dtk</span></div>
          </div>
          <div class="shot">
            <figure><img data-croot-zoom src="img/github-actions-green.jpg" alt="GitHub Actions berhasil"><figcaption>Bukti: proses otomatis di GitHub, hijau</figcaption></figure>
            <figure><img data-croot-zoom src="img/landing-page-live.jpg" alt="Situs Coneckin yang tayang" style="max-height:200px;object-fit:cover;object-position:top"><figcaption>Situs unduhan yang tayang: versi 1.0.27</figcaption></figure>
          </div>
        </div>
        <div class="foot"><span>Coneckin · Proyek 2</span><span>Bab IV laporan</span></div>
        <aside class="croot-notes" data-detik="40">
          <p><b class="r">RIDHO</b> Terakhir, bagaimana aplikasi sampai ke pengguna. Setiap kali kami menggabungkan perubahan, GitHub menjalankan semuanya otomatis: pemeriksaan, pengecekan minimal delapan puluh persen, membuat aplikasi, lalu merilisnya. Kalau satu langkah gagal, rilis berhenti.</p>
          <p class="act">Layar: klik "Putar ulang" untuk melihat animasinya.</p>
          <p><b class="r">RIDHO</b> Pada rilis versi 1.0.27, seluruh proses selesai dalam sekitar tiga menit dan hasilnya hijau. Gambar di kanan adalah buktinya.</p>
        </aside>
      </div>
    </section>''')

# ---------- 9. kesimpulan dan penutup
S.append(tag("kesimpulan", 9, "Kesimpulan dan penutup") + '''
      <div class="sl">
        <p class="eyebrow rv"><b>08</b> Kesimpulan</p>
        <h2 class="rv" style="--i:1">Tujuan tercapai, batasnya kami catat</h2>
        <div class="two rv" style="--i:2">
          <div class="card">
            <h3>Hasil</h3>
            <ul class="tick">
              <li>Login WiFi kampus cukup satu ketukan</li>
              <li>Akun terkunci di HP, tidak dikirim ke server</li>
              <li>170 pemeriksaan lulus, 97,25% logika inti teruji</li>
              <li>Setiap rilis diperiksa otomatis lebih dulu</li>
            </ul>
          </div>
          <div class="card">
            <h3>Yang masih perlu dikembangkan</h3>
            <ul class="dot">
              <li>Baru dicoba di satu WiFi kampus</li>
              <li>Belum bisa membedakan WiFi palsu yang meniru kampus</li>
              <li>Kenyamanan belum diuji ke banyak pengguna</li>
              <li>Tampilan layar belum diukur otomatis</li>
            </ul>
          </div>
        </div>
        <div class="stats4 rv" style="--i:3">
          <div class="mini"><b>170</b><span>pemeriksaan lulus</span></div>
          <div class="mini"><b>97,25%</b><span>logika inti teruji</span></div>
          <div class="mini"><b>10/10</b><span>skenario pemakaian nyata</span></div>
          <div class="mini"><b>2,4 MB</b><span>ukuran aplikasi</span></div>
        </div>
        <div class="thx rv" style="--i:4">
          <img src="img/ikon-coneckin.png" alt="Ikon aplikasi Coneckin">
          <div class="tt"><b>Terima kasih</b><span>Kami siap menerima pertanyaan dan masukan dari Bapak dan Ibu.</span></div>
        </div>
        <div class="foot"><span>github.com/coneckin/coneckin · coneckin.github.io</span><span>Bab V laporan</span></div>
        <aside class="croot-notes" data-detik="50">
          <p><b class="a">ARIS</b> Kesimpulannya, Coneckin sudah mencapai tujuannya: login WiFi kampus cukup satu ketukan, akun terkunci di HP, dan sudah diperiksa seratus tujuh puluh kali dengan hasil lulus.</p>
          <p><b class="a">ARIS</b> Kami juga jujur tentang batasnya. Baru dicoba di satu WiFi kampus, belum bisa membedakan WiFi palsu yang meniru kampus, dan kenyamanannya belum diuji ke banyak pengguna.</p>
          <p><b class="r">RIDHO</b> Demikian presentasi kami. Terima kasih atas perhatian Bapak dan Ibu.</p>
          <p><b class="a">ARIS</b> Kami siap menjawab pertanyaan.</p>
          <p class="q"><b>Kemungkinan tanya:</b> Apa kontribusi masing-masing anggota? Jawab sesuai pembagian kerja tim yang sebenarnya (isi sebelum sidang). Untuk pertanyaan teknis yang dalam, buka versi teknis di halaman utama (index.html).</p>
        </aside>
      </div>
    </section>''')

body = '<main class="croot-viewport" data-croot>\n  <div class="canvas">\n\n' + "\n\n".join(S) + "\n\n  </div>\n</main>\n\n"
# <main ...> dan pembungkus asli
orig_open = h[h.index("<main"):h.index("</main>")]
inner_open = orig_open[:orig_open.index(">") + 1]
after_main = orig_open[len(inner_open):]
wrapper = after_main[:after_main.index("<section")]
body = '<main class="croot-viewport" data-croot>' + wrapper + "\n\n".join(S) + "\n\n  </div>\n"
open(f"{D}/awam.html", "w", encoding="utf-8").write(head + body + tail)
print("ok", len(S), "slide")
