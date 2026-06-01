"""
Konten edukatif untuk mahasiswa Teori Pengambilan Keputusan (Statistika).
Bahasa Indonesia, tingkat pengantar–menengah.
"""

WORKFLOW = [
    {"id": "data", "label": "1. Data", "page": "Data Input"},
    {"id": "ahp", "label": "2. AHP", "page": "AHP"},
    {"id": "topsis", "label": "3. TOPSIS", "page": "TOPSIS"},
    {"id": "promethee", "label": "4. PROMETHEE", "page": "PROMETHEE"},
    {"id": "uncertainty", "label": "5. Ketidakpastian", "page": "Ketidakpastian"},
    {"id": "ev", "label": "6. Nilai Harapan", "page": "Expected Value"},
    {"id": "sensitivity", "label": "7. Sensitivitas", "page": "Sensitivitas"},
]

ONBOARDING_STEPS = [
    {
        "title": "Selamat datang di DSS Dashboard",
        "body": """
Dashboard ini membantu Anda **menyelesaikan tugas analisis keputusan** tanpa menghitung manual di Excel.

**Untuk siapa?** Mahasiswa Statistika / Teori Pengambilan Keputusan yang pertama kali memakai metode AHP, TOPSIS, PROMETHEE, dan analisis ketidakpastian.

**Yang perlu Anda siapkan:** file CSV berisi **nama alternatif** (misalnya kandidat investasi) dan **nilai numerik per kriteria** (misalnya return, risiko).
        """,
    },
    {
        "title": "Alur kerja yang disarankan",
        "body": """
Ikuti urutan ini agar tidak bingung:

1. **Data Input** — unggah CSV atau pakai contoh  
2. **AHP** — tentukan bobot kriteria (mana yang lebih penting)  
3. **TOPSIS** & **PROMETHEE** — ranking alternatif (boleh keduanya untuk perbandingan)  
4. **Ketidakpastian** & **Nilai Harapan** — jika soal memakai **matriks payoff** (bukan skor kriteria)  
5. **Sensitivitas** — uji apakah ranking berubah jika bobot digeser  
6. **Export** — unduh hasil dari sidebar

> **Tips:** Modul 4–6 **tidak wajib** jika tugas Anda hanya multi-kriteria (AHP + TOPSIS).
        """,
    },
    {
        "title": "Dua jenis masalah keputusan",
        "body": """
| Jenis | Contoh | Modul yang dipakai |
|-------|--------|-------------------|
| **Multi-kriteria** | Memilih vendor terbaik dari banyak atribut | Data → AHP → TOPSIS/PROMETHEE |
| **Payoff + kondisi alam** | Keuntungan tergantung ekonomi baik/buruk | Ketidakpastian, Nilai Harapan |

Jangan mencampur keduanya dalam satu interpretasi: **TOPSIS** memakai tabel skor kriteria; **EMV** memakai tabel payoff (uang/keuntungan).
        """,
    },
    {
        "title": "Tombol bantuan di setiap halaman",
        "body": """
- **📘 Panduan modul ini** — penjelasan konsep singkat  
- **📋 Langkah di halaman ini** — apa yang harus Anda klik  
- **💡 Cara membaca hasil** — arti angka & ranking  

Aktifkan/nonaktifkan panduan dari sidebar: **Tampilkan panduan kontekstual**.

Menu **Panduan Lengkap** berisi glosarium istilah (AHP, CR, Ci, EMV, EVPI, dll.).
        """,
    },
]

