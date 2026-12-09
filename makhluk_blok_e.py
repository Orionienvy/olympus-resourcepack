"""Makhluk mitologi kelompok E (perbaikan v06, gaya Minotaur: kubus besar + tulang berengsel; rotasi HANYA di bone).
hippocampus, charybdis, harpi, ladon, python  +  python_kepala / python_ruas / python_ekor (versi ruas untuk plugin).
Pemakaian: cd scripts && ../.venv/bin/python makhluk_blok_e.py [nama ...]"""
import math
import os
import shutil
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobkit import Mob, bangun_dan_render, OUT_ROOT  # noqa: E402
from makhluk_blok import kaki  # noqa: E402
from makhluk_blok_c import ruas_y, kepala  # noqa: E402


# ------------------------------------------------------------------ pembantu
def ruas_z(m, nm, parent, y, z0, L, ws, hs, rxs, mats, x=0.0, pola="sisik", warna2=None):
    """Rantai ruas mendatar ke belakang (+z), tiap ruas 1 bone (rx) + 1 kubus; menirus lewat ws/hs. Mengembalikan daftar bone."""
    n = len(ws)
    par, out = parent, []
    for i in range(n):
        b = f"{nm}{i}"
        zp = z0 + i * L
        m.bone(b, par, (x, y, zp), (rxs[i], 0, 0))
        ov = 1.0 if i else 0.0
        kw = dict(pola=pola)
        if warna2:
            kw.update(warna2=warna2, t=i / max(1, n - 1))
        m.cube(b, b, (x - ws[i] / 2, y - hs[i] / 2, zp - ov), (ws[i], hs[i], L + ov), mats[i % len(mats)], **kw)
        par = b
        out.append(b)
    return out


def gelung(m, nm, n, per, R0, R1, y0, pitch, d, h, mats, ang0=0.0, taper=0.18, pola="sisik", warna2=None):
    """Gelung spiral: n ruas kubus, per ruas/putaran. Tiap ruas = 1 bone (ry bertahap, pivot di pusat gelung)."""
    for k in range(n):
        f = k / max(1, n - 1)
        R = R0 + (R1 - R0) * f
        s = 0.42 + 0.58 * min(1.0, f / taper) if taper else 1.0
        dd, hh = d * s, h * s
        y = y0 + pitch * k / per
        arc = 2 * (R + dd / 2) * math.tan(math.pi / per) * 1.04
        b = f"{nm}{k}"
        m.bone(b, "root", (0, y, 0), (0, ang0 + 360.0 * k / per, 0))
        kw = dict(pola=pola)
        if warna2:
            kw.update(warna2=warna2, t=0.3)
        m.cube(b, b, (-arc / 2, y, -R - dd / 2), (arc, hh, dd), mats(k), **kw)


