"""Konversi model Bedrock (geo.json + png) -> model item Java (resource pack Olympus).
Java hanya mengizinkan rotasi 1 sumbu per elemen, jadi kubus yang berputar bebas dipotong menjadi irisan balok sejajar sumbu
yang mengikuti garis kubus (pendekatan). Model diskalakan agar muat di rentang -16..32 dan dikembalikan lewat skala display entity.
Pemakaian: python scripts/pack_olympus.py [nama ...]   (tulis ke <REPO>/pack, REPO default /tmp/olympus-resourcepack)"""
import json, math, os, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_mc import _rot

REPO = os.environ.get("REPO", "/tmp/olympus-resourcepack")
SUMBER = os.path.join(REPO, "sumber-bedrock")
NS = "olympus"
IRIS = 2.5          # tebal irisan minimum (unit 1/16 blok)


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
            out.append((p, s, R, tuple(c.get("uv", [0, 0]))))
    return out


def irisan(p, s, R):
    """Potong satu kubus berputar menjadi balok sejajar sumbu: [(pusat, ukuran(x,y,z), indeks_irisan, jumlah)]."""
    sumbu = [R[:, i] for i in range(3)]
    if all(max(abs(a)) > 0.9995 for a in sumbu):          # sudah sejajar sumbu (permutasi): satu balok
        ext = sum(np.abs(R[:, i]) * s[i] for i in range(3))
        return [(p, ext, 0, 1)]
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
        hasil.append((c, ext, i, n))
    return hasil


def bangun(nama):
    dr = os.path.join(SUMBER, nama)
    geo = json.load(open(os.path.join(dr, f"{nama}.geo.json")))["minecraft:geometry"][0]
    TEX = geo["description"]["texture_width"]
    kb = kubus_dunia(geo)
    balok = []
    for p, s, R, (u, v) in kb:
        sl = irisan(p, s, R)
        # sumbu panjang kubus dalam tekstur: pakai wajah 'n' (u+d, v+d, w, h)
        w, h, dd = s
        for c, ext, i, n in sl:
            balok.append((c, ext, (u, v, w, h, dd), i, n))
    pts = np.array([[c[0] - e[0] / 2, c[1] - e[1] / 2, c[2] - e[2] / 2] for c, e, *_ in balok] + [[c[0] + e[0] / 2, c[1] + e[1] / 2, c[2] + e[2] / 2] for c, e, *_ in balok])
    lo, hi = pts.min(0), pts.max(0)
    tinggi = hi[1] - lo[1]; lebar = hi[0] - lo[0]; dalam = hi[2] - lo[2]
    f = min(1.0, 44.0 / tinggi, 40.0 / lebar, 40.0 / dalam)
    cx, cz = (lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2
    elems = []
    for c, e, (u, v, w, h, dd), i, n in balok:
        x0 = 8 - ((c[0] - cx) + e[0] / 2) * f; x1 = 8 - ((c[0] - cx) - e[0] / 2) * f     # cermin sumbu x (Bedrock -> Java)
        y0 = -12 + (c[1] - lo[1] - e[1] / 2) * f; y1 = -12 + (c[1] - lo[1] + e[1] / 2) * f
        z0 = 8 + ((c[2] - cz) - e[2] / 2) * f; z1 = 8 + ((c[2] - cz) + e[2] / 2) * f
        if min(x1 - x0, y1 - y0, z1 - z0) < 0.01:
            continue
        iw, ih, idp = max(1, int(round(w))), max(1, int(round(h))), max(1, int(round(dd)))
        # wilayah sisi 'n' dipotong sesuai nomor irisan; tutup memakai wilayah 'u'
        sv = v + idp + int(i * ih / n); sh = max(1, int(round(ih / n)))
        sisi = [u + idp, sv, u + idp + iw, min(sv + sh, v + idp + ih)]
        atas = [u + idp, v, u + idp + iw, v + idp]
        T = 16.0 / TEX
        def uv(r):
            r = [max(0, min(TEX, q)) for q in r]
            if r[2] <= r[0]: r[2] = r[0] + 1
            if r[3] <= r[1]: r[3] = r[1] + 1
            return [round(r[0] * T, 4), round(r[1] * T, 4), round(r[2] * T, 4), round(r[3] * T, 4)]
        fs, fa = uv(sisi), uv(atas)
        elems.append({"from": [round(x0, 3), round(y0, 3), round(z0, 3)], "to": [round(x1, 3), round(y1, 3), round(z1, 3)],
                      "faces": {k: {"uv": fs if k in ("north", "south", "east", "west") else fa, "texture": "#0"} for k in ("north", "south", "east", "west", "up", "down")}})
    return elems, f, (lebar, tinggi, dalam), TEX


def tulis(nama, tujuan):
    elems, f, dim, TEX = bangun(nama)
    A = os.path.join(tujuan, "assets", NS)
    for sub in ("models/item", "items", "textures/entity"):
        os.makedirs(os.path.join(A, sub), exist_ok=True)
    json.dump({"textures": {"0": f"{NS}:entity/{nama}", "particle": f"{NS}:entity/{nama}"}, "elements": elems},
              open(os.path.join(A, "models/item", f"{nama}.json"), "w"), separators=(",", ":"))
    json.dump({"model": {"type": "minecraft:model", "model": f"{NS}:item/{nama}"}}, open(os.path.join(A, "items", f"{nama}.json"), "w"))
    shutil.copy(os.path.join(SUMBER, nama, f"{nama}.png"), os.path.join(A, "textures/entity", f"{nama}.png"))
    return {"elemen": len(elems), "skala_model": round(f, 4), "skala_entity": round(1 / f, 4), "ukuran_unit": [round(x, 1) for x in dim]}


if __name__ == "__main__":
    nama = sys.argv[1:] or sorted(d for d in os.listdir(SUMBER))
    info = {}
    for n in nama:
        info[n] = tulis(n, os.path.join(REPO, "pack"))
        print(n, info[n])
    json.dump(info, open(os.path.join(REPO, "pack", "olympus_skala.json"), "w"), indent=1)
