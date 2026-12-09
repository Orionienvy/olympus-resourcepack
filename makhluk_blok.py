"""Makhluk mitologi gaya Minotaur: kubus besar + tulang berengsel (rotasi tulang), tekstur per sisi. Ramah format model Java.
Pemakaian: python scripts/makhluk_blok.py [nama ...]"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobkit import Mob, bangun_dan_render


def kaki(m, nm, sg, px, pz, tinggi_pinggul, mat, kuku, t1, t2, t3, lebar=7, tebal=8, atas=12, bawah=11, pola="bulu", warna_kuku="tulang"):
    """Kaki 3 ruas (paha, betis, telapak) dengan sendi: t1 rotasi paha, t2 rotasi betis, t3 rotasi telapak."""
    x0 = px - lebar / 2
    y1 = tinggi_pinggul
    m.bone(f"{nm}_paha", "root", (px, y1, pz), (t1, 0, 0))
    m.cube(f"{nm}_paha", f"{nm}_paha", (x0, y1 - atas, pz - tebal / 2), (lebar, atas, tebal), mat, pola=pola)
    y2 = y1 - atas + 1
    m.bone(f"{nm}_betis", f"{nm}_paha", (px, y2, pz), (t2, 0, 0))
    m.cube(f"{nm}_betis", f"{nm}_betis", (x0 + 0.5, y2 - bawah, pz - tebal / 2 + 0.5), (lebar - 1, bawah, tebal - 1), mat, pola=pola)
    y3 = y2 - bawah + 1.5
    m.bone(f"{nm}_kaki", f"{nm}_betis", (px, y3, pz), (t3, 0, 0))
    m.cube(f"{nm}_kaki", f"{nm}_kaki", (x0 - 0.5, 0, pz - tebal / 2 - 3.5), (lebar + 1, y3, tebal + 3), kuku, pola="logam" if kuku != mat else pola)


def cerberus():
    m = Mob("cerberus")
    m.bone("dada", "root", (0, 28, -8), (6, 0, 0))
    m.cube("pinggul", "root", (-9, 20, 6), (18, 17, 16), "hitam", pola="bulu")
    m.cube("perut", "root", (-9.5, 19, -6), (19, 17, 13), "hitam", pola="bulu")
    m.cube("dada", "dada", (-11, 20, -22), (22, 19, 17), "hitam", pola="bulu")
    m.cube("surai_api", "dada", (-8, 38, -20), (16, 4, 24), "hitam", pola="bulu")
    for i in range(5):
        m.cube(f"lidah_api{i}", "dada", (-2 + (i % 2) * 2 - 1.5, 42, -19 + i * 5), (3, 6 + (i % 3) * 2, 4), "api_merah", pola="api")
    m.cube("kalung", "dada", (-12, 29, -22.5), (24, 3, 18), "emas", pola="logam")
    for i in range(4):
        m.cube(f"duri_kalung{i}", "dada", (-11 + i * 7, 32, -23.5), (3, 4, 2), "perak", pola="logam")
    # tiga kepala: tengah lebih tinggi, samping sedikit menyamping
    for i, (hx, hy, rz) in enumerate(((0, 3, 0), (-15, -3, 12), (15, -3, -12))):
        b, n = f"kepala{i}", f"leher{i}"
        m.bone(n, "dada", (hx * 0.7, 34, -20), (-20, 0, 0))
        m.cube(n, n, (hx * 0.7 - 5, 34, -27), (10, 10, 12), "hitam", pola="bulu")
        m.bone(b, n, (hx, 42 + hy, -27), (12, 0, 0))
        y = 40 + hy
        m.cube(f"tengkorak{i}", b, (hx - 6, y, -37), (12, 11, 11), "hitam", pola="bulu")
        m.cube(f"moncong{i}", b, (hx - 4, y + 0.5, -46), (8, 6, 10), "abu_gelap", pola="bulu")
        m.cube(f"hidung{i}", b, (hx - 2.2, y + 4.5, -46.8), (4.4, 2.6, 1.6), "hitam")
        m.bone(f"rahang{i}", b, (hx, y + 1.5, -36), (14, 0, 0))
        m.cube(f"rahang_bawah{i}", f"rahang{i}", (hx - 3.6, y - 2.5, -45), (7.2, 3, 9), "abu_gelap", pola="bulu")
        for sg in (-1, 1):
            m.cube(f"mata{i}{sg}", b, (hx + sg * 4.6 - 1.2, y + 7, -37.6), (2.4, 2, 1.2), "mata_merah")
            m.cube(f"telinga{i}{sg}", b, (hx + sg * 5.2 - 1.5, y + 11, -33), (3, 5, 3), "hitam", pola="bulu")
            m.cube(f"taring{i}{sg}", f"rahang{i}", (hx + sg * 2.6 - 0.6, y + 0.2, -44.8), (1.2, 3, 1.2), "tulang")
            m.cube(f"taring_atas{i}{sg}", b, (hx + sg * 3 - 0.6, y - 2.2, -45.2), (1.2, 3, 1.2), "tulang")
    # kaki depan & belakang (kuku tulang)
    for sg in (-1, 1):
        kaki(m, f"kd{sg}", sg, sg * 7.5, -14, 24, "hitam", "abu_gelap", -8, 14, -6, lebar=8, tebal=9, atas=12, bawah=11)
        kaki(m, f"kb{sg}", sg, sg * 7.5, 14, 26, "hitam", "abu_gelap", -26, 40, -16, lebar=8.5, tebal=10, atas=13, bawah=11)
    # ekor ular hijau melengkung ke atas
    m.bone("ekor1", "root", (0, 30, 22), (-40, 0, 0))
    m.cube("ekor1", "ekor1", (-2.5, 28, 22), (5, 5, 10), "hijau_tua", pola="sisik")
    m.bone("ekor2", "ekor1", (0, 29, 31), (-34, 0, 0))
    m.cube("ekor2", "ekor2", (-2.2, 27, 31), (4.4, 4.4, 10), "hijau_tua", pola="sisik")
    m.bone("ekor3", "ekor2", (0, 28, 40), (-30, 0, 0))
    m.cube("ekor3", "ekor3", (-1.9, 26, 40), (3.8, 3.8, 9), "hijau", pola="sisik")
    m.bone("ekor_kepala", "ekor3", (0, 27, 48), (-30, 0, 0))
    m.cube("ekor_kepala", "ekor_kepala", (-3, 24.5, 47), (6, 5, 8), "hijau", pola="sisik")
    m.cube("ekor_moncong", "ekor_kepala", (-2.2, 24.5, 42.5), (4.4, 3, 4.5), "hijau_muda", pola="sisik")
    for sg in (-1, 1):
        m.cube(f"ekor_mata{sg}", "ekor_kepala", (sg * 2.7 - 0.5, 27.8, 43.2), (1, 1.4, 1), "mata_emas")
    return m


def pegasus():
    m = Mob("pegasus")
    m.cube("pinggul", "root", (-8, 24, 6), (16, 17, 14), "putih", pola="bulu")
    m.cube("perut", "root", (-8, 24, -8), (16, 17, 15), "putih", pola="bulu")
    m.bone("dada", "root", (0, 30, -8), (4, 0, 0))
    m.cube("dada", "dada", (-8.5, 22, -20), (17, 20, 14), "putih", pola="bulu")
    m.bone("leher", "dada", (0, 40, -18), (-32, 0, 0))
    m.cube("leher", "leher", (-4.5, 38, -24), (9, 18, 12), "putih", pola="bulu")
    m.cube("surai_leher", "leher", (-1.5, 40, -12.5), (3, 20, 4), "biru_muda", pola="bulu")
    m.bone("kepala", "leher", (0, 55, -22), (34, 0, 0))
    m.cube("tengkorak", "kepala", (-4.5, 50, -33), (9, 10, 12), "putih", pola="bulu")
    m.cube("moncong", "kepala", (-3.5, 48, -42), (7, 7, 10), "perak", pola="bulu")
    m.cube("jambul", "kepala", (-1.5, 60, -26), (3, 5, 8), "biru_muda", pola="bulu")
    m.cube("hidung", "kepala", (-3.7, 48.2, -42.6), (7.4, 3, 1.4), "abu")
    for sg in (-1, 1):
        m.cube(f"mata{sg}", "kepala", (sg * 4.4 - 0.7, 55.5, -32), (1.6, 2, 1.8), "mata_biru")
        m.cube(f"telinga{sg}", "kepala", (sg * 3 - 1.2, 60, -22), (2.4, 5.5, 2.4), "putih", pola="bulu")
    for sg in (-1, 1):
        kaki(m, f"kd{sg}", sg, sg * 5.5, -12, 25, "putih", "emas", -6, 10, -6, lebar=6, tebal=7, atas=12, bawah=12)
        kaki(m, f"kb{sg}", sg, sg * 5.5, 13, 27, "putih", "emas", -14, 26, -12, lebar=6.5, tebal=8, atas=13, bawah=12)
    # ekor: tiga ruas bulu biru
    m.bone("ekor1", "root", (0, 38, 19), (30, 0, 0))
    m.cube("ekor1", "ekor1", (-2.5, 30, 18), (5, 10, 5), "biru_muda", pola="bulu", warna2="putih")
    m.bone("ekor2", "ekor1", (0, 30, 20), (-14, 0, 0))
    m.cube("ekor2", "ekor2", (-3, 18, 18), (6, 14, 5), "biru_muda", pola="bulu", warna2="putih")
    m.cube("ekor3", "ekor2", (-3.5, 8, 17), (7, 12, 5), "putih", pola="bulu")
    # sayap: tulang bahu + 6 bulu lebar, dua tulang (dalam & luar)
    for sg in (-1, 1):
        s = f"s{sg}"
        m.bone(f"sayap_{s}", "dada", (sg * 7, 40, -10), (0, 0, sg * 30))
        m.cube(f"lengan_sayap_{s}", f"sayap_{s}", (sg * 7 - (0 if sg > 0 else 14), 38, -13), (14, 5, 6), "putih", pola="bulu")
        for k in range(4):
            x0 = sg * (11 + k * 6) - (0 if sg > 0 else 5.5)
            m.cube(f"bulu_dalam{s}{k}", f"sayap_{s}", (x0, 38.5 - k * 0.5, -10 + k * 2.5), (5.5, 1.6, 20 - k * 1.2), "putih", pola="burung", warna2="biru_muda", t=0.15 + 0.15 * k)
        m.bone(f"sayap2_{s}", f"sayap_{s}", (sg * 22, 40, -10), (0, 0, sg * 12))
        for k in range(4):
            x0 = sg * (24 + k * 6) - (0 if sg > 0 else 5.5)
            m.cube(f"bulu_luar{s}{k}", f"sayap2_{s}", (x0, 38.5 - k * 0.8, -4 + k * 4), (5.5, 1.6, 22 - k * 3), "putih", pola="burung", warna2="biru_muda", t=0.5 + 0.1 * k)
    return m


def hydra():
    m = Mob("hydra")
    m.cube("badan", "root", (-14, 10, -12), (28, 18, 32), "hijau_tua", pola="sisik")
    m.cube("dada", "root", (-12, 12, -26), (24, 20, 18), "hijau_tua", pola="sisik")
    m.cube("perut", "root", (-10, 6, -18), (20, 5, 38), "hijau_muda", pola="sisik")
    for i in range(7):
        m.cube(f"duri{i}", "root", (-1.5, 28, -22 + i * 7), (3, 5 - abs(i - 3) * 0.4, 4), "hijau", pola="sisik")
    for sg in (-1, 1):
        for z in (-14, 14):
            kaki(m, f"kaki{z}{sg}", sg, sg * 15, z, 12, "hijau_tua", "tulang", -12, 22, -10, lebar=9, tebal=9, atas=7, bawah=6, pola="sisik")
    # lima leher: tiga ruas melengkung ke atas dengan sudut berbeda, lalu kepala
    # (x pangkal, rz1 sudut condong ke samping, rx1, rx2, rx3 condong ke depan tiap ruas, tinggi ruas)
    arah = [(-22, 30, 20, -4, 12, 12), (-11, 14, 16, -8, 14, 14), (0, 0, 8, -10, 18, 17), (11, -14, 16, -8, 14, 14), (22, -30, 20, -4, 12, 12)]
    for i, (px, rz, r1, r2, r3, hh) in enumerate(arah):
        n1, n2, n3, kp = f"l{i}a", f"l{i}b", f"l{i}c", f"k{i}"
        y1 = 26; y2 = y1 + hh; y3 = y2 + hh
        m.bone(n1, "root", (px, y1, -20), (r1, 0, rz))
        m.cube(n1, n1, (px - 4.5, y1, -25), (9, hh + 1, 9), "hijau_tua", pola="sisik", warna2="hijau")
        m.bone(n2, n1, (px, y2, -21), (r2, 0, rz * 0.4))
        m.cube(n2, n2, (px - 4, y2 - 1, -25), (8, hh + 1, 8), "hijau_tua", pola="sisik", warna2="hijau")
        m.bone(n3, n2, (px, y3, -21), (r3, 0, rz * 0.2))
        m.cube(n3, n3, (px - 3.6, y3 - 1, -24.6), (7.2, hh * 0.8 + 1, 7.2), "hijau", pola="sisik")
        y4 = y3 + hh * 0.8
        m.bone(kp, n3, (px, y4, -21), (38, 0, 0))
        hx, hy = px, y4 - 2
        m.cube(f"kepala{i}", kp, (hx - 5, hy, -32), (10, 8, 11), "hijau", pola="sisik")
        m.cube(f"moncong{i}", kp, (hx - 3.5, hy + 0.5, -39), (7, 5, 8), "hijau_muda", pola="sisik")
        m.bone(f"rahang{i}", kp, (hx, hy + 1.5, -31), (12, 0, 0))
        m.cube(f"rahang_bawah{i}", f"rahang{i}", (hx - 3, hy - 1.5, -38), (6, 2.5, 8), "hijau_muda", pola="sisik")
        m.cube(f"lidah{i}", f"rahang{i}", (hx - 0.5, hy - 0.2, -41), (1, 0.8, 5), "merah")
        for sg in (-1, 1):
            m.cube(f"mata{i}{sg}", kp, (hx + sg * 4.4 - 0.8, hy + 5.5, -33), (1.6, 2, 2), "mata_emas")
            m.cube(f"tanduk{i}{sg}", kp, (hx + sg * 3.6 - 1, hy + 8, -27), (2, 6, 2.4), "tulang", pola="tulang")
            m.cube(f"taring{i}{sg}", f"rahang{i}", (hx + sg * 2 - 0.4, hy + 0.3, -37), (0.9, 3, 0.9), "tulang")
    # ekor
    m.bone("ekor1", "root", (0, 16, 20), (-8, 0, 12))
    m.cube("ekor1", "ekor1", (-6, 10, 20), (12, 10, 16), "hijau_tua", pola="sisik")
    m.bone("ekor2", "ekor1", (0, 14, 36), (-4, 0, 18))
    m.cube("ekor2", "ekor2", (-4, 9, 36), (8, 8, 16), "hijau_tua", pola="sisik")
    m.bone("ekor3", "ekor2", (0, 12, 52), (0, 0, 20))
    m.cube("ekor3", "ekor3", (-2.5, 8, 52), (5, 5, 14), "hijau", pola="sisik")
    return m


CAT = {"cerberus": cerberus, "pegasus": pegasus, "hydra": hydra}

if __name__ == "__main__":
    for nm in (sys.argv[1:] or CAT):
        bangun_dan_render(CAT[nm](), nm)
