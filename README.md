# UV dan Heat Index Bandung (ITB)

[![Update data](https://github.com/Skydragoncrazykiller/UVBANDUNG/actions/workflows/update.yml/badge.svg)](https://github.com/Skydragoncrazykiller/UVBANDUNG/actions/workflows/update.yml)
[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Skydragoncrazykiller/UVBANDUNG/blob/main/notebook/Bandung_UV_HeatIndex.ipynb)

Pemantauan intensitas sinar UV dan heat index di kampus ITB Ganesha, Bandung, per segmen waktu dalam sehari. Data diambil dari Open-Meteo setiap jam melalui GitHub Actions, lalu diterjemahkan menjadi tindakan praktis untuk setiap segmen waktu.

**Dasbor:** <https://skydragoncrazykiller.github.io/UVBANDUNG/> · **Notebook analisis:** [`notebook/Bandung_UV_HeatIndex.ipynb`](notebook/Bandung_UV_HeatIndex.ipynb) · **Metodologi:** [`METODOLOGI.md`](METODOLOGI.md)

## Kondisi hari ini

<!-- TODAY:START -->
**Senin, 21 Desember 2026** · 14:08 WIB

| Puncak UV | Jam proteksi | Heat index maks |
|---|---|---|
| **6,9** Tinggi (14:00) | 09:00–16:00 | **25,0 °C** Aman |

| Segmen | Jam (WIB) | UV maks | Heat index maks | Std | Tindakan |
|---|---|---|---|---|---|
| **Dini hari** | 00:00–06:00 | Tidak ada | **23,4 °C** Aman | HI 23–24 °C | • Tabir surya tidak diperlukan |
| **Pagi** | 06:00–10:00 | **3,9** Sedang (09:00) | **23,0 °C** Aman | UV 2,9–3,9<br>HI 22–26 °C | • SPF 30+ dan kacamata hitam<br>• Cari teduh saat terik<br>• Mendung tidak mengurangi risiko UV<br>• Bawa payung |
| **Siang** (berlangsung) | 10:00–15:00 | **6,9** Tinggi (14:00) | **25,0 °C** Aman | UV 5,2–6,9<br>HI 24–29 °C | • SPF 50+, topi, lengan panjang<br>• Ulangi tiap 2 jam<br>• Bawa botol minum<br>• Minum sebelum haus<br>• Mendung tidak mengurangi risiko UV<br>• Bawa payung |
| **Sore** | 15:00–18:00 | **5,7** Sedang (15:00) | **24,2 °C** Aman | UV 0,7–5,7<br>HI 23–28 °C | • SPF 30+ dan kacamata hitam<br>• Cari teduh saat terik<br>• Bawa botol minum<br>• Minum sebelum haus<br>• Mendung tidak mengurangi risiko UV<br>• Bawa payung |
| **Malam** | 18:00–24:00 | Tidak ada | **23,5 °C** Aman | HI 23–24 °C | • Tabir surya tidak diperlukan<br>• Bawa payung |

<sub>Data: Open-Meteo. Angka adalah keluaran model, bukan pengukuran sensor di ITB; lihat [METODOLOGI.md](METODOLOGI.md) untuk asumsi dan ketidakpastian.</sub>
<!-- TODAY:END -->

![UV dan heat index per jam hari ini](docs/today.png)

<details>
<summary>Rincian per jam</summary>

<!-- HOURLY:START -->
| Jam | UV | Heat index (°C) | Suhu (°C) | RH (%) | Awan (%) |
|---:|---:|---:|---:|---:|---:|
| 05:00 | 0,0 | 22,4 | 21,8 | 90 | 100 |
| 06:00 | 0,0 | 22,2 | 21,6 | 90 | 100 |
| 07:00 | 0,5 | 21,8 | 21,3 | 90 | 100 |
| 08:00 | 2,0 | 22,1 | 21,5 | 91 | 100 |
| 09:00 | 3,9 | 23,0 | 22,4 | 88 | 100 |
| 10:00 | 4,9 | 24,1 | 23,5 | 85 | 100 |
| 11:00 | 4,8 | 25,0 | 24,3 | 83 | 100 |
| 12:00 | 5,5 | 23,8 | 23,1 | 90 | 100 |
| 13:00 | 6,8 | 24,5 | 23,8 | 85 | 100 |
| 14:00 | 6,9 | 24,7 | 24,1 | 82 | 100 |
| 15:00 | 5,7 | 24,2 | 23,6 | 84 | 100 |
| 16:00 | 2,7 | 23,3 | 22,6 | 91 | 100 |
| 17:00 | 1,3 | 23,4 | 22,7 | 90 | 100 |
| 18:00 | 0,3 | 23,4 | 22,6 | 94 | 100 |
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
