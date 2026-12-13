"""Konversi model Bedrock (geo.json + png) -> model item Java (resource pack Olympus).
Java hanya mengizinkan rotasi 1 sumbu per elemen, jadi kubus yang berputar bebas dipotong menjadi irisan balok sejajar sumbu
yang mengikuti garis kubus (pendekatan). Model diskalakan agar muat di rentang -16..32 dan dikembalikan lewat skala display entity.
Pemakaian: python scripts/pack_olympus.py [nama ...]   (tulis ke <REPO>/pack, REPO default /tmp/olympus-resourcepack)"""
import json, math, os, re, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_mc import _rot

REPO = os.environ.get("REPO", "/tmp/olympus-resourcepack")
SUMBER = os.path.join(REPO, "sumber-bedrock")
NS = "olympus"
IRIS = 2.0          # tebal irisan minimum (unit 1/16 blok)


def rantai(by, nama):
    r = []
    while nama:
        b = by[nama]
        r.append((np.array(b.get("rotation", [0, 0, 0]), float), np.array(b.get("pivot", [0, 0, 0]), float)))
        nama = b.get("parent")
    return r


def kubus_dunia(geo):
    """Hasilkan [(pusat, ukuran(w,h,d), R(3x3 kolom=sumbu lokal di dunia), uv(u,v)) ...] dalam koordinat Bedrock."""
    bones = geo["bones"]
    by = {b["name"]: b for b in bones}
    out = []
    for b in bones:
        ch = rantai(by, b["name"])
        for c in b.get("cubes", []):
            o = np.array(c["origin"], float); s = np.array(c["size"], float)
            R = np.eye(3); p = o + s / 2
            if "rotation" in c:
                Rc = _rot(*c["rotation"]); pv = np.array(c.get("pivot", [0, 0, 0]), float)
                p = pv + Rc @ (p - pv); R = Rc @ R
            for rot, pv in ch:
                if np.any(rot):
                    Rb = _rot(*rot); p = pv + Rb @ (p - pv); R = Rb @ R
            out.append((p, s, R, tuple(c.get("uv", [0, 0])), b["name"]))
    return out


def irisan(p, s, R):
    """Potong satu kubus berputar menjadi balok sejajar sumbu: [(pusat, ukuran(x,y,z), indeks_irisan, jumlah)]."""
    sumbu = [R[:, i] for i in range(3)]
    if all(max(abs(a)) > 0.9995 for a in sumbu):          # sudah sejajar sumbu (permutasi): satu balok
        ext = sum(np.abs(R[:, i]) * s[i] for i in range(3))
        return [(p, ext, 0, 1, -1)]
    a = int(np.argmax(s)); L = s[a]
    d = sumbu[a]; k = int(np.argmax(np.abs(d)))
    lain = [i for i in range(3) if i != a]
    n = max(1, int(math.ceil(L * abs(d[k]) / IRIS)))
    n = min(n, 14)
    hasil = []
    for i in range(n):
        t = ((i + 0.5) / n - 0.5) * L
        c = p + d * t
        ext = sum(np.abs(R[:, j]) * s[j] for j in lain)          # penampang di dunia (AABB)
        ext = ext.copy(); ext[k] = L * abs(d[k]) / n * 1.12 + 0.05   # tebal irisan menurut sumbu dominan
        # penampang miring: tebal irisan lateral ditambah sedikit agar bersambung
        hasil.append((c, ext, i, n, a))
    return hasil


def uvj(r, TEX):
    T = 16.0 / TEX
    a0, b0, a1, b1 = r
    lo_u, hi_u = min(a0, a1), max(a0, a1)
    lo_v, hi_v = min(b0, b1), max(b0, b1)
    if hi_u - lo_u < 1: hi_u = lo_u + 1
    if hi_v - lo_v < 1: hi_v = lo_v + 1
    res = [a0, b0, a1, b1]
    if a0 <= a1: res[0], res[2] = lo_u, hi_u
    else: res[0], res[2] = hi_u, lo_u
    res[1], res[3] = lo_v, hi_v
    return [round(max(0, min(TEX, q)) * T, 4) for q in res]


