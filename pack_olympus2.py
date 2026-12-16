"""Konversi model Bedrock -> model item Java, VERSI 2: tulang berengsel tanpa irisan.

Masalah versi lama (pack_olympus.py): sudut istirahat tulang (leher miring 24 derajat, kaki menekuk, tanduk bercabang) dilebur ke dalam
bentuk kotak. Java tak bisa memutar kotak bebas, jadi kotak miring DIIRIS menjadi balok bertangga -> leher/kaki/tanduk berlapis dan bergerigi,
ditambah 'tutup sendi' bertekstur salah dan batas sudut gerak (lim) yang membuat gerak kaku. Di semua 28 model, TIDAK ADA kubus yang miring
sendiri; semua kemiringan berasal dari sudut istirahat tulang.

Versi 2: kubus setiap tulang disimpan MENTAH (sejajar sumbu, tanpa irisan). Sudut istirahat tulang diserahkan ke Rangka.java sebagai quaternion
('bind'), yang memutarnya lewat matriks transformasi display bersama animasi. Ujung kubus yang bersentuhan dengan sendi diperpanjang sedikit ke
dalam induknya supaya tidak muncul celah bila sendi menekuk.

Pemakaian: python pack_olympus2.py rusa_kerynea [nama ...]   (menulis ke <REPO>/pack dan memperbarui pack/olympus_skala.json)
"""
import json, math, os, re, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_mc import _rot
import pack_olympus as lama                         # pakai ulang: rect_sisi, uvj, tipe_tulang, PROFIL_ANIM, kubus_dunia, irisan

REPO = lama.REPO
SUMBER = lama.SUMBER
NS = lama.NS
SENDI = {"paha", "betis", "telapak", "lengan", "kepala", "leher", "ekor", "sayap", "rahang", "dada"}
MAKS_DISPLAY = int(os.environ.get("MAKS_DISPLAY", "56"))   # makhluk raksasa (charybdis dst.) dirilis dengan MAKS_DISPLAY=120


