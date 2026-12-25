/**
 * Presentasi Coneckin (Proyek 2) di atas engine crootss v0.6.0.
 * Berisi: HUD, naskah presenter, penghitung waktu, dan animasi interaktif tiap slide.
 * Semua interaksi memakai DOM biasa, jadi tetap jalan walau engine hanya dipakai untuk kamera 3D.
 */
const CDN = 'https://cdn.jsdelivr.net/gh/crootss/crootss@v0.6.0/croot.min.js';
let croot = null;
try { ({ croot } = await import(CDN)); }
catch { try { ({ croot } = await import('./vendor/croot.min.js')); } catch { console.warn('crootss gagal dimuat, deck tampil sebagai halaman biasa'); } }

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const store = {
  get: (k) => { try { return localStorage.getItem(k); } catch { return null; } },
  set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* penyimpanan diblokir: abaikan */ } },
};
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const root = $('.croot-viewport');
const deck = croot ? croot(root) : null;
const slides = $$('.croot-node[data-croot-step]', root).sort((a, b) => parseFloat(a.dataset.crootStep) - parseFloat(b.dataset.crootStep));
const sidang = new URLSearchParams(location.search).has('sidang');

/* ---------- Utilitas animasi ---------- */
const fmt = (v, d) => v.toLocaleString('id-ID', { minimumFractionDigits: d, maximumFractionDigits: d });
function countUp(el) {
  const to = parseFloat(el.dataset.count), d = +(el.dataset.dec || 0);
  if (reduced) { el.textContent = fmt(to, d); return; }
  const t0 = performance.now();
  const tick = (t) => {
    const k = Math.min(1, (t - t0) / 1100);
    el.textContent = fmt(to * (1 - Math.pow(1 - k, 3)), d);
    if (k < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}
let timers = [];
const later = (fn, ms) => { const id = setTimeout(fn, ms); timers.push(id); return id; };
const clearTimers = () => { timers.forEach(clearTimeout); timers = []; };

/* ---------- Tab generik (CRUD, perancangan) ---------- */
root.addEventListener('click', (e) => {
  const t = e.target.closest('.tab[data-tab]');
  if (!t) return;
  const g = t.closest('.tabgroup');
  $$('.tab', g).forEach((b) => b.classList.toggle('on', b === t));
  $$('.pane', g).forEach((p) => p.classList.toggle('on', p.dataset.pane === t.dataset.tab));
});

/* ---------- Slide 2: tombol demo ---------- */
const demo = $('#demo-btn'), demoSt = $('#demo-state');
function resetDemo() { demo.className = 'demo-btn'; demo.textContent = 'Login WiFi'; demoSt.textContent = 'Ketuk tombol di atas'; }
demo.addEventListener('click', () => {
  if (demo.classList.contains('run')) return;
  demo.className = 'demo-btn run'; demo.textContent = 'Menyambung…';
  demoSt.textContent = 'cek koneksi → isi login → verifikasi';
  later(() => { demo.className = 'demo-btn ok'; demo.textContent = 'Tersambung ✓'; demoSt.textContent = 'Selesai dengan satu ketukan'; }, 1300);
});

/* ---------- Slide 6: simulasi alur login ---------- */
const SC = window.TXT?.SC ?? {
  sukses: { upto: 6, exit: 'end', cls: 'ok', label: 'berhasil', txt: '<b>Berhasil.</b> Setelah login ditekan, probe mendapat kode 204: internet terbuka. WebView ditutup dan pengguna sudah tersambung.' },
  online: { upto: 2, exit: 'online', txt: '<b>Sudah online.</b> Probe langsung mendapat kode 204, jadi tidak ada yang perlu dilakukan.' },
  unknown: { upto: 3, exit: 'unknown', txt: '<b>Portal belum terdaftar.</b> Host pada header Location tidak ada di daftar pengguna, jadi aplikasi berhenti dan tidak mengisi apa pun.' },
  mismatch: { upto: 4, exit: 'mismatch', txt: '<b>Dibatalkan: HOST_MISMATCH.</b> Halaman yang dimuat ada di host lain. Username dan password tidak diisikan, sehingga tidak terkirim ke halaman yang salah.' },
  timeout: { upto: 6, exit: 'end', cls: 'bad', label: 'gagal: LOGIN_TIMEOUT', txt: '<b>Gagal: LOGIN_TIMEOUT.</b> Sepuluh kali probe (sekitar 20 detik) tanpa kode 204, jadi login dianggap gagal dan pengguna diberi pesan.' },
};
function runSim(name) {
  clearTimers();
  const s = SC[name];
  $$('#fl-chips .chip-b').forEach((b) => b.classList.toggle('on', b.dataset.sc === name));
  const endEl = $('#fl .fl-exit[data-x="end"]');
  $$('#fl .fl-step, #fl .fl-exit').forEach((el) => el.classList.remove('on'));
  endEl.classList.remove('ok', 'bad'); endEl.textContent = 'hasil akhir';
  $('#fl-result').innerHTML = 'Memproses…';
  for (let i = 1; i <= s.upto; i++) later(() => $(`#fl .fl-step[data-s="${i}"]`).classList.add('on'), reduced ? 0 : i * 600);
  later(() => {
    const ex = $(`#fl .fl-exit[data-x="${s.exit}"]`);
    if (s.cls) { ex.classList.add(s.cls); ex.textContent = s.label; }
    ex.classList.add('on');
    $('#fl-result').innerHTML = s.txt;
  }, reduced ? 0 : (s.upto + 1) * 600);
}
$('#fl-chips').addEventListener('click', (e) => { const b = e.target.closest('[data-sc]'); if (b) runSim(b.dataset.sc); });

/* ---------- Slide 7: ke mana data pergi ---------- */
const DF = window.TXT?.DF ?? {
  kred: { on: ['hp', 'portal'], d: { hp: 'tersimpan terenkripsi', portal: 'diisikan ke login', server: 'tidak dikirim', gh: 'tidak dikirim' },
    txt: '<b>Username dan password</b> disimpan terenkripsi di HP, lalu hanya diisikan ke halaman login yang host-nya sama persis dengan host terdaftar. <b>Tidak pernah ke server Coneckin.</b>' },
  cad: { on: ['hp'], d: { hp: 'berkas terenkripsi', portal: 'tidak dikirim', server: 'tidak dikirim', gh: 'tidak dikirim' },
    txt: '<b>Cadangan</b> dienkripsi dengan kata sandi (PBKDF2 dan AES-256-GCM) dan disimpan di lokasi pilihan pengguna. Saat impor, domain yang dipercaya ditampilkan dulu dan ukuran berkas dibatasi 1 MB.' },
  lap: { on: ['server'], d: { hp: 'dibuat di HP', portal: 'tidak dikirim', server: 'hanya bila diizinkan', gh: 'tidak dikirim' },
    txt: '<b>Laporan masalah</b> bawaannya mati. Bila diaktifkan, isinya hanya kode galat, host portal, versi aplikasi, versi Android, dan merek perangkat. Tanpa username atau password.' },
  upd: { on: ['server', 'gh'], d: { hp: 'dipasang di HP', portal: 'tidak dikirim', server: 'info versi', gh: 'unduh lewat HTTPS' },
    txt: '<b>Pembaruan</b> memeriksa versi ke server, lalu mengunduh APK dari GitHub Releases lewat HTTPS (maks. 5 pengalihan, 25 MB). Dipasang hanya bila paket, tanda tangan, dan versinya cocok.' },
};
function showFlow(k) {
  const c = DF[k];
  $$('#df-chips .chip-b').forEach((b) => b.classList.toggle('on', b.dataset.df === k));
  $$('#df-dests .dest').forEach((el) => {
    const id = el.dataset.d, t = c.d[id];
    el.classList.toggle('on', c.on.includes(id));
    el.classList.toggle('off', t === 'tidak dikirim');
    $('small', el).textContent = t;
  });
  $('#df-note').innerHTML = c.txt;
}
$('#df-chips').addEventListener('click', (e) => { const b = e.target.closest('[data-df]'); if (b) showFlow(b.dataset.df); });

/* ---------- Slide 9: sorot masukan, proses, keluaran ---------- */
const HL = {
  m: '<b>Masukan</b>Empat isian dari layar: nama, username, password, dan alamat portal.',
  p: '<b>Proses</b>Memeriksa isian wajib, lalu merapikan alamat portal dengan normalizeHost.',
  k: '<b>Keluaran</b>Tiga kemungkinan: MissingFields, InvalidHost, atau Valid berisi data yang sudah dipangkas.',
  '': '<b>Klik salah satu</b>Cuplikan nyata dari Models.kt, dirapikan agar muat di layar.',
};
$('#hl-chips')?.addEventListener('click', (e) => {
  const b = e.target.closest('[data-hl]'); if (!b) return;
  const k = b.dataset.hl, code = $('#code');
  if (k) code.dataset.hl = k; else code.removeAttribute('data-hl');
  $$('#hl-chips .chip-b').forEach((x) => x.classList.toggle('on', x === b && !!k));
  $('#hl-note').innerHTML = HL[k];
});

/* ---------- Slide 10: kartu jenis tes ---------- */
const TN = window.TXT?.TN ?? {
  j: 'JUnit 4 untuk logika murni (CRUD, PIN, cadangan, pemilihan portal). Berjalan di JVM tanpa ponsel dan diukur dengan JaCoCo.',
  i: 'Tes di ponsel fisik Infinix X6873 (Android 16): enkripsi dengan Android Keystore dan penyimpanan akun. Dijalankan manual lewat connectedDebugAndroidTest.',
  s: 'Tes API server dengan test runner bawaan Node.js: 96,84% baris, ambang 80%. Berjalan otomatis di GitHub Actions saat folder server berubah.',
};
function showTest(k) {
  $$('#tcards .tcard').forEach((b) => b.classList.toggle('on', b.dataset.t === k));
  $('#tnote').textContent = TN[k];
}
$('#tcards').addEventListener('click', (e) => { const b = e.target.closest('[data-t]'); if (b) showTest(b.dataset.t); });

/* ---------- Slide 11: coverage ---------- */
function runCoverage() {
  const dn = $('#dn'), C = 628.3;
  dn.style.transition = 'none'; dn.style.strokeDashoffset = C; void dn.getBoundingClientRect();
  dn.style.transition = ''; dn.style.strokeDashoffset = C * (1 - parseFloat(dn.dataset.pct) / 100);
  $$('#bars .bar').forEach((b, i) => {
    const f = $('.fi', b); b.title = b.dataset.t;
    f.style.transition = 'none'; f.style.width = '0%'; void f.offsetWidth;
    f.style.transition = `width 1.2s cubic-bezier(.2,.8,.2,1) ${i * 70}ms`; f.style.width = b.dataset.v + '%';
  });
}

/* ---------- Slide 12: pipeline ---------- */
function runPipe() {
  clearTimers();
  const st = $$('#pipe .stage');
  st.forEach((s) => s.classList.remove('run', 'done'));
  let i = 0;
  const next = () => {
    if (i > 0) { st[i - 1].classList.remove('run'); st[i - 1].classList.add('done'); }
    if (i >= st.length) return;
    const s = st[i++], d = parseFloat(s.dataset.d) * (reduced ? 0.05 : 0.8);
    s.style.setProperty('--d', d + 's'); void s.offsetWidth; s.classList.add('run');
    later(next, d * 1000);
  };
  next();
}
$('#pipe-replay').addEventListener('click', runPipe);

/* ---------- Kait per slide (dijalankan tiap slide menjadi aktif) ---------- */
const hooks = {
  mulai: (n) => $$('[data-count]', n).forEach(countUp),
  masalah: resetDemo,
  alur: () => runSim('sukses'),
  keamanan: () => showFlow('kred'),
  pengujian: (n) => { showTest('j'); $$('[data-count]', n).forEach(countUp); },
  coverage: (n) => { $$('[data-count]', n).forEach(countUp); runCoverage(); },
  cicd: runPipe,
};

/* ---------- Naskah presenter ---------- */
const body = document.body;
if (sidang) body.classList.add('sidang');
let naskahOn = !sidang && store.get('coneckin.naskah') !== '0';
let fontPx = +store.get('coneckin.naskah.px') || 21;
$('#n-body').style.setProperty('--nfs', fontPx + 'px');
function applyNaskah(on) {
  naskahOn = on && !sidang;
  body.classList.toggle('naskah', naskahOn);
  $('#naskah-btn').classList.toggle('on', naskahOn);
}
function setNaskah(on) {
  applyNaskah(on);
  store.set('coneckin.naskah', naskahOn ? '1' : '0');
  window.dispatchEvent(new Event('resize'));
  // Kamera dipasang ulang ke slide aktif agar pas dengan tinggi layar yang baru (tanpa memutar ulang animasi).
  skipNext = true;
  later(() => { try { if (!deck?.goto(current)) skipNext = false; } catch { skipNext = false; } }, 120);
}
$('#naskah-btn').addEventListener('click', () => setNaskah(!naskahOn));
$('#n-close').addEventListener('click', () => setNaskah(false));
const setPx = (d) => { fontPx = Math.max(15, Math.min(36, fontPx + d)); $('#n-body').style.setProperty('--nfs', fontPx + 'px'); store.set('coneckin.naskah.px', fontPx); };
$('#n-plus').addEventListener('click', () => setPx(2));
$('#n-minus').addEventListener('click', () => setPx(-2));
addEventListener('keydown', (e) => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'n' || e.key === 'N') setNaskah(!naskahOn);
});

