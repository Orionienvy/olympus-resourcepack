"""Makhluk mitologi kelompok D (humanoid) gaya Minotaur: kubus besar + tulang berengsel.
Pemakaian: python makhluk_blok_d.py [cyclops talos satir lamia medusa]"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobkit import Mob, bangun_dan_render
from makhluk_blok import kaki


def lengan(m, nm, induk, bx, by, bz, pa, pb, lebar, tebal, mat, mat_tangan, r_bahu, r_siku, tangan=(None, None, None), pola=None, pola_tangan=None):
    """Lengan 2 ruas + tangan. Mengembalikan titik pergelangan (x,y,z) pada pose istirahat."""
    a, b = f"{nm}_a", f"{nm}_b"
    m.bone(a, induk, (bx, by, bz), r_bahu)
    m.cube(a, a, (bx - lebar / 2, by - pa, bz - tebal / 2), (lebar, pa, tebal), mat, pola=pola)
    yb = by - pa + 1
    m.bone(b, a, (bx, yb, bz), r_siku)
    lb = lebar - 1
    m.cube(b, b, (bx - lb / 2, yb - pb, bz - (tebal - 1) / 2), (lb, pb, tebal - 1), mat, pola=pola)
    tw, th, td = tangan
    tw = tw or lebar
    th = th or lebar * 0.8
    td = td or tebal
    m.cube(f"{nm}_tangan", b, (bx - tw / 2, yb - pb - th + 1, bz - td / 2), (tw, th, td), mat_tangan, pola=pola_tangan)
    return (bx, yb - pb - th / 2 + 1, bz)


# ------------------------------------------------------------------ CYCLOPS
def cyclops():
    m = Mob("cyclops")
    P, G = "pasir", "coklat_tua"
    for sg in (-1, 1):
        kaki(m, f"k{sg}", sg, sg * 10, 0, 46, P, P, -4, 8, -4, lebar=16, tebal=16, atas=22, bawah=21, pola="otot")
        m.cube(f"jempol{sg}", f"k{sg}_kaki", (sg * 10 - 6, 0, -17), (12, 3, 4), "tulang", pola="tulang")
    m.cube("pinggul", "root", (-17, 40, -9), (34, 12, 18), P, pola="otot")
    m.cube("cawat_d", "root", (-13, 25, -10.5), (26, 20, 2), "coklat", pola="bulu")
    m.cube("cawat_b", "root", (-13, 28, 8.5), (26, 18, 2), "coklat", pola="bulu")
    m.cube("sabuk", "root", (-17.5, 48, -9.5), (35, 4, 19), G, pola="bulu")
    m.cube("kepala_sabuk", "root", (-3, 47.5, -10.5), (6, 5, 1.5), "emas", pola="logam")
    m.bone("dada", "root", (0, 52, 0), (12, 0, 0))
    m.cube("perut", "dada", (-16, 52, -8), (32, 10, 16), P, pola="otot")
    m.cube("dada", "dada", (-22, 62, -10), (44, 22, 20), P, pola="otot")
    m.cube("punggung", "dada", (-20, 64, 9), (40, 16, 5), G, pola="bulu")
    m.cube("bahu_k", "dada", (-34, 76, -12), (15, 11, 24), G, pola="bulu")
    m.cube("bahu_t", "dada", (19, 76, -12), (15, 11, 24), G, pola="bulu")
    m.cube("tali_kalung", "dada", (-14, 80, -10.8), (28, 2, 1), G)
    for i in range(5):
        m.cube(f"gigi_kalung{i}", "dada", (-10.5 + i * 5, 74.5 + (2 if i in (0, 4) else 0 if i != 2 else -2), -11.8), (3, 6, 2), "tulang", pola="tulang")
    # leher & kepala
    m.cube("leher", "dada", (-8, 82, -8), (16, 6, 14), P, pola="otot")
    m.bone("kepala", "dada", (0, 84, -4), (-14, 0, 0))
    m.cube("kepala", "kepala", (-13, 85, -15), (26, 22, 22), P, pola="otot")
    m.cube("rambut", "kepala", (-9, 106, -10), (18, 3, 16), G, pola="bulu")
    m.cube("alis", "kepala", (-12, 98, -16.5), (24, 4, 2.5), G, pola="bulu")
    m.cube("mata_putih", "kepala", (-8, 91, -16.2), (16, 11, 1.2), "putih")
    m.cube("mata_emas", "kepala", (-5, 92, -17.2), (10, 9, 1), "mata_emas")
    m.cube("pupil", "kepala", (-2, 93, -18.2), (4, 6, 1), "hitam")
    m.cube("hidung", "kepala", (-3.5, 86.5, -19), (7, 6, 4), P, pola="otot")
    m.cube("telinga_k", "kepala", (-16, 91, -7), (3, 8, 6), P)
    m.cube("telinga_t", "kepala", (13, 91, -7), (3, 8, 6), P)
    m.bone("rahang", "kepala", (0, 87, -12), (8, 0, 0))
    m.cube("rahang", "rahang", (-10, 80, -19), (20, 6, 15), P, pola="otot")
    m.cube("taring_k", "rahang", (-8, 85, -19.5), (3, 5, 3), "tulang")
    m.cube("taring_t", "rahang", (5, 85, -19.5), (3, 5, 3), "tulang")
    # lengan kiri (menjuntai) & kanan (membawa gada)
    lengan(m, "lk", "dada", -26, 78, -2, 24, 22, 14, 14, P, P, (-12, 0, -4), (-8, 0, 0), tangan=(14, 12, 14), pola="otot")
    kanan = lengan(m, "lt", "dada", 26, 78, -2, 24, 22, 14, 14, P, P, (-34, 0, 4), (-52, 0, 0), tangan=(14, 12, 14), pola="otot")
    hx, hy, hz = kanan
    # gada: tulang sendiri di pergelangan, ditegakkan (rotasi lawan dari lengan)
    m.bone("gada", "lt_b", (hx, hy, hz), (96, 0, 0))
    m.cube("gagang", "gada", (hx - 3, hy - 14, hz - 3), (6, 52, 6), "coklat_tua")
    m.cube("kepala_gada", "gada", (hx - 10, hy + 28, hz - 10), (20, 24, 20), "coklat", pola="bulu")
    m.cube("ikat_gada", "gada", (hx - 10.5, hy + 26, hz - 10.5), (21, 3, 21), "abu_gelap", pola="logam")
    for i, (dx, dy, dz) in enumerate(((-14, 36, -3), (10, 36, -3), (-3, 36, -14), (-3, 36, 10), (-3, 52, -3), (-14, 44, -3), (10, 44, -3), (-3, 44, 10))):
        m.cube(f"duri{i}", "gada", (hx + dx, hy + dy, hz + dz), (6, 6, 6) if dy < 50 else (6, 8, 6), "tulang", pola="tulang")
    return m


# ------------------------------------------------------------------ TALOS
def talos():
    m = Mob("talos")
    B, E = "perunggu", "emas"
    for sg in (-1, 1):
        px = sg * 14
        kaki(m, f"k{sg}", sg, px, 0, 66, B, B, -3, 6, -3, lebar=22, tebal=22, atas=30, bawah=30, pola="logam")
        m.cube(f"lutut{sg}", f"k{sg}_paha", (px - 10, 31, -14), (20, 12, 3), E, pola="logam")
        m.cube(f"ichor_tumit{sg}", f"k{sg}_kaki", (px - 3, 4, 11.5), (6, 12, 1), "api_merah", pola="api")
        m.cube(f"ichor_betis{sg}", f"k{sg}_betis", (px - 1.5, 12, 11.5), (3, 18, 1), "api_merah", pola="api")
        m.cube(f"ichor_paha{sg}", f"k{sg}_paha", (px - 1.5, 44, 11.5), (3, 18, 1), "api_merah", pola="api")
    m.cube("pinggul", "root", (-22, 60, -12), (44, 12, 24), B, pola="logam")
    m.cube("sabuk", "root", (-23, 70, -12.5), (46, 4, 25), E, pola="logam")
    for i, x in enumerate((-20, -6.5, 7, 20 - 0)):
        m.cube(f"rok{i}", "root", (x - 5 if i < 3 else 13, 40, -14), (11, 22, 2.5), B, pola="logam")
    m.cube("ichor_pinggul", "root", (-2, 56, -12.5), (4, 6, 1), "api_merah", pola="api")
    m.bone("dada", "root", (0, 74, 0), (6, 0, 0))
    for i in range(3):
        m.cube(f"perut{i}", "dada", (-18 - i, 74 + i * 6, -10), (36 + 2 * i, 6, 20), B if i != 1 else "perunggu", pola="logam")
    m.cube("dada", "dada", (-29, 92, -13), (58, 26, 26), B, pola="logam")
    m.cube("dada_pelat_k", "dada", (-26, 98, -15), (24, 16, 2.5), E, pola="logam")
    m.cube("dada_pelat_t", "dada", (2, 98, -15), (24, 16, 2.5), E, pola="logam")
    m.cube("ichor_dada", "dada", (-2, 92, -14), (4, 22, 1.5), "api_merah", pola="api")
    m.cube("punggung", "dada", (-26, 92, 13), (52, 24, 4), "abu_gelap", pola="logam")
    m.cube("ichor_punggung", "dada", (-2, 94, 17), (4, 20, 1), "api_merah", pola="api")
    for sg, nm in ((-1, "k"), (1, "t")):
        x0 = -46 if sg < 0 else 29
        m.cube(f"bahu_{nm}", "dada", (x0, 114, -15), (17, 12, 30), B, pola="logam")
        m.cube(f"duri_bahu_{nm}", "dada", (x0 + 4, 126, -3), (9, 10, 6), E, pola="logam")
    m.cube("leher", "dada", (-9, 118, -8), (18, 6, 16), "abu_gelap", pola="logam")
    m.cube("ichor_leher", "dada", (-3, 118, 8), (6, 6, 1.5), "api_merah", pola="api")
    m.bone("kepala", "dada", (0, 122, -4), (-6, 0, 0))
    m.cube("kepala", "kepala", (-15, 123, -15), (30, 24, 26), B, pola="logam")
    m.cube("jambul", "kepala", (-3.5, 147, -14), (7, 8, 30), E, pola="logam")
    m.cube("alis", "kepala", (-15, 138, -16.5), (30, 3, 2.5), E, pola="logam")
    m.cube("hidung", "kepala", (-3.5, 128, -18), (7, 12, 3.5), B, pola="logam")
    m.cube("mulut", "kepala", (-9, 125, -16.5), (18, 5, 1.5), "abu_gelap", pola="logam")
    m.cube("mata_k", "kepala", (-11, 132, -16.5), (7, 3.5, 1.5), "mata_merah")
    m.cube("mata_t", "kepala", (4, 132, -16.5), (7, 3.5, 1.5), "mata_merah")
    m.cube("telinga_k", "kepala", (-18, 130, -6), (3, 8, 6), E, pola="logam")
    m.cube("telinga_t", "kepala", (15, 130, -6), (3, 8, 6), E, pola="logam")
    for sg, nm in ((-1, "k"), (1, "t")):
        h = lengan(m, f"l{nm}", "dada", sg * 38, 114, 0, 30, 28, 18, 18, B, B, (-8 if sg < 0 else -22, 0, sg * 4), (-14 if sg < 0 else -40, 0, 0), tangan=(20, 14, 20), pola="logam")
        m.cube(f"gelang{nm}", f"l{nm}_b", (sg * 38 - 10, 62, -10), (20, 5, 20), E, pola="logam")
        m.cube(f"ichor_siku{nm}", f"l{nm}_b", (sg * 38 - 1.5, 78, 9.5), (3, 16, 1), "api_merah", pola="api")
        m.cube(f"ichor_lengan{nm}", f"l{nm}_a", (sg * 38 + sg * 9 - 0.5 - (0 if sg > 0 else 0), 92, -3), (1, 14, 6), "api_merah", pola="api")
    return m


# ------------------------------------------------------------------ SATIR
def satir():
    m = Mob("satir")
    F, K = "coklat", "kulit"
    for sg in (-1, 1):
        kaki(m, f"k{sg}", sg, sg * 3.5, 0, 22, F, "hitam", -24, 50, -26, lebar=5.5, tebal=6, atas=12, bawah=12, pola="bulu")
    m.cube("pinggul", "root", (-6, 18, -3.5), (12, 6, 7), F, pola="bulu")
    m.cube("ekor", "root", (-1.5, 20, 3.5), (3, 4, 4), "coklat_tua", pola="bulu")
    m.bone("dada", "root", (0, 24, 0), (-4, 0, 0))
    m.cube("perut", "dada", (-5.5, 24, -3.5), (11, 6, 7), K, pola="otot")
    m.cube("dada", "dada", (-7.5, 30, -4), (15, 9, 8), K, pola="otot")
    m.cube("selempang", "dada", (-7.8, 31, -4.5), (15.6, 2, 9), "daging")
    m.cube("leher", "dada", (-2.5, 39, -2.5), (5, 3, 5), K)
    m.bone("kepala", "dada", (0, 40, -1), (4, 0, 0))
    m.cube("kepala", "kepala", (-4.5, 40, -5), (9, 8.5, 9), K)
    m.cube("rambut", "kepala", (-5, 46, -5.5), (10, 3.5, 10.5), "coklat_tua", pola="bulu")
    m.cube("rambut_b", "kepala", (-5, 41, 3), (10, 7, 2.5), "coklat_tua", pola="bulu")
    m.cube("hidung", "kepala", (-1.2, 42.5, -6.5), (2.4, 3, 2), K)
    m.cube("jenggot", "kepala", (-1.8, 38.5, -5.4), (3.6, 3.5, 2), "coklat_tua", pola="bulu")
    m.cube("mata_k", "kepala", (-3.4, 45, -5.5), (2, 1.4, 0.8), "mata_emas")
    m.cube("mata_t", "kepala", (1.4, 45, -5.5), (2, 1.4, 0.8), "mata_emas")
    m.cube("telinga_k", "kepala", (-7.5, 44, -2), (3, 4, 1.5), K)
    m.cube("telinga_t", "kepala", (4.5, 44, -2), (3, 4, 1.5), K)
    for sg, nm in ((-1, "k"), (1, "t")):
        m.cube(f"tanduk_a{nm}", "kepala", (sg * 3.2 - 1, 48.5, -3), (2, 3, 2), "tulang", pola="tulang")
        m.cube(f"tanduk_b{nm}", "kepala", (sg * 4.4 - 1, 51, -3.2), (1.6, 3, 1.6), "tulang", pola="tulang")
    lengan(m, "lk", "dada", -9.5, 38, 0, 9, 8, 4.5, 4.5, K, K, (-12, 0, -6), (-14, 0, 0), tangan=(4.5, 3.5, 4.5), pola="otot")
    h = lengan(m, "lt", "dada", 9.5, 38, 0, 9, 8, 4.5, 4.5, K, K, (-30, 0, 4), (-110, 0, 0), tangan=(4.5, 3.5, 4.5), pola="otot")
    # seruling panpipe di tangan kanan (menempel ke tulang lengan bawah)
    hx, hy, hz = h
    m.cube("seruling_tali", "lt_b", (hx - 5, hy - 0.5, hz - 3.2), (10, 1.2, 1.8), "coklat_tua")
    for i in range(5):
        m.cube(f"pipa{i}", "lt_b", (hx - 5 + i * 2, hy - 0.5, hz - 3.5 - 0.0), (1.8, 6 - abs(i - 2) * 1.0 + 0, 2.2), "pasir", pola="tulang")
    return m


# ------------------------------------------------------------------ pembantu badan ular
def ular(m, pref, induk, x, y, z0, n, panjang, w0, w1, h0, h1, mat, warna2, ry, rx=None, pola="sisik"):
    """Rantai ruas ular rebah di tanah, mengarah +z pada pose istirahat; belok lewat rotasi ry tiap sendi."""
    prev = induk
    for i in range(n):
        t = i / max(1, n - 1)
        w = w0 + (w1 - w0) * t
        h = h0 + (h1 - h0) * t
        nm = f"{pref}{i}"
        zi = z0 + i * panjang
        r = (rx[i] if rx else 0, ry[i] if isinstance(ry, (list, tuple)) else ry, 0)
        m.bone(nm, prev, (x, y, zi), r)
        mi = mat[i % len(mat)] if isinstance(mat, (list, tuple)) else mat
        kw = {} if isinstance(mat, (list, tuple)) else dict(warna2=warna2, t=t)
        m.cube(nm, nm, (x - w / 2, y - h / 2, zi - 0.5), (w, h, panjang + 1), mi, pola=pola, **kw)
        prev = nm
    return prev


def torso_wanita(m, bone, kulit, atas_baju, y0=34, perhiasan="emas"):
    """Torso wanita y0 (pinggang) .. y0+16 + kepala; mengembalikan pivot bahu."""
    m.cube("pinggang", bone, (-5, y0 - 3, -3.5), (10, 6, 7), kulit)
    m.cube("perut", bone, (-5.5, y0, -4), (11, 6, 8), kulit)
    m.cube("dada", bone, (-7, y0 + 6, -4.5), (14, 8, 9), kulit)
    m.cube("bra_k", bone, (-6.5, y0 + 7, -5.8), (6, 4.5, 2), atas_baju, pola="logam")
    m.cube("bra_t", bone, (0.5, y0 + 7, -5.8), (6, 4.5, 2), atas_baju, pola="logam")
    m.cube("leher", bone, (-2.5, y0 + 14, -2.5), (5, 3, 5), kulit)
    m.cube("kalung", bone, (-4, y0 + 13.5, -3.6), (8, 2, 1.2), perhiasan, pola="logam")


# ------------------------------------------------------------------ LAMIA
def lamia():
    m = Mob("lamia")
    K = "kulit"
    # tonggak ular yang mengangkat torso + gulungan badan di tanah
    m.cube("tonggak_bawah", "root", (-8, 0, -4), (16, 16, 16), "ungu", pola="sisik", warna2="hijau", t=0.1)
    m.bone("tonggak", "root", (0, 14, 0), (-8, 0, 0))
    m.cube("tonggak_atas", "tonggak", (-7, 14, -5), (14, 14, 11), "ungu", pola="sisik", warna2="hijau", t=0.2)
    m.cube("perut_ular", "tonggak", (-4, 14, -6), (8, 14, 1.2), "hijau_muda", pola="sisik")
    ular(m, "ekor", "root", 0, 6, 4, 9, 13, 15, 2.5, 12, 2.5, ["ungu", "ungu", "hijau_tua"], None, ry=[-30, -34, -34, -34, -34, -30, -26, -20, -14],
         rx=[0, 0, 0, 0, 0, 12, 22, 26, 20])
    m.bone("dada", "tonggak", (0, 28, 0), (-2, 0, 0))
    torso_wanita(m, "dada", K, "emas", y0=28)
    m.bone("kepala", "dada", (0, 45, -1), (3, 0, 0))
    m.cube("kepala", "kepala", (-4.5, 45, -5.5), (9, 9, 9), K)
    m.cube("rambut_atas", "kepala", (-5, 53, -6), (10, 2.5, 10.5), "hitam", pola="bulu")
    m.cube("rambut_b", "kepala", (-5.5, 40, 3), (11, 14, 3.5), "hitam", pola="bulu")
    m.cube("rambut_k", "kepala", (-5.5, 44, -5.5), (1.4, 9, 9), "hitam", pola="bulu")
    m.cube("rambut_t", "kepala", (4.1, 44, -5.5), (1.4, 9, 9), "hitam", pola="bulu")
    m.cube("rambut_bawah", "dada", (-5.5, 31, 3.5), (11, 9, 3), "hitam", pola="bulu")
    m.cube("mahkota", "kepala", (-5, 55, -5.5), (10, 2, 10), "emas", pola="logam")
    for i in range(3):
        m.cube(f"mahkota_{i}", "kepala", (-4 + i * 3.5, 57, -5.7), (2.2, 3.2 + (i == 1) * 1.5, 2), "emas", pola="logam")
    m.cube("hidung", "kepala", (-0.8, 47.8, -6.5), (1.6, 2, 1.4), K)
    m.cube("mata_k", "kepala", (-3.4, 49.5, -6.2), (2.2, 1.4, 0.8), "mata_emas")
    m.cube("mata_t", "kepala", (1.2, 49.5, -6.2), (2.2, 1.4, 0.8), "mata_emas")
    m.cube("mulut", "kepala", (-2.2, 46.4, -6.1), (4.4, 1.2, 0.7), "merah")
    m.cube("taring_k", "kepala", (-1.8, 44.6, -6.2), (1, 2, 0.8), "tulang")
    m.cube("taring_t", "kepala", (0.8, 44.6, -6.2), (1, 2, 0.8), "tulang")
    lengan(m, "lk", "dada", -9, 42, 0, 9, 8, 4.5, 4.5, K, K, (-18, 0, -14), (-30, 0, 0), tangan=(4.5, 4, 4.5))
    lengan(m, "lt", "dada", 9, 42, 0, 9, 8, 4.5, 4.5, K, K, (-50, 0, 12), (-60, 0, 0), tangan=(4.5, 4, 4.5))
    m.cube("gelang_k", "lk_b", (-11.5, 29.5, -2.8), (5, 1.6, 5.6), "emas", pola="logam")
    m.cube("gelang_t", "lt_b", (6.5, 29.5, -2.8), (5, 1.6, 5.6), "emas", pola="logam")
    for sg, nm in ((-1, "k"), (1, "t")):
        m.cube(f"cakar_{nm}", f"l{nm}_b", (sg * 9 - 2.2, 25, -3.4), (4.4, 1.6, 1.4), "tulang")
    return m


# ------------------------------------------------------------------ MEDUSA
def medusa():
    m = Mob("medusa")
    K = "hijau_muda"
    m.cube("tonggak_bawah", "root", (-8, 0, -4), (16, 14, 16), "hijau_tua", pola="sisik", warna2="hijau", t=0.4)
    m.bone("tonggak", "root", (0, 12, 0), (-6, 0, 0))
    m.cube("tonggak_atas", "tonggak", (-7, 12, -5), (14, 16, 11), "hijau_tua", pola="sisik", warna2="hijau", t=0.6)
    m.cube("perut_ular", "tonggak", (-4, 12, -6), (8, 16, 1.2), "pasir", pola="sisik")
    ular(m, "ekor", "root", 0, 5, 4, 8, 12, 14, 3, 10, 3, ["hijau_tua", "hijau", "hijau_tua", "hijau_tua"], None, ry=[-34, -36, -36, -36, -36, -30, -24, -18],
         rx=[0, 0, 0, 0, 10, 16, 20, 20])
    m.bone("dada", "tonggak", (0, 28, 0), (-2, 0, 0))
    torso_wanita(m, "dada", K, "emas", y0=28, perhiasan="emas")
    m.cube("kain", "tonggak", (-8.5, 26, -5.6), (17, 3, 12), "emas", pola="logam")
    m.bone("kepala", "dada", (0, 45, -1), (2, 0, 0))
    m.cube("kepala", "kepala", (-4.5, 45, -5.5), (9, 9, 9), K)
    m.cube("hidung", "kepala", (-0.8, 47.6, -6.6), (1.6, 2, 1.6), K)
    m.cube("mata_k", "kepala", (-3.4, 49.5, -6.2), (2.2, 1.6, 0.8), "mata_emas")
    m.cube("mata_t", "kepala", (1.2, 49.5, -6.2), (2.2, 1.6, 0.8), "mata_emas")
    m.cube("mulut", "kepala", (-2.2, 46.2, -6.1), (4.4, 1.2, 0.7), "merah")
    m.cube("taring_k", "kepala", (-1.9, 44.8, -6.2), (0.9, 1.8, 0.8), "tulang")
    m.cube("taring_t", "kepala", (1.0, 44.8, -6.2), (0.9, 1.8, 0.8), "tulang")
    m.cube("tiara", "kepala", (-5, 52.5, -5.8), (10, 1.8, 10.6), "emas", pola="logam")
    m.cube("permata", "kepala", (-1, 52.6, -6.6), (2, 1.8, 1), "mata_merah")
    m.cube("anting_k", "kepala", (-5.5, 44, -1), (1.2, 3, 1.2), "emas")
    m.cube("anting_t", "kepala", (4.3, 44, -1), (1.2, 3, 1.2), "emas")
    lengan(m, "lk", "dada", -9, 42, 0, 9, 8, 4.5, 4.5, K, K, (-30, 0, -10), (-55, 0, 0), tangan=(4.5, 4, 4.5))
    lengan(m, "lt", "dada", 9, 42, 0, 9, 8, 4.5, 4.5, K, K, (-30, 0, 10), (-55, 0, 0), tangan=(4.5, 4, 4.5))
    for sg, nm in ((-1, "k"), (1, "t")):
        m.cube(f"gelang_{nm}", f"l{nm}_b", (sg * 9 - 2.8, 29.5, -2.8), (5.6, 1.6, 5.6), "emas", pola="logam")
        m.cube(f"cakar_{nm}", f"l{nm}_b", (sg * 9 - 2.2, 25, -3.4), (4.4, 1.6, 1.4), "tulang")
    # ular-ular rambut: 10 ular, tiap ular 3 ruas pendek + kepala
    N = 10
    for i in range(N):
        ang = 2 * math.pi * i / N + 0.3
        px, pz = 4.2 * math.cos(ang), 3.8 * math.sin(ang) + 0.5
        dx, dz = math.cos(ang), math.sin(ang)
        a = 24 + 8 * (i % 3)
        y0 = 53.5
        s0 = f"u{i}a"
        m.bone(s0, "kepala", (px, y0, pz), (-a * dz, 0, -a * dx))
        m.cube(s0, s0, (px - 1.4, y0 - 1, pz - 1.4), (2.8, 5, 2.8), "hijau_tua", pola="sisik")
        s1 = f"u{i}b"
        m.bone(s1, s0, (px, y0 + 4, pz), (-22 * dz, 0, -22 * dx + (14 if i % 2 else -14)))
        m.cube(s1, s1, (px - 1.3, y0 + 3.5, pz - 1.3), (2.6, 5, 2.6), "hijau", pola="sisik")
        s2 = f"u{i}c"
        m.bone(s2, s1, (px, y0 + 8.5, pz), (-24 * dz, 0, -24 * dx + (-26 if i % 2 else 26)))
        m.cube(s2, s2, (px - 1.2, y0 + 8, pz - 1.2), (2.4, 4.5, 2.4), "hijau_muda", pola="sisik")
        m.cube(f"u{i}k", s2, (px - 1.6, y0 + 12, pz - 2.4), (3.2, 2.4, 3.6), "hijau_muda")
        m.cube(f"u{i}m", s2, (px - 1.7, y0 + 12.6, pz - 2.7), (3.4, 1, 0.8), "mata_emas")
    return m


CAT = {"cyclops": cyclops, "talos": talos, "satir": satir, "lamia": lamia, "medusa": medusa}

if __name__ == "__main__":
    for nm in (sys.argv[1:] or CAT):
        bangun_dan_render(CAT[nm](), nm)
