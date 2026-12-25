# Membuat 5 diagram untuk slide Rancangan (SVG 1152x440, latar terang agar terbaca di proyektor).
# Sumber isi: laporan Bab III dan kode (server/app.js, server/lib.js, AccountRepository.kt).
import sys, html
OUT = sys.argv[1]
W, H = 1152, 440
SANS = "Segoe UI, Arial, Helvetica, DejaVu Sans, sans-serif"
INK, MUT, BG = "#14203a", "#5b6b8a", "#f7f9ff"
BLUE_F, BLUE_S, AMB_F, AMB_S = "#e6eefc", "#3d6fb5", "#fdf0d8", "#b97a1c"
GRN_F, GRN_S, RED_F, RED_S = "#dff3e4", "#2f8a4a", "#fbe3e3", "#b23b3b"

def esc(s): return html.escape(s, quote=False)

class S:
    def __init__(s): s.p = []
    def add(s, x): s.p.append(x)
    def text(s, x, y, t, size=16, w=400, fill=INK, anchor="middle", extra=""):
        s.add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(t)}</text>')
    def lines(s, cx, cy, ts, size=16, w=400, fill=INK, lh=None, anchor="middle"):
        lh = lh or size * 1.2; y0 = cy - lh * (len(ts) - 1) / 2 + size * 0.35
        for i, t in enumerate(ts): s.text(cx, y0 + i * lh, t, size, w, fill, anchor)
    def rect(s, x, y, w, h, fill, stroke, r=8, sw=2, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def ell(s, cx, cy, rx, ry, fill, stroke):
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    def line(s, pts, stroke=MUT, sw=2, dash="", marker=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = f' marker-end="url(#{marker})"' if marker else ""
        s.add(f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{stroke}" stroke-width="{sw}"{d}{m}/>')
    def save(s, name):
        defs = ('<defs>'
          '<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#44546f"/></marker>'
          '<marker id="op" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="#44546f" stroke-width="1.6"/></marker>'
          '<linearGradient id="hd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8bbcf0"/><stop offset="1" stop-color="#4f8fd6"/></linearGradient>'
          '<linearGradient id="hd2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c36e"/><stop offset="1" stop-color="#d9962f"/></linearGradient>'
          '</defs>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{SANS}">'
               f'<rect width="{W}" height="{H}" fill="{BG}"/>{defs}{"".join(s.p)}</svg>')
        open(f"{OUT}/{name}", "w", encoding="utf-8").write(svg)

# ---------------------------------------------------------------- USE CASE
def usecase():
    s = S()
    # aktor
    def actor(x, y, w, h, l1, l2):
        s.rect(x, y, w, h, "#fff", INK, 10); s.lines(x + w / 2, y + h / 2, [l1, l2], 16, 700)
    actor(6, 120, 124, 64, "Pengguna", "(Mahasiswa)")
    actor(1040, 120, 106, 64, "Admin", "(Pengelola)")
    # kotak Android
    s.rect(160, 6, 580, 340, "#fbfcff", "#6b7a99", 14)
    s.text(176, 32, "Aplikasi Android Coneckin", 17, 700, BLUE_S, "start")
    cols = [172, 360, 548]; ow, oh = 176, 50
    uc = [
        (0, 0, "UC-01", "Tambah akun, portal"), (0, 1, "UC-02", "Lihat daftar akun"), (0, 2, "UC-03", "Ubah akun"), (0, 3, "UC-04", "Hapus akun"),
        (1, 0, "UC-05", "Login satu ketukan"), (1, 1, "UC-06", "Login manual WebView"), (1, 2, "UC-07", "Atur PIN dan kunci"), (1, 3, "UC-08", "Ekspor cadangan"),
        (2, 0, "UC-09", "Impor cadangan"), (2, 1, "UC-10", "Perbarui aplikasi"), (2, 2, "UC-11", "Laporan masalah")]
    pos = {}
    for c, r, code, name in uc:
        cx = cols[c] + ow / 2; cy = 78 + r * 70; pos[code] = (cx, cy)
    # relasi dulu (di bawah oval)
    def rel(a, b, label, dx=0):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        if x1 == x2:
            s.line([(x1 + 40, y1 + 22 + (3 if y2 > y1 else 0)), (x2 + 40, y2 - 22)], "#44546f", 2, "6 4", "op") if y2 > y1 else s.line([(x1 + 40, y1 - 22), (x2 + 40, y2 + 22)], "#44546f", 2, "6 4", "op")
        s.text(x1 + 48 + dx, (y1 + y2) / 2 + 5, label, 13, 600, "#44546f", "start")
    rel("UC-05", "UC-06", "«extend»"); rel("UC-03", "UC-02", "«include»")
    for c, r, code, name in uc:
        cx, cy = pos[code]; s.ell(cx, cy, ow / 2, oh / 2, BLUE_F, BLUE_S)
        s.text(cx, cy - 5, code, 13, 700, BLUE_S); s.text(cx, cy + 13, name, 15, 600)
    # kotak server
    s.rect(776, 6, 244, 340, "#fffcf6", "#6b7a99", 14)
    s.text(790, 32, "Layanan Server API", 17, 700, AMB_S, "start")
    srv = [("UC-12", "Baca portal, konfigurasi"), ("UC-13", "Kelola portal"), ("UC-14", "Ubah konfigurasi"), ("UC-15", "Lihat/hapus laporan")]
    for i, (code, name) in enumerate(srv):
        cy = 78 + i * 70; s.ell(898, cy, 106, 25, AMB_F, AMB_S)
        s.text(898, cy - 5, code, 13, 700, AMB_S); s.text(898, cy + 13, name, 15, 600)
    # asosiasi: aktor ke kotak
    s.line([(130, 152), (160, 152)], INK, 3)
    s.line([(1020, 152), (1040, 152)], INK, 3)
    s.line([(68, 184), (68, 384), (898, 384), (898, 346)], INK, 3)
    s.text(486, 376, "Pengguna juga memakai UC-12", 14, 600, MUT)
    # legenda
    s.text(160, 420, "Garis tebal dari aktor ke kotak: berlaku untuk semua use case di dalam kotak.", 15, 500, MUT, "start")
    s.save("dsn-usecase.svg")

# ---------------------------------------------------------------- MENU
def menu():
    s = S()
    pitch = 32.2; top = 10
    def row(i): return top + i * pitch + 15
    # urutan baris
    items = [("Beranda (HOME)", ["Tombol Login WiFi", "Daftar akun: pilih, ubah, hapus", "Panel status dan banner info", "Dialog pembaruan aplikasi"]),
             ("Tambah Akun (ADD)", []), ("Ubah Akun (EDIT)", []),
             ("Pengaturan (SETTINGS)", ["Keamanan: PIN dan kunci perangkat", "Notifikasi portal otomatis", "Laporan masalah (opt-in)", "Pembaruan aplikasi", "Cadangan: ekspor dan impor", "Pengaturan WiFi"]),
             ("Login Manual (MANUAL)", ["Halaman portal di WebView"])]
    r = 0; scr = []
    for name, leaves in items:
        n = max(len(leaves), 1); ys = [row(r + k) for k in range(n)]
        scr.append((name, sum(ys) / n, leaves, ys)); r += n
    cy_root = sum(y for _, y, _, _ in scr) / len(scr)
    # garis
    for name, y, leaves, ys in scr:
        s.line([(176, cy_root), (206, cy_root), (206, y), (236, y)], "#8a97b3", 2)
        if leaves:
            s.line([(470, y), (500, y)], "#8a97b3", 2)
            s.line([(500, ys[0]), (500, ys[-1])], "#8a97b3", 2)
            for ly in ys: s.line([(500, ly), (524, ly)], "#8a97b3", 2)
    s.rect(10, cy_root - 30, 166, 60, BLUE_S, INK, 14, 0); s.text(93, cy_root + 8, "Coneckin", 22, 800, "#fff")
    for name, y, leaves, ys in scr:
        s.rect(236, y - 16, 234, 32, BLUE_F, BLUE_S, 10); s.text(353, y + 6, name, 16, 700)
        for t, ly in zip(leaves, ys):
            s.rect(524, ly - 15, 360, 30, "#fff", "#8a97b3", 8, 1.6); s.text(538, ly + 6, t, 16, 500, INK, "start")
    s.save("dsn-menu.svg")

# ---------------------------------------------------------------- ERD (gaya MySQL Workbench)
def key(s, x, y, color="#d4a017", small=False):
    r = 4.2
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{color}" stroke-width="2.2"/>'
          f'<path d="M{x+r} {y} h10 M{x+10} {y} v5 M{x+6} {y} v4" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round"/>')
def diamond(s, x, y, filled):
    f = "#c0392b" if filled else "none"
    s.add(f'<path d="M{x} {y-6} L{x+6} {y} L{x} {y+6} L{x-6} {y} z" fill="{f}" stroke="#c0392b" stroke-width="1.6"/>' if filled else
          f'<path d="M{x} {y-6} L{x+6} {y} L{x} {y+6} L{x-6} {y} z" fill="none" stroke="#4f8fd6" stroke-width="1.8"/>')

def table(s, x, y, w, name, cols, hd="hd", rh=34, tag=None):
    """cols: (nama, tipe, mode, catatan). mode: pk, fk, nn (not null), n (nullable)."""
    h = 40 + rh * len(cols)
    s.add(f'<rect x="{x+4}" y="{y+5}" width="{w}" height="{h}" rx="6" fill="#000" opacity=".14"/>')
    s.rect(x, y, w, h, "#ffffff", "#4a6486", 6, 1.8)
    s.add(f'<path d="M{x} {y+40} V{y+6} Q{x} {y} {x+6} {y} H{x+w-6} Q{x+w} {y} {x+w} {y+6} V{y+40} z" fill="url(#{hd})" stroke="#4a6486" stroke-width="1.8"/>')
    s.text(x + w / 2, y + 27, name, 19, 800, "#fff")
    if tag: s.text(x + w - 10, y + 27, tag, 12, 700, "#fff", "end")
    pos = {}
    for i, (n, t, mode, note) in enumerate(cols):
        cy = y + 40 + rh * i + rh / 2; pos[n] = cy
        if i: s.add(f'<line x1="{x+1}" y1="{cy-rh/2}" x2="{x+w-1}" y2="{cy-rh/2}" stroke="#e1e7f0" stroke-width="1"/>')
        if mode == "pk": key(s, x + 18, cy)
        elif mode == "fk": key(s, x + 18, cy, "#7f93ad")
        else: diamond(s, x + 22, cy, mode == "nn")
        s.text(x + 46, cy + 6, n, 17, 800 if mode == "pk" else 600, INK, "start")
        s.text(x + w - 12, cy + 6, t, 15, 500, MUT, "end")
        if note: s.text(x + 46 + len(n) * 9.4 + 8, cy + 6, note, 12, 700, "#b23b3b", "start")
    return h, pos

def crow(s, x, y, d):  # kaki gagak menghadap tabel; d = arah menjauhi tabel (+1 kanan, -1 kiri)
    s.add(f'<path d="M{x+d*18} {y} L{x} {y-9} M{x+d*18} {y} L{x} {y} M{x+d*18} {y} L{x} {y+9}" stroke="#44546f" stroke-width="2" fill="none"/>')
def one(s, x, y, d):
    s.add(f'<path d="M{x+d*12} {y-9} V{y+9} M{x+d*20} {y-9} V{y+9}" stroke="#44546f" stroke-width="2"/>')

def note(s, x, y, w, h, lines):
    s.add(f'<path d="M{x} {y} H{x+w-16} L{x+w} {y+16} V{y+h} H{x} z" fill="#fff6bf" stroke="#c9b24a" stroke-width="1.6"/>'
          f'<path d="M{x+w-16} {y} V{y+16} H{x+w}" fill="#f1e08a" stroke="#c9b24a" stroke-width="1.4"/>')
    for i, t in enumerate(lines): s.text(x + 12, y + 28 + i * 22, t, 15, 500, "#4a4220", "start")

def erd_lokal():
    s = S()
    hA, pA = table(s, 20, 140, 280, "AppData", [("activeAccountId", "String?", "n", "")])
    hB, pB = table(s, 440, 60, 280, "Account", [("id", "String (UUID)", "pk", ""), ("name", "String", "nn", ""), ("username", "String", "nn", ""), ("password", "String", "nn", "")])
    hC, pC = table(s, 860, 130, 280, "Portal", [("host", "String", "pk", ""), ("accountId", "String", "fk", "")])
    ya = 140 + 40 + 17; yb = pB["id"]
    s.line([(300, ya), (370, ya), (370, yb), (440, yb)], "#44546f", 2, "8 5"); one(s, 300, ya, 1); crow(s, 440, yb, -1)
    s.text(304, ya + 26, "accounts", 15, 700, MUT, "start")
    yc = pC["accountId"]
    s.line([(720, yb), (790, yb), (790, yc), (860, yc)], "#44546f", 2, "8 5"); one(s, 720, yb, 1); crow(s, 860, yc, -1)
    s.text(796, yc + 26, "portals", 15, 700, MUT, "start")
    note(s, 24, 300, 560, 100, ["Bukan basis data relasional: seluruh akun disimpan sebagai satu",
                                "dokumen JSON terenkripsi (AES-256-GCM) di SharedPreferences.",
                                "Gambar ini menunjukkan struktur dan relasinya."])
    s.add(f'<g transform="translate(700,330)"><path d="M0 0" /></g>')
    # legenda
    ly = 332
    key(s, 640, ly); s.text(662, ly + 5, "kunci utama (PK)", 14, 500, MUT, "start")
    key(s, 640, ly + 28, "#7f93ad"); s.text(662, ly + 33, "kunci asing (FK)", 14, 500, MUT, "start")
    diamond(s, 646, ly + 56, True); s.text(662, ly + 61, "wajib diisi", 14, 500, MUT, "start")
    diamond(s, 806, ly, False); s.text(822, ly + 5, "boleh kosong", 14, 500, MUT, "start")
    one(s, 800, ly + 28, 1); s.text(822, ly + 33, "satu", 14, 500, MUT, "start")
    crow(s, 790, ly + 56, 1); s.text(822, ly + 61, "banyak", 14, 500, MUT, "start")
    s.save("dsn-erd-lokal.svg")

def erd_server():
    s = S()
    hP, pP = table(s, 20, 20, 340, "portals", [("_id", "ObjectId", "pk", ""), ("host", "String", "nn", "UNIQUE"), ("name", "String (maks. 60)", "nn", ""), ("verified", "Boolean", "nn", ""), ("createdAt", "Date", "nn", "")], "hd2")
    hC, pC = table(s, 410, 250, 330, "app_config", [("_id", '"main"', "pk", ""), ("message", "String (maks. 500)", "nn", ""), ("minSupportedCode", "Integer", "nn", "")], "hd2")
    hR, pR = table(s, 790, 20, 342, "reports", [("_id", "ObjectId", "pk", ""), ("host", "String", "nn", ""), ("code", "String", "nn", ""), ("androidSdk", "Integer", "nn", ""), ("appCode", "Integer", "nn", ""), ("appVersion", "String", "nn", ""), ("manufacturer", "String", "nn", ""), ("createdAt", "Date", "nn", "TTL 90 hari")], "hd2")
    y = pP["host"]
    s.line([(360, y), (790, y)], "#44546f", 2, "8 5"); one(s, 360, y, 1); crow(s, 790, y, -1)
    s.text(575, y - 12, "host (rujukan logis, bukan FK)", 15, 700, MUT)
    note(s, 20, 276, 350, 128, ["MongoDB: koleksi dan dokumen,", "bukan tabel SQL, jadi tidak ada", "foreign key. Laporan dihapus", "otomatis setelah 90 hari (TTL)."])
    ly = 270 + 140 + 20
    s.save("dsn-erd-server.svg")

# ---------------------------------------------------------------- ACTIVITY
def activity():
    s = S()
    X = lambda i: 70 + 198 * i
    R1, R2 = 54, 262; BAND = 158; BOT = 350
    def box(cx, cy, t, fill=BLUE_F, stroke=BLUE_S, w=152, h=58, bold=False):
        s.rect(cx - w / 2, cy - h / 2, w, h, fill, stroke, 12); s.lines(cx, cy, t, 16, 700 if bold else 500, INK, 19)
    def dia(cx, cy, t, w=160, h=96):
        s.add(f'<path d="M{cx} {cy-h/2} L{cx+w/2} {cy} L{cx} {cy+h/2} L{cx-w/2} {cy} z" fill="{AMB_F}" stroke="{AMB_S}" stroke-width="2"/>')
        s.lines(cx, cy, t, 15, 700, INK, 18)
    def lab(x, y, t): s.text(x, y, t, 15, 800, "#44546f")
    # simpul awal
    s.add(f'<circle cx="{X(0)}" cy="{R1}" r="14" fill="{INK}"/>')
    HB, HD = 76, 80  # setengah lebar kotak dan belah ketupat
    def arrow(x1, x2, y, label="", lx=None):
        s.line([(x1, y), (x2, y)], "#44546f", 2, "", "ar")
        if label: s.text((x1 + x2) / 2, y - 9, label, 14, 800, "#44546f")
    def vst(x, y1, y2, label, col):
        s.line([(x, y1), (x, y2)], col, 2, "", "ar"); s.text(x + 8, (y1 + y2) / 2 + 5, label, 14, 800, col, "start")
    # baris 1 (kiri ke kanan)
    box(X(1), R1, ["Tekan Login WiFi", "atau Quick Tile"]); dia(X(2), R1, ["WiFi", "tersedia?"])
    box(X(3), R1, ["Probe", "generate_204"]); dia(X(4), R1, ["Sudah online", "(kode 204)?"])
    box(X(5), R1, ["Ambil host,", "pilih akun"])
    arrow(X(0) + 14, X(1) - HB, R1); arrow(X(1) + HB, X(2) - HD, R1)
    arrow(X(2) + HD, X(3) - HB, R1, "ya"); arrow(X(3) + HB, X(4) - HD, R1); arrow(X(4) + HD, X(5) - HB, R1, "tidak")
    s.line([(X(5), R1 + 29), (X(5), R2 - 48)], "#44546f", 2, "", "ar")
    # baris 2 (kanan ke kiri)
    dia(X(5), R2, ["Portal", "terdaftar?"]); box(X(4), R2, ["Buka WebView,", "isi formulir"])
    dia(X(3), R2, ["Host sama dan", "form ada?"], 172); box(X(2), R2, ["Probe ulang 2 dtk,", "maks. 10 kali"])
    dia(X(1), R2, ["Kode 204", "tercapai?"])
    arrow(X(5) - HD, X(4) + HB, R2, "ya"); arrow(X(4) - HB, X(3) + 86, R2)
    arrow(X(3) - 86, X(2) + HB, R2, "ya"); arrow(X(2) - HB, X(1) + HD, R2)
    # hasil
    def out(cx, cy, t, kind):
        f, st = (GRN_F, GRN_S) if kind == "ok" else (RED_F, RED_S)
        box(cx, cy, t, f, st, 152, 52, True)
    out(X(2), BAND, ["NO_WIFI"], "er"); out(X(4), BAND, ["Sudah tersambung"], "ok")
    out(X(3), BAND, ["Galat, tawarkan", "laporan"], "er"); out(X(1), BAND, ["Tersambung"], "ok")
    out(X(1), BOT, ["LOGIN_TIMEOUT"], "er"); out(X(5), BOT, ["Portal belum", "terdaftar"], "er")
    vst(X(2), R1 + 48, BAND - 26, "tidak", RED_S); vst(X(4), R1 + 48, BAND - 26, "ya", GRN_S)
    vst(X(3), R2 - 48, BAND + 26, "tidak", RED_S); vst(X(1), R2 - 48, BAND + 26, "ya", GRN_S)
    vst(X(1), R2 + 48, BOT - 26, "tidak", RED_S); vst(X(5), R2 + 48, BOT - 26, "tidak", RED_S)
    # penutup
    s.rect(300, 396, 700, 34, "#eef1f6", "#8a97b3", 17, 1.8)
    s.text(650, 419, "Semua jalur berakhir: lepas jaringan dan hapus WebView", 16, 600, INK)
    s.add(f'<circle cx="1034" cy="413" r="13" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle cx="1034" cy="413" r="7" fill="{INK}"/>')
    s.save("dsn-activity.svg")

usecase(); menu(); erd_lokal(); erd_server(); activity()