# ------------------------------------------------------------------ HIPPOCAMPUS
def hippocampus():
    m = Mob("hippocampus")
    T, T2 = "teal", "biru"
    Y0 = 40
    m.cube("dada", "root", (-9, Y0 - 11, -18), (18, 22, 19), T, pola="sisik", warna2=T2, t=0.2)
    m.cube("dada_muda", "root", (-6.5, Y0 - 12.2, -17), (13, 2, 16), "putih", pola="sisik")
    m.cube("dada_perak", "root", (-7, Y0 - 6, -19.2), (14, 13, 1.6), "perak", pola="sisik")
    # leher kuda melengkung: condong ke depan, lalu kepala menunduk
    ns = []
    par, y, zc = "root", Y0 + 8, -11
    rx = (20, 14, 10, 8)
    ws = (12, 10.5, 9, 8)
    for i in range(4):
        b = f"leher{i}"
        m.bone(b, par, (0, y + i * 8, zc), (rx[i], 0, 0))
        m.cube(b, b, (-ws[i] / 2, y + i * 8 - (1 if i else 0), zc - ws[i] / 2 - 1), (ws[i], 9 + (1 if i else 0), ws[i] + 2), T if i % 2 == 0 else T2, pola="sisik")
        m.cube(b + "_surai", b, (-1.4, y + i * 8 - (1 if i else 0), zc + ws[i] / 2 + 0.5), (2.8, 8, 4), "hijau_muda" if i % 2 else "biru_muda", pola="burung", warna2="biru_muda", t=0.4)
        par = b
    yh, zh = y + 4 * 8, zc
    m.bone("kepala", par, (0, yh, zh), (-14, 0, 0))
    m.cube("tengkorak", "kepala", (-5.5, yh - 3, zh - 11), (11, 11, 13), T, pola="sisik")
    m.cube("dahi", "kepala", (-4.5, yh + 8, zh - 8), (9, 3, 8), T2, pola="sisik")
    m.cube("moncong", "kepala", (-3.5, yh - 2, zh - 26), (7, 7, 16), "perak", pola="sisik", warna2="biru_muda", t=0.3)
    m.cube("moncong_ujung", "kepala", (-4, yh - 2.5, zh - 29), (8, 8, 4), T2, pola="sisik")
    m.cube("hidung", "kepala", (-3.7, yh + 4.6, zh - 27), (2, 1.4, 2), "hitam")
    m.cube("hidung2", "kepala", (1.7, yh + 4.6, zh - 27), (2, 1.4, 2), "hitam")
    for i, h in enumerate((7, 6, 5)):      # jambul sirip di kepala
        m.cube(f"jambul{i}", "kepala", (-1.2, yh + 10 + i * 0.5, zh - 4 + i * 3.2), (2.4, h, 3), "hijau_muda" if i % 2 == 0 else "biru_muda", pola="burung")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 5.5 - (0.6 if sg > 0 else 1.0), yh + 4.5, zh - 9.5), (1.6, 3, 3.4), "mata_emas")
        m.bone(f"sirip_telinga{sg}", "kepala", (sg * 4, yh + 8, zh - 2), (0, 0, sg * 38))
        m.cube(f"sirip_telinga{sg}", f"sirip_telinga{sg}", (sg * 4 - (0 if sg > 0 else 7), yh + 7.5, zh - 6), (7, 1.6, 8), "hijau_muda", pola="burung", warna2="biru_muda", t=0.5)
    # badan menyambung mengecil jadi ekor ikan berruas melengkung S
    nb = 2
    wsb = [17, 14.5]
    hsb = [20, 16]
    wst = [11.5, 10, 8.8, 7.6, 6.6, 5.6, 4.8]
    hst = [13, 11, 9.5, 8.2, 7, 6, 5]
    rxs = [-7, -7, -4, 8, 18, 26, 30, 30, 28]
    mats = [T, T2, T, T2, T, T2, T, T2, T]
    bs = ruas_z(m, "badan", "root", Y0 - 1, 0, 9, wsb + wst, hsb + hst, rxs, mats, warna2=None)
    for i, b in enumerate(bs):    # sirip punggung berundak di sepanjang badan & ekor
        zp = i * 9
        hh = (hsb + hst)[i]
        fh = (9, 9, 8, 7, 7, 6, 5, 4, 3)[i]
        m.cube(f"sirip_pg{i}", b, (-1.2, Y0 - 1 + hh / 2 - 0.5, zp + 0.5), (2.4, fh, 7.5), "hijau_muda" if i % 2 else "biru_muda", pola="burung", warna2="teal", t=0.5)
    m.cube("perut_muda", "badan0", (-4.5, Y0 - 1 - 10.4, 0), (9, 1.6, 17), "putih", pola="sisik")
    # sirip ekor kipas
    zend, ye = 9 * len(bs), Y0 - 1
    for k, a in enumerate((-60, -36, -12, 12, 36, 60)):
        b = f"kipas{k}"
        m.bone(b, bs[-1], (0, ye, zend), (a, 0, 0))
        m.cube(b, b, (-1.2, ye - 3.2, zend - 1), (2.4, 6.4, 15 - abs(a) * 0.05), "hijau_muda" if k % 2 else "teal", pola="burung", warna2="biru", t=0.4)
        m.cube(b + "u", b, (-1.2, ye - 4.2, zend + 12.5), (2.4, 8.4, 5), "perak" if k % 2 else "biru_muda", pola="burung", warna2="teal", t=0.3)
    # kaki depan kuda ditekuk (berenang), telapak bersirip selaput
    for sg in (-1, 1):
        px, pz, y1 = sg * 6.5, -9, Y0 - 10
        m.bone(f"kd{sg}_paha", "root", (px, y1, pz), (-40, 0, 0))
        m.cube(f"kd{sg}_paha", f"kd{sg}_paha", (px - 3.2, y1 - 10, pz - 3.8), (6.4, 11, 7.6), T, pola="sisik")
        m.bone(f"kd{sg}_betis", f"kd{sg}_paha", (px, y1 - 9, pz), (75, 0, 0))
        m.cube(f"kd{sg}_betis", f"kd{sg}_betis", (px - 2.6, y1 - 19, pz - 3), (5.2, 11, 6), T2, pola="sisik")
        m.bone(f"kd{sg}_kaki", f"kd{sg}_betis", (px, y1 - 18, pz), (-40, 0, 0))
        m.cube(f"kd{sg}_kaki", f"kd{sg}_kaki", (px - 3, y1 - 22, pz - 4.5), (6, 5, 9), T, pola="sisik")
        m.cube(f"kd{sg}_selaput", f"kd{sg}_kaki", (px - 6, y1 - 22.6, pz - 14), (12, 1.2, 11), "hijau_muda", pola="burung", warna2="biru_muda", t=0.5)
        for j in range(3):
            m.cube(f"kd{sg}_jari{j}", f"kd{sg}_kaki", (px - 5 + j * 4.2, y1 - 22.2, pz - 15), (1.4, 1, 6), "teal")
        m.bone(f"sirip_dada{sg}", "root", (sg * 9, Y0 + 2, -8), (0, 0, -sg * 28))
        for j in range(3):
            m.cube(f"sirip_dada{sg}_{j}", f"sirip_dada{sg}", (sg * 9 - (0 if sg > 0 else 6 + j * 3), Y0 + 2 - j * 2.5, -8 + j * 3), (6 + j * 3, 1.4, 8 - j), "hijau_muda" if j % 2 else "biru_muda", pola="burung", warna2="perak", t=0.5)
    return m