/* ---------- Penghitung waktu ---------- */
let t0 = 0, tick = 0;
const showTime = () => { const s = Math.floor((Date.now() - t0) / 1000); $('#hud-time').textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
function startTimer() { if (t0) return; t0 = Date.now(); tick = setInterval(showTime, 1000); }
$('#hud-time').addEventListener('click', () => { clearInterval(tick); t0 = 0; $('#hud-time').textContent = '0:00'; });

/* ---------- HUD memudar saat tidak dipakai ---------- */
let idleT = 0;
const wake = () => { body.classList.remove('idle'); clearTimeout(idleT); idleT = setTimeout(() => body.classList.add('idle'), 3500); };
['mousemove', 'keydown', 'touchstart'].forEach((ev) => addEventListener(ev, wake, { passive: true }));
wake();

/* ---------- HUD dan perpindahan slide ---------- */
let current = slides[0];
let skipNext = false;
function show(node) {
  if (!node) return;
  if (skipNext && node === current) { skipNext = false; return; }
  current = node;
  const i = slides.indexOf(node);
  const isPeta = node.id === 'peta';
  $('#hud-pos').textContent = isPeta ? 'peta' : (i >= 0 ? `${i + 1} / ${slides.length}` : 'cadangan');
  if (!isPeta) $('#prog').style.width = (i >= 0 ? ((i + 1) / slides.length) * 100 : 100) + '%';
  if (i > 0) startTimer();
  const notes = $('.croot-notes', node);
  $('#n-title').textContent = (isPeta ? 'Peta · ' : (i >= 0 ? `Slide ${i + 1}/${slides.length} · ` : 'Cadangan · ')) + (node.getAttribute('aria-label') || '');
  $('#n-time').textContent = notes?.dataset.detik ? `± ${notes.dataset.detik} dtk` : '';
  $('#n-body').innerHTML = notes ? notes.innerHTML : '';
  $('#n-body').scrollTop = 0;
  clearTimers();
  node.classList.remove('in'); void node.offsetWidth; node.classList.add('in');
  hooks[node.id]?.(node);
}
root.addEventListener('croot:enter', (e) => show(e.target.closest('.croot-node')));
root.addEventListener('croot:overview', () => {
  const ov = $('#peta');
  if (ov) show(ov);
  else $$('.slide').forEach((s) => s.classList.add('in'));
  $('#hud-pos').textContent = 'peta';
});
$('[data-act="prev"]').addEventListener('click', () => deck?.prev());
$('[data-act="next"]').addEventListener('click', () => deck?.next());
$('[data-act="overview"]').addEventListener('click', () => deck?.overview());

applyNaskah(naskahOn);
show(deck?.current || slides[0]);
// Jika engine gagal dimuat, semua slide ditampilkan apa adanya.
setTimeout(() => { if (!deck) $$('.slide').forEach((s) => s.classList.add('in')); }, 300);
