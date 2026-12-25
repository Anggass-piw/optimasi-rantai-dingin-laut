# optimasi-rantai-dingin-laut

Optimasi distribusi ikan rantai dingin: kinetika susut Q10, VRP dengan jendela waktu (OR-Tools), dan rincian biaya bahan bakar, penanganan, serta susut mutu.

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