# ------------------------------------------------------------------ CHARYBDIS
def charybdis():
    m = Mob("charybdis")
    N = 32
    for k in range(N):
        m.bone(f"sek{k}", "root", (0, 0, 0), (0, 360.0 * k / N, 0))
    YM = 8
    m.bone("mulut", "root", (0, YM, 0), (18, 0, 0))
    NM = 32
    for k in range(NM):
        m.bone(f"msek{k}", "mulut", (0, YM, 0), (0, 360.0 * k / NM, 0))
    # cincin ombak datar berundak, gradasi biru -> teal -> putih buih
    cin = [(42, 7, 9, "biru", "teal", 0.2), (35, 7.5, 7, "teal", "biru", 0.5), (28.5, 7, 5, "teal", "biru_muda", 0.5),
           (22, 6, 3.5, "biru_muda", "putih", 0.4)]
    for r, (Rc, tb, top, mat, mat2, t) in enumerate(cin):
        for k in range(N):
            arc = 2 * (Rc + tb / 2) * math.tan(math.pi / N) * 1.04
            m.cube(f"cin{r}_{k}", f"sek{k}", (-arc / 2, 0, -Rc - tb / 2), (arc, top, tb), mat, pola="sisik", warna2=mat2, t=t)
            if (k + r) % 3 == 0:
                m.cube(f"buih{r}_{k}", f"sek{k}", (-arc * 0.35, top, -Rc - tb * 0.3), (arc * 0.7, 1.6, tb * 0.6), "putih")
    # bibir mulut: cincin putih buih + lantai gelap (bone mulut, miring ke depan)
    Rb, tb = 16.5, 5
    for k in range(NM):
        arc = 2 * (Rb + tb / 2) * math.tan(math.pi / NM) * 1.04
        m.cube(f"bibir{k}", f"msek{k}", (-arc / 2, YM - 3, -Rb - tb / 2), (arc, 6, tb), "putih" if k % 2 else "biru_muda", pola="sisik")
    m.cube("lantai1", "mulut", (-12, YM - 2.5, -12), (24, 2, 24), "hitam")
    m.bone("lantai_b", "mulut", (0, YM, 0), (0, 45, 0))
    m.cube("lantai2", "lantai_b", (-12, YM - 2.5, -12), (24, 2, 24), "hitam")
    m.cube("tenggorokan", "mulut", (-6, YM - 6, -6), (12, 4, 12), "hitam")
    # lidah merah menjulur ke depan melewati bibir
    m.bone("lidah0", "mulut", (0, YM - 0.5, 10), (-6, 0, 0))
    m.cube("lidah0", "lidah0", (-5, YM - 0.5, -10), (10, 2.2, 21), "merah", pola="otot")
    m.bone("lidah1", "lidah0", (0, YM - 0.5, -10), (38, 0, 0))
    m.cube("lidah1", "lidah1", (-4.6, YM - 0.5, -23), (9.2, 2.2, 14), "merah", pola="otot")
    m.cube("lidah_belah", "lidah1", (-0.6, YM - 0.5, -25), (1.2, 2.2, 3), "hitam")
    # lingkaran gigi tulang besar di tepi lubang (miring ke dalam)
    NG = 16
    for k in range(NG):
        m.bone(f"gb{k}", "mulut", (0, YM, 0), (0, 360.0 * k / NG, 0))
        m.bone(f"gigi{k}", f"gb{k}", (0, YM + 3, -15.5), (-5, 0, 0))
        hh = 19 if k % 2 == 0 else 14
        m.cube(f"gigi{k}", f"gigi{k}", (-2.1, YM + 3, -18.2), (4.2, hh, 4), "tulang", pola="tulang")
        m.cube(f"gigi_ujung{k}", f"gigi{k}", (-1.3, YM + 3 + hh, -17.8), (2.6, 4, 2.8), "tulang", pola="tulang")
    # tentakel besar berruas keluar dari pusaran, ujung melengkung
    for i, ang in enumerate((25, 95, 160, 230, 300)):
        tb_ = f"tb{i}"
        m.bone(tb_, "root", (0, 0, 0), (0, ang, 0))
        L = 11 + (i % 2)
        ruas_y(m, f"te{i}_", tb_, 0, 3, -40, 6, L, 10, 4.5, (6, 8, 14, 22, 30, 36), (0,) * 6, "ungu", warna2="biru", pola="sedotan")
    return m


