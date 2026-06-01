# Cara Penggunaan — DSS Advanced Dashboard

Dashboard ini adalah alat bantu analisis keputusan berbasis web untuk mahasiswa Statistika / Teori Pengambilan Keputusan. Dibangun dengan Python + Streamlit, mendukung metode AHP, TOPSIS, PROMETHEE, Ketidakpastian, Expected Value, dan Analisis Sensitivitas.

---

## Prasyarat & Instalasi

### 1. Pastikan Python sudah terinstal
```bash
python --version   # minimal Python 3.10
```

### 2. Buat virtual environment (disarankan)
```bash
cd dss-dashboard
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependensi
```bash
pip install -r requirements.txt
```

### 4. Jalankan aplikasi
```bash
streamlit run app.py
```

Browser akan terbuka otomatis di `http://localhost:8501`.

---

## Struktur Navigasi

Semua halaman diakses lewat **sidebar kiri**:

| Menu | Fungsi |
|------|--------|
| **Beranda** | Halaman utama, ringkasan alur kerja |
| **Panduan** | Referensi lengkap, glosarium, checklist laporan |
| **Data Input** | Upload CSV atau pilih dataset contoh |
| **AHP** | Hitung bobot kriteria dari perbandingan berpasangan |
| **TOPSIS** | Ranking alternatif berdasarkan jarak ke solusi ideal |
| **PROMETHEE** | Ranking berdasarkan aliran preferensi |
| **Ketidakpastian** | Analisis payoff tanpa probabilitas (5 metode) |
| **Expected Value** | EMV & EVPI dengan probabilitas |
| **Sensitivitas** | Uji kestabilan ranking jika bobot berubah |

---

## Alur Kerja yang Disarankan

### Jalur A — Analisis Multi-Kriteria (paling umum)

```
Data Input → AHP → TOPSIS → (PROMETHEE) → Sensitivitas → Export
```

1. **Data Input** — muat data CSV atau klik dataset contoh
2. **AHP** — isi perbandingan berpasangan, simpan bobot
3. **TOPSIS** — klik "Hitung TOPSIS", lihat ranking di tab "Ranking Final"
4. **PROMETHEE** *(opsional)* — bandingkan hasil dengan TOPSIS
5. **Sensitivitas** *(opsional)* — uji apakah ranking stabil
6. **Export** — unduh ZIP hasil dari sidebar

### Jalur B — Analisis Payoff (matriks keputusan)

```
Ketidakpastian → Expected Value → Export
```

1. **Ketidakpastian** — edit matriks payoff, atur α Hurwicz, klik "Hitung Semua Kriteria"
2. **Expected Value** — atur probabilitas tiap state, klik "Hitung EMV & EVPI"

> **Catatan:** Jangan mencampur kedua jalur dalam satu interpretasi. TOPSIS memakai tabel skor kriteria; EMV memakai tabel payoff (uang/keuntungan).

---

## Panduan Per Halaman

### Data Input

**Tujuan:** Menyiapkan matriks keputusan dari file CSV.

**Langkah:**
1. Klik salah satu **Dataset Contoh** (Investasi Saham, Seleksi Vendor, Penilaian Karyawan) untuk latihan cepat — tidak perlu upload file.
2. Atau klik **Browse files** untuk upload CSV sendiri (maks. 50 MB).
3. Periksa **preview** 10 baris — pastikan angka masuk akal.
4. Pilih **kolom alternatif** (nama baris, biasanya kolom teks pertama).
5. Centang **kolom kriteria** yang akan dianalisis (hanya kolom numerik).
6. Atur setiap kriteria sebagai **benefit** (semakin besar semakin baik) atau **cost** (semakin kecil semakin baik).
7. Klik **Lanjut ke AHP**.

**Format CSV yang valid:**
```
Nama,Return,Risiko,Likuiditas
Saham_A,12.5,3.2,8.1
Saham_B,9.8,2.1,9.5
Saham_C,15.2,5.8,6.3
```
- Baris pertama = header kolom
- Satu baris = satu alternatif
- Kolom numerik = kriteria
- Kolom teks = nama alternatif

---

### AHP (Analytic Hierarchy Process)

**Tujuan:** Menentukan bobot relatif antar kriteria dari perbandingan berpasangan.

**Langkah:**
1. Isi nilai perbandingan untuk setiap pasang kriteria menggunakan **skala Saaty**:

   | Nilai | Arti |
   |-------|------|
   | 1 | Sama penting |
   | 3 | Sedikit lebih penting |
   | 5 | Lebih penting |
   | 7 | Sangat lebih penting |
   | 9 | Mutlak lebih penting |
   | 2, 4, 6, 8 | Nilai antara |

2. Perhatikan **Consistency Ratio (CR)** di panel kanan:
   - 🟢 CR < 0.05 — sangat konsisten
   - 🟡 CR 0.05–0.10 — masih dapat diterima
   - 🔴 CR > 0.10 — perlu direvisi (klik **Reset Matrix** dan isi ulang)

3. Klik **Simpan Bobot** agar bobot dipakai oleh TOPSIS dan PROMETHEE.

