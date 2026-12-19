DASHBOARD ANALISIS PENJUALAN VIDEO GAME - GAMESCOPE
==================================================

Isi folder:
- app.py             : kode utama dashboard dengan Streamlit dan Plotly
- vgsales.csv        : dataset Video Game Sales
- requirements.txt  : library Python yang diperlukan

Identitas awal dashboard:
- Nama              : Ismail Nur Hidayatulloh
- NIM               : 23090250006
- Kelas             : 3A Sains Data
- Program Studi     : Sains Data
- Mata Kuliah       : Visualisasi Data
- Perguruan Tinggi  : UIN Salatiga

Cara menjalankan:
1. Pastikan Python sudah terpasang.
2. Ekstrak ZIP dan buka terminal pada folder hasil ekstraksi.
3. Jalankan: pip install -r requirements.txt
4. Jalankan: streamlit run app.py
5. Dashboard akan terbuka di browser.

Fitur dashboard:
- Filter rentang tahun, genre, dan platform.
- KPI total penjualan, jumlah judul, jumlah platform, dan game terlaris.
- Lima grafik dengan lima jenis/variasi visual: garis, batang, batang horizontal,
  diagram donat, dan scatter plot.
- Interpretasi setiap grafik mencakup tujuan, variabel, alasan pemilihan grafik,
  temuan/pola, dan implikasi/rekomendasi.
- Ringkasan data, kesimpulan, rekomendasi, dan tautan sumber dataset.

Sumber dataset:
https://www.kaggle.com/datasets/gregorut/videogamesales

Catatan data:
- Dataset terdiri dari 16.598 baris dan 11 kolom.
- Nilai tahun rilis yang kosong tidak ditebak dan tidak dimasukkan ke grafik tren tahunan.
- Nilai publisher yang kosong diberi label "Tidak diketahui".
- Penjualan dinyatakan dalam juta unit.