MODULES = {
    "data": {
        "title": "Data Input",
        "subtitle": "Menyiapkan matriks keputusan dari file CSV",
        "when_to_use": "Langkah pertama untuk analisis **multi-kriteria** (TOPSIS/PROMETHEE).",
        "concept": """
**Matriks keputusan** = baris adalah **alternatif** (pilihan), kolom adalah **kriteria** (faktor penilaian).

Contoh: 5 saham (alternatif) dinilai pada Return, Risiko, Likuiditas (kriteria).

- **Benefit** = semakin besar nilai semakin baik (mis. profit).  
- **Cost** = semakin kecil nilai semakin baik (mis. biaya, risiko jika dianggap 'buruk').
        """,
        "steps": [
            "Unggah CSV **atau** klik salah satu **Dataset Contoh**.",
            "Periksa **preview** 10 baris: pastikan angka masuk akal.",
            "Pilih **kolom alternatif** (nama baris) — biasanya kolom teks pertama.",
            "Centang **kolom kriteria** yang akan dipakai (hanya numerik).",
            "Atur setiap kriteria sebagai **benefit** atau **cost**.",
            "Klik **Lanjut ke AHP** jika tidak ada error.",
        ],
        "results": """
| Output | Arti |
|--------|------|
| Preview tabel | Data mentah yang akan dianalisis |
| Statistik deskriptif | mean/min/max per kriteria — berguna untuk EDA di laporan |
        """,
        "tips": [
            "Satu baris = satu alternatif. Hindari baris kosong.",
            "Nama kriteria sebaiknya singkat dan jelas untuk laporan.",
            "Jika tugas tidak menyebut AHP, Anda tetap bisa lanjut ke TOPSIS (bobot otomatis seragam).",
        ],
        "requires": [],
    },
    "ahp": {
        "title": "AHP (Analytic Hierarchy Process)",
        "subtitle": "Menentukan bobot relatif antar kriteria",
        "when_to_use": "Ketika soal meminta **bobot kriteria** dari perbandingan berpasangan, atau sebelum TOPSIS/PROMETHEE.",
        "concept": """
Anda membandingkan **sepasang kriteria**: mana yang lebih penting?

Skala Saaty (umum): 1 = sama penting, 3 = sedikit lebih, 5 = lebih, 7 = sangat lebih, 9 = mutlak lebih.

**Consistency Ratio (CR):** ukur apakah perbandingan Anda **konsisten**.  
- CR **< 0,10** → boleh dipakai  
- CR **≥ 0,10** → perbaiki perbandingan (tombol Reset Matrix)
        """,
        "steps": [
            "Baca pasangan kriteria di panel kiri (mis. Return vs Risiko).",
            "Isi nilai 1–9 sesuai penilaian Anda (reciprocal terisi otomatis).",
            "Lihat **bobot** dan **CR** di panel kanan.",
            "Jika CR merah, revisi perbandingan yang ekstrem.",
            "Klik **Simpan Bobot** agar TOPSIS/PROMETHEE memakai bobot ini.",
        ],
        "results": """
| Output | Arti |
|--------|------|
| **Bobot** | Proporsi kepentingan tiap kriteria (jumlah = 1) |
| **CI** | Consistency Index — semakin kecil semakin baik |
| **CR** | Consistency Ratio — bandingkan dengan 0,10 |
| **λ max** | Eigenvalue maksimum — untuk perhitungan CI |
        """,
        "tips": [
            "Jangan membandingkan semua kriteria dengan nilai 9 — CR biasanya tinggi.",
            "Bobot terbesar = kriteria paling dominan dalam keputusan akhir.",
        ],
        "requires": ["data"],
    },
    "topsis": {
        "title": "TOPSIS",
        "subtitle": "Ranking berdasarkan jarak ke solusi ideal",
        "when_to_use": "Ranking alternatif dengan banyak kriteria berbobot (bobot dari AHP).",
        "concept": """
**Ide utama:** alternatif terbaik **dekat** ke solusi ideal positif (A⁺) dan **jauh** dari solusi ideal negatif (A⁻).

**Skor Ci** ∈ [0, 1]: semakin **besar** Ci semakin **baik** (rank 1 = Ci tertinggi).

Tab perhitungan menunjukkan langkah seperti di modul ajar: normalisasi → berbobot → ideal → jarak Euclidean.
        """,
        "steps": [
            "Pastikan data dan (disarankan) bobot AHP sudah tersimpan.",
            "Buka setiap **tab** untuk melihat langkah perhitungan.",
            "Tab **Ranking Final** = hasil untuk laporan.",
            "Bandingkan dengan PROMETHEE jika diminta dosen.",
        ],
        "results": """
| Output | Arti |
|--------|------|
| Matriks ternormalisasi | Skala dibandingkan antar kriteria |
| A⁺ / A⁻ | Titik acuan terbaik/terburuk per kriteria |
| **D⁺, D⁻** | Jarak alternatif ke A⁺ dan A⁻ |
| **Ci** | Kedekatan relatif ke solusi ideal — **ini yang diranking** |
| **Rank** | 1 = alternatif terbaik menurut TOPSIS |
        """,
        "tips": [
            "Pastikan benefit/cost sudah benar di Data Input — salah tipe = ranking terbalik.",
            "Grafik radar membantu membandingkan profil alternatif teratas.",
        ],
        "requires": ["data"],
    },
    "promethee": {
        "title": "PROMETHEE",
        "subtitle": "Ranking berdasarkan aliran preferensi",
        "when_to_use": "Alternatif ranking yang mempertimbangkan **preferensi bertahap** antar alternatif.",
        "concept": """
**Phi⁺** = seberapa sering alternatif **mengalahkan** alternatif lain (outranking strength).  
**Phi⁻** = seberapa sering alternatif **kalah**.  
**Phi = Phi⁺ − Phi⁻** → semakin besar semakin baik (PROMETHEE II).

**Preference function** mengatur seberapa besar perbedaan nilai dianggap signifikan (Usual, Linear, dll.).
        """,
        "steps": [
            "Pilih tipe **preference function** per kriteria (default Usual untuk pemula).",
            "Tunggu perhitungan (maks. 100 alternatif).",
            "Baca **Phi** dan **Rank_II**.",
            "Lihat tabel perbandingan dengan TOPSIS jika keduanya diminta.",
        ],
        "results": """
| Output | Arti |
|--------|------|
| **Phi⁺** | Aliran preferensi positif |
| **Phi⁻** | Aliran preferensi negatif |
| **Phi** | Net flow — dasar ranking PROMETHEE II |
| **Rank_II** | Peringkat akhir (1 = terbaik) |
        """,
        "tips": [
            "Jika ranking TOPSIS dan PROMETHEE berbeda, jelaskan di laporan: metode mengukur 'dekat ideal' vs 'outranking'.",
            "Dataset besar = waktu hitung lebih lama (normal).",
        ],
        "requires": ["data"],
    },
    "uncertainty": {
        "title": "Keputusan di Bawah Ketidakpastian",
        "subtitle": "Tanpa probabilitas resmi — 5 kriteria klasik",
        "when_to_use": "Soal memberi **payoff matrix** dan **tidak** memberi probabilitas state of nature.",
        "concept": """
**Payoff matrix:** baris = **alternatif/strategi**, kolom = **state of nature** (kondisi ekonomi, cuaca, dll.).

| Kriteria | Sikap | Pilih berdasarkan |
|----------|-------|-------------------|
| Maximax | Optimis | Nilai terbesar di baris, lalu max |
| Maximin (Wald) | Pesimis | Nilai terkecil di baris, lalu max |
| Laplace | Netral | Rata-rata baris |
| Hurwicz | Campuran | α×max + (1−α)×min per baris |
| Minimax Regret | Savage | Regret maksimum terkecil |
        """,
        "steps": [
            "Edit matriks payoff di tabel (atau salin dari soal).",
            "Atur slider **α** untuk Hurwicz (0 = pesimis, 1 = optimis).",
            "Klik **Hitung Semua Kriteria**.",
            "Bandingkan rekomendasi per metode — boleh berbeda!",
        ],
        "results": """
Setiap metode bisa merekomendasikan **alternatif berbeda** — itu normal. Di laporan, sebutkan **kriteria mana** Anda pilih dan **mengapa** (mis. perusahaan risk-averse → Maximin).

**Regret** = selisih payoff Anda dengan payoff terbaik di kondisi itu.
        """,
        "tips": [
            "Ini bukan TOPSIS — jangan pakai tabel skor kriteria di sini.",
            "Jelaskan asumsi sikap pengambil keputusan (optimis/pesimis/netral).",
        ],
        "requires": [],
    },
    "ev": {
        "title": "Expected Value (Nilai Harapan)",
        "subtitle": "EMV dan EVPI dengan probabilitas",
        "when_to_use": "Soal memberi **probabilitas** tiap state of nature.",
        "concept": """
**EMVᵢ** = Σⱼ Pⱼ × payoffᵢⱼ — rata-rata tertimbang payoff alternatif i.

Pilih alternatif dengan **EMV terbesar** (jika payoff = keuntungan).

**EVPI** = nilai informasi sempurna − EMV terbaik.  
Artinya: **berapa banyak** Anda rela bayar untuk informasi yang menghilangkan ketidakpastian (teoretis).
        """,
        "steps": [
            "Pastikan matriks payoff sudah benar (dari halaman Ketidakpastian atau default).",
            "Atur **slider probabilitas** hingga total = 1,00.",
            "Klik **Hitung EMV & EVPI**.",
            "Baca grafik batang dan kartu rekomendasi.",
        ],
        "results": """
| Output | Arti |
|--------|------|
| **EMV** per alternatif | Nilai harapan — bandingkan, ambil maksimum |
| **EVPI** | Upper bound nilai informasi sempurna |
| **Rekomendasi** | Alternatif optimal risk-neutral |
        """,
        "tips": [
            "Total probabilitas harus 1 — sistem memperingatkan jika tidak.",
            "EVPI = 0 berarti ketidakpastian tidak 'mahal' dalam model ini.",
        ],
        "requires": [],
    },
    "sensitivity": {
        "title": "Analisis Sensitivitas",
        "subtitle": "Apakah ranking TOPSIS stabil jika bobot berubah?",
        "when_to_use": "Setelah TOPSIS + AHP — untuk laporan 'uji kestabilan' atau tugas lanjutan.",
        "concept": """
Satu **kriteria** divariasikan bobotnya (mis. ±20%), bobot lain disesuaikan agar total tetap 1.

TOPSIS dihitung ulang di setiap titik. Jika **Rank** alternatif berubah → keputusan **sensitif** terhadap bobot itu.
        """,
        "steps": [
            "Pilih kriteria yang ingin diuji.",
            "Pilih rentang variasi % (mis. -20, 0, +20).",
            "Klik **Jalankan Simulasi**.",
            "Lihat grafik garis Ci vs % perubahan bobot.",
            "Periksa tabel titik perubahan ranking.",
        ],
        "results": """
| Output | Arti |
|--------|------|
| Grafik stabilitas | Semakin landai = skor stabil; persilangan garis = ranking bisa tukar |
| Tabel perubahan rank | Pada % bobot berapa peringkat berubah |
| Insight kriteria sensitif | Kriteria yang paling sering mengubah ranking saat diuji cepat |
        """,
        "tips": [
            "Sensitif bukan berarti salah — laporkan bahwa keputusan bergantung pada bobot kriteria X.",
        ],
        "requires": ["data", "topsis"],
    },
    "panduan": {
        "title": "Panduan Lengkap & Glosarium",
        "subtitle": "Referensi cepat untuk tugas dan ujian",
        "when_to_use": "Baca kapan saja — terutama sebelum menyusun laporan.",
        "concept": "Gunakan daftar istilah di bawah dan ikuti alur kerja 7 langkah.",
        "steps": [],
        "results": "",
        "tips": [],
        "requires": [],
    },
}