# ------------------------------------------------------------------ HARPI
def sayap_harpi(m, sg, parent, sx, sy, sz, rz1=30, rz2=14):
    s = f"s{sg}"
    b1, b2 = f"sayap_{s}", f"sayap2_{s}"
    A1, A2 = 15, 12
    m.bone(b1, parent, (sg * sx, sy, sz), (0, 0, sg * rz1))
    m.cube(f"lengan_{s}", b1, (sg * sx - (0 if sg > 0 else A1), sy - 2.5, sz - 3), (A1, 5, 6), "kulit", pola="otot")
    for k in range(3):     # bulu sekunder: pelat terpisah berjarak, menggantung dari lengan, berundak
        xc = sx + 2.4 + k * 5.2
        fb = f"fi{s}{k}"
        m.bone(fb, b1, (sg * xc, sy - 2.5, sz), (-6, 0, -sg * (4 * k)))
        m.cube(fb, fb, (sg * xc - 2, sy - 2.5 - (15 - k * 1.5), sz - 0.6 - k * 0.5), (4, 15 - k * 1.5, 1.3), "coklat", pola="burung", warna2="coklat_tua", t=0.2 + 0.1 * k)
        m.cube(fb + "c", fb, (sg * xc - 2.3, sy - 2.5 - 7, sz + 0.9 - k * 0.5), (4.6, 7, 1.3), "coklat_tua", pola="burung")
    xo = sx + A1
    m.bone(b2, b1, (sg * xo, sy, sz), (0, 0, sg * rz2))
    m.cube(f"lengan2_{s}", b2, (sg * xo - (0 if sg > 0 else A2), sy - 2, sz - 2.5), (A2, 4, 5), "kulit", pola="otot")
    m.cube(f"cakar_{s}", b2, (sg * (xo + A2) - (0 if sg > 0 else 2.5), sy - 2, sz - 2.2), (2.5, 3, 4.4), "tulang", pola="tulang")
    for k in range(4):     # bulu primer: lebih panjang, mengipas
        xc = xo + 1.8 + k * 5.0
        fb = f"fo{s}{k}"
        m.bone(fb, b2, (sg * xc, sy - 2, sz), (-6, 0, -sg * (6 + 7 * k)))
        m.cube(fb, fb, (sg * xc - 1.9, sy - 2 - (24 - k * 2), sz - 0.6 - k * 0.5), (3.8, 24 - k * 2, 1.3), "coklat", pola="burung", warna2="coklat_tua", t=0.5 + 0.1 * k)
        m.cube(fb + "c", fb, (sg * xc - 2.2, sy - 2 - 9, sz + 0.9 - k * 0.5), (4.4, 9, 1.3), "coklat_tua", pola="burung")


