"""Tekstur + model 16 Artefak Dewa Olympus (16x16 pixel art, dibuat dengan PIL).
Dipakai lewat komponen item_model: olympus:artefak/<id>  ->  assets/olympus/items/artefak/<id>.json
-> pack/assets/olympus/{textures,models}/item/artefak/*.png|json
"""
import json, os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
TEX = f"{ROOT}/pack/assets/olympus/textures/item/artefak"
MOD = f"{ROOT}/pack/assets/olympus/models/item/artefak"
ITM = f"{ROOT}/pack/assets/olympus/items/artefak"
for d in (TEX, MOD, ITM):
    os.makedirs(d, exist_ok=True)

def baru():
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def px(g, pts, c):
    for x, y in pts:
        g.point((x, y), fill=c)

# palet
EMAS, EMAS_T, EMAS_G = (255, 205, 70), (255, 240, 170), (170, 120, 20)
MERAH, MERAH_T, MERAH_G = (200, 45, 40), (255, 110, 90), (120, 20, 20)
HIJAU, HIJAU_T, HIJAU_G = (70, 160, 70), (140, 220, 120), (35, 90, 35)
BIRU, BIRU_T, BIRU_G = (60, 150, 210), (150, 225, 255), (25, 80, 130)
UNGU, UNGU_T, UNGU_G = (120, 70, 170), (190, 140, 235), (60, 30, 90)
PUTIH, ABU, ABU_G, HITAM = (240, 240, 245), (170, 175, 185), (95, 100, 110), (25, 25, 30)
COKLAT, COKLAT_G = (140, 95, 55), (85, 55, 30)
ORANYE = (255, 140, 40)

def sandal_hermes():
    im, g = baru()
    g.polygon([(4, 10), (11, 10), (12, 14), (3, 14)], fill=COKLAT, outline=COKLAT_G)   # sol
    g.line([(5, 9), (10, 9)], fill=(205, 170, 110))                                     # tali
    g.line([(6, 11), (9, 13)], fill=(190, 150, 90))
    for sx, a in ((3, -1), (12, 1)):                                                    # sepasang sayap
        g.polygon([(sx, 10), (sx + a * 3, 3), (sx + a * 1, 6), (sx + a * 3, 7), (sx + a * 1, 9)],
                  fill=PUTIH, outline=ABU)
        px(g, [(sx + a * 2, 5)], (215, 225, 240))
    return im

def aegis_athena():
    im, g = baru()
    g.ellipse([2, 1, 13, 14], fill=EMAS, outline=EMAS_G)
    g.ellipse([4, 3, 11, 12], fill=PUTIH, outline=ABU)
    px(g, [(6, 6), (9, 6)], HIJAU_G)                                                   # mata gorgon
    g.line([(6, 9), (9, 9)], fill=HIJAU_G)
    for y in (4, 11):
        px(g, [(5, y), (10, y)], HIJAU)
    px(g, [(3, 7), (12, 7), (7, 2), (8, 13)], EMAS_T)
    return im

def busur_apollo():
    im, g = baru()
    g.arc([4, 1, 14, 14], 300, 60, fill=EMAS, width=2)
    g.line([(6, 2), (6, 13)], fill=PUTIH)                                              # tali
    g.line([(2, 7), (9, 7)], fill=EMAS_T)                                              # panah
    g.polygon([(1, 7), (4, 5), (4, 9)], fill=EMAS_T)
    for p in ((12, 2), (13, 7), (12, 12)):
        px(g, [p], (255, 255, 200))
    return im

def mahkota_hera():
    im, g = baru()
    g.polygon([(2, 12), (13, 12), (13, 7), (11, 9), (9, 5), (7, 9), (5, 5), (3, 9), (2, 7)], fill=EMAS, outline=EMAS_G)
    px(g, [(5, 5), (9, 5)], UNGU_T)
    g.line([(2, 13), (13, 13)], fill=EMAS_G)
    px(g, [(4, 11), (8, 11), (11, 11)], (90, 200, 190))                                # mata bulu merak
    return im

