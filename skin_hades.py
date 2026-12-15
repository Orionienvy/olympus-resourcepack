"""Skin Hades bergaya God of War 3: bertubuh besar, bertelanjang dada, kulit pucat kelabu,
jubah/kulit api jiwa, helm bertanduk, lengan berbalut rantai besi.
Format skin Java 64x64 (model CLASSIC). -> pack/assets/olympus/textures/entity/dewa/hades.png
"""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = f"{ROOT}/pack/assets/olympus/textures/entity/dewa/hades.png"

# palet
KULIT, KULIT_G, KULIT_T = (176, 170, 168), (120, 114, 116), (208, 203, 200)
OTOT = (150, 143, 142)
BESI, BESI_G, BESI_T = (92, 96, 104), (54, 57, 64), (140, 146, 156)
EMAS, EMAS_G = (198, 158, 62), (132, 100, 32)
API, API_T, API_G = (120, 55, 160), (190, 120, 240), (70, 25, 100)
HITAM, GELAP = (18, 16, 22), (36, 32, 40)
MATA = (235, 170, 255)

im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
g = ImageDraw.Draw(im)

def kotak(x, y, w, h, c):
    g.rectangle([x, y, x + w - 1, y + h - 1], fill=c)

def bintik(pts, c):
    for p in pts:
        g.point(p, fill=c)

# ---------------------------------------------------------------- KEPALA (8x8 muka di 8,8)
# urutan muka kepala: kanan(0,8) depan(8,8) kiri(16,8) belakang(24,8) atas(8,0) bawah(16,0)
for x in (0, 8, 16, 24):
    kotak(x, 8, 8, 8, KULIT)
kotak(8, 0, 8, 8, GELAP)          # atas kepala: rambut gelap
kotak(16, 0, 8, 8, KULIT_G)       # bawah dagu
# wajah: mata menyala, mulut keras, janggut
kotak(8, 8, 8, 3, GELAP)                       # bayangan helm/dahi
bintik([(10, 11), (11, 11), (13, 11), (14, 11)], MATA)
bintik([(10, 12), (14, 12)], (255, 220, 255))
kotak(9, 14, 6, 2, KULIT_G)                    # janggut
bintik([(11, 13), (12, 13)], KULIT_G)
# sisi kepala: rambut gelap menjuntai
kotak(0, 8, 8, 4, GELAP); kotak(16, 8, 8, 4, GELAP)
kotak(24, 8, 8, 6, GELAP)                      # belakang kepala: rambut

# ---------------------------------------------------------------- LAPIS KEPALA (helm bertanduk) 32..63, 0..15
kotak(40, 8, 8, 8, BESI)                       # depan helm
kotak(32, 8, 8, 8, BESI_G); kotak(48, 8, 8, 8, BESI_G); kotak(56, 8, 8, 8, BESI_G)
kotak(40, 0, 8, 8, BESI_T)                     # atas helm
# bukaan wajah
kotak(41, 11, 6, 5, (0, 0, 0, 0))
# tanduk: tepi kiri/kanan helm depan naik
bintik([(40, 8), (40, 9), (47, 8), (47, 9)], EMAS)
bintik([(41, 8), (46, 8)], EMAS_G)
# tanduk di sisi (lapis kiri/kanan) supaya tampak menonjol
for x0, arah in ((32, 1), (48, 1)):
    bintik([(x0 + 1, 8), (x0 + 2, 9), (x0 + 3, 10)], EMAS)
    bintik([(x0 + 1, 9), (x0 + 2, 10)], EMAS_G)
# api jiwa di puncak helm
bintik([(42, 0), (45, 0), (43, 1), (44, 1)], API_T)
bintik([(41, 1), (46, 1)], API)

# ---------------------------------------------------------------- BADAN (20,20 depan 8x12)
kotak(20, 20, 8, 12, KULIT)                    # dada telanjang
kotak(32, 20, 8, 12, KULIT)                    # punggung
kotak(16, 20, 4, 12, KULIT_G)                  # sisi kanan
kotak(28, 20, 4, 12, KULIT_G)                  # sisi kiri
kotak(20, 16, 8, 4, KULIT_T)                   # atas (bahu)
kotak(28, 16, 8, 4, KULIT_G)                   # bawah
# otot dada & perut
kotak(21, 22, 2, 3, OTOT); kotak(25, 22, 2, 3, OTOT)
for y in (26, 28, 30):
    kotak(22, y, 1, 1, KULIT_G); kotak(25, y, 1, 1, KULIT_G)