def mat_ke_quat(R):
    """matriks rotasi 3x3 -> quaternion (x, y, z, w)."""
    t = np.trace(R)
    if t > 0:
        s = math.sqrt(t + 1.0) * 2
        w, x, y, z = 0.25 * s, (R[2, 1] - R[1, 2]) / s, (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s
    elif R[0, 0] > R[1, 1] and R[0, 0] > R[2, 2]:
        s = math.sqrt(1.0 + R[0, 0] - R[1, 1] - R[2, 2]) * 2
        w, x, y, z = (R[2, 1] - R[1, 2]) / s, 0.25 * s, (R[0, 1] + R[1, 0]) / s, (R[0, 2] + R[2, 0]) / s
    elif R[1, 1] > R[2, 2]:
        s = math.sqrt(1.0 + R[1, 1] - R[0, 0] - R[2, 2]) * 2
        w, x, y, z = (R[0, 2] - R[2, 0]) / s, (R[0, 1] + R[1, 0]) / s, 0.25 * s, (R[1, 2] + R[2, 1]) / s
    else:
        s = math.sqrt(1.0 + R[2, 2] - R[0, 0] - R[1, 1]) * 2
        w, x, y, z = (R[1, 0] - R[0, 1]) / s, (R[0, 2] + R[2, 0]) / s, (R[1, 2] + R[2, 1]) / s, 0.25 * s
    q = np.array([x, y, z, w], float)
    return q / np.linalg.norm(q)


def quat_ke_mat(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


D = np.diag([-1.0, 1.0, 1.0])                         # cermin sumbu x (Bedrock -> Java)


def kubus_mentah(geo):
    """[(pusat, ukuran, uv, nama_tulang, indeks)] dalam koordinat Bedrock MENTAH (tanpa rotasi tulang)."""
    out = []
    for b in geo["bones"]:
        for k, c in enumerate(b.get("cubes", [])):
            if "rotation" in c and any(abs(a) > 0.01 for a in c["rotation"]):
                raise ValueError(f"kubus berputar sendiri di {b['name']} (butuh jalur lama)")
            o = np.array(c["origin"], float); s = np.array(c["size"], float)
            out.append((o + s / 2, s, tuple(c.get("uv", [0, 0])), b["name"], k))
    return out


def bangun2(nama):
    dr = os.path.join(SUMBER, nama)
    geo = json.load(open(os.path.join(dr, f"{nama}.geo.json")))["minecraft:geometry"][0]
    TEX = geo["description"]["texture_width"]
    by = {b["name"]: b for b in geo["bones"]}
    # --- skala & penempatan dari pose istirahat (sama dengan versi lama supaya ukuran & posisi di game tidak berubah)
    kb = lama.kubus_dunia(geo)
    balok = []
    for p, s, R, (u, v), bn in kb:
        for c, ext, i, n, a in lama.irisan(p, s, R):
            balok.append((c, ext))
    pts = np.array([[c[0] - e[0] / 2, c[1] - e[1] / 2, c[2] - e[2] / 2] for c, e in balok] + [[c[0] + e[0] / 2, c[1] + e[1] / 2, c[2] + e[2] / 2] for c, e in balok])
    lo, hi = pts.min(0), pts.max(0)
    tinggi, lebar, dalam = hi[1] - lo[1], hi[0] - lo[0], hi[2] - lo[2]
    f = min(1.0, 44.0 / tinggi, 40.0 / lebar, 40.0 / dalam)
    cx, cz = (lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2
    # --- kubus mentah -> unsur Java
    km = kubus_mentah(geo)
    mp = np.array([c - s / 2 for c, s, *_ in km] + [c + s / 2 for c, s, *_ in km])
    # f harus juga memuat geometri MENTAH di rentang -16..32 (bisa lebih tinggi/lebar dari pose istirahat)
    def ke_java(v, f_):
        return np.array([8 - (v[0] - cx) * f_, -12 + (v[1] - lo[1]) * f_, 8 + (v[2] - cz) * f_])
    for _ in range(40):
        jv = np.array([ke_java(v, f) for v in mp])
        if jv.min() >= -15.5 and jv.max() <= 31.5:
            break
        f *= 0.97
    per = {}
    R1 = np.eye(3)
    for c, s, (u, v), bn, k in km:
        x0 = 8 - ((c[0] - cx) + s[0] / 2) * f; x1 = 8 - ((c[0] - cx) - s[0] / 2) * f
        y0 = -12 + (c[1] - lo[1] - s[1] / 2) * f; y1 = -12 + (c[1] - lo[1] + s[1] / 2) * f
        z0 = 8 + ((c[2] - cz) - s[2] / 2) * f; z1 = 8 + ((c[2] - cz) + s[2] / 2) * f
        if min(x1 - x0, y1 - y0, z1 - z0) < 0.01:
            continue
        w, h, dd = s
        faces = {}
        for fj, dvec in (("east", (-1, 0, 0)), ("west", (1, 0, 0)), ("north", (0, 0, -1)), ("south", (0, 0, 1)), ("up", (0, 1, 0)), ("down", (0, -1, 0))):
            j = int(np.argmax(np.abs(dvec))); t = 1 if dvec[j] > 0 else -1
            fl = {(0, 1): "e", (0, -1): "w", (1, 1): "u", (1, -1): "d", (2, -1): "n", (2, 1): "s"}[(j, t)]
            r = lama.rect_sisi(fl, u, v, w, h, dd, -1, 0, 1)
            if fj in ("up", "down"):
                r = [r[2], r[1], r[0], r[3]]
            faces[fj] = {"uv": lama.uvj(r, TEX), "texture": "#0"}
        el = {"from": [x0, y0, z0], "to": [x1, y1, z1], "faces": faces}
        per.setdefault(bn, []).append(el)
    # --- metadata tulang: pivot MENTAH (tanpa transformasi rantai) dan rotasi istirahat sebagai quaternion Java
    meta = {}
    for b in geo["bones"]:
        pv = ke_java(np.array(b.get("pivot", [0, 0, 0]), float), f)
        rot = b.get("rotation") or [0, 0, 0]
        Rb = _rot(*rot) if any(abs(a) > 0.01 for a in rot) else np.eye(3)
        q = mat_ke_quat(D @ Rb @ D)
        meta[b["name"]] = {"induk": b.get("parent"), "pivot": [round(float(x), 3) for x in pv],
                           "bind": [round(float(x), 5) for x in q] if any(abs(a) > 0.01 for a in rot) else None, "model": b["name"] in per}
    return per, meta, f, (lebar, tinggi, dalam), TEX, (cx, cz, lo), by


def gabung_tepat(per, meta):
    """Gabungkan tulang STATIS tanpa rotasi istirahat dan bukan anak bergerak ke leluhur tampilnya (translasi murni, tak butuh irisan)."""
    tipe = {b: lama.tipe_tulang(b) for b in meta}
    def rot0(b):
        return meta[b]["bind"] is None
    # tulang boleh digabung ke induk bila: tak bertipe animasi, tak berotasi, dan induknya (atau leluhurnya) tampil
    hasil = {b: list(e) for b, e in per.items()}
    induk_tampil = {}
    for b in list(hasil):
        if tipe[b] or not rot0(b):
            continue
        p = meta[b]["induk"]
        while p and not (p in hasil and (tipe.get(p) or not rot0(p) or True)):
            p = meta[p]["induk"]
        if p and p in hasil and (tipe.get(p) or not rot0(p) or True):
            # syarat tambahan: semua tulang antara b dan p juga tanpa rotasi & tak bertipe
            q = meta[b]["induk"]; aman = True
            while q and q != p:
                if tipe.get(q) or not rot0(q):
                    aman = False; break
                q = meta[q]["induk"]
            if aman and p != b:
                hasil[p].extend(hasil.pop(b))
                meta[b]["model"] = False
    return hasil


def perpanjang_sendi(hasil, meta):
    """Perpanjang kubus yang menyentuh pivot sendi sedikit ke dalam induknya agar tak ada celah saat menekuk."""
    tipe = {b: lama.tipe_tulang(b) for b in meta}
    n = 0
    for b, els in hasil.items():
        t = tipe.get(b)
        if t not in SENDI or not meta[b]["induk"]:
            continue
        p = np.array(meta[b]["pivot"], float)
        pusat = np.mean([(np.array(e["from"]) + np.array(e["to"])) / 2 for e in els], axis=0)
        u = p - pusat
        if np.linalg.norm(u) < 1e-6:
            continue
        for e in els:
            lo, hi = np.array(e["from"], float), np.array(e["to"], float)
            d = np.maximum(0, np.maximum(lo - p, p - hi))
            if np.linalg.norm(d) > 1.2:
                continue                                          # kubus ini tak menyentuh sendi
            uc = p - (lo + hi) / 2
            a = int(np.argmax(np.abs(uc)))
            lintang = [k for k in range(3) if k != a]
            w = float(min(hi[k] - lo[k] for k in lintang))
            ext = float(np.clip(0.28 * w, 0.45, 1.8))
            if uc[a] > 0:
                hi[a] = max(hi[a], p[a] + ext)
            else:
                lo[a] = min(lo[a], p[a] - ext)
            e["from"], e["to"] = [float(x) for x in lo], [float(x) for x in hi]
            n += 1
    return n


def bulat(els):
    for e in els:
        e["from"] = [round(min(32.0, max(-16.0, x)), 3) for x in e["from"]]
        e["to"] = [round(min(32.0, max(-16.0, x)), 3) for x in e["to"]]


def verifikasi(nama, meta, f, cx, cz, lo, geo):
    """Pose istirahat versi 2 (kubus mentah x rantai sendi + quaternion bind) harus SAMA dengan pose istirahat lama (kubus terbake).
    Mengembalikan (galat posisi maks dalam unit model Java, galat orientasi maks dalam derajat)."""
    kb = lama.kubus_dunia(geo)                     # [(pusat, ukuran, R, uv, nama_tulang)] urutan sama dengan kubus_mentah
    km = kubus_mentah(geo)
    W = {}

    def hit(b):
        if b in W:
            return W[b]
        o = meta[b]
        Mp = hit(o["induk"]) if o["induk"] else np.eye(4)
        P = np.array(o["pivot"], float)
        T1 = np.eye(4); T1[:3, 3] = P
        T2 = np.eye(4); T2[:3, 3] = -P
        R = np.eye(4)
        if o["bind"]:
            R[:3, :3] = quat_ke_mat(o["bind"])
        W[b] = Mp @ T1 @ R @ T2
        return W[b]

    gp = go = 0.0
    for (c, s, uv, bn, k), (p, s2, R, uv2, bn2) in zip(km, kb):
        assert bn == bn2 and abs(s - s2).max() < 1e-9
        pj = np.array([8 - (c[0] - cx) * f, -12 + (c[1] - lo[1]) * f, 8 + (c[2] - cz) * f])
        dunia = (hit(bn) @ np.append(pj, 1.0))[:3]
        target = np.array([8 - (p[0] - cx) * f, -12 + (p[1] - lo[1]) * f, 8 + (p[2] - cz) * f])
        gp = max(gp, float(np.linalg.norm(dunia - target)))
        Rj = hit(bn)[:3, :3]
        Rt = D @ R @ D
        cos = (np.trace(Rj.T @ Rt) - 1) / 2
        go = max(go, math.degrees(math.acos(max(-1.0, min(1.0, cos)))))
    return gp, go


def tulis2(nama, tujuan):
    per, meta, f, dim, TEX, (cx, cz, lo), by = bangun2(nama)
    geo = json.load(open(os.path.join(SUMBER, nama, f"{nama}.geo.json")))["minecraft:geometry"][0]
    gp, go = verifikasi(nama, meta, f, cx, cz, lo, geo)
    assert gp < 0.02 and go < 0.5, f'{nama}: pose istirahat BEDA dari versi lama (posisi {gp:.4f}, orientasi {go:.3f} derajat)'
    hasil = gabung_tepat(per, meta)
    if len(hasil) > MAKS_DISPLAY:
        raise ValueError(f"{len(hasil)} display > {MAKS_DISPLAY}; tetap jalur lama")
    n_sendi = perpanjang_sendi(hasil, meta)
    for els in hasil.values():
        bulat(els)
    jml = len(hasil)
    A = os.path.join(tujuan, "assets", NS)
    for sub in ("models/item", "items", "textures/item"):
        os.makedirs(os.path.join(A, sub), exist_ok=True)
    shutil.copy(os.path.join(SUMBER, nama, f"{nama}.png"), os.path.join(A, "textures/item", f"{nama}.png"))
    for sub, pola in (("models/item", f"{nama}__"), ("items", f"{nama}__")):
        d_ = os.path.join(A, sub)
        for fn in os.listdir(d_):
            if fn.startswith(pola):
                os.remove(os.path.join(d_, fn))
    kel = {}
    for b, o in meta.items():
        tp = lama.tipe_tulang(b)
        fase = (sum(ord(ch) * (i + 1) for i, ch in enumerate(b)) % 628) / 100.0
        kode = None
        if b in hasil:
            kode = re.sub(r"[^a-z0-9._-]", "_", f"{nama}__{b}".lower())
            json.dump({"textures": {"0": f"{NS}:item/{nama}", "particle": f"{NS}:item/{nama}"}, "elements": hasil[b]},
                      open(os.path.join(A, "models/item", f"{kode}.json"), "w"), separators=(",", ":"))
            json.dump({"model": {"type": "minecraft:model", "model": f"{NS}:item/{kode}"}}, open(os.path.join(A, "items", f"{kode}.json"), "w"))
        entri = {"induk": o["induk"], "pivot": o["pivot"], "tipe": tp, "fase": round(fase, 2), "model": b in hasil, "lim": 1.0}
        if o["bind"]:
            entri["bind"] = o["bind"]
        if kode:
            entri["kode"] = kode
        kel[b] = entri
    # tulang tanpa model & tanpa anak bermodel tak perlu: biarkan (Rangka melewati yang tak bermodel)
    info = {"anim": lama.PROFIL_ANIM.get(nama, {"mult": {}, "fiK": 1.7}), "tulang": kel,
            "elemen": sum(len(e) for e in hasil.values()), "skala_model": round(f, 4), "skala_entity": round(1 / f, 4),
            "ukuran_unit": [round(x, 1) for x in dim], "versi": 2}
    print(f"  {nama}: {jml} display ({n_sendi} sambungan diperpanjang), f={f:.4f}")
    return info


if __name__ == "__main__":
    nama = sys.argv[1:]
    if not nama:
        sys.exit("sebutkan nama makhluk")
    berkas = os.path.join(REPO, "skala.json")                      # data tulang semua makhluk (disalin ke plugin sebagai makhluk_skala.json)
    info = json.load(open(berkas)) if os.path.exists(berkas) else {}
    for n in nama:
        try:
            info[n] = tulis2(n, os.path.join(REPO, "pack"))
        except ValueError as e:
            print(f"  {n}: DILEWATI ({e})")
    json.dump(info, open(berkas, "w"), indent=1)
    print("ditulis:", berkas)