def harpi():
    m = Mob("harpi")
    # torso & kepala diperbesar
    m.cube("pinggul", "root", (-9, 28, -5.5), (18, 9, 11), "coklat_tua", pola="bulu")
    m.cube("bulu_paha", "root", (-10, 24, -4.5), (20, 6, 9), "coklat", pola="burung", warna2="coklat_tua", t=0.4)
    m.cube("perut", "root", (-7.5, 36, -5), (15, 10, 10), "kulit", pola="otot")
    m.bone("dada", "root", (0, 46, 0), (6, 0, 0))
    m.cube("dada", "dada", (-9.5, 46, -6), (19, 15, 12), "kulit", pola="otot")
    m.cube("dada_bulu", "dada", (-10, 45, -6.8), (20, 6, 13.6), "coklat", pola="burung", warna2="coklat_tua", t=0.3)
    m.cube("bulu_kerah", "dada", (-8, 59.5, -5.5), (16, 3, 11), "coklat", pola="bulu")
    m.cube("punggung_bulu", "dada", (-8, 46, 4), (16, 14, 3), "coklat_tua", pola="burung")
    m.bone("kepala", "dada", (0, 60, 0), (-4, 0, 0))
    m.cube("leher", "kepala", (-3.5, 59, -3.5), (7, 5, 7), "kulit")
    m.cube("kepala", "kepala", (-6.5, 62, -7), (13, 13, 13), "kulit", pola="otot")
    m.cube("dagu", "kepala", (-4, 61, -8), (8, 2, 5), "kulit")
    m.cube("hidung", "kepala", (-1.2, 65, -8.2), (2.4, 3.4, 1.6), "kulit")
    m.cube("mulut", "kepala", (-3, 63.4, -7.8), (6, 1.2, 1), "daging")
    for sg in (-1, 1):
        m.cube(f"taring{sg}", "kepala", (sg * 2 - 0.6, 62, -7.8), (1.2, 2, 1), "tulang")
        m.cube(f"mata{sg}", "kepala", (sg * 3.4 - 1.1, 68, -7.8), (2.2, 2, 1.2), "mata_emas")
        m.cube(f"alis{sg}", "kepala", (sg * 3.4 - 1.6, 70, -7.8), (3.2, 0.9, 1.2), "hitam")
        m.cube(f"telinga{sg}", "kepala", (sg * 6.8 - (0.5 if sg > 0 else 1.5), 66, -2), (2, 5, 3), "kulit")
    # rambut liar
    m.cube("rambut_atas", "kepala", (-7.2, 74, -7.4), (14.4, 4, 14.8), "hitam", pola="bulu")
    m.cube("rambut_belakang", "kepala", (-7.2, 56, 5), (14.4, 20, 4), "hitam", pola="bulu")
    m.cube("rambut_sisi_k", "kepala", (-8, 60, -3), (2, 14, 6), "hitam", pola="bulu")
    m.cube("rambut_sisi_n", "kepala", (6, 60, -3), (2, 14, 6), "hitam", pola="bulu")
    hs = ((-6, 55, -6), (-3.5, 30, -12), (-1.5, 12, -18), (1.5, -12, -18), (3.5, -30, -12), (6, -55, -6), (0, 0, -34))
    for i, (hx, rz, rx) in enumerate(hs):
        b = f"rambut{i}"
        m.bone(b, "kepala", (hx, 77, 0), (rx, 0, rz))
        m.cube(b, b, (hx - 2, 76, -2), (4, 9, 4), "hitam", pola="bulu")
        b2 = b + "b"
        m.bone(b2, b, (hx, 85, 0), (-18, 0, rz * 0.5))
        m.cube(b2, b2, (hx - 1.5, 84, -1.5), (3, 8, 3), "abu_gelap", pola="bulu")
        b3 = b + "c"
        m.bone(b3, b2, (hx, 92, 0), (-22, 0, rz * 0.4))
        m.cube(b3, b3, (hx - 1, 91, -1), (2, 6, 2), "abu", pola="bulu")
    for sg in (-1, 1):
        sayap_harpi(m, sg, "dada", 9, 58, 3)
    # kaki burung besar bercakar
    for sg in (-1, 1):
        nm, px, pz = f"kk{sg}", sg * 5.5, 0
        m.bone(f"{nm}_paha", "root", (px, 30, pz), (16, 0, 0))
        m.cube(f"{nm}_paha", f"{nm}_paha", (px - 3.8, 18, pz - 4), (7.6, 13, 8), "coklat_tua", pola="burung", warna2="coklat", t=0.4)
        m.bone(f"{nm}_betis", f"{nm}_paha", (px, 18, pz), (-32, 0, 0))
        m.cube(f"{nm}_betis", f"{nm}_betis", (px - 2.6, 7, pz - 2.6), (5.2, 12, 5.2), "kulit", pola="sisik")
        m.bone(f"{nm}_kaki", f"{nm}_betis", (px, 7, pz), (16, 0, 0))
        m.cube(f"{nm}_tapak", f"{nm}_kaki", (px - 3, 0, pz - 3), (6, 8, 6), "kulit", pola="sisik")
        for j, dx in enumerate((-4.6, 0, 4.6)):
            m.cube(f"{nm}_jari{j}", f"{nm}_kaki", (px + dx - 1.9, 0, pz - 15), (3.8, 3.4, 13), "kulit", pola="sisik")
            m.bone(f"{nm}_ck{j}", f"{nm}_kaki", (px + dx, 1.5, pz - 15), (38, 0, 0))
            m.cube(f"{nm}_cakar{j}", f"{nm}_ck{j}", (px + dx - 1.6, 0, pz - 21.5), (3.2, 3.2, 7), "tulang", pola="tulang")
        m.cube(f"{nm}_jari_b", f"{nm}_kaki", (px - 1.9, 0, pz + 2), (3.8, 3.4, 6), "kulit", pola="sisik")
        m.bone(f"{nm}_ckb", f"{nm}_kaki", (px, 1.5, pz + 8), (-38, 0, 0))
        m.cube(f"{nm}_cakar_b", f"{nm}_ckb", (px - 1.6, 0, pz + 8), (3.2, 3.2, 6), "tulang", pola="tulang")
    for i, sudut in enumerate((-22, 0, 22)):
        b = f"ekor{i}"
        m.bone(b, "root", (0, 30, 5), (62, sudut, 0))
        m.cube(b, b, (-2.2, 14, 4), (4.4, 17, 3), "coklat", pola="burung", warna2="coklat_tua", t=0.4)
    return m


