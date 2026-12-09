"""Menyusun tokoh.json (koreografi 15 scene) untuk cerita 002. Jalankan: python3 stories/002-sari-bakau/susun.py
lalu: python -m engine.cli storyboard stories/002-sari-bakau"""
import json, pathlib

def K(t, pos, target, fov=40, aper=.9, roll=0):
    return {"t": t, "pos": pos, "target": target, "fov": fov, "aper": aper, **({"roll": roll} if roll else {})}
def cam(*ks, goyang=1): return {"kunci": list(ks), "goyang": goyang}

def _e(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def ikut_ombak(x, y, z0, z1, mulai, akhir, fov=44, dz=.8, n=7, ty=1.5):
    """Kamera samping yang mengikuti ombak (profil ombak terlihat dari samping)."""
    ks = []
    for i in range(n):
        t = i / (n - 1); u = (t - mulai) / max(.01, akhir - mulai); z = z0 + (z1 - z0) * _e(u)
        ks.append(K(t, [x, y, z + dz], [0, ty, z], fov, .6))
    return cam(*ks, goyang=.6)
def A(i, x, aksi="diam", **kw): return {"id": i, "x": x, "aksi": aksi, **kw}

TOKOH = json.loads((pathlib.Path(__file__).parent / "tokoh.json").read_text())["tokoh"]
HUTAN = lambda g0, g1, mulai=0, akhir=1: [
    {"jenis": "bakau", "x0": .08, "x1": .92, "z": -1.7, "n": 7, "tumbuh": [g0, g1], "mulai": mulai, "akhir": akhir, "skala": .9, "seed": 1},
    {"jenis": "bakau", "x0": .02, "x1": .98, "z": -2.9, "n": 8, "tumbuh": [g0, g1], "mulai": mulai, "akhir": akhir, "skala": 1.0, "seed": 2},
    {"jenis": "bakau", "x0": -.05, "x1": 1.05, "z": -4.2, "n": 8, "tumbuh": [g0, g1], "mulai": mulai, "akhir": akhir, "skala": 1.1, "seed": 3}]
BADAI_WAVE = {"jenis": "ombak", "z0": -30, "z1": -2.4, "tinggi": 4.6, "redam": .66, "zA": -7.0, "zB": -2.2, "mulai": .0, "akhir": .92}

adegan = {
 # 1 HOOK — Sari jongkok menanam, teman-teman tertawa di kanan; judul memantul
 "1": {"set": "pantai", "waktu": "pagi", "kamera": cam(K(0, [-.8, .75, 4.6], [.1, .7, -.2], 42, .6), K(1, [-.3, .85, 4.0], [.25, .72, -.2], 40, .6)),
       "aktor": [A("hero", .36, "tanam", z=-.2, hadap=1, yaw=.55), A("pengejek", .78, "tertawa", z=-1.1, hadap=-1, yaw=-.6, mulai=.0), A("teman1", .90, "tertawa", z=-.8, hadap=-1, yaw=-.5), A("teman2", .64, "senang", z=-.5, hadap=-1, yaw=-.3)],
       "props": [{"jenis": "tunas", "pos": [[.30, -1.3], [.46, -1.5], [.60, -1.2]], "mulai": .05, "jeda": .55}], "partikel": ["kilau"],
       "kartu": [{"jenis": "judul", "teks": "SARI & BAKAU", "sub": "Cerita Anak Pesisir", "y": .105, "skala": .8, "mulai": .02, "akhir": .78, "rot": -4}]},
 # 2 SETUP — perkenalan, lambai; lokasi
 "2": {"set": "pantai", "waktu": "pagi", "trans": {"jenis": "iris", "lama": .6, "fokus": "hero"},
       "kamera": cam(K(0, [2.4, 4.2, 8.6], [0, .8, -4], 46, .5), K(1, [.4, 1.35, 5.8], [-.1, 1.05, 0], 40, .9)),
       "aktor": [A("hero", .38, "lambai", z=0, hadap=1, yaw=.45)], "partikel": ["kilau"],
       "kartu": [{"jenis": "lokasi", "teks": "PANTAI UTARA JAWA", "mulai": .25, "akhir": 1, "y": .075}]},
 # 3 laut makin dekat — Sari memandang laut, ombak kecil menjilat pantai
 "3": {"set": "pantai", "waktu": "siang", "trans": {"jenis": "geser-kiri", "lama": .45},
       "kamera": cam(K(0, [-.9, 1.0, 2.8], [-.1, .85, -1.2], 46, .5), K(1, [-.4, 1.05, 2.0], [.2, .8, -3], 48, .5)),
       "aktor": [A("hero", .30, "tunjuk_laut", z=-.6, hadap=1, yaw=1.7)],
       "props": [{"jenis": "ombak", "z0": -16, "z1": -3.6, "tinggi": .55, "redam": 0, "mulai": 0, "akhir": 1}],
       "kartu": [{"jenis": "chip", "teks": "LAUT MAKIN DEKAT", "warna": "putih", "x": .5, "y": .11, "mulai": .3, "rot": -2}]},
 # 4 bawa 20 bibit
 "4": {"set": "pantai", "waktu": "pagi", "trans": {"jenis": "geser-kanan", "lama": .45},
       "kamera": cam(K(0, [-1.6, .85, 3.9], [-.2, .95, 0], 42, .9), K(1, [.3, .95, 3.5], [.2, .95, 0], 40, .9)),
       "aktor": [A("hero", .18, "bawa", z=0, jalan_ke=.62, mulai=.05, lama=.9, hadap=1)], "partikel": ["kilau"],
       "kartu": [{"jenis": "chip", "teks": "20 BIBIT BAKAU", "warna": "hijau", "x": .5, "y": .12, "mulai": .35, "rot": -3}]},
 # 5 Bimo di perahu
 "5": {"set": "pantai", "waktu": "pagi", "trans": {"jenis": "fade", "lama": .4},
       "kamera": cam(K(0, [-.3, 1.0, 5.6], [.45, .95, -.2], 40, .6), K(1, [.3, 1.1, 4.8], [.55, 1.0, -.2], 38, .8)),
       "aktor": [A("pengejek", .78, "duduk", z=-.2, y=.3, hadap=-1, yaw=-.35), A("hero", .26, "bangga", z=.2, hadap=1, yaw=.7)],
       "props": [{"jenis": "perahu", "x": .76, "z": -.2, "rot": 0, "skala": .7, "goyang": True}]},
 # 6 pengejek tertawa + bubble
 "6": {"set": "pantai", "waktu": "pagi", "trans": {"jenis": "zoom", "lama": .4}, "fokus": "pengejek",
       "kamera": cam(K(0, [-.9, 1.0, 6.6], [.5, 1.0, 0], 42, .6), K(.46, [-.5, 1.1, 6.0], [.55, 1.1, 0], 41, .8), K(.62, [.2, 1.25, 4.7], [.6, 1.35, 0], 36, 1.6), K(1, [.35, 1.25, 4.3], [.62, 1.35, 0], 35, 1.8)),
       "aktor": [A("pengejek", .78, "tertawa", z=-.2, y=.3, hadap=-1, yaw=-.3, aksi_akhir="sombong", ganti=.5)], "props": [{"jenis": "perahu", "x": .76, "z": -.2, "rot": 0, "skala": .7, "goyang": True}],
       "bubble": {"oleh": "pengejek", "teks": "Pohon kok ditanam di lumpur! Hanyut nanti!", "mulai": .52}, "garis": "fokus"},
 # 7 tenang menanam
 "7": {"set": "pantai", "waktu": "pagi", "trans": {"jenis": "fade", "lama": .5},
       "kamera": cam(K(0, [-.3, .8, 3.7], [.05, .6, -.8], 42, 1.0), K(.6, [.2, .85, 3.5], [.2, .6, -.8], 41, 1.0), K(1, [.5, .95, 4.0], [.25, .7, -.6], 40, .9)),
       "aktor": [A("hero", .42, "tanam", z=-.3, hadap=1, yaw=.5)],
       "props": [{"jenis": "tunas", "pos": [[.28, -1.2], [.38, -1.4], [.48, -1.2], [.58, -1.45], [.68, -1.2], [.33, -2.0], [.5, -2.1], [.64, -2.0]], "mulai": .08, "jeda": .55}], "partikel": ["kilau"]},
 # 8 tiap minggu, matahari bergeser
 "8": {"set": "pantai", "waktu": {"dari": "pagi", "ke": "senja"}, "trans": {"jenis": "tirai", "lama": .5},
       "kamera": cam(K(0, [-1.6, 1.2, 5.6], [-.3, .9, -.5], 42, .8), K(1, [1.6, 1.2, 5.2], [.3, .9, -.5], 42, .8)),
       "aktor": [A("hero", .18, "bawa", z=.1, jalan_ke=.46, mulai=.05, lama=.9, hadap=1), A("pengejek", .74, "tertawa", z=-.2, y=.3, hadap=-1, yaw=-.4)],
       "props": [{"jenis": "perahu", "x": .74, "z": -.2, "rot": 0, "skala": .7, "goyang": True}, {"jenis": "tunas", "pos": [[.15, -1.3], [.25, -1.5], [.35, -1.3], [.45, -1.5], [.55, -1.3], [.65, -1.5], [.3, -2.2], [.5, -2.3], [.7, -2.2]], "mulai": .0, "jeda": .35}],
       "kartu": [{"jenis": "chip", "teks": "TIAP MINGGU", "warna": "kuning", "x": .5, "y": .11, "mulai": .1, "rot": 2}]},
 # 9 dua tahun kemudian, hutan tumbuh
 "9": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "bintang", "lama": .65, "x": .5, "y": .5},
       "kamera": cam(K(0, [-1.3, .9, 5.6], [-.1, .9, -1.5], 44, .6), K(1, [.9, 1.0, 5.2], [.1, .9, -1.5], 42, .6)),
       "aktor": [A("hero", .42, "tunjuk", z=.8, hadap=1, yaw=.5)],
       "props": HUTAN(.18, 1.0, .12, .75), "partikel": ["kilau", "daun"],
       "kartu": [{"jenis": "waktu", "teks": "2 TAHUN KEMUDIAN", "ikon": "matahari", "y": .2, "mulai": .02, "akhir": .55}]},
 # 10 akar seperti tiang
 "10": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "ombak", "lama": .6},
        "kamera": cam(K(0, [-.9, .45, 2.4], [-.1, .45, -1.8], 44, 1.2), K(1, [.5, .35, 1.6], [0, .4, -1.8], 40, 1.6)),
        "aktor": [A("hero", .78, "pikir", z=.7, hadap=-1, yaw=-.5)], "props": HUTAN(1.0, 1.0, 0, 1)[:2],
        "kartu": [{"jenis": "stiker", "ikon": "akar", "x": .5, "y": .2, "ukuran": 230, "mulai": .25, "rot": -6}, {"jenis": "chip", "teks": "AKAR = TIANG KECIL", "warna": "kuning", "x": .5, "y": .31, "mulai": .45, "rot": 2}], "partikel": ["gelembung"]},
 # 11 memecah ombak, menahan tanah, rumah kepiting
 "11": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "gelembung", "lama": .55},
        "kamera": cam(K(0, [1.3, .9, 3.4], [-.2, 1.9, -1.5], 42, 1.0), K(1, [-1.1, 1.0, 3.4], [.2, 1.9, -1.5], 42, 1.0)),
        "aktor": [A("hero", .55, "bicara", z=-1.0, hadap=1, yaw=.7)], "props": HUTAN(1.0, 1.0, 0, 1)[:2],
        "kartu": [{"jenis": "catatan", "judul": "Akar Bakau", "langkah": [{"ikon": "ombak", "teks": "Memecah ombak"}, {"ikon": "akar", "teks": "Menahan tanah"}, {"ikon": "kepiting", "teks": "Rumah kepiting & ikan"}], "kaki": "satu pohon, banyak penjaga", "mulai": .05, "durasiAnim": 3.4, "y": .24, "skala": .8}]},
 # 12 satu pohon banyak penjaga
 "12": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "hati", "lama": .5, "fokus": "hero"},
        "kamera": cam(K(0, [0, 1.4, 4.8], [0, 1.0, -2], 44, .9), K(1, [0, 3.2, 8.5], [0, .9, -3], 50, .5)),
        "aktor": [A("hero", .5, "senang", z=1.0, hadap=1, yaw=0)], "props": HUTAN(1.0, 1.0, 0, 1), "partikel": ["kilau", "kelopak"],
        "kartu": [{"jenis": "stiker", "ikon": "hati", "x": .72, "y": .34, "ukuran": 170, "mulai": .2, "rot": 10}]},
 # 13 badai malam
 "13": {"set": "pantai", "waktu": "badai", "cuaca": "badai", "trans": {"jenis": "kilat", "lama": .5},
        "kamera": cam(K(0, [0, 1.3, 4.6], [0, 1.1, -9], 48, .8, -3), K(1, [.5, 1.1, 3.2], [-.1, 1.0, -9], 46, .8, 4), goyang=1.4),
        "aktor": [], "props": HUTAN(1.15, 1.15) + [BADAI_WAVE], "kilatJeda": 1.7},
 # 14 data: 66 persen
 "14": {"set": "pantai", "waktu": "badai", "cuaca": "hujan", "trans": {"jenis": "geser-atas", "lama": .45},
        "kamera": cam(K(0, [7.2, 1.9, -1.8], [-2.4, 1.0, -8.8], 44, .8, -4), K(1, [5.4, 1.6, -1.0], [-1.8, .9, -8.2], 42, .8, 3)),
        "aktor": [], "props": HUTAN(1.15, 1.15) + [dict(BADAI_WAVE, z0=-26, z1=-6.5, zA=-16, zB=-8.5, mulai=.05, akhir=.92)],
        "kartu": [{"jenis": "fakta", "judul": "TAHUKAH KAMU?", "kiri": {"judul": "TANPA BAKAU", "sub": "ombak penuh"}, "kanan": {"judul": "100 m BAKAU", "sub": "ombak mengecil"}, "turun": .66, "tunda": 1.3, "sumber": "TNC & Wetlands Int'l, 2012", "y": .22, "mulai": .1}]},
 # 15 pagi cerah, Bimo datang bawa sekarung bibit
 "15": {"set": "pantai", "waktu": "cerah", "trans": {"jenis": "hati", "lama": .6, "x": .5, "y": .55},
        "kamera": cam(K(0, [-.1, 1.0, 5.4], [.25, 1.0, 0], 42, .9), K(1, [.45, 1.1, 4.6], [.36, 1.05, 0], 40, .9)),
        "aktor": [A("hero", .38, "tepuk", z=.2, hadap=1, yaw=.5), A("pengejek", .95, "bawa", z=.7, jalan_ke=.72, mulai=.0, lama=.75, hadap=-1, aksi_akhir="bawa"), A("teman1", .1, "lambai", z=.8, hadap=1, yaw=.5), A("teman2", .5, "senang", z=-.7, hadap=1, yaw=0)],
        "props": HUTAN(1.15, 1.15)[:2], "partikel": ["konfeti", "kilau"], "konfetiT": .5, "pelangi": {"mulai": .2}, "sinar": .6,
        "kartu": [{"jenis": "stiker", "ikon": "bintang", "x": .8, "y": .24, "ukuran": 150, "mulai": .5, "rot": 12}]},
}
cfg = {"set": "pantai", "tokoh": TOKOH, "adegan": adegan}
# Transisi yang dipotong langsung (cut) karena macet di render GitHub: scene tujuan 2 (iris), 10 (ombak), 12 (hati).
# Kosongkan himpunan ini untuk memakai semua transisi yang tertulis di tiap scene.
TRANSISI_DIPOTONG = {"2", "10", "12"}
for _k in TRANSISI_DIPOTONG:
    adegan[_k]["trans"] = {"jenis": "potong", "lama": 0}

(pathlib.Path(__file__).parent / "tokoh.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print("tokoh.json ok", len(adegan), "scene")
