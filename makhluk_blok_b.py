"""Makhluk mitologi kelompok B (gaya Minotaur: kubus besar + tulang berengsel): feniks, griffin, harpi, burung_stymphalia, hippocampus.
Pemakaian: python scripts/makhluk_blok_b.py [nama ...]"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobkit import Mob, bangun_dan_render
from makhluk_blok import kaki


def sayap(m, sg, parent, sx, sy, sz, rz1, rz2, mat, mat2, n1=4, n2=4, fw=6, flen=20, mat_lengan=None, pola="burung", ry2=0, t0=0.1):
    """Sayap: bone bahu (rz1) + bone luar (rz2), bulu lebar berundak. sg=+1 kanan(+x), -1 kiri."""
    s = f"s{sg}"
    mat_lengan = mat_lengan or mat
    b1, b2 = f"sayap_{s}", f"sayap2_{s}"
    m.bone(b1, parent, (sg * sx, sy, sz), (0, 0, sg * rz1))
    sh = 0 if sg > 0 else 1

    def x0(a, w):
        return sg * a - (0 if sg > 0 else w)
    m.cube(f"lengan_{s}", b1, (x0(sx, fw * 2), sy - 2.5, sz - 3), (fw * 2, 5, 6), mat_lengan, pola="bulu" if pola != "logam" else "logam")
    for k in range(n1):
        m.cube(f"bd{s}{k}", b1, (x0(sx + fw * (k + 1), fw), sy - 2 - k * 0.3, sz - 1 + k * 2.0), (fw, 1.6, flen - k * 1.0), mat, pola=pola, warna2=mat2, t=t0 + 0.12 * k)
    xo = sx + fw * n1
    m.bone(b2, b1, (sg * xo, sy, sz), (0, sg * ry2, sg * rz2))
    m.cube(f"lengan2_{s}", b2, (x0(xo, fw * 1.5), sy - 2, sz - 2.5), (fw * 1.5, 4, 5), mat_lengan, pola="bulu" if pola != "logam" else "logam")
    for k in range(n2):
        m.cube(f"bl{s}{k}", b2, (x0(xo + fw * (k + 1), fw), sy - 2 - k * 0.5, sz + 1 + k * 3.0), (fw, 1.6, flen + 1 - k * 3.5), mat, pola=pola, warna2=mat2, t=t0 + 0.5 + 0.1 * k)


def kaki_burung(m, nm, px, pz, tinggi, mat, mat_kaki, mat_cakar, lebar=5, tebal=6, tb=9, tk=7):
    """Kaki burung: paha berbulu, betis tipis, telapak dengan 3 jari depan + 1 belakang bercakar."""
    m.bone(f"{nm}_paha", "root", (px, tinggi, pz), (20, 0, 0))
    m.cube(f"{nm}_paha", f"{nm}_paha", (px - lebar / 2, tinggi - 8, pz - tebal / 2), (lebar, 9, tebal), mat, pola="bulu")
    y2 = tinggi - 8
    m.bone(f"{nm}_betis", f"{nm}_paha", (px, y2, pz), (-38, 0, 0))
    m.cube(f"{nm}_betis", f"{nm}_betis", (px - 1.6, y2 - tb, pz - 1.6), (3.2, tb + 0.5, 3.2), mat_kaki, pola="sisik")
    y3 = y2 - tb
    m.bone(f"{nm}_kaki", f"{nm}_betis", (px, y3, pz), (18, 0, 0))
    m.cube(f"{nm}_tapak", f"{nm}_kaki", (px - 1.4, 0, pz - 1.4), (2.8, y3, 2.8), mat_kaki, pola="sisik")
    for j, dx in enumerate((-3, 0, 3)):
        m.cube(f"{nm}_jari{j}", f"{nm}_kaki", (px + dx - 1, 0, pz - tk - 1), (2, 2, tk), mat_kaki, pola="sisik")
        m.cube(f"{nm}_cakar{j}", f"{nm}_kaki", (px + dx - 0.8, 0, pz - tk - 3), (1.6, 1.6, 2.2), mat_cakar, pola="logam")
    m.cube(f"{nm}_jari_b", f"{nm}_kaki", (px - 1, 0, pz + 1), (2, 2, 4), mat_kaki, pola="sisik")


def feniks():
    m = Mob("feniks")
    m.bone("badan", "root", (0, 28, 0), (-12, 0, 0))
    m.cube("badan", "badan", (-8, 16, -10), (16, 17, 22), "merah", pola="bulu", warna2="oranye", t=0.3)
    m.cube("dada", "badan", (-7, 14, -13), (14, 16, 6), "oranye", pola="bulu", warna2="kuning", t=0.4)
    m.cube("punggung", "badan", (-6, 33, -8), (12, 2, 16), "api_merah", pola="api")
    for sg in (-1, 1):
        kaki_burung(m, f"kk{sg}", sg * 5, 0, 16, "oranye", "kuning", "emas")
    # leher dua ruas & kepala
    m.bone("leher", "badan", (0, 30, -10), (22, 0, 0))
    m.cube("leher", "leher", (-4.5, 28, -15), (9, 15, 9), "oranye", pola="bulu", warna2="kuning", t=0.4)
    m.bone("kepala", "leher", (0, 43, -12), (-4, 0, 0))
    m.cube("kepala", "kepala", (-4.5, 41, -20), (9, 9, 10), "kuning", pola="bulu", warna2="oranye", t=0.3)
    m.cube("paruh", "kepala", (-2.5, 42, -26), (5, 4, 6.5), "emas", pola="logam")
    m.cube("paruh_bawah", "kepala", (-2, 39.5, -24.5), (4, 2.2, 5), "emas", pola="logam")
    m.cube("paruh_ujung", "kepala", (-1.2, 40.8, -28), (2.4, 2.4, 2.4), "api_merah")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 4.5 - 0.6, 46, -18.5), (1.2, 2, 2.5), "mata_emas")
    for i in range(4):  # jambul api
        m.bone(f"jambul{i}", "kepala", (0, 50, -12 + i * 2.5), (-15 - i * 12, 0, 0))
        m.cube(f"jambul{i}", f"jambul{i}", (-1.5 + (i % 2) * 0.01, 50, -13 + i * 2.5), (3, 7 - i, 2.5), "api_merah" if i % 2 else "api_kuning", pola="api")
    # sayap terbentang, naik ke atas
    for sg in (-1, 1):
        sayap(m, sg, "badan", 7, 30, -4, 38, 14, "oranye", "api_merah", n1=4, n2=4, fw=6.5, flen=20, mat_lengan="merah")
        # bulu api ujung sayap
        m.cube(f"api_ujung{sg}", f"sayap2_s{sg}", (sg * 44 - (0 if sg > 0 else 4), 28.5, 8), (4, 1.6, 16), "api_kuning", pola="api")
    # ekor: 3 untai panjang, tiap untai 3 ruas yang menjuntai ke belakang
    for i, (rx, ry, nm_, mt) in enumerate(((0, 0, "t", "api_merah"), (-12, 0, "l", "oranye"), (12, 0, "r", "oranye"))):
        px = (i - (1 if i == 0 else 0)) * 0
        px = {0: 0, 1: -4, 2: 4}[i]
        sudut = {0: 0, 1: 14, 2: -14}[i]
        b0 = f"ekor{nm_}0"
        m.bone(b0, "badan", (px, 24, 11), (62 - abs(sudut) * 0.3, sudut, 0))
        m.cube(b0, b0, (px - 2.5, 12, 10), (5, 12, 4), "api_merah", pola="api")
        b1 = f"ekor{nm_}1"
        m.bone(b1, b0, (px, 12, 11), (-12, 0, 0))
        m.cube(b1, b1, (px - 2.2, 0, 10), (4.4, 12, 3.6), "oranye", pola="api")
        b2 = f"ekor{nm_}2"
        m.bone(b2, b1, (px, 0, 11), (-12, 0, 0))
        m.cube(b2, b2, (px - 2, -12, 10.2), (4, 12, 3.2), "api_kuning", pola="api")
    return m


def griffin():
    m = Mob("griffin")
    m.cube("pinggul", "root", (-8, 22, 4), (16, 16, 14), "pasir", pola="bulu")
    m.cube("perut", "root", (-8, 22, -8), (16, 15, 13), "pasir", pola="bulu")
    m.bone("dada", "root", (0, 30, -8), (-4, 0, 0))
    m.cube("dada", "dada", (-9, 21, -22), (18, 20, 15), "putih", pola="burung", warna2="pasir", t=0.5)
    m.cube("jambang", "dada", (-8, 24, -24), (16, 8, 4), "putih", pola="burung")
    m.bone("leher", "dada", (0, 36, -18), (-16, 0, 0))
    m.cube("leher", "leher", (-5, 36, -25), (10, 12, 10), "putih", pola="burung", warna2="pasir", t=0.3)
    m.bone("kepala", "leher", (0, 46, -22), (14, 0, 0))
    m.cube("kepala", "kepala", (-5, 44, -33), (10, 10, 11), "putih", pola="burung")
    m.cube("paruh", "kepala", (-2.5, 45, -41), (5, 5, 9), "emas", pola="logam")
    m.cube("paruh_bawah", "kepala", (-2, 43, -39), (4, 2.2, 6), "emas", pola="logam")
    m.cube("paruh_kait", "kepala", (-1.8, 42.6, -43), (3.6, 3.4, 2.5), "emas", pola="logam")
    m.cube("alis", "kepala", (-5.4, 50.5, -33.5), (10.8, 2, 4), "pasir", pola="bulu")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 4.6 - 0.6, 48.2, -32.6), (1.2, 2, 2.5), "mata_emas")
        m.cube(f"telinga{sg}", "kepala", (sg * 3.2 - 1.2, 54, -29), (2.4, 6, 2.6), "putih", pola="burung")
    # kaki depan cakar elang, kaki belakang singa
    for sg in (-1, 1):
        kaki(m, f"kd{sg}", sg, sg * 6, -14, 22, "putih", "emas", -6, 10, -4, lebar=6, tebal=7, atas=11, bawah=10)
        kaki(m, f"kb{sg}", sg, sg * 6.5, 12, 24, "pasir", "coklat_tua", -22, 36, -16, lebar=7, tebal=8, atas=12, bawah=10)
    # ekor singa
    m.bone("ekor1", "root", (0, 32, 17), (-32, 0, 0))
    m.cube("ekor1", "ekor1", (-1.8, 30, 17), (3.6, 3.6, 10), "pasir", pola="bulu")
    m.bone("ekor2", "ekor1", (0, 31, 27), (-18, 0, 0))
    m.cube("ekor2", "ekor2", (-1.8, 29.5, 27), (3.6, 3.6, 9), "pasir", pola="bulu")
    m.cube("ekor_rumbai", "ekor2", (-3, 28, 35), (6, 6, 7), "coklat_tua", pola="bulu")
    for sg in (-1, 1):
        sayap(m, sg, "dada", 7, 38, -12, 26, 12, "putih", "coklat", n1=4, n2=4, fw=6, flen=22, mat_lengan="putih", t0=0.05)
    return m


def harpi():
    m = Mob("harpi")
    m.cube("pinggul", "root", (-5.5, 22, -3.5), (11, 6, 7.5), "coklat_tua", pola="bulu")
    m.cube("perut", "root", (-4.5, 27.5, -3), (9, 6, 6), "kulit", pola="otot")
    m.bone("dada", "root", (0, 33, 0), (8, 0, 0))
    m.cube("dada", "dada", (-6, 33, -3.8), (12, 9, 7.6), "kulit", pola="otot")
    m.cube("dada_bulu", "dada", (-6.4, 33, -4.3), (12.8, 4.5, 8.6), "coklat", pola="burung", warna2="coklat_tua", t=0.3)
    m.cube("bulu_kerah", "dada", (-5, 42, -3.5), (10, 2.5, 7), "coklat", pola="bulu")
    m.bone("kepala", "dada", (0, 43, 0), (-12, 0, 0))
    m.cube("leher", "kepala", (-2, 41.5, -2), (4, 3, 4), "kulit")
    m.cube("kepala", "kepala", (-4, 44, -4.5), (8, 8, 8), "kulit")
    m.cube("hidung", "kepala", (-0.8, 45, -5.5), (1.6, 2.2, 1.2), "kulit")
    m.cube("mulut", "kepala", (-1.8, 44.4, -5), (3.6, 0.8, 0.8), "daging")
    m.cube("taring", "kepala", (-1.8, 43.2, -5), (0.8, 1.2, 0.8), "tulang")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 2.2 - 0.7, 47, -4.9), (1.4, 1.2, 0.8), "mata_emas")
        m.cube(f"telinga{sg}", "kepala", (sg * 4.3 - 0.5, 46.5, -1.5), (1, 2.6, 2), "kulit")
    m.cube("rambut_atas", "kepala", (-4.6, 51.5, -5), (9.2, 3, 9.6), "hitam", pola="bulu")
    m.cube("rambut_belakang", "kepala", (-4.6, 42, 3), (9.2, 10, 3), "hitam", pola="bulu")
    for i, (hx, rz, rx) in enumerate(((-4, 30, -8), (-2, 14, -14), (0, 0, -20), (2, -14, -14), (4, -30, -8))):
        b = f"rambut{i}"
        m.bone(b, "kepala", (hx, 52, 0), (rx, 0, rz))
        m.cube(b, b, (hx - 1.6, 51, -1.6), (3.2, 8, 3.2), "hitam", pola="bulu")
        b2 = b + "b"
        m.bone(b2, b, (hx, 59, 0), (-14, 0, rz * 0.6))
        m.cube(b2, b2, (hx - 1.2, 58, -1.2), (2.4, 6, 2.4), "abu_gelap", pola="bulu")
    # lengan = sayap lebar berundak
    for sg in (-1, 1):
        sayap(m, sg, "dada", 6, 40, 0, 30, 14, "coklat", "coklat_tua", n1=4, n2=5, fw=7, flen=24, mat_lengan="kulit", t0=0.05)
        m.cube(f"cakar_sayap{sg}", f"sayap_s{sg}", (sg * 15 - (0 if sg > 0 else 2), 36, -3), (2, 2.5, 4), "tulang", pola="logam")
    # kaki burung besar: 3 cakar depan + 1 belakang dari kubus tulang
    for sg in (-1, 1):
        nm, px, pz = f"kk{sg}", sg * 3.5, 0
        m.bone(f"{nm}_paha", "root", (px, 24, pz), (18, 0, 0))
        m.cube(f"{nm}_paha", f"{nm}_paha", (px - 2.8, 15, pz - 3), (5.6, 10, 6), "coklat_tua", pola="bulu")
        m.bone(f"{nm}_betis", f"{nm}_paha", (px, 15, pz), (-34, 0, 0))
        m.cube(f"{nm}_betis", f"{nm}_betis", (px - 1.8, 5, pz - 1.8), (3.6, 10.5, 3.6), "kulit", pola="sisik")
        m.bone(f"{nm}_kaki", f"{nm}_betis", (px, 5, pz), (16, 0, 0))
        m.cube(f"{nm}_tapak", f"{nm}_kaki", (px - 2, 0, pz - 2), (4, 5, 4), "kulit", pola="sisik")
        for j, dx in enumerate((-3.2, 0, 3.2)):
            m.cube(f"{nm}_jari{j}", f"{nm}_kaki", (px + dx - 1.3, 0, pz - 9), (2.6, 2.4, 8), "kulit", pola="sisik")
            m.cube(f"{nm}_cakar{j}", f"{nm}_kaki", (px + dx - 1.1, 0, pz - 13), (2.2, 2.2, 4.5), "tulang", pola="tulang")
        m.cube(f"{nm}_jari_b", f"{nm}_kaki", (px - 1.3, 0, pz + 1), (2.6, 2.4, 4), "kulit", pola="sisik")
        m.cube(f"{nm}_cakar_b", f"{nm}_kaki", (px - 1.1, 0, pz + 4.5), (2.2, 2.2, 4), "tulang", pola="tulang")
    for i, sudut in enumerate((-20, 0, 20)):
        b = f"ekor{i}"
        m.bone(b, "root", (0, 24, 3), (58, sudut, 0))
        m.cube(b, b, (-2, 10, 2.5), (4, 14, 3), "coklat", pola="burung", warna2="coklat_tua", t=0.4)
    return m


def burung_stymphalia():
    m = Mob("burung_stymphalia")
    m.bone("badan", "root", (0, 30, 0), (-8, 0, 0))
    m.cube("badan", "badan", (-8, 20, -9), (16, 16, 21), "perunggu", pola="logam")
    m.cube("dada", "badan", (-7, 21, -13), (14, 14, 6), "perunggu", pola="logam", warna2="emas", t=0.3)
    m.cube("ekor_pangkal", "badan", (-5, 22, 11), (10, 6, 8), "perunggu", pola="logam")
    for sg in (-1, 1):
        kaki_burung(m, f"kk{sg}", sg * 5, 1, 20, "perunggu", "abu", "perak", lebar=5, tebal=6, tb=12, tk=8)
    # leher panjang tiga ruas
    m.bone("leher1", "badan", (0, 33, -9), (22, 0, 0))
    m.cube("leher1", "leher1", (-3.2, 32, -12), (6.4, 11, 6.4), "perunggu", pola="logam")
    m.bone("leher2", "leher1", (0, 43, -10), (-18, 0, 0))
    m.cube("leher2", "leher2", (-2.8, 42, -13), (5.6, 11, 5.6), "perunggu", pola="logam")
    m.bone("leher3", "leher2", (0, 52, -12), (-14, 0, 0))
    m.cube("leher3", "leher3", (-2.6, 51, -14.6), (5.2, 9, 5.2), "perunggu", pola="logam")
    m.bone("kepala", "leher3", (0, 60, -13), (25, 0, 0))
    m.cube("kepala", "kepala", (-3.8, 58, -19), (7.6, 7, 9), "perunggu", pola="logam")
    m.cube("paruh", "kepala", (-1.8, 58.5, -31), (3.6, 3.6, 13), "abu", pola="logam")
    m.cube("paruh_ujung", "kepala", (-1.2, 58.5, -35), (2.4, 2.4, 4.5), "perak", pola="logam")
    m.cube("paruh_bawah", "kepala", (-1.4, 56.6, -27), (2.8, 1.8, 8), "abu_gelap", pola="logam")
    m.cube("jambul", "kepala", (-1, 65, -17), (2, 4, 6), "abu_gelap", pola="logam")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 3.8 - 0.5, 61.5, -17.5), (1, 2, 2.4), "mata_merah")
    # ekor logam pendek menjuntai
    for i, sudut in enumerate((-16, 0, 16)):
        b = f"ekor{i}"
        m.bone(b, "badan", (0, 27, 13), (50, sudut, 0))
        m.cube(b, b, (-2, 12, 12), (4, 15, 2.6), "perunggu", pola="logam", warna2="abu", t=0.4)
    # sayap logam: bulu bilah perak-perunggu
    for sg in (-1, 1):
        sayap(m, sg, "badan", 7, 33, -2, 30, 16, "perunggu", "perak", n1=4, n2=4, fw=6.5, flen=22, mat_lengan="abu_gelap", pola="logam", t0=0.0)
        # bilah baja runcing di ujung
        m.cube(f"bilah{sg}", f"sayap2_s{sg}", (sg * 42 - (0 if sg > 0 else 5), 30, 5), (5, 1.4, 12), "perak", pola="logam")
    return m


def hippocampus():
    m = Mob("hippocampus")
    T, T2 = "teal", "biru"
    m.cube("pinggul", "root", (-8, 24, 6), (16, 17, 14), T, pola="sisik", warna2=T2, t=0.5)
    m.cube("perut", "root", (-8, 24, -8), (16, 17, 15), T, pola="sisik", warna2=T2, t=0.2)
    m.cube("perut_muda", "root", (-6, 23, -12), (12, 1.5, 28), "hijau_muda", pola="sisik")
    m.bone("dada", "root", (0, 30, -8), (4, 0, 0))
    m.cube("dada", "dada", (-8.5, 22, -20), (17, 20, 14), T, pola="sisik")
    m.bone("leher", "dada", (0, 40, -18), (-32, 0, 0))
    m.cube("leher", "leher", (-4.5, 38, -24), (9, 18, 12), T, pola="sisik")
    for i in range(4):   # sirip surai berundak
        m.cube(f"surai{i}", "leher", (-1.5, 40 + i * 4.5, -12.5 + i * 0.6), (3, 6, 4), "hijau_muda", pola="burung", warna2="biru_muda", t=i / 3)
    m.bone("kepala", "leher", (0, 55, -22), (34, 0, 0))
    m.cube("tengkorak", "kepala", (-4.5, 50, -33), (9, 10, 12), T, pola="sisik")
    m.cube("moncong", "kepala", (-3.5, 48, -42), (7, 7, 10), T2, pola="sisik")
    m.cube("hidung", "kepala", (-3.7, 48.2, -42.6), (7.4, 3, 1.4), "hijau_tua")
    m.cube("jambul", "kepala", (-1.5, 60, -26), (3, 5, 8), "hijau_muda", pola="burung")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 4.4 - 0.7, 55.5, -32), (1.6, 2, 1.8), "mata_emas")
        m.bone(f"sirip_telinga{sg}", "kepala", (sg * 4, 58, -22), (0, 0, sg * 35))
        m.cube(f"sirip_telinga{sg}", f"sirip_telinga{sg}", (sg * 4 - (0 if sg > 0 else 6), 57, -26), (6, 1.8, 7), "hijau_muda", pola="burung", warna2="biru_muda", t=0.5)
        # kaki depan kuda, telapak bersirip selaput
        kaki(m, f"kd{sg}", sg, sg * 5.5, -12, 25, T, T2, -6, 10, -6, lebar=6, tebal=7, atas=12, bawah=12, pola="sisik", warna_kuku=T2)
        m.cube(f"kd{sg}_selaput", f"kd{sg}_kaki", (sg * 5.5 - 5, 0, -26), (10, 1.2, 10), "hijau_muda", pola="burung", warna2="biru_muda", t=0.5)
        m.cube(f"kd{sg}_jari", f"kd{sg}_kaki", (sg * 5.5 - 0.6, 1.2, -24), (1.2, 0.6, 8), "teal")
    # sirip punggung berundak
    for i, h in enumerate((7, 9, 10, 9, 7, 5)):
        m.cube(f"sirip_pg{i}", "root", (-1.2, 41, -6 + i * 4.5), (2.4, h, 4), "hijau_muda" if i % 2 else "biru_muda", pola="burung")
    # ekor ikan 5 ruas melengkung ke atas
    asal = [(8, 10, 12), (18, 9, 10), (24, 8, 9), (26, 7, 8), (24, 6, 7)]
    par, z, y = "root", 20, 30
    for k, (rx, w, ln) in enumerate(asal):
        b = f"ekor{k}"
        m.bone(b, par, (0, y, z), (rx, 0, 0))
        m.cube(b, b, (-w / 2, y - w / 2, z - 0.5), (w, w, ln + 1), T if k % 2 == 0 else T2, pola="sisik")
        par, z = b, z + ln
        if k == 0:
            y = 32
    # sirip ekor kipas lebar: beberapa bulu lebar
    for k, rx in enumerate((-45, -22, 0, 22, 45)):
        b = f"kipas{k}"
        m.bone(b, par, (0, y, z), (rx, 0, 0))
        m.cube(b, b, (-1, y - 2.5, z), (2, 5, 14 - abs(rx) * 0.08), "hijau_muda" if k % 2 else "biru_muda", pola="burung", warna2="teal", t=0.4)
        m.cube(b + "u", b, (-1, y - 3.5, z + 12), (2, 7, 5 - abs(rx) * 0.03), "hijau_muda", pola="burung", warna2="biru_muda", t=0.6)
    return m


CAT = {"feniks": feniks, "griffin": griffin, "harpi": harpi, "burung_stymphalia": burung_stymphalia, "hippocampus": hippocampus}

if __name__ == "__main__":
    for nm in (sys.argv[1:] or CAT):
        bangun_dan_render(CAT[nm](), nm)
