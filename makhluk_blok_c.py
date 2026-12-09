"""Makhluk mitologi kelompok C (ular/tentakel/air), gaya Minotaur: kubus besar + tulang berengsel.
Pemakaian: python scripts/makhluk_blok_c.py [nama ...]"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobkit import Mob, bangun_dan_render  # noqa: E402


def ruas_y(m, nm, parent, x, y0, z, n, L, w0, w1, rxs, rzs, mat, pola="sisik", warna2=None, tz=None):
    """Rantai ruas tegak (ke atas, +y). Tiap ruas = 1 tulang + 1 kubus; sudut bertahap lewat rxs/rzs. Mengembalikan (tulang_akhir, y_puncak)."""
    par = parent
    for i in range(n):
        w = w0 + (w1 - w0) * i / max(1, n - 1)
        t = (tz or w) * (1 if tz is None else (w / w0))
        b = f"{nm}{i}"
        y = y0 + i * L
        m.bone(b, par, (x, y, z), (rxs[i], 0, rzs[i]))
        kw = dict(pola=pola)
        if warna2:
            kw.update(warna2=warna2, t=i / max(1, n - 1))
        m.cube(b, b, (x - w / 2, y - (0 if i == 0 else 1), z - t / 2), (w, L + (0 if i == 0 else 1), t), mat, **kw)
        par = b
    return par, y0 + n * L


def ruas_h(m, nm, parent, x, y, z0, dz, n, L, w0, w1, rxs, rys, rzs, mat, pola="sisik", warna2=None, tinggi=None, mats=None):
    """Rantai ruas mendatar sepanjang z (dz=+1 ke belakang, -1 ke depan). Mengembalikan (tulang_akhir, z_ujung)."""
    par = parent
    for i in range(n):
        w = w0 + (w1 - w0) * i / max(1, n - 1)
        h = (tinggi * w / w0) if tinggi else w
        b = f"{nm}{i}"
        zp = z0 + dz * i * L
        m.bone(b, par, (x, y, zp), (rxs[i], rys[i], rzs[i]))
        ov = 0 if i == 0 else 1
        zz = zp - ov * (dz > 0) if dz > 0 else zp - L
        kw = dict(pola=pola)
        if warna2:
            kw.update(warna2=warna2, t=i / max(1, n - 1))
        m.cube(b, b, (x - w / 2, y - h / 2, zz - (0 if dz > 0 else ov * 0)), (w, h, L + ov), mm(mats, i, mat), **kw)
        par = b
    return par, z0 + dz * n * L


def mm(mats, i, d):
    return mats[i % len(mats)] if mats else d


def kepala(m, nm, bone, hx, hy, hz, s, mat, mat2, mata, tanduk="tulang", pola="sisik", rot=(0, 0, 0), lidah=True, taring=False, tanduk_h=6, rahang_buka=14):
    """Kepala naga/ular menghadap -z. (hx,hy,hz) = engsel leher (belakang-bawah kepala)."""
    kb = f"{nm}_k"
    m.bone(kb, bone, (hx, hy, hz), rot)
    m.cube(f"{nm}_tengkorak", kb, (hx - 5 * s, hy, hz - 11 * s), (10 * s, 8 * s, 11 * s), mat, pola=pola)
    m.cube(f"{nm}_moncong", kb, (hx - 3.5 * s, hy + 0.5 * s, hz - 18 * s), (7 * s, 5 * s, 8 * s), mat2, pola=pola)
    m.bone(f"{nm}_rahang", kb, (hx, hy + 1.5 * s, hz - 10 * s), (rahang_buka, 0, 0))
    m.cube(f"{nm}_rahang", f"{nm}_rahang", (hx - 3 * s, hy - 1.5 * s, hz - 17.5 * s), (6 * s, 2.5 * s, 8 * s), mat2, pola=pola)
    if lidah:
        m.cube(f"{nm}_lidah", f"{nm}_rahang", (hx - 0.5 * s, hy - 0.2 * s, hz - 22 * s), (1 * s, 0.8 * s, 5 * s), "merah")
    for sg in (-1, 1):
        m.cube(f"{nm}_mata{sg}", kb, (hx + sg * 4.4 * s - 0.8 * s, hy + 5.5 * s, hz - 11.6 * s), (1.6 * s, 2 * s, 2 * s), mata)
        if tanduk:
            m.cube(f"{nm}_tanduk{sg}", kb, (hx + sg * 3.6 * s - 1 * s, hy + 8 * s, hz - 6 * s), (2 * s, tanduk_h * s, 2.4 * s), tanduk, pola="tulang")
        if taring:
            m.cube(f"{nm}_taring{sg}", f"{nm}_rahang", (hx + sg * 2 * s - 0.5 * s, hy + 0.3 * s, hz - 16.5 * s), (1.1 * s, 4 * s, 1.1 * s), "tulang")


# ------------------------------------------------------------------ LADON
def ladon():
    m = Mob("ladon")
    # gelungan tubuh: tiga tingkat cincin sisik emas
    for k, (lebar, tinggi, y) in enumerate(((54, 9, 0), (42, 9, 9), (30, 9, 18))):
        mat = "emas" if k % 2 == 0 else "hijau_tua"
        m.cube(f"gelung{k}_d", "root", (-lebar / 2, y, -lebar / 2), (lebar, tinggi, 12), mat, pola="sisik", warna2="hijau", t=0.3)
        m.cube(f"gelung{k}_b", "root", (-lebar / 2, y, lebar / 2 - 12), (lebar, tinggi, 12), mat, pola="sisik", warna2="hijau", t=0.3)
        m.cube(f"gelung{k}_k", "root", (-lebar / 2, y, -lebar / 2 + 12), (12, tinggi, lebar - 24), mat, pola="sisik", warna2="hijau", t=0.3)
        m.cube(f"gelung{k}_r", "root", (lebar / 2 - 12, y, -lebar / 2 + 12), (12, tinggi, lebar - 24), mat, pola="sisik", warna2="hijau", t=0.3)
    m.cube("inti", "root", (-9, 18, -9), (18, 12, 18), "emas", pola="sisik")
    # ekor menjulur ke belakang
    ruas_h(m, "ekor", "root", 0, 5, 24, 1, 5, 9, 10, 3, (0,) * 5, (12, 14, 14, 10, 8), (0,) * 5, "emas", warna2="hijau_tua", tinggi=8)
    # tujuh leher berruas, mengipas
    # (x pangkal, tinggi ruas, rz1, rz2, rz3, rx1, rx2, rx3)
    cfg = [(0, 13, 0, 0, 0, 4, -6, 10),
           (-5, 12, 20, 12, 8, 6, -4, 8), (5, 12, -20, -12, -8, 6, -4, 8),
           (-9, 10, 36, 20, 12, 10, -2, 8), (9, 10, -36, -20, -12, 10, -2, 8),
           (-12, 8, 52, 24, 16, 14, 0, 6), (12, 8, -52, -24, -16, 14, 0, 6)]
    for i, (px, L, a, b, c, r1, r2, r3) in enumerate(cfg):
        end, ytop = ruas_y(m, f"n{i}_", "root", px, 28, 0, 3, L, 8 if i == 0 else 6.5, 6 if i == 0 else 5, (r1, r2, r3), (a, b, c),
                           "emas", warna2="hijau_tua")
        kepala(m, f"h{i}", end, px, ytop - 1, 2, 0.95 if i == 0 else 0.8, "hijau", "hijau_muda", "mata_merah", tanduk="perak",
               rot=(30, 0, 0), tanduk_h=7)
    # surai duri emas di punggung gelungan
    for i in range(4):
        m.cube(f"duri{i}", "root", (-1.5 - 25 + i * 16.5, 9, -4), (3, 6, 3), "emas", pola="logam")
    return m


# ------------------------------------------------------------------ PYTHON
def python():
    m = Mob("python")
    for k, (lebar, y) in enumerate(((56, 0), (44, 11), (32, 22))):
        mat = ("hijau_tua", "coklat_tua", "hijau_tua")[k]
        pr = lebar / 2
        m.cube(f"gelung{k}_d", "root", (-pr, y, -pr), (lebar, 11, 12), mat, pola="sisik", warna2="hijau", t=0.4)
        m.cube(f"gelung{k}_b", "root", (-pr, y, pr - 12), (lebar, 11, 12), mat, pola="sisik", warna2="hijau", t=0.4)
        m.cube(f"gelung{k}_k", "root", (-pr, y, -pr + 12), (12, 11, lebar - 24), mat, pola="sisik", warna2="hijau", t=0.4)
        m.cube(f"gelung{k}_r", "root", (pr - 12, y, -pr + 12), (12, 11, lebar - 24), mat, pola="sisik", warna2="hijau", t=0.4)
    for k, (lebar, y) in enumerate(((56, 0), (44, 11), (32, 22))):
        pr = lebar / 2
        for j in range(3):
            m.cube(f"belang{k}_{j}", "root", (-pr + 8 + j * (lebar - 22) / 2, y + 3, -pr - 0.6), (6, 5, 1), "coklat_tua", pola="sisik")
    m.cube("bercak", "root", (-12, 33, -12), (24, 6, 24), "hijau_tua", pola="sisik")
    # ekor melingkar ke belakang
    ruas_h(m, "ekor", "root", -10, 6, 26, 1, 6, 9, 14, 4, (0,) * 6, (-6, -12, -16, -20, -22, -22), (0,) * 6, "hijau_tua", warna2="coklat_tua", tinggi=11)
    # leher tegak membentuk S, kepala besar
    L = 11
    end, yt = ruas_y(m, "leher", "root", 0, 36, 0, 6, L, 17, 11, (-14, -10, -2, 12, 14, 12), (0,) * 6, "hijau", warna2="hijau_tua")
    for i in range(3):   # bercak belang di leher
        m.cube(f"belang{i}", "leher%d" % (i + 1), (-4, 36 + (i + 1) * L + 2, -8.5), (8, 3, 1.5), "kuning", pola="sisik")
    kepala(m, "py", end, 0, yt - 2, 3, 1.5, "hijau", "hijau_muda", "mata_emas", tanduk=None, rot=(-6, 0, 0), taring=True, rahang_buka=24)
    return m


# ------------------------------------------------------------------ KRAKEN
def kraken():
    m = Mob("kraken")
    m.cube("dasar", "root", (-16, 12, -16), (32, 10, 32), "ungu", pola="otot", warna2="daging", t=0.3)
    m.cube("kepala", "root", (-14, 22, -14), (28, 14, 28), "ungu", pola="otot", warna2="daging", t=0.2)
    m.cube("kubah1", "root", (-12, 36, -12), (24, 9, 24), "ungu", pola="otot", warna2="daging", t=0.2)
    m.cube("kubah2", "root", (-9, 45, -9), (18, 6, 18), "ungu", pola="otot")
    m.cube("kubah3", "root", (-5, 51, -4), (10, 4, 10), "ungu", pola="otot")
    # mata besar di depan
    for sg in (-1, 1):
        m.cube(f"mata_putih{sg}", "root", (sg * 9 - 5, 26, -16.5), (10, 10, 2.5), "putih")
        m.cube(f"mata{sg}", "root", (sg * 9 - 2.5, 28, -17.8), (5, 6, 1.5), "mata_emas")
        m.cube(f"pupil{sg}", "root", (sg * 9 - 1, 29.5, -18.4), (2, 3, 1), "hitam")
        m.cube(f"alis{sg}", "root", (sg * 9 - 6, 36.2, -16.5), (12, 2.5, 3), "ungu", pola="otot")
    m.cube("paruh", "root", (-4, 14, -17), (8, 5, 5), "tulang", pola="tulang")
    # delapan tentakel pendek
    import math as _m
    for i in range(8):
        ang = 22.5 + i * 45
        rb = f"tr{i}"
        m.bone(rb, "root", (0, 18, 0), (0, ang, 0))
        sudut = [(8, 8, 10, 12, 12, 8), (10, 8, 8, 8, 14, 14)][i % 2]
        ruas_h(m, f"t{i}_", rb, 0, 17, -10, -1, 6, 11, 10, 4.5, sudut, (0,) * 6, (0,) * 6, "ungu", pola="sedotan", warna2="daging")
    # dua tentakel panjang ke depan, terangkat
    for sg in (-1, 1):
        rb = f"tp{sg}"
        m.bone(rb, "root", (sg * 8, 20, 0), (0, sg * -28, 0))
        ruas_h(m, f"tp{sg}_", rb, sg * 8, 20, -12, -1, 7, 12, 9, 4, (-6, -8, -4, 6, 8, 12, 16), (0,) * 7, (0,) * 7, "ungu", pola="sedotan", warna2="daging")
    return m


# ------------------------------------------------------------------ SCYLLA
def scylla():
    m = Mob("scylla")
    # alas karang
    m.cube("karang1", "root", (-22, 0, -22), (44, 8, 44), "abu_gelap", pola="tulang")
    m.cube("karang2", "root", (-16, 8, -16), (32, 8, 32), "daging", pola="otot", warna2="merah", t=0.4)
    m.cube("karang3", "root", (-11, 16, -11), (22, 10, 22), "merah", pola="otot")
    for i, (x, z, h) in enumerate(((-20, 14, 14), (18, -16, 12), (-18, -18, 10), (20, 14, 16))):
        m.cube(f"cabang{i}", "root", (x - 3, 8, z - 3), (6, h, 6), "oranye", pola="otot", warna2="merah", t=0.5)
    # badan wanita
    m.cube("pinggang", "root", (-7, 22, -5), (14, 8, 10), "kulit")
    m.cube("dada", "root", (-8, 30, -5), (16, 14, 10), "kulit")
    m.cube("kain", "root", (-8.5, 30, -5.5), (17, 7, 11), "teal", pola="sisik")
    m.cube("leher", "root", (-2.5, 44, -2.5), (5, 3, 5), "kulit")
    m.cube("kepala", "root", (-4.5, 47, -4.5), (9, 9, 9), "kulit")
    m.cube("rambut", "root", (-5, 53, -5.5), (10, 4, 11), "hitam", pola="bulu")
    m.cube("rambut_b", "root", (-5, 38, 3), (10, 18, 3), "hitam", pola="bulu")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "root", (sg * 2.3 - 0.8, 51, -5.3), (1.6, 1.6, 1), "mata_biru")
        # lengan terangkat
        m.bone(f"bahu{sg}", "root", (sg * 10, 42, 0), (-10, 0, sg * 35))
        m.cube(f"lengan{sg}", f"bahu{sg}", (sg * 10 - 2.2, 30, -2.2), (4.4, 12, 4.4), "kulit")
        m.bone(f"siku{sg}", f"bahu{sg}", (sg * 10, 30, 0), (-40, 0, 0))
        m.cube(f"lengan_b{sg}", f"siku{sg}", (sg * 10 - 2, 21, -2), (4, 10, 4), "kulit")
    # enam kepala anjing/serigala menjulur dari pinggang
    sudut = (-155, -100, -45, 45, 100, 155)
    for i, a in enumerate(sudut):
        rb = f"kr{i}"
        m.bone(rb, "root", (0, 22, 0), (0, a, 0))
        naik = (-14, -4, 8)  # leher terangkat lalu menunduk
        end, zu = ruas_h(m, f"anj{i}_", rb, 0, 24, -9, -1, 3, 9, 7, 5.5, (-18 + (i % 2) * 4, 10, 18), (0, 0, 0), (0, 0, 0), "abu", pola="bulu", warna2="hitam", tinggi=7)
        hz = zu + 0
        hb = f"ak{i}"
        m.bone(hb, end, (0, 24, hz), (6, 0, 0))
        m.cube(f"tengkorak{i}", hb, (-4.5, 21, hz - 9), (9, 8, 9), "abu_gelap", pola="bulu")
        m.cube(f"moncong{i}", hb, (-3, 21.5, hz - 15), (6, 4.5, 7), "abu", pola="bulu")
        m.cube(f"hidung{i}", hb, (-1.8, 25, hz - 15.6), (3.6, 2, 1.4), "hitam")
        m.bone(f"rah{i}", hb, (0, 22.5, hz - 8), (16, 0, 0))
        m.cube(f"rahang{i}", f"rah{i}", (-2.6, 19.5, hz - 14), (5.2, 2.2, 6.5), "abu", pola="bulu")
        m.cube(f"taring{i}", f"rah{i}", (-2.4, 21.5, hz - 14), (1, 2.4, 1), "tulang")
        for sg in (-1, 1):
            m.cube(f"am{i}{sg}", hb, (sg * 3.6 - 0.7, 26.6, hz - 9.6), (1.4, 1.6, 1.4), "mata_merah")
            m.cube(f"tel{i}{sg}", hb, (sg * 3.5 - 1.2, 29, hz - 3.5), (2.4, 4, 2.2), "hitam", pola="bulu")
    # ekor ikan/tentakel ke belakang atas karang
    end, yt = ruas_y(m, "ekor", "root", 0, 8, 14, 5, 10, 10, 4, (-30, -30, -30, -30, -20), (0,) * 5, "teal", warna2="biru", pola="sisik")
    m.cube("sirip1", end, (-9, yt - 2, 12.5), (18, 7, 3), "biru", pola="burung")
    m.cube("sirip2", end, (-5, yt + 5, 12.5), (10, 5, 3), "teal", pola="burung")
    return m


# ------------------------------------------------------------------ CHARYBDIS
def charybdis():
    m = Mob("charybdis")
    DY = 24  # dasar corong terangkat; corong dimiringkan ke depan supaya mulutnya terbaca dari depan
    # alas ombak + tiang air penyangga
    m.cube("alas", "root", (-40, 0, -40), (80, 5, 80), "biru", pola="sisik", warna2="teal", t=0.5)
    m.cube("alas2", "root", (-30, 5, -30), (60, 5, 60), "teal", pola="sisik", warna2="biru", t=0.5)
    m.cube("tiang", "root", (-18, 10, -18), (36, DY - 4, 36), "biru", pola="sisik", warna2="putih", t=0.3)
    for k, (x, z) in enumerate(((-44, -20), (40, 14), (-30, 38), (30, -40))):
        m.cube(f"buih_alas{k}", "root", (x - 5, 5, z - 5), (10, 3, 10), "putih")
    m.bone("corong", "root", (0, DY + 8, 0), (36, 0, 0))
    tingkat = [(72, 9, 24, "biru"), (58, 9, 19, "teal"), (44, 8, 14, "biru"), (34, 6, 9, "teal")]
    for k, (w, tb, top, mat) in enumerate(tingkat):
        b = f"tingkat{k}"
        pr = w / 2
        y0 = DY + 4 - (4 if k == 0 else 0)
        h = top - 4 + (4 if k == 0 else 0)
        kw = dict(pola="sisik", warna2="putih" if k % 2 == 0 else "biru_muda", t=0.3)
        m.cube(f"{b}_d", "corong", (-pr, y0, -pr), (w, h, tb), mat, **kw)
        m.cube(f"{b}_b", "corong", (-pr, y0, pr - tb), (w, h, tb), mat, **kw)
        m.cube(f"{b}_k", "corong", (-pr, y0, -pr + tb), (tb, h, w - 2 * tb), mat, **kw)
        m.cube(f"{b}_r", "corong", (pr - tb, y0, -pr + tb), (tb, h, w - 2 * tb), mat, **kw)
        m.cube(f"{b}_buih1", "corong", (-pr + 3, y0 + h, -pr + 1), (12, 2, tb - 2), "putih")
        m.cube(f"{b}_buih2", "corong", (pr - 15, y0 + h, pr - tb + 1), (12, 2, tb - 2), "putih")
    # mulut gelap di dasar corong
    m.cube("kerongkongan", "corong", (-12, DY + 4, -12), (24, 4, 24), "hitam")
    m.cube("lidah", "corong", (-6, DY + 8, -3), (12, 2, 10), "daging", pola="otot")
    # lingkaran 12 gigi tulang di tepi mulut
    pos = []
    for t in (-7, 0, 7):
        pos += [(t, -11), (t, 11), (-11, t), (11, t)]
    for i, (x, z) in enumerate(pos):
        m.cube(f"gigi{i}", "corong", (x - 2.2, DY + 4, z - 2.2), (4.4, 12 if i % 2 == 0 else 9, 4.4), "tulang", pola="tulang")
    # tentakel mencuat dari tepi luar corong, ujung menekuk ke arah mulut
    sudut = (-14, -4, 18, 34)
    for i, (x, z, sumbu) in enumerate(((32, 0, "x"), (-32, 0, "x"), (0, -32, "z"), (0, 32, "z"))):
        sg = (1 if x > 0 else -1) if sumbu == "x" else (1 if z < 0 else -1)
        rx, rz = ((0,) * 4, tuple(-sg * a for a in sudut)) if sumbu == "x" else (tuple(sg * a for a in sudut), (0,) * 4)
        ruas_y(m, f"te{i}_", "corong", x, DY + 28, z, 4, 9, 8, 4, rx, rz, "teal", pola="sedotan", warna2="biru")
    return m


CAT = {"ladon": ladon, "python": python, "kraken": kraken, "scylla": scylla, "charybdis": charybdis}

if __name__ == "__main__":
    for nm in (sys.argv[1:] or CAT):
        bangun_dan_render(CAT[nm](), nm)
