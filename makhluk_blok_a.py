"""Makhluk mitologi kelompok A (gaya Minotaur: kubus besar + tulang berengsel): banteng_kreta, singa_nemea, kimera,
rusa_kerynea, kentaur, sphinx.  Pemakaian: cd scripts && ../.venv/bin/python makhluk_blok_a.py [nama ...]"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobkit import Mob, bangun_dan_render
from makhluk_blok import kaki


def sx(sg, a, w):
    """Origin x kubus yang membentang dari sg*a sampai sg*(a+w) (cermin kiri-kanan)."""
    return a if sg > 0 else -(a + w)


# ------------------------------------------------------------------ banteng kreta
def banteng_kreta():
    m = Mob("banteng_kreta")
    m.cube("pinggul", "root", (-9.5, 22, 6), (19, 19, 15), "putih", pola="bulu")
    m.cube("perut", "root", (-9.5, 21.5, -8), (19, 19, 15), "putih", pola="bulu")
    m.bone("dada", "root", (0, 30, -10), (3, 0, 0))
    m.cube("dada", "dada", (-11, 20, -25), (22, 24, 17), "putih", pola="bulu")
    m.cube("punuk", "dada", (-7.5, 43, -23), (15, 6, 13), "putih", pola="bulu")
    m.cube("gelambir", "dada", (-4, 12, -26), (8, 9, 7), "perak", pola="bulu")
    # leher tebal turun ke depan, lalu kepala menunduk sedikit
    m.bone("leher", "dada", (0, 34, -22), (62, 0, 0))
    m.cube("leher", "leher", (-8, 32, -30), (16, 17, 15), "putih", pola="bulu")
    m.bone("kepala", "leher", (0, 47, -24), (-62, 0, 0))
    m.cube("tengkorak", "kepala", (-6.5, 42, -37), (13, 13, 13), "putih", pola="bulu")
    m.cube("moncong", "kepala", (-5.5, 40, -46), (11, 10, 10), "perak", pola="bulu")
    m.cube("hidung", "kepala", (-5, 40.5, -46.8), (10, 4, 1.8), "kulit")
    m.cube("dahi", "kepala", (-4, 55, -36), (8, 2.5, 8), "perak", pola="bulu")
    # cincin hidung emas
    m.cube("cincin_a", "kepala", (-2.6, 36, -46.5), (1.2, 5, 1.2), "emas", pola="logam")
    m.cube("cincin_b", "kepala", (1.4, 36, -46.5), (1.2, 5, 1.2), "emas", pola="logam")
    m.cube("cincin_c", "kepala", (-2.6, 35, -46.5), (5.2, 1.3, 1.2), "emas", pola="logam")
    m.bone("rahang", "kepala", (0, 42, -38), (8, 0, 0))
    m.cube("rahang_bawah", "rahang", (-4, 38.5, -45), (8, 3, 8), "perak", pola="bulu")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 6.8 - 0.9 if sg > 0 else -7.7, 49, -36), (1.6, 2.2, 3), "mata_emas")
        m.cube(f"telinga{sg}", "kepala", (sx(sg, 6.5, 6), 51, -31), (6, 3, 3), "putih", pola="bulu")
        m.cube(f"telinga_dlm{sg}", "kepala", (sx(sg, 8, 3), 51.3, -30.7), (3, 2.4, 3.4), "kulit")
        # tanduk lebar: mendatar, naik serong, lalu melengkung ke depan
        m.cube(f"tanduk1{sg}", "kepala", (sx(sg, 6.5, 7), 52, -35), (7, 3.5, 3.5), "tulang", pola="tulang")
        m.bone(f"tanduk2{sg}", "kepala", (sg * 13.5, 53.7, -33.3), (0, 0, sg * 34))
        m.cube(f"tanduk2{sg}", f"tanduk2{sg}", (sx(sg, 13.5, 7), 52, -35), (7, 3.2, 3.2), "tulang", pola="tulang")
        m.bone(f"tanduk3{sg}", f"tanduk2{sg}", (sg * 19, 53.7, -33.3), (0, 0, sg * 24))
        m.cube(f"tanduk3{sg}", f"tanduk3{sg}", (sx(sg, 19, 6.5), 52.2, -34.8), (6.5, 2.8, 2.8), "tulang", pola="tulang")
        m.bone(f"tanduk4{sg}", f"tanduk3{sg}", (sg * 24.5, 53.7, -33.3), (-40, 0, sg * 8))
        m.cube(f"tanduk4{sg}", f"tanduk4{sg}", (sx(sg, 24.5, 5), 52.4, -34.6), (5, 2.4, 2.4), "tulang", pola="tulang")
    for sg in (-1, 1):
        kaki(m, f"kd{sg}", sg, sg * 7.5, -15, 24, "putih", "abu_gelap", -6, 12, -6, lebar=8, tebal=9, atas=12, bawah=10)
        kaki(m, f"kb{sg}", sg, sg * 7.5, 14, 27, "putih", "abu_gelap", -18, 32, -14, lebar=8.5, tebal=10, atas=13, bawah=11)
    m.bone("ekor1", "root", (0, 40, 21), (16, 0, 0))
    m.cube("ekor1", "ekor1", (-1.5, 26, 20), (3, 14, 3), "putih", pola="bulu")
    m.bone("ekor2", "ekor1", (0, 26, 21), (10, 0, 0))
    m.cube("ekor2", "ekor2", (-1.3, 14, 20), (2.6, 12.5, 2.6), "putih", pola="bulu")
    m.cube("ekor_jumbai", "ekor2", (-2.8, 6, 19), (5.6, 9, 5), "perak", pola="bulu")
    m.cube("kalung", "dada", (-11.5, 30, -26), (23, 2.5, 3), "emas", pola="logam")
    return m


# ------------------------------------------------------------------ pembantu singa
def badan_singa(m, mat, perut, kuku, pola="bulu"):
    m.bone("dada", "root", (0, 28, -8), (4, 0, 0))
    m.cube("pinggul", "root", (-8.5, 20, 5), (17, 17, 16), mat, pola=pola)
    m.cube("perut", "root", (-9, 19.5, -7), (18, 17, 13), perut, pola=pola)
    m.cube("dada", "dada", (-10.5, 19, -24), (21, 21, 17), mat, pola=pola)
    for sg in (-1, 1):
        kaki(m, f"kd{sg}", sg, sg * 7.5, -15, 25, mat, kuku, -6, 12, -6, lebar=8, tebal=9, atas=12, bawah=11, pola=pola)
        kaki(m, f"kb{sg}", sg, sg * 7.5, 14, 26, mat, kuku, -24, 38, -14, lebar=8.5, tebal=10, atas=13, bawah=11, pola=pola)


def kepala_singa(m, par, awalan, hy, hz, mat, moncong, surai, surai2, s=1.0, api=False):
    """Kepala singa: tengkorak 13x13x12 mulai (hy, hz). par = tulang induk; membuat tulang kepala+rahang."""
    b, r = f"{awalan}kepala", f"{awalan}rahang"
    m.bone(b, par, (0, hy + 5, hz + 12), (0, 0, 0))
    m.cube(f"{awalan}tengkorak", b, (-6.5, hy, hz), (13, 13, 12), mat, pola="bulu")
    m.cube(f"{awalan}moncong", b, (-4.5, hy, hz - 6.5), (9, 7.5, 7), moncong, pola="bulu")
    m.cube(f"{awalan}hidung", b, (-2.4, hy + 5.6, hz - 7.2), (4.8, 2.6, 1.6), "hitam")
    m.cube(f"{awalan}dahi", b, (-3, hy + 12.5, hz + 1), (6, 2, 8), surai2, pola="bulu")
    m.bone(r, b, (0, hy + 2, hz + 1), (14, 0, 0))
    m.cube(f"{awalan}rahang_bawah", r, (-3.6, hy - 2.5, hz - 6), (7.2, 3, 8), moncong, pola="bulu")
    if api:
        for i, (dy, dz, w) in enumerate(((0, 0, 4), (1.5, -4, 3.4), (3, -8, 2.6))):
            m.cube(f"{awalan}api{i}", r, (-w / 2, hy + 1 + dy - 1.5, hz - 7.5 + dz - 2), (w, 3 + i, 4), "api_merah" if i != 1 else "api_kuning", pola="api")
    for sg in (-1, 1):
        m.cube(f"{awalan}mata{sg}", b, (sg * 4.3 - 1.2, hy + 8, hz - 0.6), (2.4, 2, 1.2), "mata_emas")
        m.cube(f"{awalan}alis{sg}", b, (sg * 4.3 - 1.7, hy + 10, hz - 0.8), (3.4, 1.3, 1.2), "coklat_tua")
        m.cube(f"{awalan}telinga{sg}", b, (sg * 5.4 - 1.5, hy + 13, hz + 7), (3, 3, 2.5), mat, pola="bulu")
        m.cube(f"{awalan}taring{sg}", r, (sg * 2.5 - 0.65, hy - 0.2, hz - 5), (1.3, 3.5, 1.3), "tulang")
        m.cube(f"{awalan}taring_atas{sg}", b, (sg * 3.2 - 0.65, hy - 2.8, hz - 5.4), (1.3, 3.6, 1.3), "tulang")
    # surai berlapis: lapis belakang besar & gelap, lapis depan membingkai wajah
    t = s
    m.cube(f"{awalan}surai_blk", b, (-7 - 8 * t, hy - 6 * t, hz + 8), (14 + 16 * t, 13 + 14 * t, 6), surai, pola="bulu")
    m.cube(f"{awalan}surai_blk2", b, (-5 - 5 * t, hy - 3 * t, hz + 14), (10 + 10 * t, 9 + 12 * t, 3), surai, pola="bulu")
    m.cube(f"{awalan}surai_atas", b, (-7 - 3 * t, hy + 13, hz + 2.5), (14 + 6 * t, 2 + 3 * t, 10), surai2, pola="bulu")
    m.cube(f"{awalan}surai_bawah", b, (-6 - 2 * t, hy - 4 * t - 1, hz + 3), (12 + 4 * t, 3 + 3 * t, 9), surai2, pola="bulu")
    for sg in (-1, 1):
        m.cube(f"{awalan}surai_pipi{sg}", b, (sx(sg, 6.3, 2 + 4 * t), hy - 1.5 * t, hz + 2.5), (2 + 4 * t, 12 + 3 * t, 9), surai2, pola="bulu")
    return b, r


def ekor_singa(m, mat, jumbai, n=3):
    m.bone("ekor1", "root", (0, 30, 20), (28, 0, 0))
    m.cube("ekor1", "ekor1", (-1.8, 28, 20), (3.6, 3.6, 10), mat, pola="bulu")
    m.bone("ekor2", "ekor1", (0, 30, 30), (-12, 0, 0))
    m.cube("ekor2", "ekor2", (-1.6, 28, 30), (3.2, 3.2, 10), mat, pola="bulu")
    m.bone("ekor3", "ekor2", (0, 30, 40), (-22, 0, 0))
    m.cube("ekor3", "ekor3", (-3.2, 27, 40), (6.4, 6.4, 9), jumbai, pola="bulu")


# ------------------------------------------------------------------ singa nemea
def singa_nemea():
    m = Mob("singa_nemea")
    badan_singa(m, "emas", "pasir", "coklat_tua")
    m.cube("surai_punggung", "dada", (-8, 40, -20), (16, 5, 18), "coklat_tua", pola="bulu")
    m.cube("surai_dada", "dada", (-8, 20, -27), (16, 12, 5), "coklat_tua", pola="bulu")
    m.bone("leher", "dada", (0, 34, -20), (-12, 0, 0))
    m.cube("leher", "leher", (-8, 30, -30), (16, 14, 14), "coklat", pola="bulu")
    m.bone("kepala_b", "leher", (0, 40, -28), (14, 0, 0))
    kepala_singa(m, "kepala_b", "", 33, -43, "emas", "pasir", "coklat_tua", "coklat", s=1.0)
    ekor_singa(m, "emas", "coklat_tua")
    # cakar emas -> sabuk emas kecil tak perlu; kalung gigi
    return m


# ------------------------------------------------------------------ kimera
def kimera():
    m = Mob("kimera")
    badan_singa(m, "pasir", "putih", "coklat_tua")
    m.cube("punggung", "dada", (-6, 40, -16), (12, 4, 30), "coklat", pola="bulu")
    m.bone("leher", "dada", (0, 34, -20), (-10, 0, 0))
    m.cube("leher", "leher", (-6.5, 30, -29), (13, 13, 12), "pasir", pola="bulu")
    m.bone("kepala_b", "leher", (0, 40, -26), (12, 0, 0))
    kepala_singa(m, "kepala_b", "", 33, -41, "pasir", "putih", "coklat", "coklat_tua", s=0.5, api=True)
    # kepala kambing tumbuh dari punggung
    m.bone("leher_k", "dada", (0, 40, -6), (20, 0, 0))
    m.cube("leher_k", "leher_k", (-4, 38, -10), (8, 12, 8), "putih", pola="bulu")
    m.bone("kepala_k", "leher_k", (0, 50, -6), (-24, 0, 0))
    m.cube("tengkorak_k", "kepala_k", (-4, 48, -15), (8, 8, 10), "putih", pola="bulu")
    m.cube("moncong_k", "kepala_k", (-3, 46.5, -21), (6, 5.5, 7), "abu", pola="bulu")
    m.cube("hidung_k", "kepala_k", (-2.4, 49, -21.6), (4.8, 2, 1.2), "hitam")
    m.cube("jenggot", "kepala_k", (-1.3, 42, -20), (2.6, 5, 2.4), "putih", pola="bulu")
    for sg in (-1, 1):
        m.cube(f"mata_k{sg}", "kepala_k", (sg * 4 - 0.5 if sg > 0 else -4.5, 53, -14.6), (1, 1.6, 1.2), "mata_emas")
        m.cube(f"telinga_k{sg}", "kepala_k", (sx(sg, 4, 5), 52, -9), (5, 2, 3), "putih", pola="bulu")
        m.cube(f"tanduk_k1{sg}", "kepala_k", (sg * 2.5 - 1.1, 56, -9.5), (2.2, 5, 2.2), "tulang", pola="tulang")
        m.bone(f"tanduk_k2{sg}", "kepala_k", (sg * 2.5, 61, -8.4), (-40, 0, sg * 10))
        m.cube(f"tanduk_k2{sg}", f"tanduk_k2{sg}", (sg * 2.5 - 1, 60.5, -9.5), (2, 5, 2), "tulang", pola="tulang")
        m.bone(f"tanduk_k3{sg}", f"tanduk_k2{sg}", (sg * 2.5, 65.5, -8.4), (-40, 0, sg * 8))
        m.cube(f"tanduk_k3{sg}", f"tanduk_k3{sg}", (sg * 2.5 - 0.8, 65, -9.2), (1.6, 4.5, 1.6), "tulang", pola="tulang")
    # sayap kecil
    for sg in (-1, 1):
        s = f"s{sg}"
        m.bone(f"sayap{s}", "dada", (sg * 7, 40, -4), (0, 0, sg * 50))
        m.cube(f"lengan{s}", f"sayap{s}", (sx(sg, 7, 12), 38.5, -6), (12, 4, 5), "coklat", pola="bulu")
        for k in range(4):
            m.cube(f"bulu{s}{k}", f"sayap{s}", (sx(sg, 8 + k * 5, 5), 38.5 - k * 0.6, -3 + k * 2), (5, 2.2, 20 - k * 2.5), "perunggu", pola="burung", warna2="coklat_tua", t=0.2 + 0.2 * k)
    # ekor ular: lima ruas menjulur ke belakang lalu naik, kepala ular
    rx = (18, 14, 12, 10)
    z, y = 20, 29
    ruas = 9
    for i, r in enumerate(rx):
        w = 5 - i * 0.6
        nm = f"ekor{i}"
        par = "root" if i == 0 else f"ekor{i - 1}"
        m.bone(nm, par, (0, y, z), (r, 0, 0))
        m.cube(nm, nm, (-w / 2, y - w / 2, z), (w, w, ruas), "hijau_tua" if i % 2 == 0 else "hijau", pola="sisik")
        z += ruas
    m.bone("ekor_k", f"ekor{len(rx) - 1}", (0, y, z), (14, 0, 0))
    m.cube("ekor_kepala", "ekor_k", (-2.6, y - 2.2, z), (5.2, 4.4, 5), "hijau", pola="sisik")
    m.cube("ekor_moncong", "ekor_k", (-2, y - 2, z + 5), (4, 3, 3.5), "hijau_muda", pola="sisik")
    m.cube("ekor_lidah", "ekor_k", (-0.4, y - 1.3, z + 8.5), (0.8, 0.8, 3.5), "merah")
    for sg in (-1, 1):
        m.cube(f"ekor_mata{sg}", "ekor_k", (sg * 2.6 - 0.5, y + 0.3, z + 2), (1, 1.4, 1.4), "mata_merah")
    return m


# ------------------------------------------------------------------ rusa kerynea
def rusa_kerynea():
    m = Mob("rusa_kerynea")
    m.cube("pinggul", "root", (-6, 24, 5), (12, 14, 13), "pasir", pola="bulu")
    m.cube("perut", "root", (-6.2, 23, -8), (12.4, 14, 14), "pasir", pola="bulu")
    m.cube("bawah_perut", "root", (-5.4, 21.5, -6), (10.8, 2, 12), "putih", pola="bulu")
    m.bone("dada", "root", (0, 32, -10), (3, 0, 0))
    m.cube("dada", "dada", (-6.8, 22, -21), (13.6, 17, 13), "pasir", pola="bulu")
    # leher panjang tegak, 2 ruas
    m.bone("leher1", "dada", (0, 36, -16), (24, 0, 0))
    m.cube("leher1", "leher1", (-4.3, 34, -21), (8.6, 12, 9), "pasir", pola="bulu")
    m.bone("leher2", "leher1", (0, 45, -16.5), (14, 0, 0))
    m.cube("leher2", "leher2", (-3.6, 43, -20.5), (7.2, 12, 8), "pasir", pola="bulu")
    m.cube("leher_putih", "leher2", (-2.6, 43, -21.4), (5.2, 10, 1), "putih", pola="bulu")
    m.bone("kepala", "leher2", (0, 54, -17), (-40, 0, 0))
    m.cube("tengkorak", "kepala", (-4, 52, -27), (8, 8.5, 10), "pasir", pola="bulu")
    m.cube("moncong", "kepala", (-3, 50.5, -34), (6, 6, 8), "putih", pola="bulu")
    m.cube("hidung", "kepala", (-2.6, 53, -34.7), (5.2, 2.6, 1.4), "hitam")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 4 - 0.5 if sg > 0 else -4.5, 56.5, -26.6), (1, 2, 2.4), "coklat_tua")
        m.cube(f"telinga{sg}", "kepala", (sx(sg, 4, 5.5), 57, -20), (5.5, 2.5, 4), "pasir", pola="bulu")
        # tanduk emas bercabang: batang 4 ruas melengkung ke belakang, cabang ke depan/atas
        bx = sg * 2.2
        m.bone(f"tdk0{sg}", "kepala", (bx, 60, -21), (-12, 0, sg * 14))
        m.cube(f"tdk0{sg}", f"tdk0{sg}", (bx - 1.2, 59.5, -22.2), (2.4, 7, 2.4), "emas", pola="logam")
        m.bone(f"tdk1{sg}", f"tdk0{sg}", (bx, 66.5, -21), (-14, 0, sg * 12))
        m.cube(f"tdk1{sg}", f"tdk1{sg}", (bx - 1.1, 66, -22.1), (2.2, 7, 2.2), "emas", pola="logam")
        m.cube(f"tdk1c{sg}", f"tdk1{sg}", (sx(sg, bx * sg + 0.5, 1) if False else bx - 1 + sg * 1.6 - (0 if sg > 0 else 0), 67, -26), (2 if False else 1.8, 1.8, 5.5), "emas", pola="logam")
        m.bone(f"tdk2{sg}", f"tdk1{sg}", (bx, 73, -21), (-16, 0, sg * 10))
        m.cube(f"tdk2{sg}", f"tdk2{sg}", (bx - 1, 72.5, -22), (2, 7, 2), "emas", pola="logam")
        m.cube(f"tdk2c{sg}", f"tdk2{sg}", (bx - 0.9 + sg * 1.6, 73.5, -26), (1.8, 1.8, 5), "emas", pola="logam")
        m.bone(f"tdk3{sg}", f"tdk2{sg}", (bx, 79.5, -21), (-18, 0, sg * 8))
        m.cube(f"tdk3{sg}", f"tdk3{sg}", (bx - 0.9, 79, -21.9), (1.8, 6.5, 1.8), "emas", pola="logam")
        m.cube(f"tdk3c{sg}", f"tdk3{sg}", (bx - 0.8 + sg * 1.4, 81, -24.5), (1.6, 1.6, 3.5), "emas", pola="logam")
    for sg in (-1, 1):
        kaki(m, f"kd{sg}", sg, sg * 4.2, -14, 34, "pasir", "coklat_tua", -6, 10, -6, lebar=3.8, tebal=4.4, atas=16, bawah=15, pola="bulu")
        kaki(m, f"kb{sg}", sg, sg * 4.5, 14, 35, "pasir", "coklat_tua", -12, 26, -14, lebar=4.2, tebal=5, atas=16, bawah=16, pola="bulu")
    m.bone("ekor", "root", (0, 37, 18), (14, 0, 0))
    m.cube("ekor", "ekor", (-2, 31, 17.5), (4, 7, 3), "putih", pola="bulu")
    m.cube("pantat_putih", "root", (-4, 29, 17.6), (8, 8, 1), "putih", pola="bulu")
    return m


# ------------------------------------------------------------------ kentaur
def kentaur():
    m = Mob("kentaur")
    # badan kuda
    m.cube("pinggul", "root", (-8, 24, 6), (16, 17, 14), "coklat", pola="bulu")
    m.cube("perut", "root", (-8, 24, -8), (16, 17, 15), "coklat", pola="bulu")
    m.bone("dada", "root", (0, 30, -8), (3, 0, 0))
    m.cube("dada", "dada", (-8.5, 22, -23), (17, 20, 15), "coklat", pola="bulu")
    m.cube("pelana", "root", (-8.7, 40.5, -2), (17.4, 1.5, 10), "merah", pola="logam")
    for sg in (-1, 1):
        kaki(m, f"kd{sg}", sg, sg * 5.5, -15, 25, "coklat", "abu_gelap", -6, 10, -6, lebar=6, tebal=7, atas=12, bawah=12, pola="bulu")
        kaki(m, f"kb{sg}", sg, sg * 5.5, 14, 27, "coklat", "abu_gelap", -16, 28, -12, lebar=6.5, tebal=8, atas=13, bawah=12, pola="bulu")
    m.bone("ekor1", "root", (0, 39, 19), (24, 0, 0))
    m.cube("ekor1", "ekor1", (-2.5, 30, 18.5), (5, 10, 5), "coklat_tua", pola="bulu")
    m.bone("ekor2", "ekor1", (0, 30, 20), (-10, 0, 0))
    m.cube("ekor2", "ekor2", (-3, 19, 18), (6, 12, 5), "coklat_tua", pola="bulu")
    m.cube("ekor3", "ekor2", (-3.5, 8, 17.5), (7, 12, 5), "hitam", pola="bulu")
    # torso manusia tegak dari dada kuda
    m.bone("torso", "dada", (0, 41, -17), (-4, 0, 0))
    m.cube("pinggang", "torso", (-5.5, 40, -22), (11, 6, 9), "kulit", pola="otot")
    m.cube("sabuk", "torso", (-6, 39.5, -22.6), (12, 2.4, 10), "emas", pola="logam")
    m.cube("dada_atas", "torso", (-8, 46, -23), (16, 12, 11), "kulit", pola="otot")
    m.cube("bahu", "torso", (-10, 55, -22.5), (20, 3.5, 10), "kulit", pola="otot")
    m.cube("tali_dada", "torso", (-8.4, 49, -23.4), (16.8, 2, 1), "coklat_tua")
    # kepala manusia berjanggut
    m.bone("leher", "torso", (0, 58, -17.5), (0, 0, 0))
    m.cube("leher", "leher", (-2.8, 57.5, -20.5), (5.6, 3.5, 6), "kulit")
    m.bone("kepala", "leher", (0, 60, -17.5), (-6, 0, 0))
    m.cube("wajah", "kepala", (-4.5, 60, -22.5), (9, 9, 9), "kulit")
    m.cube("rambut_atas", "kepala", (-5, 68.5, -23), (10, 3, 10), "coklat_tua", pola="bulu")
    m.cube("rambut_belakang", "kepala", (-5, 58, -14), (10, 12, 3), "coklat_tua", pola="bulu")
    m.cube("jenggot", "kepala", (-3, 57.5, -23.3), (6, 4, 2.2), "coklat_tua", pola="bulu")
    m.cube("hidung", "kepala", (-1, 62.5, -23.6), (2, 2.4, 1.2), "kulit")
    m.cube("kumis", "kepala", (-3, 61, -23.2), (6, 1.3, 1.2), "coklat_tua", pola="bulu")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 2.4 - 0.9, 65, -22.9), (1.8, 1.4, 0.8), "mata_biru")
        m.cube(f"alis{sg}", "kepala", (sg * 2.4 - 1.2, 66.5, -22.9), (2.4, 0.9, 0.8), "coklat_tua")
    m.cube("ikat_kepala", "kepala", (-4.8, 67, -22.8), (9.6, 1.2, 9.6), "emas", pola="logam")
    # lengan kiri (x-) memegang busur ke depan; lengan kanan (x+) menarik tali, menekuk
    for sg, nm in ((-1, "b"), (1, "t")):
        px = sg * 10
        up, lo = ("lengan_b", "lengan_b2") if sg < 0 else ("lengan_t", "lengan_t2")
        m.bone(up, "torso", (px, 55, -17.5), (-45 if sg < 0 else -30, 0, sg * 8))
        m.cube(f"{up}_c", up, (px - 2.2 if sg > 0 else px - 2.2, 44, -19.5), (4.4, 11.5, 4.4), "kulit", pola="otot")
        m.cube(f"{up}_gel", up, (px - 2.7, 44.5, -20), (5.4, 1.6, 5.4), "emas", pola="logam")
        m.bone(lo, up, (px, 44, -17.5), (-45 if sg < 0 else -75, 0, 0))
        m.cube(f"{lo}_c", lo, (px - 2, 33, -19.5), (4, 11.5, 4), "kulit", pola="otot")
        m.cube(f"{lo}_gel", lo, (px - 2.6, 33.5, -20), (5.2, 3, 5.2), "emas", pola="logam")
        m.cube(f"{lo}_tangan", lo, (px - 2, 29.5, -19.5), (4, 4, 4), "kulit")
    # busur di tangan kiri: pegangan + dua lengkung + tali
    m.bone("busur", "lengan_b2", (-10, 31.5, -17.5), (90, 0, 0))
    m.cube("busur_pegangan", "busur", (-11.5, 28, -19), (3, 7, 3), "coklat_tua", pola="tulang")
    m.bone("busur_atas", "busur", (-10, 35, -17.5), (-18, 0, 0))
    m.cube("busur_atas", "busur_atas", (-11.2, 35, -18.7), (2.4, 9, 2.4), "coklat", pola="tulang")
    m.bone("busur_atas2", "busur_atas", (-10, 44, -17.5), (-24, 0, 0))
    m.cube("busur_atas2", "busur_atas2", (-10.9, 44, -18.4), (1.8, 7, 1.8), "coklat", pola="tulang")
    m.bone("busur_bawah", "busur", (-10, 28, -17.5), (18, 0, 0))
    m.cube("busur_bawah", "busur_bawah", (-11.2, 19, -18.7), (2.4, 9, 2.4), "coklat", pola="tulang")
    m.bone("busur_bawah2", "busur_bawah", (-10, 19, -17.5), (24, 0, 0))
    m.cube("busur_bawah2", "busur_bawah2", (-10.9, 12, -18.4), (1.8, 7, 1.8), "coklat", pola="tulang")
    # tabung panah di punggung (tegak) + bulu panah
    m.cube("tabung_panah", "torso", (3, 43, -13), (5, 18, 4.5), "coklat_tua", pola="kayu" if False else "tulang")
    m.cube("tabung_tali", "torso", (-8, 52, -13.2), (16, 1.6, 0.8), "coklat")
    m.cube("tabung_cincin", "torso", (2.6, 59, -13.4), (5.8, 1.5, 5.3), "emas", pola="logam")
    for i, x in enumerate((3.8, 5.3, 6.8)):
        m.cube(f"panah{i}", "torso", (x - 0.3, 61, -11.6 + (i % 2) * 0.6), (1, 5 + i % 2, 1), "putih")
        m.cube(f"bulu_panah{i}", "torso", (x - 0.7, 65 + i % 2, -11.8 + (i % 2) * 0.6), (1.8, 2.4, 1.2), "merah")
    return m


# ------------------------------------------------------------------ sphinx
def sphinx():
    m = Mob("sphinx")
    # badan singa berbaring: pantat, punggung, dada terangkat
    m.cube("pinggul", "root", (-9, 0, 6), (18, 17, 18), "pasir", pola="bulu")
    m.cube("punggung", "root", (-8.5, 2, -6), (17, 16, 13), "pasir", pola="bulu")
    m.bone("dada", "root", (0, 10, -8), (-4, 0, 0))
    m.cube("dada", "dada", (-9.5, 2, -17), (19, 20, 12), "pasir", pola="bulu")
    m.cube("alas", "root", (-14, 0, -40), (28, 1.2, 74), "coklat_tua", pola="logam") if False else None
    # kaki depan terjulur ke depan, telapak besar
    for sg in (-1, 1):
        m.cube(f"lengan{sg}", "root", (sx(sg, 4.5, 6.5), 0, -39), (6.5, 7, 23), "pasir", pola="bulu")
        m.cube(f"telapak{sg}", "root", (sx(sg, 4, 7.5), 0, -45), (7.5, 5, 7), "pasir", pola="bulu")
        for j in range(3):
            m.cube(f"jari{sg}{j}", "root", (sx(sg, 4.3 + j * 2.5, 2), 0, -45.6), (2, 3.2, 1.6), "tulang")
        # kaki belakang ditekuk di samping badan
        m.cube(f"paha{sg}", "root", (sx(sg, 8.5, 5), 0, 3), (5, 13, 14), "pasir", pola="bulu")
        m.cube(f"kaki_bel{sg}", "root", (sx(sg, 6.5, 7), 0, 14), (7, 4, 12), "pasir", pola="bulu")
    # leher & kepala manusia, nemes emas bergaris
    m.bone("leher", "dada", (0, 20, -12), (6, 0, 0))
    m.cube("leher", "leher", (-4.5, 19, -16), (9, 8, 8), "kulit")
    m.bone("kepala", "leher", (0, 27, -12), (-4, 0, 0))
    m.cube("wajah", "kepala", (-5, 26, -19), (10, 11, 10), "kulit")
    m.cube("hidung", "kepala", (-1.1, 29, -19.9), (2.2, 3, 1.2), "kulit")
    m.cube("bibir", "kepala", (-2.2, 27.6, -19.6), (4.4, 1.2, 1), "daging")
    m.cube("jenggot_palsu", "kepala", (-1.6, 20.5, -18.8), (3.2, 6.5, 2.4), "biru", pola="logam")
    m.cube("jenggot_ujung", "kepala", (-1.2, 18.5, -18.4), (2.4, 2.5, 2), "emas", pola="logam")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 2.7 - 1.2, 32, -19.5), (2.4, 1.8, 0.9), "mata_emas")
        m.cube(f"celak{sg}", "kepala", (sg * 3.6 - 2.4 + (0 if sg > 0 else 0), 31.6, -19.6) if False else (sg * 2.7 - 1.7, 31.2, -19.7), (3.4, 0.7, 0.8), "hitam")
        m.cube(f"alis{sg}", "kepala", (sg * 2.7 - 1.5, 34, -19.5), (3, 0.9, 0.9), "hitam")
        # nemes: lembaran samping jatuh ke depan dada, bergaris emas & biru
        m.cube(f"nemes_sisi{sg}", "kepala", (sx(sg, 5, 3.5), 15, -19), (3.5, 21, 9), "emas", pola="belang")
        m.cube(f"nemes_sisi_biru{sg}", "kepala", (sx(sg, 5.2, 3.1), 14, -19.6), (3.1, 3, 8), "biru", pola="logam")
    m.cube("nemes_atas", "kepala", (-5.8, 37, -20), (11.6, 3.5, 11.5), "emas", pola="belang")
    m.cube("nemes_belakang", "kepala", (-5.8, 26, -10.5), (11.6, 14.5, 3.5), "emas", pola="belang")
    m.cube("nemes_ekor", "leher", (-3.5, 9, -12), (7, 17, 3), "biru", pola="belang")
    m.cube("ikat_dahi", "kepala", (-5.6, 35, -20.4), (11.2, 2.2, 1.2), "biru", pola="logam")
    m.cube("kobra", "kepala", (-0.9, 36.5, -21.4), (1.8, 4.2, 1.2), "emas", pola="logam")
    m.cube("kobra_mata", "kepala", (-0.5, 38, -21.7), (1, 1, 0.5), "mata_merah")
    m.cube("kalung", "dada", (-8.8, 20, -19.5), (17.6, 2.5, 5), "emas", pola="logam")
    # sayap terlipat di punggung: lengan tegak + 5 baris bulu bertingkat memanjang ke belakang
    for sg in (-1, 1):
        s = f"s{sg}"
        m.bone(f"sayap_{s}", "root", (sg * 8, 20, -2), (-14, 0, sg * 8))
        m.cube(f"lengan_sayap_{s}", f"sayap_{s}", (sx(sg, 7.5, 3.5), 17, -4), (3.5, 17, 7), "pasir", pola="bulu")
        for k in range(5):
            m.cube(f"bulu{s}{k}", f"sayap_{s}", (sx(sg, 8, 3), 30 - k * 3.6, -3), (3, 3.8, 11 + k * 4.5), "biru" if k % 2 == 0 else "emas", pola="burung", warna2="putih", t=0.15 + 0.08 * k)
    # ekor melingkar di samping kanan
    m.bone("ekor1", "root", (0, 5, 24), (0, 0, 0))
    m.cube("ekor1", "ekor1", (-2.2, 0, 24), (4.4, 4.4, 10), "pasir", pola="bulu")
    m.bone("ekor2", "ekor1", (0, 2, 34), (0, 20, 0))
    m.cube("ekor2", "ekor2", (-2, 0, 34), (4, 4, 9), "pasir", pola="bulu")
    m.bone("ekor3", "ekor2", (0, 2, 43), (0, 25, 0))
    m.cube("ekor3", "ekor3", (-3, 0, 43), (6, 6, 8), "coklat_tua", pola="bulu")
    return m


CAT = {"banteng_kreta": banteng_kreta, "singa_nemea": singa_nemea, "kimera": kimera, "rusa_kerynea": rusa_kerynea, "kentaur": kentaur, "sphinx": sphinx}

if __name__ == "__main__":
    for nm in (sys.argv[1:] or CAT):
        bangun_dan_render(CAT[nm](), nm)