# ------------------------------------------------------------------ LADON
def ladon():
    m = Mob("ladon")
    # gelung naga emas: 2,25 putaran spiral dari kubus, selang-seling emas / hijau
    per = 18
    n = int(per * 2.4)
    gelung(m, "g", n, per, 31, 17, 0, 13.5, 10, 12.5, lambda k: "hijau" if k % 6 == 5 else "emas", ang0=200, taper=0.1)
    top = 13.5 * n / per + 6
    m.cube("hub", "root", (-9, top - 8, -9), (18, 8, 18), "emas", pola="sisik")
    # tujuh leher berruas dari tengah gelung, mengipas ke segala arah, kepala bertanduk
    cfg = [(0, 8, 4, 12, 15, 11, 4), (50, 26, 12, -10, 13, 10, 3), (-50, 26, 12, -10, 13, 10, 3), (105, 32, 14, -8, 12, 9.5, 3),
           (-105, 32, 14, -8, 12, 9.5, 3), (160, 36, 16, -4, 11, 9, 3), (-160, 36, 16, -4, 11, 9, 3)]
    for i, (ang, r1, r2, r3, L, w0, ns) in enumerate(cfg):
        pb = f"pl{i}"
        m.bone(pb, "root", (0, top - 4, 0), (0, ang, 0))
        w0 = w0 - i * 0.15
        rr = (r1, r2, r3, 0)[:ns] if ns == 3 else (r1, r2, r3 * 0.5, r3)
        end, yt = ruas_y(m, f"n{i}_", pb, 0, top - 4, 0, ns, L, w0, w0 * 0.72, rr, (0,) * ns, "emas")
        s = 1.0 if i == 0 else 0.82
        kepala(m, f"h{i}", end, 0, yt - 1, 2, s, "hijau", "hijau_muda", "mata_merah", tanduk="emas", rot=(30, 0, 0), tanduk_h=8)
    return m