**Tips:** Hindari memberi nilai 9 ke semua pasangan — CR biasanya akan tinggi.

---

### TOPSIS

**Tujuan:** Meranking alternatif berdasarkan kedekatan ke solusi ideal.

**Langkah:**
1. Pastikan data sudah dimuat dan (disarankan) bobot AHP sudah disimpan.
2. Klik **Hitung TOPSIS**.
3. Jelajahi 5 tab perhitungan:
   - **Matriks Awal** — data asli dan versi ternormalisasi
   - **Matriks Berbobot** — normalisasi × bobot + heatmap
   - **Solusi Ideal** — A⁺ (terbaik) dan A⁻ (terburuk) per kriteria
   - **Jarak & Skor** — D⁺, D⁻, dan Ci per alternatif
   - **Ranking Final** — hasil akhir untuk laporan

**Membaca hasil:**
- **Ci** ∈ [0, 1] — semakin besar semakin baik
- **Rank 1** = alternatif dengan Ci tertinggi = alternatif terbaik
- Grafik radar di tab Ranking Final membantu membandingkan profil top-5

---

### PROMETHEE

**Tujuan:** Ranking alternatif menggunakan aliran preferensi (outranking).

**Langkah:**
1. Pilih **tipe preference function** per kriteria:
   - **Usual** — perbedaan sekecil apapun dianggap signifikan (cocok untuk pemula)
   - **Linear** — preferensi meningkat linear antara q dan p
   - **Gaussian** — preferensi berbentuk kurva normal (gunakan p sebagai sigma)
2. Atur parameter **q** (indifference threshold) dan **p** (preference threshold) jika diperlukan.
3. Klik **Hitung PROMETHEE**.

**Membaca hasil:**
- **Phi⁺** — seberapa sering alternatif mengalahkan yang lain
- **Phi⁻** — seberapa sering alternatif dikalahkan
- **Phi = Phi⁺ − Phi⁻** — net flow, dasar ranking PROMETHEE II
- Jika ranking berbeda dengan TOPSIS, jelaskan di laporan: kedua metode mengukur hal yang berbeda

---

### Ketidakpastian

**Tujuan:** Analisis keputusan dari matriks payoff **tanpa** probabilitas.

**Langkah:**
1. Edit matriks payoff di tabel (baris = alternatif, kolom = state of nature).
   - Bisa salin langsung dari soal kuliah
   - Klik sel untuk mengedit, tambah baris dengan tombol "+" di bawah tabel
2. Atur slider **α** untuk kriteria Hurwicz (0 = sangat pesimis, 1 = sangat optimis).
3. Klik **Hitung Semua Kriteria**.

**5 metode yang dihitung:**

| Metode | Sikap pengambil keputusan |
|--------|--------------------------|
| **Maximax** | Optimis — fokus pada hasil terbaik |
| **Maximin (Wald)** | Pesimis — fokus pada hasil terburuk |
| **Laplace** | Netral — semua state dianggap sama mungkin |
| **Hurwicz** | Campuran optimis-pesimis (diatur lewat α) |
| **Minimax Regret** | Minimasi penyesalan maksimum |

> Setiap metode bisa merekomendasikan alternatif berbeda — itu normal. Di laporan, pilih satu metode dan jelaskan alasannya sesuai profil risiko.

---

### Expected Value

**Tujuan:** Menghitung EMV dan EVPI ketika probabilitas tiap state diketahui.

**Langkah:**
1. Edit matriks payoff di tabel (atau gunakan yang sudah diisi di halaman Ketidakpastian).
2. Atur **slider probabilitas** untuk setiap state of nature.
   - Total probabilitas harus = 1.00 (sistem akan memperingatkan jika tidak)
3. Klik **Hitung EMV & EVPI**.

**Membaca hasil:**
- **EMV** = nilai harapan per alternatif — pilih yang terbesar
- **EVPI** = batas atas nilai informasi sempurna; berapa maksimum yang layak dibayar untuk menghilangkan ketidakpastian
- EVPI = 0 berarti ketidakpastian tidak berpengaruh pada keputusan optimal

---

### Analisis Sensitivitas

**Tujuan:** Menguji apakah ranking TOPSIS berubah jika bobot satu kriteria digeser.

**Prasyarat:** Data sudah dimuat dan TOPSIS sudah dijalankan minimal sekali.

**Langkah:**
1. Pilih **kriteria** yang ingin diuji dari dropdown.
2. Pilih **rentang variasi** (%) — default: -20, -10, 0, +10, +20.
3. Klik **Jalankan Simulasi**.

**Membaca hasil:**
- **Grafik garis** — sumbu X = % perubahan bobot, sumbu Y = skor Ci
  - Garis landai = ranking stabil
  - Garis bersilangan = ranking bisa bertukar pada titik tersebut
- **Tabel titik perubahan** — pada % berapa peringkat suatu alternatif berubah
- **Insight kriteria sensitif** — kriteria yang paling sering mengubah ranking

---

## Export Hasil