def rect_sisi(fl, u, v, w, h, d, a, i, n):
    """Persegi tekstur [u1,v1,u2,v2] (piksel) sisi lokal fl ('n','s','e','w','u','d') kubus Bedrock; irisan ke-i dari n sepanjang sumbu lokal a."""
    iw, ih, idp = max(1, int(round(w))), max(1, int(round(h))), max(1, int(round(d)))
    if fl == "n": x0, y0, fw, fh, hz, vt = u + idp, v + idp, iw, ih, 0, 1
    elif fl == "s": x0, y0, fw, fh, hz, vt = u + 2 * idp + iw, v + idp, iw, ih, 0, 1
    elif fl == "w": x0, y0, fw, fh, hz, vt = u, v + idp, idp, ih, 2, 1
    elif fl == "e": x0, y0, fw, fh, hz, vt = u + idp + iw, v + idp, idp, ih, 2, 1
    elif fl == "u": x0, y0, fw, fh, hz, vt = u + idp, v, iw, idp, 0, 2
    else: x0, y0, fw, fh, hz, vt = u + idp + iw, v, iw, idp, 0, 2
    r = [x0, y0, x0 + fw, y0 + fh]
    if n > 1 and a in (hz, vt):
        k0, k1 = i / n, (i + 1) / n                           # bagian sepanjang sumbu +a
        if a == hz:
            # arah u tiap sisi terhadap +sumbu: n:+x, s:-x, w:-z, e:+z, u:+x, d:+x
            plus = fl in ("n", "e", "u", "d")
            lo, hi = (k0, k1) if plus else (1 - k1, 1 - k0)
            r[0], r[2] = x0 + lo * fw, x0 + hi * fw
        else:
            # arah v turun: sisi samping v naik ke -y; atas (u): -z; bawah (d): +z
            plus = fl in ("d",) if a == 2 else False
            if a == 1: lo, hi = 1 - k1, 1 - k0
            else: lo, hi = ((k0, k1) if plus else (1 - k1, 1 - k0))
            r[1], r[3] = y0 + lo * fh, y0 + hi * fh
    return [int(round(q)) for q in r]

# Profil animasi per makhluk: mult = pengali amplitudo per tipe tulang; fiK = radian langkah per blok (makin besar makhluk makin kecil); lajuRef = laju (blok/tick) saat amplitudo penuh
PROFIL_ANIM = {
    "banteng_kreta": {"mult": {"paha": 1.2, "betis": 1.1, "ekor": 1.2}, "fiK": 1.8},
    "burung_stymphalia": {"mult": {"paha": 1.4, "betis": 1.2, "sayap": 1.1}, "fiK": 2.4},
    "cerberus": {"mult": {"kepala": 1.2, "ekor": 1.3, "rahang": 1.1}, "fiK": 1.8},
    "charybdis": {"mult": {"ujung": 1.5}, "fiK": 1.0},
    "cyclops": {"mult": {"paha": 0.75, "betis": 0.7, "lengan": 0.8, "dada": 0.7}, "fiK": 1.0, "lajuRef": 0.07},
    "feniks": {"mult": {"sayap": 1.25, "ekor": 1.5, "paha": 0.7}, "fiK": 2.2},
    "griffin": {"mult": {"sayap": 1.1, "ekor": 1.3}, "fiK": 1.8},
    "harpi": {"mult": {"sayap": 1.25, "ujung": 1.5, "paha": 0.8}, "fiK": 2.0},
    "hippocampus": {"mult": {"ekor": 1.6, "sayap": 1.3, "paha": 0.6}, "fiK": 1.5},
    "hydra": {"mult": {"leher": 1.5, "kepala": 1.4, "paha": 0.7, "betis": 0.7}, "fiK": 1.2, "lajuRef": 0.07},
    "kentaur": {"mult": {"lengan": 0.5, "paha": 1.0}, "fiK": 1.7},
    "kimera": {"mult": {"ekor": 1.9, "rahang": 1.0, "sayap": 1.2}, "fiK": 1.8},
    "kraken": {"mult": {"ujung": 1.2}, "fiK": 1.2},
    "ladon": {"mult": {"leher": 1.4, "kepala": 1.3, "rahang": 1.1}, "fiK": 1.0},
    "lamia": {"mult": {"ekor": 1.6, "lengan": 0.6, "dada": 1.6}, "fiK": 1.4},
    "medusa": {"mult": {"ekor": 1.5, "ujung": 1.3, "lengan": 0.6, "dada": 1.4}, "fiK": 1.4},
    "minotaur": {"mult": {"paha": 0.8, "betis": 0.8, "lengan": 0.7}, "fiK": 1.3, "lajuRef": 0.08},
    "pegasus": {"mult": {}, "fiK": 1.9},
    "python": {"mult": {"leher": 1.5, "kepala": 1.3, "rahang": 1.1}, "fiK": 1.0},
    "rusa_kerynea": {"mult": {"paha": 1.15, "kepala": 1.2}, "fiK": 2.0},
    "satir": {"mult": {"paha": 0.9, "lengan": 0.8}, "fiK": 1.6},
    "scylla": {"mult": {"ujung": 1.1, "ekor": 1.2, "rahang": 1.2}, "fiK": 1.3},
    "singa_nemea": {"mult": {"ekor": 1.3, "kepala": 1.1}, "fiK": 1.8},
    "sphinx": {"mult": {"ekor": 1.2, "sayap": 0.5}, "fiK": 1.5},
    "talos": {"mult": {"paha": 0.7, "betis": 0.6, "lengan": 0.6, "dada": 0.6}, "fiK": 0.9, "lajuRef": 0.07},
}