# ------------------------------------------------------------------ PYTHON
def python():
    m = Mob("python")
    per = 14
    n = int(per * 2.2)
    gelung(m, "g", n, per, 33, 17, 0, 15, 14, 15, lambda k: "coklat_tua" if k % 4 == 0 else "hijau_tua", ang0=160, taper=0.22)
    top = 15 * n / per + 8
    m.cube("hub", "root", (-9, top - 7, -9), (18, 7, 18), "hijau_tua", pola="sisik")
    end, yt = ruas_y(m, "leher", "root", 0, top - 4, 0, 6, 11, 16, 11, (-14, -10, -2, 12, 14, 12), (0,) * 6, "hijau", warna2="hijau_tua")
    for i in range(3):
        m.cube(f"belang{i}", f"leher{i + 1}", (-4, top - 4 + (i + 1) * 11 + 2, -9), (8, 3, 1.5), "kuning", pola="sisik")
    kepala(m, "py", end, 0, yt - 2, 3, 1.8, "hijau", "hijau_muda", "mata_emas", tanduk=None, rot=(-6, 0, 0), taring=True, rahang_buka=26)
    return m


# ------------------------------------------------------------------ PYTHON versi ruas (plugin: beberapa entity saling mengikuti)
# Ukuran seragam: ruas & ekor-pangkal 14 (lebar x) x 12 (tinggi y) x 12 (panjang z). Origin = tengah dasar; depan = -z.
def _penampang(m, nm, z0, z1, w, h, mats_atas, mat_samping, mat_perut, bone="root"):
    """Penampang segi delapan dari 4 kubus: perut terang, dua sisi, punggung. mats_atas/mat_samping bisa beda tiap bagian z."""
    L = z1 - z0
    bw = w * 0.64
    sw = w
    m.cube(f"{nm}_perut", bone, (-bw / 2, 0, z0), (bw, h * 0.25, L), mat_perut, pola="sisik")
    m.cube(f"{nm}_sisi", bone, (-sw / 2, h * 0.25, z0), (sw, h * 0.45, L), mat_samping, pola="sisik")
    tw = w * 0.72
    m.cube(f"{nm}_atas", bone, (-tw / 2, h * 0.70, z0), (tw, h * 0.30, L), mats_atas, pola="sisik")


