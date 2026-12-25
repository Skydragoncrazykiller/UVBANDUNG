# UV dan Heat Index Bandung (ITB)

[![Update data](https://github.com/Skydragoncrazykiller/UVBANDUNG/actions/workflows/update.yml/badge.svg)](https://github.com/Skydragoncrazykiller/UVBANDUNG/actions/workflows/update.yml)
[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Skydragoncrazykiller/UVBANDUNG/blob/main/notebook/Bandung_UV_HeatIndex.ipynb)

Pemantauan intensitas sinar UV dan heat index di kampus ITB Ganesha, Bandung, per segmen waktu dalam sehari. Data diambil dari Open-Meteo setiap jam melalui GitHub Actions, lalu diterjemahkan menjadi tindakan praktis untuk setiap segmen waktu.

**Dasbor:** <https://skydragoncrazykiller.github.io/UVBANDUNG/> · **Notebook analisis:** [`notebook/Bandung_UV_HeatIndex.ipynb`](notebook/Bandung_UV_HeatIndex.ipynb) · **Metodologi:** [`METODOLOGI.md`](METODOLOGI.md)

## Kondisi hari ini

<!-- TODAY:START -->
**Sabtu, 26 Desember 2026** · 03:50 WIB

| Puncak UV | Jam proteksi | Heat index maks |
|---|---|---|
| **7,3** Tinggi (13:00) | 12:00–17:00 | **29,4 °C** Waspada |

| Segmen | Jam (WIB) | UV maks | Heat index maks | Std | Tindakan |
|---|---|---|---|---|---|
| **Dini hari** (berlangsung) | 00:00–06:00 | Tidak ada | **22,6 °C** Aman | HI 22–24 °C | • Tabir surya tidak diperlukan<br>• Bawa payung |
| **Pagi** | 06:00–10:00 | **1,6** Rendah (09:00) | **24,9 °C** Aman | UV 1,6–5,9<br>HI 24–26 °C | • SPF 30+ dan kacamata hitam<br>• Cari teduh saat terik<br>• Mendung tidak mengurangi risiko UV<br>• Bawa payung |
| **Siang** | 10:00–15:00 | **7,3** Tinggi (13:00) | **29,4 °C** Waspada | UV 7,3–8,2<br>HI 26–32 °C | • Hindari luar ruang tanpa naungan<br>• Bila perlu SPF 50+, topi, pakaian menutup<br>• Bawa botol minum<br>• Minum sebelum haus<br>• Mendung tidak mengurangi risiko UV<br>• Bawa payung |
| **Sore** | 15:00–18:00 | **3,9** Sedang (16:00) | **26,2 °C** Aman | UV 0,6–3,9<br>HI 25–28 °C | • SPF 30+ dan kacamata hitam<br>• Cari teduh saat terik<br>• Bawa botol minum<br>• Minum sebelum haus<br>• Mendung tidak mengurangi risiko UV |
| **Malam** | 18:00–24:00 | Tidak ada | **24,3 °C** Aman | HI 23–25 °C | • Tabir surya tidak diperlukan |

<sub>Data: Open-Meteo. Angka adalah keluaran model, bukan pengukuran sensor di ITB; lihat [METODOLOGI.md](METODOLOGI.md) untuk asumsi dan ketidakpastian.</sub>
<!-- TODAY:END -->

![UV dan heat index per jam hari ini](docs/today.png)

<details>
<summary>Rincian per jam</summary>

<!-- HOURLY:START -->
| Jam | UV | Heat index (°C) | Suhu (°C) | RH (%) | Awan (%) |
|---:|---:|---:|---:|---:|---:|
| 05:00 | 0,0 | 21,5 | 20,9 | 93 | 100 |
| 06:00 | 0,0 | 21,4 | 20,8 | 93 | 100 |
| 07:00 | 0,7 | 22,3 | 21,7 | 91 | 100 |
| 08:00 | 1,4 | 23,7 | 23,1 | 85 | 100 |
| 09:00 | 1,6 | 24,9 | 24,4 | 76 | 100 |
| 10:00 | 1,3 | 24,9 | 24,5 | 74 | 98 |
| 11:00 | 2,9 | 27,9 | 26,5 | 67 | 88 |
| 12:00 | 4,4 | 29,4 | 27,7 | 64 | 95 |
| 13:00 | 7,3 | 26,5 | 25,9 | 74 | 99 |
| 14:00 | 4,6 | 26,1 | 25,6 | 74 | 99 |
| 15:00 | 3,7 | 26,2 | 25,7 | 70 | 98 |
| 16:00 | 3,9 | 25,9 | 25,4 | 72 | 99 |
| 17:00 | 1,6 | 25,4 | 24,9 | 73 | 99 |
| 18:00 | 0,3 | 24,3 | 23,8 | 79 | 97 |
<!-- HOURLY:END -->

</details>

## Tren 14 hari terakhir

![UV dan heat index maksimum per segmen](docs/trend.png)

## Cara membaca

Hari dibagi menjadi lima segmen (WIB). Untuk tiap segmen diambil nilai **maksimum** UV dan heat index, yaitu kondisi terburuk dalam segmen tersebut.

| Segmen | Jam |
|---|---|
| Dini hari | 00:00–06:00 |
| Pagi | 06:00–10:00 |
| Siang | 10:00–15:00 |
| Sore | 15:00–18:00 |
| Malam | 18:00–24:00 |

| Indeks UV (WHO) | Kategori | Heat index (NWS) | Kategori |
|---|---|---|---|
| < 3 | Rendah | < 27 °C (80 °F) | Aman |
| 3–5 | Sedang | 27–32 °C (80–90 °F) | Waspada |
| 6–7 | Tinggi | 32–39 °C (90–103 °F) | Sangat waspada |
| 8–10 | Sangat tinggi | 39–52 °C (103–125 °F) | Bahaya |
| ≥ 11 | Ekstrem | ≥ 52 °C (≥ 125 °F) | Sangat bahaya |

Ambang tepatnya adalah 26,7 / 32,2 / 39,4 / 51,7 °C (konversi dari °F). WHO menganjurkan perlindungan dari matahari saat UV ≥ 3, sehingga dasbor menampilkan "jam perlu proteksi" (UV ≥ 3) dan "jendela aman" (UV < 3).

Kolom **Std** menampilkan kisaran UV dan heat index (nilai ± 1 simpangan baku ensemble, ditambah pembanding dan UV CAMS). Bila batas atas kisaran melewati kategori yang lebih berat, tindakan mengikuti batas atas itu. Spread ensemble menunjukkan sebaran prakiraan, bukan galat terhadap pengamatan.

Bandung berada di sekitar 770 mdpl dan relatif sejuk, sehingga heat index umumnya mendekati suhu udara; UV cenderung menjadi faktor risiko yang lebih menentukan.

## Sumber, asumsi, dan batasan

- Data adalah keluaran model numerik Open-Meteo, **bukan pengukuran sensor di ITB**, dan belum divalidasi dengan alat ukur lokal. Hasil bersifat indikatif.
- Satu titik lokasi (−6,8915; 107,6107); iklim mikro kampus tidak tertangkap.
- Batas segmen adalah pilihan analis; hasil sensitif terhadapnya (lihat analisis di notebook).
- Tindakan adalah pedoman umum, bukan nasihat medis. Estimasi waktu kulit memerah (sekitar 200/UVI menit) sangat kasar.
- Asumsi lengkap, sumber, dan metode ketidakpastian: [`METODOLOGI.md`](METODOLOGI.md).

## Struktur repositori

```
uvheat/core.py            pengambilan data, heat index, klasifikasi, rekomendasi, ketidakpastian
uvheat/render.py          keluaran Markdown, HTML, dan grafik
scripts/update.py         pembaruan data dan keluaran (dijalankan Actions tiap jam)
notebook/                 notebook Colab dan skrip pembangunnya
data/hourly.csv           riwayat per jam (UV, suhu, RH, awan, heat index)
data/forecast_log.csv     catatan perubahan prakiraan hari ini
data/uncertainty_log.csv  UV utama vs CAMS dan SD ensemble per jam (riwayat pembanding)
data/sumber_status.json   status pengambilan Ensemble Mean dan CAMS pada run terakhir
data/today.json           ringkasan terbaru (JSON)
docs/                     dasbor web (GitHub Pages) dan grafik
tests/                    tes unit
```

## Menjalankan secara lokal

```bash
pip install -r requirements.txt
python scripts/update.py      # ambil data dan perbarui semua keluaran
python -m pytest -q tests     # tes unit
```

Notebook dibangun ulang dari `uvheat/core.py` dengan `python notebook/build_notebook.py`.

## Data dan atribusi

Data cuaca: [Open-Meteo.com](https://open-meteo.com/) (CC BY 4.0, penggunaan non-komersial). Skala UV: WHO/WMO/UNEP/ICNIRP (2002). Heat index: US National Weather Service (Rothfusz, 1990).