RE_TIPE = [
    ("rahang", re.compile(r"rahang|^rah\d|_rahang$")),
    ("paha", re.compile(r"_paha$")), ("betis", re.compile(r"_betis$")), ("telapak", re.compile(r"_kaki$")),
    ("sayap", re.compile(r"sayap|^kipas\d|^sirip")),
    ("lengan", re.compile(r"^(lk|lt)_|^lengan_[kt]\d?$|^lengan_[kt]2$")),
    ("ekor", re.compile(r"^ekor|^badan\d")),
    ("kepala", re.compile(r"^kepala|^k\d+$|^h\d+_k$")),
    ("leher", re.compile(r"^leher|^l\d+[abc]$|^n\d+_\d+$")),
    ("putar", re.compile(r"^(sek|msek|gb|gigi|tb)\d")),
    ("ujung", re.compile(r"^(t\d+_\d+|te\d+_\d+|tp\d+_\d+|tr\d+|anj\d+_\d+|kr\d+|ak\d+|u\d+[abc]|rambut\d+[abc]?|fos\d+|fis\d+)$")),
    ("dada", re.compile(r"^dada$")),
    ("putar_a", re.compile(r"^putar_a$")), ("putar_b", re.compile(r"^putar_b$")),
]
PRIORITAS_BUANG = ["ujung", "putar", "sayap", "lengan"]


def tipe_tulang(n):
    for t, rx in RE_TIPE:
        if rx.search(n):
            return t
    return None


def gabung_tulang(per_tulang, meta, maks=40):
    """Tulang yang tak dianimasikan digabung ke leluhur teranimasi terdekat (atau root), supaya jumlah display sedikit."""
    tipe = {b: tipe_tulang(b) for b in meta}
    aktif = [b for b in meta if tipe[b]]
    for t in PRIORITAS_BUANG:
        while len(aktif) > maks:
            kand = sorted(b for b in aktif if tipe[b] == t)
            if not kand:
                break
            if len(kand) <= 2 or t == "putar":
                buang = kand
            else:
                buang = kand[1::2]                        # tipiskan: buang tiap bone kedua dari jenis ini
            for b in buang:
                tipe[b] = None
                aktif.remove(b)
    def leluhur(b):
        p = meta[b]["induk"]
        while p and not tipe.get(p):
            p = meta[p]["induk"]
        return p or "root"
    hasil = {}
    for b, els in per_tulang.items():
        tujuan = b if tipe.get(b) else leluhur(b)
        hasil.setdefault(tujuan, []).extend(els)
    keluar = {}
    for b in set(list(hasil.keys()) + aktif + ["root"]):
        if b not in hasil and not tipe.get(b):
            continue
        ind = leluhur(b) if b != "root" else None
        if ind == b:
            ind = None
        pv = meta[b]["pivot"] if b in meta else [8.0, 0.0, 8.0]
        faseb = (sum(ord(ch) * (i + 1) for i, ch in enumerate(b)) % 628) / 100.0
        keluar[b] = {"induk": ind, "pivot": pv, "tipe": tipe.get(b), "fase": round(faseb, 2), "model": b in hasil}
    return hasil, keluar



# ---- Pemeriksa sambungan: letakkan sendi di titik sambung & batasi sudut agar bagian tidak terpisah saat bergerak
BASE_AMP = {"paha": (20, 0, 0), "betis": (12, 0, 0), "telapak": (26, 0, 0), "lengan": (20, 0, 0), "dada": (3, 3, 0), "kepala": (18, 7, 0),
            "leher": (3, 6, 0), "rahang": (24, 0, 0), "ekor": (3, 21, 0), "sayap": (0, 0, 30), "ujung": (0, 13, 8)}