def python_ruas():
    m = Mob("python_ruas")
    for j, (a, b) in enumerate(((-6, -2), (-2, 2), (2, 6))):
        bercak = j == 1
        _penampang(m, f"r{j}", a, b, 14, 12, "coklat_tua" if bercak else "hijau_tua", "coklat" if bercak else "hijau", "pasir")
    return m


def python_ekor():
    m = Mob("python_ekor")
    ukuran = ((14, 12), (10.5, 9), (7.5, 6.4), (4.8, 4))
    for j, (w, h) in enumerate(ukuran):
        a = -6 + 3 * j
        _penampang(m, f"e{j}", a, a + 3, w, h, "hijau_tua" if j % 2 == 0 else "coklat_tua", "hijau" if j % 2 == 0 else "coklat", "pasir")
    return m


def python_kepala():
    m = Mob("python_kepala")
    # leher pendek (penampang sama dgn ruas: 14 x 12) z=+2..+10 menyambung ke ruas pertama di z=+10
    for j, (a, b) in enumerate(((2, 6), (6, 10))):
        _penampang(m, f"lh{j}", a, b, 14, 12, "hijau_tua", "hijau", "pasir")
    m.cube("tengkorak", "root", (-9, 0, -10), (18, 14, 12), "hijau", pola="sisik")
    m.cube("alis", "root", (-9.4, 11.5, -10.6), (18.8, 3, 4), "hijau_tua", pola="sisik")
    m.cube("moncong", "root", (-6, 5, -22), (12, 6.5, 12), "hijau_muda", pola="sisik")
    m.cube("moncong_ujung", "root", (-5, 5.5, -24), (10, 5.5, 2.5), "hijau_muda", pola="sisik")
    m.cube("pelipis", "root", (-9.4, 3, -9), (18.8, 4, 8), "hijau", pola="sisik")
    m.bone("rahang", "root", (0, 5, -9), (20, 0, 0))
    m.cube("rahang", "rahang", (-5.2, 1.6, -21.5), (10.4, 3.4, 12.5), "hijau_muda", pola="sisik")
    m.cube("rahang_pangkal", "rahang", (-8, 1, -10), (16, 4, 9), "hijau", pola="sisik")
    m.cube("lidah", "rahang", (-0.8, 3.4, -30), (1.6, 0.9, 9), "merah")
    m.cube("lidah_k", "rahang", (-2.2, 3.4, -33), (1.4, 0.9, 4), "merah")
    m.cube("lidah_n", "rahang", (0.8, 3.4, -33), (1.4, 0.9, 4), "merah")
    for sg in (-1, 1):
        m.cube(f"taring_atas{sg}", "root", (sg * 3.6 - 0.9, 1.3, -21), (1.8, 4.2, 1.8), "tulang")
        m.cube(f"taring_bawah{sg}", "rahang", (sg * 4 - 0.7, 4.8, -20.6), (1.4, 3.2, 1.4), "tulang")
        m.cube(f"mata{sg}", "root", (sg * 7.4 - (1.2 if sg > 0 else 1.4), 8.6, -10.9), (2.6, 3, 1.6), "mata_emas")
        m.cube(f"lubang_hidung{sg}", "root", (sg * 2.4 - 0.9, 10.2, -24.3), (1.8, 1.4, 1.8), "hitam")
    return m


CAT = {"hippocampus": hippocampus, "charybdis": charybdis, "harpi": harpi, "ladon": ladon, "python": python,
       "python_kepala": python_kepala, "python_ruas": python_ruas, "python_ekor": python_ekor}

TAMPAK = (("depan", -32, 14), ("sisi", -78, 12), ("belakang", 150, 14), ("atas", -32, 55))

if __name__ == "__main__":
    for nm in (sys.argv[1:] or CAT):
        asal, tujuan = os.path.join(OUT_ROOT, nm), os.path.join(OUT_ROOT, "_v05", nm)
        if os.path.isdir(asal) and not os.path.exists(tujuan):
            os.makedirs(os.path.dirname(tujuan), exist_ok=True)
            shutil.copytree(asal, tujuan)
        bangun_dan_render(CAT[nm](), nm, tampak=TAMPAK)
