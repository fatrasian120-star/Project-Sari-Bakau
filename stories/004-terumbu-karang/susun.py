"""Menyusun tokoh.json (koreografi 13 scene) untuk cerita 004. Jalankan: python3 stories/004-terumbu-karang/susun.py
lalu: python -m engine.cli storyboard stories/004-terumbu-karang  (lalu tempel durasi dari suara/batas.json)"""
import json, pathlib

def K(t, pos, target, fov=40, aper=.9, roll=0):
    return {"t": t, "pos": pos, "target": target, "fov": fov, "aper": aper, **({"roll": roll} if roll else {})}
def cam(*ks, goyang=1): return {"kunci": list(ks), "goyang": goyang}
def A(i, x, aksi="diam", **kw): return {"id": i, "x": x, "aksi": aksi, **kw}

D = pathlib.Path(__file__).parent
TOKOH = json.loads((D / "tokoh_dasar.json").read_text())["tokoh"]
TOKOH["ayah"] = {"kulit": "#a9693f", "warna": "#3d6a86", "celana": "#34343f", "rambut": "#14100e", "gayaRambut": "rapi", "kumis": True, "topi": "caping", "lengan": "panjang"}
DY = -3.2
def SW(x, aksi, z=.4, y=.55, **kw): return A("hero", x, aksi, z=z, y=y, hadap=1, yaw=1.0, skala=.7, **kw)
   # dasar laut
KOLONI = {"jenis": "karang", "x": .5, "z": 0, "tipe": "cabang", "warna": 0, "skala": .9}
PERAHU = {"jenis": "perahu", "x": .5, "z": -9, "laut": True, "skala": .85, "goyang": True}

KLASTER = [{**KOLONI, "x": .22, "z": -1.3, "tipe": "kipas", "warna": 5, "skala": 1.15, "benih": 11}, {**KOLONI, "x": .74, "z": -1.1, "tipe": "otak", "warna": 2, "skala": 1.1, "benih": 12},
           {**KOLONI, "x": .64, "z": -.1, "tipe": "anemon", "warna": 1, "skala": 1.7, "benih": 13}, {**KOLONI, "x": .14, "z": -.4, "tipe": "tabung", "warna": 4, "skala": 1.1, "benih": 14},
           {**KOLONI, "x": .36, "z": .8, "tipe": "bintang", "warna": 0, "skala": 1.3, "benih": 15}, {**KOLONI, "x": .9, "z": .9, "tipe": "bulu", "warna": 3, "skala": 1.0, "benih": 16}, {**KOLONI, "x": .86, "z": .2, "tipe": "meja", "warna": 3, "skala": .9, "benih": 17}]