ATK_AMP = {"lengan": (105, 0, 0), "dada": (11, 0, 0), "kepala": (24, 0, 0), "leher": (14, 0, 0), "rahang": (38, 0, 0), "sayap": (0, 0, 30), "ujung": (0, 0, 30)}
DCAP = 2.4           # tebal tutup sendi (unit model Java) pada antarmuka anak-induk
TOL = 0.9            # toleransi celah (unit model Java, 1/16 blok sebelum skala)
TOL_TIPE = {"paha": 1.5, "lengan": 1.5, "sayap": 1.5, "kepala": 1.4, "betis": 1.2, "telapak": 1.2, "rahang": 1.2, "leher": 1.0, "ekor": 1.0, "ujung": 1.0, "dada": 1.0}


def _rotm(rx, ry, rz):
    a, b, c = map(math.radians, (rx, ry, rz))
    Rx = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    Ry = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    Rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


def _kotak(els):
    return np.array([[e["from"], e["to"]] for e in els], float)


def _verts(B):
    lo, hi = B[:, 0, :], B[:, 1, :]
    out = []
    for sx in (0, 1):
        for sy in (0, 1):
            for sz in (0, 1):
                out.append(np.stack([[lo, hi][sx][:, 0], [lo, hi][sy][:, 1], [lo, hi][sz][:, 2]], 1))
    return np.concatenate(out, 0)


def _jarak_titik_kotak(V, B):
    """jarak minimum dari tiap titik V (n,3) ke himpunan kotak B (m,2,3): kembalikan array (n,)"""
    lo, hi = B[:, 0, :][None, :, :], B[:, 1, :][None, :, :]
    d = np.maximum(0, np.maximum(lo - V[:, None, :], V[:, None, :] - hi))
    return np.sqrt((d ** 2).sum(2)).min(1)


def _celah(Bc, Bp, p, R):
    """celah minimum antara kotak anak (diputar R di pusat p) dan kotak induk (diam)."""
    Vc = _verts(Bc)
    Vc2 = p + (Vc - p) @ R.T
    d1 = _jarak_titik_kotak(Vc2, Bp).min()
    Vp = _verts(Bp)
    Vp2 = p + (Vp - p) @ R                                           # induk dalam kerangka anak
    d2 = _jarak_titik_kotak(Vp2, Bc).min()
    return min(d1, d2)


def periksa_sambungan(gab, kel, mult):
    """Perbarui kel[b]['pivot'] ke titik sambung & tambahkan kel[b]['lim'] (0..1). Mengembalikan daftar (bone, lim) < 1."""
    laporan = []
    for b, o in kel.items():
        ind = o.get("induk")
        if not ind or not o.get("tipe") or o["tipe"].startswith("putar") or b not in gab or ind not in gab:
            o["lim"] = 1.0
            continue
        Bc, Bp = _kotak(gab[b]), _kotak(gab[ind])
        # titik sambung: pusat titik anak yang paling dekat ke induk
        Vc = _verts(Bc)
        dv = _jarak_titik_kotak(Vc, Bp)
        dmin = dv.min()
        dekat = Vc[dv <= dmin + 1.2]
        J = dekat.mean(0)
        p0 = np.array(o["pivot"], float)
        if dmin < 2.5 and np.linalg.norm(J - p0) > 1.0:
            o["pivot"] = [round(float(x), 3) for x in J]
        p = np.array(o["pivot"], float)
        t = o["tipe"]
        m = mult.get(t, 1.0)
        base = np.array(BASE_AMP.get(t, (0, 0, 0)), float) * m
        atk = np.array(ATK_AMP.get(t, (0, 0, 0)), float)
        A = base + atk
        if t == "telapak":
            A = np.array([abs(26 * m), 0, 0])
        TOLB = TOL_TIPE.get(t, 1.0) + DCAP * 0.8                       # sendi bertutup menutupi celah sedalam DCAP
        antar = Vc[dv <= dmin + 1.2]                                   # titik antarmuka anak-induk (sudut bidang sambung)
        lim = 0.0
        for f in (1.0, 0.8, 0.65, 0.5, 0.4, 0.3, 0.2, 0.12):
            ok = True
            for sx in (-1, 0, 1):
                for sy in (-1, 0, 1):
                    for sz in (-1, 0, 1):
                        if sx == sy == sz == 0:
                            continue
                        R = _rotm(sx * A[0] * f, sy * A[1] * f, sz * A[2] * f)
                        V2 = p + (antar - p) @ R.T
                        if _jarak_titik_kotak(V2, Bp).max() > dmin + TOLB:
                            ok = False
                            break
                    if not ok: break
                if not ok: break
            if ok:
                lim = f
                break
        o["lim"] = lim if lim > 0 else 0.1
        # tutup sendi: kotak tipis di bidang sambung menjorok DCAP ke kedua sisi (bagian dari anak), supaya tak ada celah saat berputar
        if dmin < 2.5 and len(antar) >= 3:
            lo_, hi_ = antar.min(0), antar.max(0)
            ext = hi_ - lo_
            ax = int(np.argmin(ext))
            lo2, hi2 = lo_.copy(), hi_.copy()
            lo2[ax] -= DCAP; hi2[ax] += DCAP
            for k in range(3):
                if k != ax and ext[k] < 0.8:
                    lo2[k] -= 0.4; hi2[k] += 0.4
            ref = gab[b][0]
            fc = {"uv": ref["faces"]["north"]["uv"], "texture": "#0"}
            gab[b].append({"from": [round(float(min(32.0, max(-16.0, x))), 3) for x in lo2], "to": [round(float(min(32.0, max(-16.0, x))), 3) for x in hi2], "faces": {d: dict(fc) for d in ("north", "south", "east", "west", "up", "down")}})
        if o["lim"] < 1.0:
            laporan.append((b, o["lim"]))
    return laporan


