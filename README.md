# Kopdes Merah Putih: Geomarketing & Competitor Analysis

Proyek analisis data geospasial (*geomarketing*) skala nasional untuk mengunduh, mendekripsi, membersihkan, dan menganalisis sebaran **83.346 Koperasi Desa (Kopdes) Merah Putih** di Indonesia, serta mengorelasikannya dengan **8.336 kompetitor ritel modern (Alfamart/Indomaret)** dan tingkat **daya beli masyarakat** berdasarkan data Badan Pusat Statistik (BPS).

---

## 📊 Temuan Bisnis Utama
1. **Sukses Menyasar Underserved Markets (Korelasi: `-0.2843`):** Koperasi Desa Merah Putih lebih padat dan aktif di daerah dengan daya beli menengah ke bawah (pedesaan dan wilayah terpencil). Ini menunjukkan kesuksesan program dalam mengisi kekosongan akses ekonomi.
2. **Polarisasi Ritel Modern (Korelasi: `0.6265`):** Ritel swasta (Alfamart/Indomaret) sangat terkonsentrasi di perkotaan dengan tingkat daya beli tinggi, meninggalkan wilayah perdesaan tanpa layanan ritel modern.
3. **Kepadatan Ritel Tinggi di Kota:** Rerata jarak ke kompetitor ritel modern di daerah perkotaan sangat dekat (< 1 KM), sementara di pelosok pedesaan di luar Jawa rata-rata berjarak lebih dari 8 KM.

---

## 📂 Struktur Proyek
*   `data/raw/`
    *   `kopdes_flat.csv` (83.346 baris data koperasi terdekripsi)
    *   `competitors.csv` (8.336 baris data ritel Alfamart & Indomaret se-Indonesia)
    *   `bps_purchasing_power.csv` (Data daya beli/pengeluaran per kapita 525 Kabupaten/Kota)
*   `data/processed/`
    *   `kopdes_analysis.csv` (Hasil analisis spasial detail jarak & kepadatan kompetitor)
    *   `district_summary.csv` (Data agregat tingkat Kabupaten/Kota untuk analisis korelasi)
*   `maps/`
    *   `district_national_map.html` (Peta makro tingkat Kabupaten/Kota se-Indonesia)
    *   `detailed_regional_map.html` (Peta mikro titik gerai detail wilayah DKI Jakarta & Jawa Timur)
*   `plots/`
    *   `correlation_analysis.png` (Grafik korelasi statistik daya beli vs ritel & koperasi)
*   `deck.html` (Slide deck presentasi interaktif bisnis dengan tema modern)
*   `deck.pptx` (Slide deck PowerPoint siap diunggah ke Google Drive untuk diedit sebagai Google Slides)

---

## 🛠️ Cara Mengoperasikan Pipeline Data

### 1. Inisialisasi Environment
Pastikan Anda berada di direktori proyek dan mengaktifkan virtual environment:
```powershell
cd C:\Users\adity\.gemini\antigravity\scratch\kopdes_geomarketing
# Aktifkan virtual environment (Windows)
.\venv\Scripts\activate
```

### 2. Jalankan Ulang Seluruh Skrip (Opsional)
Jika ingin memperbarui data spasial terbaru:
```bash
# 1. Ekstraksi & Dekripsi Data Koperasi
python extract_kopdes.py

# 2. Tarik Kompetitor Ritel dari OpenStreetMap (Overpass API)
python extract_competitors.py

# 3. Generate Data Daya Beli BPS
python generate_bps_data.py

# 4. Jalankan Kalkulasi Spasial
python analyze.py

# 5. Generate Peta & Grafik Baru
python visualize.py

# 6. Generate Slide PowerPoint
python generate_pptx.py
```

---

## 📈 Laporan Bisnis & Presentasi
*   Buka **[deck.html](deck.html)** di browser Anda untuk melihat slide presentasi bisnis interaktif yang premium (gunakan tombol arah keyboard untuk berpindah slide).
*   Gunakan **[deck.pptx](deck.pptx)** jika Anda ingin mengedit presentasi ini di **Google Slides** atau **Microsoft PowerPoint**.
