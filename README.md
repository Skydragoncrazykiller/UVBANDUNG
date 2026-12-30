# UV dan Heat Index Bandung (ITB)

[![Update data](https://github.com/Skydragoncrazykiller/UVBANDUNG/actions/workflows/update.yml/badge.svg)](https://github.com/Skydragoncrazykiller/UVBANDUNG/actions/workflows/update.yml)
[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Skydragoncrazykiller/UVBANDUNG/blob/main/notebook/Bandung_UV_HeatIndex.ipynb)

Pemantauan intensitas sinar UV dan heat index di kampus ITB Ganesha, Bandung, per segmen waktu dalam sehari. Data diambil dari Open-Meteo setiap jam melalui GitHub Actions, lalu diterjemahkan menjadi tindakan praktis untuk setiap segmen waktu.

**Dasbor:** <https://skydragoncrazykiller.github.io/UVBANDUNG/> · **Notebook analisis:** [`notebook/Bandung_UV_HeatIndex.ipynb`](notebook/Bandung_UV_HeatIndex.ipynb) · **Metodologi:** [`METODOLOGI.md`](METODOLOGI.md)

## Kondisi hari ini

<!-- TODAY:START -->
**Rabu, 30 Desember 2026** · 10:42 WIB

| Puncak UV | Jam proteksi | Heat index maks |
|---|---|---|
| **9,0** Sangat tinggi (12:00) | 09:00–17:00 | **30,9 °C** Waspada |

| Segmen | Jam (WIB) | UV maks | Heat index maks | Std | Tindakan |
|---|---|---|---|---|---|
| **Dini hari** | 00:00–06:00 | Tidak ada | **23,8 °C** Aman | HI 23–24 °C | • Tabir surya tidak diperlukan |
| **Pagi** | 06:00–10:00 | **4,2** Sedang (09:00) | **25,9 °C** Aman | UV 4,2–5,3<br>HI 25–27 °C | • SPF 30+ dan kacamata hitam<br>• Cari teduh saat terik<br>• Bawa botol minum<br>• Minum sebelum haus<br>• Mendung tidak mengurangi risiko UV |
| **Siang** (berlangsung) | 10:00–15:00 | **9,0** Sangat tinggi (12:00) | **30,9 °C** Waspada | UV 8,8–9,0<br>HI 29–33 °C | • Hindari luar ruang tanpa naungan<br>• Bila perlu SPF 50+, topi, pakaian menutup<br>• Minum ±250 ml tiap jam secara perlahan<br>• Kurangi aktivitas berat<br>• Mendung tidak mengurangi risiko UV<br>• Bawa payung |
| **Sore** | 15:00–18:00 | **5,2** Sedang (15:00) | **25,8 °C** Aman | UV 1,9–5,2<br>HI 24–30 °C | • SPF 30+ dan kacamata hitam<br>• Cari teduh saat terik<br>• Bawa botol minum<br>• Minum sebelum haus<br>• Mendung tidak mengurangi risiko UV<br>• Bawa payung |
| **Malam** | 18:00–24:00 | **0,5** Tidak ada (18:00) | **24,6 °C** Aman | UV 0,0–0,5<br>HI 24–25 °C | • Tabir surya tidak diperlukan<br>• Bawa payung |

<sub>Data: Open-Meteo. Angka adalah keluaran model, bukan pengukuran sensor di ITB; lihat [METODOLOGI.md](METODOLOGI.md) untuk asumsi dan ketidakpastian.</sub>
<!-- TODAY:END -->

![UV dan heat index per jam hari ini](docs/today.png)

<details>
<summary>Rincian per jam</summary>

<!-- HOURLY:START -->
| Jam | UV | Heat index (°C) | Suhu (°C) | RH (%) | Awan (%) |
|---:|---:|---:|---:|---:|---:|
| 05:00 | 0,0 | 22,5 | 21,9 | 91 | 100 |
| 06:00 | 0,1 | 22,6 | 22,0 | 90 | 100 |
| 07:00 | 0,8 | 23,5 | 22,9 | 86 | 100 |
| 08:00 | 2,3 | 24,4 | 23,8 | 82 | 100 |
| 09:00 | 4,2 | 25,9 | 25,4 | 74 | 90 |
| 10:00 | 6,0 | 28,5 | 27,0 | 66 | 88 |
| 11:00 | 7,8 | 29,2 | 27,5 | 65 | 51 |
| 12:00 | 9,0 | 30,9 | 28,6 | 64 | 20 |
| 13:00 | 8,9 | 26,8 | 26,2 | 72 | 90 |
| 14:00 | 5,8 | 26,0 | 25,4 | 76 | 79 |
| 15:00 | 5,2 | 25,7 | 25,0 | 82 | 91 |
| 16:00 | 3,2 | 25,8 | 25,1 | 80 | 95 |
| 17:00 | 1,9 | 25,1 | 24,4 | 83 | 98 |
| 18:00 | 0,5 | 24,6 | 23,9 | 86 | 96 |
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