Setelah menjalankan analisis, tombol export muncul di bagian bawah sidebar:

- **Download ZIP (CSV)** — berisi semua hasil yang sudah dihitung:
  - `topsis_ranking.csv`
  - `promethee_ranking.csv`
  - `ahp_weights.csv`
  - `uncertainty_summary.csv`
  - `emv.csv`
  - `sensitivity_simulation.csv`

- **Download PDF** — laporan ringkas berisi ranking TOPSIS (memerlukan `fpdf2` terinstal)

---

## Fitur Tambahan

### Panduan Kontekstual
Aktifkan/nonaktifkan dari sidebar: **Tampilkan panduan kontekstual**.

Saat aktif, setiap halaman menampilkan:
- **Stepper** — posisi Anda dalam alur kerja 7 langkah
- **📘 Panduan modul** — penjelasan konsep dan langkah klik (expander)
- **💡 Cara membaca hasil** — interpretasi angka setelah perhitungan

### Progress Tugas
Sidebar menampilkan status tiga langkah utama:
- ✅ Data — data sudah dimuat
- ✅ AHP — bobot sudah disimpan
- ✅ TOPSIS — ranking sudah dihitung

### Onboarding
Muncul otomatis saat pertama kali membuka aplikasi. Untuk menampilkan ulang: klik **🎓 Ulangi onboarding** di sidebar, atau buka halaman **Panduan → Mulai Cepat → Tampilkan ulang onboarding**.

---

## Format CSV yang Didukung

| Ketentuan | Detail |
|-----------|--------|
| Encoding | UTF-8 (disarankan) |
| Separator | Koma (`,`) |
| Ukuran maks. | 50 MB |
| Baris header | Wajib ada di baris pertama |
| Kolom alternatif | Kolom teks (string) — akan dijadikan nama baris |
| Kolom kriteria | Kolom numerik — minimal 2 kolom |
| Missing values | Ditangani otomatis (isi mean atau hapus baris) |

**Contoh CSV minimal:**
```csv
Alternatif,Kriteria1,Kriteria2,Kriteria3
A,10,5,8
B,7,9,6
C,12,3,9
```

---

## Dataset Contoh Bawaan

| Dataset | Alternatif | Kriteria |
|---------|-----------|---------|
| `investasi_saham.csv` | 5 saham | Return (benefit), Risiko (cost), Likuiditas (benefit), ESG (benefit) |
| `seleksi_vendor.csv` | 5 vendor | Harga (cost), Kualitas (benefit), Pengiriman (benefit), Layanan (benefit) |
| `penilaian_karyawan.csv` | 5 karyawan | Kinerja (benefit), Kehadiran (benefit), Kompetensi (benefit), Kerjasama (benefit) |

---

## Menjalankan Tes

```bash
# Dari direktori dss-dashboard
pytest tests/ -v
```

Tes mencakup: AHP (bobot, CR, matriks resiprokal), TOPSIS (kolom output, Ci ∈ [0,1]), PROMETHEE (aliran, batas 100 alternatif), Ketidakpastian & EMV (nilai Maximax, EVPI ≥ 0).

---

## Troubleshooting

| Masalah | Solusi |
|---------|--------|
| `ModuleNotFoundError` | Pastikan virtual environment aktif dan `pip install -r requirements.txt` sudah dijalankan |
| Halaman Panduan tidak muncul | Sudah diperbaiki — pastikan menggunakan versi terbaru `app.py` |
| TOPSIS/PROMETHEE lambat | Klik tombol "Hitung" hanya saat diperlukan; perhitungan tidak lagi otomatis |
| CR selalu > 0.10 | Hindari nilai ekstrem (semua 9); coba nilai 3–5 untuk perbedaan sedang |
| Total probabilitas ≠ 1 | Atur slider satu per satu; sistem menampilkan total real-time |
| PDF tidak bisa diunduh | Install `fpdf2`: `pip install fpdf2` |
| Upload CSV gagal | Pastikan file UTF-8, separator koma, dan ada minimal 2 kolom numerik |

---

## Glosarium Singkat

| Istilah | Arti |
|---------|------|
| **Alternatif** | Pilihan yang dibandingkan (mis. vendor A, B, C) |
| **Kriteria** | Atribut penilaian (harga, kualitas, risiko) |
| **Benefit / Cost** | Kriteria maximize vs minimize |
| **Bobot (w)** | Kepentingan relatif kriteria, Σw = 1 |
| **CR** | Consistency Ratio AHP; ambang batas 0.10 |
| **Ci** | Skor TOPSIS ∈ [0,1]; lebih besar lebih baik |
| **Phi** | Net flow PROMETHEE; lebih besar lebih baik |
| **State of nature** | Kondisi luar yang tidak dikendalikan pengambil keputusan |
| **Payoff** | Nilai akibat (laba/rugi) untuk pasangan alternatif–state |
| **EMV** | Expected Monetary Value — nilai harapan |
| **EVPI** | Expected Value of Perfect Information |

---

*DSS Advanced Dashboard — dibuat untuk keperluan akademik Teori Pengambilan Keputusan*