adegan = {
 "1": {"set": "laut", "aktor": [], "waktu": "bawah", "sinar": .6,
       "kamera": cam(K(0, [-2.6, DY + 1.2, 5.2], [0, DY + .7, 0], 44, .5), K(1, [-1.6, DY + 1.0, 4.2], [0, DY + .6, 0], 42, .6)),
       "props": [dict(KOLONI), {"jenis": "jangkar", "jalur": [[0, .5, -.2, 0], [.85, .5, DY + .65, 0], [1, .5, DY + .65, 0]]}, {"jenis": "ikan", "n": 14, "x": .5, "z": 0, "r": 1.6}],
       "partikel": ["kilau"],
       "kartu": [{"jenis": "judul", "teks": "RUMAH IKAN", "sub": "Cerita Anak Pesisir", "y": .105, "skala": .62, "mulai": .02, "akhir": .8, "rot": -4}]},
 "2": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "fade", "lama": .5},
       "kamera": cam(K(0, [-1.4, 1.5, -3.4], [.35, 1.0, -9], 48, .7), K(1, [-.6, 1.5, -4.2], [.4, 1.05, -9], 46, .8)),
       "aktor": [A("hero", .36, "lambai", z=-9, y=.34, hadap=1, yaw=.5), A("pengejek", .6, "diam", z=-9, y=.34, hadap=-1, yaw=-.5), A("ayah", .88, "diam", z=-9, y=.34, hadap=-1, yaw=-.9)],
       "props": [PERAHU], "partikel": ["kilau"], "kartu": [{"jenis": "lokasi", "teks": "PERAIRAN PESISIR", "mulai": .3, "akhir": 1, "y": .075}]},
 # 3 Ayah mematikan mesin, jangkar dilepas ke air
 "3": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "geser-kiri", "lama": .45}, "fokus": "ayah",
       "kamera": cam(K(0, [-.9, 1.4, -3.2], [.6, 1.1, -9], 48, .7), K(1, [-.3, 1.35, -3.8], [.64, 1.05, -9], 46, .8)),
       "aktor": [A("ayah", .66, "tunjuk_laut", z=-9, y=.34, hadap=-1, yaw=-.7), A("hero", .38, "diam", z=-9, y=.34, hadap=1, yaw=.6)],
       "props": [PERAHU, {"jenis": "cipratan", "x": .52, "z": -8.0, "mulai": .72, "skala": .9}], "partikel": ["kilau"]},
 # 4 jangkar meluncur turun, dasar jernih penuh terumbu
 "4": {"set": "laut", "aktor": [], "waktu": "bawah", "trans": {"jenis": "fade", "lama": .45}, "sinar": .6,
       "kamera": cam(K(0, [-5.5, DY + 2.2, 7.5], [0, DY + 1.2, -1], 50, .6), K(1, [4.5, DY + 1.8, 7.0], [0, DY + .6, -1], 50, .6)),
       "props": [dict(KOLONI), *KLASTER, {"jenis": "jangkar", "jalur": [[0, .5, -.2, 0], [1, .5, DY + 1.9, 0]], "rot": .2}, {"jenis": "ikan", "n": 16, "skala": 1.5, "x": .35, "z": -2, "r": 2.4}, {"jenis": "ikan", "n": 10, "skala": 1.4, "x": .7, "z": -4, "r": 2.0, "benih": 2, "warna": [[.3, .75, .95], [.5, .9, 1], [.95, .5, .8]]}], "partikel": ["kilau"]},
 # 5 Sari berseru: tunggu, ada karang
 "5": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "potong", "lama": 0}, "fokus": "hero",
       "kamera": cam(K(0, [.0, 1.3, -3.6], [.3, 1.25, -9], 44, .7), K(1, [.3, 1.3, -4.4], [.35, 1.3, -9], 40, .9)),
       "aktor": [A("hero", .4, "tunjuk_laut", z=-9, y=.34, hadap=1, yaw=.4), A("pengejek", .66, "diam", z=-9, y=.34, hadap=-1, yaw=-.5), A("ayah", .9, "diam", z=-9, y=.34, hadap=-1, yaw=-.9)],
       "props": [PERAHU], "bubble": {"oleh": "hero", "teks": "Yah, tunggu! Di bawah ada karang!", "mulai": .1}, "narasi": "Aku berseru, \"Yah, tunggu! Di bawah ada karang!\""},
 # 6 terlambat: jangkar mendarat
 "6": {"set": "laut", "aktor": [], "waktu": "bawah", "trans": {"jenis": "zoom", "lama": .4}, "sinar": .5,
       "kamera": cam(K(0, [-2.8, DY + 2.0, 5.0], [0, DY + 1.0, 0], 46, .8), K(1, [-2.0, DY + 1.0, 4.4], [0, DY + .5, 0], 44, 1.0)),
       "props": [dict(KOLONI), *KLASTER, {"jenis": "jangkar", "jalur": [[0, .5, DY + 2.2, 0], [.5, .5, DY + .75, 0], [.6, .5, DY + .62, 0], [1, .5, DY + .65, 0]], "rot": .2}], "partikel": ["kilau"],
       "narasi": "Terlambat, jangkar sudah mendarat."},
 # 7 Bimo menunjuk dan tertawa
 "7": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "fade", "lama": .4}, "fokus": "pengejek",
       "kamera": cam(K(0, [.2, 1.3, -3.6], [.2, 1.25, -9], 44, .7), K(1, [.5, 1.3, -4.4], [.25, 1.3, -9], 40, .9)),
       "aktor": [A("pengejek", .62, "tunjuk_laut", z=-9, y=.34, hadap=-1, yaw=-.6, aksi_akhir="tertawa", ganti=.45), A("hero", .36, "diam", z=-9, y=.34, hadap=1, yaw=.5)],
       "props": [PERAHU], "bubble": {"oleh": "pengejek", "teks": "Ah, itu cuma batu warna-warni!", "mulai": .45}, "garis": "fokus",
       "narasi": "Bimo menunjuk ke bawah dan tertawa, \"Ah, itu cuma batu warna-warni!\""},
 # 8 Sari memakai kacamata selam lalu melompat menyelam
 "8": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "potong", "lama": 0}, "fokus": "hero",
       "kamera": cam(K(0, [-.6, 1.5, -5.0], [-.1, 1.0, -9], 44, .8), K(.6, [-1.0, 1.5, -3.6], [-.1, .8, -8.8], 50, .9), K(1, [-1.4, 1.3, -3.4], [-.4, -.2, -8.4], 50, .9)),
       "aktor": [A("hero", .42, "diam", z=-9, y=.34, hadap=-1, yaw=-.55, aksi_akhir="kacamata_selam", ganti=.3, yk=[[0, .34], [.67, .34], [.735, .87], [.79, .55], [.87, -.5, "j"], [.95, -1.8]], xk=[[0, .42], [.7, .42], [.9, .24]], zk=[[0, -9], [.7, -9], [.9, -8.2]], yaw_akhir=-1.1), A("pengejek", .66, "sombong", z=-9, y=.34, hadap=-1, yaw=-.5), A("ayah", .9, "diam", z=-9, y=.34, hadap=-1, yaw=-.9)],
       "props": [PERAHU, {"jenis": "cipratan", "x": .12, "z": -8.0, "mulai": .86, "skala": 1.1}], "partikel": ["kilau"]},
 "9": {"set": "laut", "aktor": [SW(.12, "berenang", xk=[[0, .02], [.5, .22]], aksi_akhir="melayang_kaget", ganti=.5, yaw_akhir=.5)], "waktu": "bawah", "trans": {"jenis": "zoom", "lama": .4}, "sinar": .5,
       "kamera": cam(K(0, [-2.4, DY + 1.0, 4.2], [0, DY + .45, 0], 44, 1.0), K(1, [2.0, DY + .9, 3.6], [0, DY + .45, 0], 42, 1.2)),
       "props": [{**KOLONI, "patah": [.05, .5]}, {"jenis": "jangkar", "jalur": [[0, .5, DY + .65, 0], [1, .5, DY + .6, 0]], "rot": .2}], "partikel": ["kilau"],
       "kartu": [{"jenis": "chip", "teks": "KARANG PATAH", "warna": "kuning", "x": .5, "y": .12, "mulai": .5, "rot": -2}]},
 "10": {"set": "laut", "aktor": [SW(.18, "melayang_sedih", y=.7)], "waktu": "redup", "trans": {"jenis": "fade", "lama": .4}, "sinar": .35,
       "kamera": cam(K(0, [-1.6, DY + 1.6, 4.6], [0, DY + .8, 0], 46, .9), K(1, [-.6, DY + 2.2, 5.0], [0, DY + 1.3, -.4], 46, .9)),
       "props": [{**KOLONI, "patah": [0, .01]}, {"jenis": "jangkar", "jalur": [[0, .5, DY + .6, 0], [1, .5, DY + .6, 0]], "rot": .2}, {"jenis": "ikan", "n": 16, "skala": 1.7, "x": .5, "z": 0, "r": 1.4, "sembunyi": [.1, .6], "rumah": [-.3, DY + .35, -.6]}],
       "kartu": [{"jenis": "chip", "teks": "HA HA HA!", "warna": "merah", "x": .78, "y": .12, "mulai": .4, "rot": 6}]},
 "11": {"set": "laut", "aktor": [], "waktu": "bawah", "trans": {"jenis": "fade", "lama": .5}, "sinar": .6,
        "kamera": cam(K(0, [-3.4, DY + 1.1, 4.6], [0, DY + .75, -1], 50, .7), K(1, [3.2, DY + 1.0, 4.2], [0, DY + .7, -1], 50, .7)),
        "props": [dict(KOLONI), *KLASTER, {"jenis": "ikan", "n": 22, "skala": 1.6, "x": .4, "z": -3, "r": 2.6}, {"jenis": "ikan", "n": 16, "skala": 1.6, "x": .6, "z": -5, "r": 2.2, "benih": 3, "warna": [[.3, .75, .95], [.95, .5, .8], [.4, .9, .6]]}], "partikel": ["kilau"],
        "kartu": [{"jenis": "stat", "angka": 1, "awalan": "< ", "akhiran": "%", "sub": "LUAS LAUTAN", "x": .5, "y": .2, "mulai": .06, "akhir": .46, "skala": .8},
                  {"jenis": "stat", "angka": 25, "awalan": "± ", "akhiran": "%", "sub": "JENIS MAKHLUK LAUT", "x": .5, "y": .2, "mulai": .54, "akhir": 1, "skala": .8}]},
 "12": {"set": "laut", "aktor": [A("hero", .5, "melayang_pegang", z=-.1, y=.3, yaw=0, skala=.8)], "waktu": "bawah", "trans": {"jenis": "potong", "lama": 0}, "sinar": .6,
        "kamera": cam(K(0, [-.4, DY + 1.3, 4.6], [0, DY + .95, 0], 44, 1.0), K(1, [0, DY + 1.25, 4.0], [0, DY + .9, 0], 40, 1.0)),
        "props": [{**KOLONI, "x": .5, "z": .42, "y": DY + .62, "rot": .4, "tipe": "meja", "warna": 3, "skala": .42, "tumbuh": [.7, 1.1]}, {**KOLONI, "x": .15, "z": -.6, "tipe": "otak", "warna": 4, "skala": .8, "benih": 4},
                  {"jenis": "ikan", "n": 14, "skala": 1.0, "x": .5, "y": DY + 1.0, "z": 0, "r": 1.6, "benih": 5}, {"jenis": "ikan", "n": 10, "skala": .9, "x": .5, "y": DY + .6, "z": 0, "r": 1.3, "benih": 6, "warna": [[.3, .75, .95], [.95, .5, .8]]}],
        "partikel": ["kilau"], "kartu": [{"jenis": "chip", "teks": "WAKTU DIPERCEPAT", "warna": "kuning", "x": .5, "y": .1, "mulai": .05, "rot": -2}, {"jenis": "stat", "angka": 1, "awalan": "< ", "akhiran": " cm", "sub": "TUMBUH PER TAHUN", "x": .5, "y": .2, "mulai": .35, "skala": .8}]},
 # 13 Sari naik, menceritakan pada Ayah
 "13": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "fade", "lama": .45}, "fokus": "hero",
        "kamera": cam(K(0, [-.2, 1.3, -3.8], [.5, 1.15, -9], 44, .8), K(1, [.2, 1.3, -4.6], [.55, 1.2, -9], 40, .9)),
        "aktor": [A("hero", .42, "jelaskan", z=-9, y=.34, hadap=1, yaw=.6), A("ayah", .68, "heran", z=-9, y=.34, hadap=-1, yaw=-.6)],
        "props": [PERAHU, {"jenis": "cipratan", "x": .3, "z": -8.0, "mulai": .02, "skala": .6}], "partikel": ["kilau"]},
 "14": {"set": "laut", "aktor": [SW(.05, "berenang", xk=[[0, .02], [.5, .2]], aksi_akhir="melayang_senang", ganti=.55, yaw_akhir=.5)], "waktu": "bawah", "trans": {"jenis": "fade", "lama": .5}, "sinar": .6,
        "kamera": cam(K(0, [-2.2, DY + 1.2, 4.6], [0, DY + .7, 0], 46, 1.0), K(.6, [-.6, DY + 1.8, 5.6], [.6, DY + 1.1, 0], 48, .8), K(1, [1.4, DY + 1.6, 5.2], [1.4, DY + .7, .6], 46, .8)),
        "props": [{**KOLONI, "patah": [0, .01]}, {"jenis": "jangkar", "jalur": [[0, .5, DY + .6, 0], [.35, .5, DY + 1.8, 0], [.7, .75, DY + 1.8, .6], [1, .75, DY + .02, .6]], "rot": .2},
                  {"jenis": "ikan", "n": 18, "skala": 1.7, "x": .5, "z": 0, "r": 1.5, "sembunyi": [0, .01], "muncul": [.5, .95], "rumah": [-.3, DY + .35, -.6]}], "partikel": ["kilau"]},
 # 15 ikan keluar lagi di sekitar jangkar yang kini di pasir
 "15": {"set": "laut", "aktor": [SW(.15, "melayang_senang", y=.7)], "waktu": "bawah", "trans": {"jenis": "fade", "lama": .4}, "sinar": .65,
        "kamera": cam(K(0, [-2.0, DY + 1.5, 5.4], [.8, DY + .8, 0], 46, .9), K(1, [.4, DY + 1.7, 5.0], [.8, DY + .8, 0], 46, .9)),
        "props": [{**KOLONI, "patah": [0, .01]}, *KLASTER, {"jenis": "jangkar", "jalur": [[0, .75, DY + .02, .6], [1, .75, DY + .02, .6]], "rot": .2},
                  {"jenis": "ikan", "n": 18, "skala": 1.7, "x": .5, "z": 0, "r": 1.5, "sembunyi": [0, .01], "muncul": [0, .6], "rumah": [-.3, DY + .35, -.6]}, {"jenis": "ikan", "n": 10, "skala": 1.4, "x": .6, "z": -1, "r": 1.9, "benih": 8, "warna": [[.3, .75, .95], [.95, .5, .8], [.4, .9, .6]]}], "partikel": ["kilau"],
        "narasi": "Bimo melihat ikan-ikan keluar lagi,"},
 # 16 Bimo malu, minta jangkar di pasir
 "16": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "geser-kanan", "lama": .45}, "fokus": "pengejek",
        "kamera": cam(K(0, [-.2, 1.4, -4.8], [.3, 1.0, -9], 40, .8), K(1, [.4, 1.35, -5.6], [.35, 1.1, -9], 34, 1.0)),
        "aktor": [A("pengejek", .6, "malu", z=-9, y=.34, hadap=-1, yaw=-.5), A("hero", .36, "senang", z=-9, y=.34, hadap=1, yaw=.5), A("ayah", .86, "senang", z=-9, y=.34, hadap=-1, yaw=-.8)], "props": [PERAHU], "partikel": ["kilau"],
        "bubble": {"oleh": "pengejek", "teks": "Pak, jangkarnya di pasir saja, ya.", "mulai": .3}, "garis": "fokus",
        "kartu": [{"jenis": "stiker", "ikon": "bintang", "x": .8, "y": .26, "ukuran": 150, "mulai": .6, "rot": 12}],
        "narasi": "lalu berkata pelan, \"Pak, jangkarnya di pasir saja, ya.\""},
}
cfg = {"set": "pantai", "tokoh": TOKOH, "adegan": adegan, "pisah": [[13, "lalu"], [5, "Bimo"], [5, "Terlambat"]]}
(D / "tokoh.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print("tokoh.json ok", len(adegan), "scene")