GLOSSARY = [
    ("Alternatif", "Pilihan yang dibandingkan (mis. vendor A, B, C)."),
    ("Kriteria", "Atribut penilaian (harga, kualitas, risiko)."),
    ("Benefit / Cost", "Kriteria maximize vs minimize."),
    ("Bobot (w)", "Kepentingan relatif kriteria, Σw = 1."),
    ("CR (Consistency Ratio)", "Indeks konsistensi AHP; ambang 0,10."),
    ("Ci (TOPSIS)", "Kedekatan ke solusi ideal; lebih besar lebih baik."),
    ("Phi (PROMETHEE)", "Net flow preferensi; lebih besar lebih baik."),
    ("State of nature", "Kondisi luar yang tidak dikendalikan pengambil keputusan."),
    ("Payoff", "Nilai akibat (laba, kerugian) untuk pasangan alternatif–state."),
    ("EMV", "Expected Monetary Value — nilai harapan."),
    ("EVPI", "Expected Value of Perfect Information."),
    ("Sensitivitas", "Pengujian perubahan output jika input (bobot) berubah."),
]

TAB_HELP_TOPSIS = {
    0: ("Matriks Awal", "Nilai asli dan versi ternormalisasi (skala comparable antar kriteria)."),
    1: ("Matriks Berbobot", "Normalisasi × bobot AHP — masukan ke perhitungan ideal."),
    2: ("Solusi Ideal", "A⁺ = target terbaik per kriteria; A⁻ = terburuk."),
    3: ("Jarak & Skor", "D⁺ dan D⁻ Euclidean; Ci = D⁻/(D⁺+D⁻)."),
    4: ("Ranking Final", "Urutkan alternatif berdasarkan Ci tertinggi."),
}
