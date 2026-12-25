# optimasi-rantai-dingin-laut

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pertanian%20%26%20Pangan-84CC16?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi distribusi ikan rantai dingin: kinetika susut Q10, VRP dengan jendela waktu (OR-Tools), dan rincian biaya bahan bakar, penanganan, serta susut mutu.

![Preview optimasi-rantai-dingin-laut](assets/preview.png)

## Struktur Proyek

```
optimasi-rantai-dingin-laut/
├── .gitignore
├── requirements.txt
├── data/
│   ├── cold_storage_nodes.csv
├── src/
│   ├── cost_breakdown.py
│   ├── spoilage_kinetics.py
│   ├── vrp_time_windows.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/spoilage_kinetics.py
python src/vrp_time_windows.py
python src/cost_breakdown.py
```


## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