# ikat pinggang emas + kain gelap
kotak(20, 30, 8, 2, GELAP)
bintik([(23, 30), (24, 30)], EMAS)
# rantai melintang di dada
for i, (x, y) in enumerate(((20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28))):
    g.point((x, y), fill=BESI_T if i % 2 == 0 else BESI)
    g.point((x, y + 1), fill=BESI_G)
bintik([(20, 27), (21, 28), (26, 22), (27, 23)], BESI_G)
# bara jiwa di punggung
bintik([(34, 23), (36, 26), (35, 29)], API)

# ---------------------------------------------------------------- LENGAN KANAN (44,20) 4x12
for x in (40, 44, 48, 52):
    kotak(x, 20, 4, 12, KULIT)
kotak(44, 16, 4, 4, KULIT_T); kotak(48, 16, 4, 4, KULIT_G)
# balutan rantai di lengan
for y in (22, 25, 28):
    kotak(44, y, 4, 1, BESI_T)
    kotak(40, y, 4, 1, BESI_G)
    kotak(48, y, 4, 1, BESI_G)
    bintik([(45, y), (47, y)], BESI)
kotak(44, 20, 4, 1, EMAS_G)                    # gelang bahu
# sarung tangan besi
kotak(44, 29, 4, 3, BESI); kotak(40, 29, 4, 3, BESI_G); kotak(48, 29, 4, 3, BESI_G); kotak(52, 29, 4, 3, BESI_G)

# ---------------------------------------------------------------- LENGAN KIRI (36,52) 4x12
for x in (32, 36, 40, 44):
    kotak(x, 52, 4, 12, KULIT)
kotak(36, 48, 4, 4, KULIT_T); kotak(40, 48, 4, 4, KULIT_G)
for y in (54, 57, 60):
    kotak(36, y, 4, 1, BESI_T)
    kotak(32, y, 4, 1, BESI_G)
    kotak(40, y, 4, 1, BESI_G)
    bintik([(37, y), (39, y)], BESI)
kotak(36, 52, 4, 1, EMAS_G)
kotak(36, 61, 4, 3, BESI); kotak(32, 61, 4, 3, BESI_G); kotak(40, 61, 4, 3, BESI_G); kotak(44, 61, 4, 3, BESI_G)

# ---------------------------------------------------------------- KAKI KANAN (4,20) 4x12
for x in (0, 4, 8, 12):
    kotak(x, 20, 4, 12, GELAP)                 # celana/kain gelap
kotak(4, 16, 4, 4, GELAP); kotak(8, 16, 4, 4, HITAM)
kotak(4, 28, 4, 4, BESI_G)                     # sepatu besi
kotak(0, 28, 4, 4, BESI_G); kotak(8, 28, 4, 4, BESI_G); kotak(12, 28, 4, 4, BESI_G)
bintik([(5, 22), (6, 25)], API_G)

# ---------------------------------------------------------------- KAKI KIRI (20,52) 4x12
for x in (16, 20, 24, 28):
    kotak(x, 52, 4, 12, GELAP)
kotak(20, 48, 4, 4, GELAP); kotak(24, 48, 4, 4, HITAM)
kotak(20, 60, 4, 4, BESI_G); kotak(16, 60, 4, 4, BESI_G); kotak(24, 60, 4, 4, BESI_G); kotak(28, 60, 4, 4, BESI_G)
bintik([(21, 54), (22, 57)], API_G)

# ---------------------------------------------------------------- LAPIS LUAR BADAN (jubah bara) 20,36 8x12
kotak(20, 36, 8, 12, (0, 0, 0, 0))
# hanya bara di tepi bawah + beberapa titik, supaya dada telanjang & rantai tetap terlihat
for x in range(20, 28):
    g.point((x, 47), fill=API_G)
    if x % 2 == 0:
        g.point((x, 46), fill=API_G)
bintik([(20, 44), (27, 44), (21, 45), (26, 45)], API_G)
bintik([(20, 45), (27, 45)], API)
bintik([(21, 47), (25, 47)], API_T)

im.save(OUT)
print("skin Hades ditulis:", OUT, im.size)
im.resize((256, 256), Image.NEAREST).save("/tmp/hades_skin_baru.png")