def bangun(nama):
    dr = os.path.join(SUMBER, nama)
    geo = json.load(open(os.path.join(dr, f"{nama}.geo.json")))["minecraft:geometry"][0]
    TEX = geo["description"]["texture_width"]
    kb = kubus_dunia(geo)
    balok = []
    for p, s, R, (u, v), bn in kb:
        sl = irisan(p, s, R)
        # sumbu panjang kubus dalam tekstur: pakai wajah 'n' (u+d, v+d, w, h)
        w, h, dd = s
        for c, ext, i, n, a in sl:
            balok.append((c, ext, (u, v, w, h, dd), i, n, R, a, bn))
    pts = np.array([[c[0] - e[0] / 2, c[1] - e[1] / 2, c[2] - e[2] / 2] for c, e, *_r in balok] + [[c[0] + e[0] / 2, c[1] + e[1] / 2, c[2] + e[2] / 2] for c, e, *_r in balok])
    lo, hi = pts.min(0), pts.max(0)
    tinggi = hi[1] - lo[1]; lebar = hi[0] - lo[0]; dalam = hi[2] - lo[2]
    f = min(1.0, 44.0 / tinggi, 40.0 / lebar, 40.0 / dalam)
    cx, cz = (lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2
    elems = []
    per_tulang = {}
    for c, e, (u, v, w, h, dd), i, n, R, a, bn in balok:
        x0 = 8 - ((c[0] - cx) + e[0] / 2) * f; x1 = 8 - ((c[0] - cx) - e[0] / 2) * f     # cermin sumbu x (Bedrock -> Java)
        y0 = -12 + (c[1] - lo[1] - e[1] / 2) * f; y1 = -12 + (c[1] - lo[1] + e[1] / 2) * f
        z0 = 8 + ((c[2] - cz) - e[2] / 2) * f; z1 = 8 + ((c[2] - cz) + e[2] / 2) * f
        if min(x1 - x0, y1 - y0, z1 - z0) < 0.01:
            continue
        faces = {}
        for fj, dvec in (("east", (-1, 0, 0)), ("west", (1, 0, 0)), ("north", (0, 0, -1)), ("south", (0, 0, 1)), ("up", (0, 1, 0)), ("down", (0, -1, 0))):
            loc = R.T @ np.array(dvec, float)                 # arah sisi dunia di kerangka lokal kubus
            j = int(np.argmax(np.abs(loc))); t = 1 if loc[j] > 0 else -1
            fl = {(0, 1): "e", (0, -1): "w", (1, 1): "u", (1, -1): "d", (2, -1): "n", (2, 1): "s"}[(j, t)]
            r = rect_sisi(fl, u, v, w, h, dd, a, i, n)
            if fj in ("up", "down"):
                r = [r[2], r[1], r[0], r[3]]                  # cermin sumbu x
            faces[fj] = {"uv": uvj(r, TEX), "texture": "#0"}
        el = {"from": [round(min(32.0, max(-16.0, x0)), 3), round(min(32.0, max(-16.0, y0)), 3), round(min(32.0, max(-16.0, z0)), 3)], "to": [round(min(32.0, max(-16.0, x1)), 3), round(min(32.0, max(-16.0, y1)), 3), round(min(32.0, max(-16.0, z1)), 3)], "faces": faces}
        elems.append(el)
        per_tulang.setdefault(bn, []).append(el)
    # metadata tulang: induk + pivot (unit model Java) pada pose istirahat
    by = {b["name"]: b for b in geo["bones"]}
    meta = {}
    for b in geo["bones"]:
        pv = np.array(b.get("pivot", [0, 0, 0]), float)
        par = b.get("parent")
        for rot, pp in rantai(by, par) if par else []:
            if np.any(rot):
                pv = pp + _rot(*rot) @ (pv - pp)
        pj = [round(8 - (pv[0] - cx) * f, 3), round(-12 + (pv[1] - lo[1]) * f, 3), round(8 + (pv[2] - cz) * f, 3)]
        meta[b["name"]] = {"induk": par, "pivot": pj, "model": b["name"] in per_tulang}
    return elems, f, (lebar, tinggi, dalam), TEX, per_tulang, meta


def tulis(nama, tujuan):
    elems, f, dim, TEX, per_tulang, meta = bangun(nama)
    A = os.path.join(tujuan, "assets", NS)
    for sub in ("models/item", "items", "textures/item"):
        os.makedirs(os.path.join(A, sub), exist_ok=True)
    json.dump({"textures": {"0": f"{NS}:item/{nama}", "particle": f"{NS}:item/{nama}"}, "elements": elems},
              open(os.path.join(A, "models/item", f"{nama}.json"), "w"), separators=(",", ":"))
    json.dump({"model": {"type": "minecraft:model", "model": f"{NS}:item/{nama}"}}, open(os.path.join(A, "items", f"{nama}.json"), "w"))
    shutil.copy(os.path.join(SUMBER, nama, f"{nama}.png"), os.path.join(A, "textures/item", f"{nama}.png"))
    if nama == "charybdis":                                       # cincin ombak berputar: gabungkan sek*/msek* jadi 2 tulang berpusat
        ga, gb_ = [], []
        pusat = list(meta["sek0"]["pivot"]) if "sek0" in meta else [8.0, 8.0, 8.0]
        for bn in list(per_tulang):
            if re.match(r"^sek\d", bn): ga += per_tulang.pop(bn)
            elif re.match(r"^msek\d", bn): gb_ += per_tulang.pop(bn)
            else: continue
            meta.pop(bn, None)
        for nm_, els in (("putar_a", ga), ("putar_b", gb_)):
            per_tulang[nm_] = els
            meta[nm_] = {"induk": "root", "pivot": [float(pusat[0]), float(pusat[1]), float(pusat[2])], "model": True}
    gab, kel = gabung_tulang(per_tulang, meta)
    lap = periksa_sambungan(gab, kel, PROFIL_ANIM.get(nama, {}).get('mult', {}))
    if lap: print('  ', nama, 'dibatasi:', ', '.join(f'{b}={l}' for b, l in lap[:12]), '...' if len(lap) > 12 else '')
    for bn, els in gab.items():
        kode = re.sub(r"[^a-z0-9._-]", "_", f"{nama}__{bn}".lower())
        kel[bn]["kode"] = kode
        json.dump({"textures": {"0": f"{NS}:item/{nama}", "particle": f"{NS}:item/{nama}"}, "elements": els},
                  open(os.path.join(A, "models/item", f"{kode}.json"), "w"), separators=(",", ":"))
        json.dump({"model": {"type": "minecraft:model", "model": f"{NS}:item/{kode}"}}, open(os.path.join(A, "items", f"{kode}.json"), "w"))
    meta = kel
    return {"anim": PROFIL_ANIM.get(nama, {"mult": {}, "fiK": 1.7}), "tulang": meta, "elemen": len(elems), "skala_model": round(f, 4), "skala_entity": round(1 / f, 4), "ukuran_unit": [round(x, 1) for x in dim]}


if __name__ == "__main__":
    nama = sys.argv[1:] or sorted(d for d in os.listdir(SUMBER))
    info = {}
    for n in nama:
        info[n] = tulis(n, os.path.join(REPO, "pack"))
        print(n, info[n])
    json.dump(info, open(os.path.join(REPO, "pack", "olympus_skala.json"), "w"), indent=1)