def kapak_ares():
    im, g = baru()
    g.line([(8, 2), (8, 14)], fill=COKLAT_G, width=2)
    g.polygon([(8, 2), (3, 4), (2, 8), (8, 8)], fill=ABU, outline=HITAM)
    g.polygon([(8, 2), (13, 4), (14, 8), (8, 8)], fill=ABU, outline=HITAM)
    px(g, [(4, 5), (5, 6), (11, 5), (10, 6)], PUTIH)
    px(g, [(3, 7), (12, 7), (8, 3)], MERAH_T)
    g.line([(7, 9), (9, 9)], fill=MERAH)
    return im

def petir_zeus():
    im, g = baru()
    g.polygon([(9, 1), (4, 8), (7, 8), (5, 15), (12, 7), (9, 7), (12, 1)], fill=EMAS, outline=(255, 255, 220))
    px(g, [(8, 4), (7, 6), (8, 10), (9, 12)], (255, 255, 255))
    px(g, [(2, 3), (13, 12), (3, 12)], EMAS_T)
    return im

def kepala_medusa():
    im, g = baru()
    g.rectangle([4, 4, 11, 11], fill=HIJAU, outline=HIJAU_G)
    g.rectangle([3, 6, 12, 10], fill=HIJAU, outline=HIJAU_G)
    px(g, [(5, 7), (6, 7), (9, 7), (10, 7)], (255, 255, 120))
    px(g, [(5, 7), (10, 7)], HITAM)
    g.line([(6, 10), (9, 10)], fill=HIJAU_G)
    for s, e in (((4, 4), (2, 1)), ((7, 3), (6, 0)), ((9, 3), (10, 0)), ((11, 4), (14, 1)), ((3, 6), (0, 5)), ((12, 6), (15, 5))):
        g.line([s, e], fill=HIJAU_T)
    return im

def trisula_poseidon():
    im, g = baru()
    g.line([(8, 5), (8, 15)], fill=(120, 170, 190), width=2)
    g.line([(3, 5), (13, 5)], fill=BIRU)
    for x in (3, 8, 13):
        g.line([(x, 5), (x, 1)], fill=BIRU)
        px(g, [(x, 0)], BIRU_T)
    px(g, [(7, 8), (9, 11)], BIRU_T)
    return im

def helm_hades():
    im, g = baru()
    g.polygon([(3, 12), (3, 6), (5, 3), (10, 3), (12, 6), (12, 12)], fill=(60, 55, 70), outline=HITAM)
    g.rectangle([5, 7, 10, 9], fill=HITAM)
    px(g, [(6, 8), (9, 8)], UNGU_T)
    g.line([(7, 2), (8, 2)], fill=UNGU)
    px(g, [(4, 5), (11, 5)], UNGU_G)
    for p in ((2, 4), (13, 4), (7, 0)):
        px(g, [p], UNGU_T)
    return im

def benang_ariadne():
    im, g = baru()
    g.ellipse([3, 4, 12, 13], fill=EMAS, outline=EMAS_G)
    for y in (6, 8, 10):
        g.line([(4, y), (11, y)], fill=EMAS_T)
    g.line([(12, 8), (15, 3)], fill=EMAS_T)
    px(g, [(15, 2)], PUTIH)
    return im

def mata_cyclops():
    im, g = baru()
    g.ellipse([1, 4, 14, 12], fill=PUTIH, outline=(150, 120, 90))
    g.ellipse([5, 4, 10, 12], fill=EMAS, outline=EMAS_G)
    g.ellipse([7, 6, 9, 10], fill=HITAM)
    px(g, [(7, 6)], PUTIH)
    g.arc([1, 2, 14, 10], 190, 350, fill=COKLAT_G)
    return im

def bulu_feniks():
    im, g = baru()
    # bulu: tangkai miring + helai melebar di tengah, warna api
    for i, y in enumerate(range(3, 14)):
        x = 12 - i                                              # tangkai
        lebar = (3 if 2 <= i <= 7 else 2 if i in (1, 8) else 1)
        c = MERAH if i < 4 else ORANYE if i < 8 else EMAS
        g.line([(x - lebar, y - lebar), (x, y)], fill=c)        # helai kiri
        g.line([(x, y), (x + lebar, y - lebar)], fill=(c[0], min(255, c[1] + 40), c[2]))
    for i, y in enumerate(range(3, 14)):
        g.point((12 - i, y), fill=EMAS_G)
    px(g, [(13, 2), (14, 1)], (255, 250, 210))
    return im

