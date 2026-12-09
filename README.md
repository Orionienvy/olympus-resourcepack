# Olympus Resource Pack

Resource pack Java untuk Season 2 "Olympus" (server Cesttles Exsplore): model 3D makhluk mitologi Yunani.

**Status:** 25 makhluk sudah dikonversi dan dirilis (lihat Releases; versi terbaru v0.5). Model dibangun bergaya "kubus besar + tulang berengsel".

## Isi repo
- `pack/` — isi resource pack (di-zip lalu dipublikasikan lewat GitHub Releases). Target Minecraft 26.2 (resource pack versi 88).
- `sumber-bedrock/` — model sumber (`*.geo.json` + tekstur PNG) 25 makhluk; bisa dibuka di Blockbench.
- `pratinjau/` — gambar lembar ringkasan makhluk.

## Makhluk
Minotaur, Pegasus, Cerberus, Hydra Lerna, Kentaur, Cyclops, Medusa, Feniks, Kraken, Griffin, Kimera, Harpi, Singa Nemea,
Sphinx, Scylla, Talos, Burung Stymphalia, Banteng Kreta, Python, Satir, Ladon, Lamia, Hippocampus, Charybdis, Rusa Kerynea.

Semua model dan tekstur dibuat dari nol untuk proyek ini.

## Konversi & pemasangan
- `makhluk_blok*.py` — pembangkit model (alat bantu di komputer pembuat; tidak dijalankan oleh server maupun game). `pack_olympus.py` mengonversi `sumber-bedrock/*` ke model item Java (`pack/assets/olympus/...`). Java hanya mengizinkan rotasi satu sumbu per elemen, jadi kubus berputar bebas dipotong menjadi irisan balok (pendekatan; tepi organik tampak agak bertangga). Model diskalakan agar muat di rentang -16..32; `skala.json` menyimpan faktor skala display entity.
- Model dipakai lewat komponen `minecraft:item_model` = `olympus:<nama>` pada `item_display`.
- Rilis: unduh `olympus-pack.zip` dari halaman Releases. Server mengirim pack hanya saat pemain masuk dunia Olympus (plugin Olympus).