def apel_emas_hesperides():
    im, g = baru()
    g.ellipse([3, 4, 12, 13], fill=EMAS, outline=EMAS_G)
    g.line([(8, 4), (9, 1)], fill=COKLAT_G)
    g.polygon([(9, 2), (13, 1), (11, 4)], fill=HIJAU)
    px(g, [(5, 6), (6, 7)], (255, 250, 210))
    return im

def darah_hydra():
    im, g = baru()
    g.polygon([(5, 5), (10, 5), (11, 13), (4, 13)], fill=(190, 215, 225), outline=ABU_G)
    g.polygon([(5, 8), (10, 8), (11, 13), (4, 13)], fill=HIJAU, outline=HIJAU_G)
    g.rectangle([6, 2, 9, 4], fill=COKLAT, outline=COKLAT_G)
    px(g, [(6, 10), (9, 11), (7, 12)], HIJAU_T)
    return im

def lagu_sirene():
    im, g = baru()
    # cangkang nautilus: lingkaran mengecil berputar
    g.ellipse([1, 4, 13, 15], fill=(252, 232, 200), outline=(195, 155, 110))
    g.ellipse([4, 6, 12, 13], fill=(245, 215, 175), outline=(195, 155, 110))
    g.ellipse([6, 8, 11, 12], fill=(252, 232, 200), outline=(195, 155, 110))
    g.ellipse([8, 9, 10, 11], fill=(205, 165, 120))
    for y, x in ((5, 7), (7, 5), (11, 4), (13, 7)):
        px(g, [(x, y)], (225, 185, 140))
    px(g, [(13, 2), (15, 4), (12, 0)], BIRU_T)                 # nada
    return im

def cakar_griffin():
    im, g = baru()
    # tiga kuku melengkung dari pangkal berbulu
    for pangkal, lengkung in ((4, -1), (8, 0), (12, 1)):
        g.line([(pangkal, 12), (pangkal + lengkung, 8)], fill=EMAS)
        g.line([(pangkal + lengkung, 8), (pangkal + lengkung * 3, 5)], fill=EMAS_T)
        g.line([(pangkal + lengkung * 3, 5), (pangkal + lengkung * 4, 3)], fill=PUTIH)
        px(g, [(pangkal + lengkung * 4, 2)], (255, 255, 240))
    g.polygon([(2, 12), (13, 12), (12, 15), (3, 15)], fill=COKLAT, outline=COKLAT_G)
    px(g, [(5, 13), (8, 14), (11, 13)], (190, 150, 90))
    return im

ART = {
    "sandal_hermes": sandal_hermes, "aegis_athena": aegis_athena, "busur_apollo": busur_apollo,
    "mahkota_hera": mahkota_hera, "kapak_ares": kapak_ares, "petir_zeus": petir_zeus,
    "kepala_medusa": kepala_medusa, "trisula_poseidon": trisula_poseidon, "helm_hades": helm_hades,
    "benang_ariadne": benang_ariadne, "mata_cyclops": mata_cyclops, "bulu_feniks": bulu_feniks,
    "apel_emas_hesperides": apel_emas_hesperides, "darah_hydra": darah_hydra,
    "lagu_sirene": lagu_sirene, "cakar_griffin": cakar_griffin,
}

for nama, f in ART.items():
    f().save(f"{TEX}/{nama}.png")
    json.dump({"parent": "minecraft:item/generated", "textures": {"layer0": f"olympus:item/artefak/{nama}"}},
              open(f"{MOD}/{nama}.json", "w"))
    json.dump({"model": {"type": "minecraft:model", "model": f"olympus:item/artefak/{nama}"}},
              open(f"{ITM}/{nama}.json", "w"))
print("dibuat:", len(ART), "tekstur + model + item")
