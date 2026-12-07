# UAS-ML-TEAM — Proyek Pembelajaran Mesin (Gasal 2026/2027)

Repositori pengerjaan proyek kelompok mata kuliah **Pembelajaran Mesin** (Gasal 2026/2027) yang mencakup **Proyek UTS** (*Data Preparation & Exploratory Data Analysis*) dan **Proyek UAS** (*Supervised Machine Learning: Klasifikasi Preferensi Belajar & Regresi Prediksi IPK + Aplikasi Streamlit*).

- **Dosen Pengampu:** Yohanes Sigit Purnomo, Ph.D. & Theresia Devi Indriasari, Ph.D.
- **Dataset Utama:** `Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx` (`Sheet1`)
- **Aplikasi Streamlit:** *(tambahkan tautan Streamlit Community Cloud setelah deployment)*

---

## Anggota Kelompok (Kelompok 77)

| No | Nama | NPM | Pembagian Tugas (UTS) | Pembagian Tugas (UAS) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Rapha Shalom Parapat | `240712999` | Notebook & Dataset Processing | *(sesuaikan pembagian tugas UAS)* |
| 2 | Ivander Wilson Wijaya | `240712930` | Notebook & Dokumentasi | *(sesuaikan pembagian tugas UAS)* |

---

## Struktur Repositori

```text
UAS-ML-TEAM/
├── README.md
│
├── project_uts/                                # Proyek UTS: Data Preparation & EDA
│   ├── dataset/
│   │   ├── raw/                                # Dataset mentah survei
│   │   └── Kelp77_survey_prepared.csv          # Dataset hasil cleaning & persiapan UTS
│   ├── dictionary/
│   │   └── Kelp77_data_dictionary.xlsx         # Kamus data variabel survei
│   ├── figures/                                # Visualisasi EDA & tabel frekuensi VARK
│   ├── notebook/
│   │   └── Kelp77_UTS_DataPreparation_EDA.ipynb
│   ├── recruitment/
│   │   └── Kelp77_rekrutmen.pdf                # Bukti rekrutmen responden UTS
│   ├── report/
│   │   └── Kelp77_laporan_UTS.pdf              # Laporan akhir UTS
│   ├── CHANGELOG.md
│   ├── Kelp77_anggota.txt
│   ├── PANDUAN_PENGERJAAN_UTS.md
│   ├── requirements.txt
│   └── Spesifikasi Proyek UTS ML - Preferensi Gaya Belajar - Gasal 2026_2027 (2).pdf
│
└── project_uas/                                # Proyek UAS: Klasifikasi, Regresi & Streamlit
    ├── Soal/                                   # Spesifikasi & panduan resmi UAS
    ├── Materi_sebelum_uas.txt                  # Catatan cakupan materi
    ├── dataset/                                # Dataset siap model (Dataset_klasifikasi.csv, Dataset_regresi.csv)
    ├── notebook/                               # Notebook_A_Klasifikasi.ipynb & Notebook_B_Regresi_IPK.ipynb
    ├── models/                                 # Model_klasifikasi.joblib & Model_regresi.joblib
    ├── figures/                                # Grafik EDA & evaluasi model UAS
    ├── reports/                                # Laporan_UAS.pdf & anggota_dan_tautan.txt
    ├── app.py                                  # (Akan dibuat) Aplikasi Streamlit gabungan
    └── requirements.txt                        # (Akan dibuat) Dependencies untuk UAS & Streamlit
```

---

## Ringkasan Proyek

### 1. Proyek UTS — Data Preparation & EDA (`project_uts/`)
Fokus pada pengumpulan dan penyiapan dataset survei preferensi gaya belajar (VARK, Honey–Mumford, Felder–Silverman, Kolb) beserta data akademik (IPS dan IPK) tanpa PII:
- Penyusunan kamus data (`Kelp77_data_dictionary.xlsx`).
- Pembersihan data (*missing values*, duplikasi, validasi rentang nilai, dan pengodean awal).
- *Exploratory Data Analysis* (distribusi akademik, rata-rata dimensi gaya belajar, frekuensi opsi VARK, dan korelasi Spearman).
- Artefak utama: `Kelp77_UTS_DataPreparation_EDA.ipynb`, `Kelp77_survey_prepared.csv`, dan `Kelp77_laporan_UTS.pdf`.

### 2. Proyek UAS — Supervised ML & Streamlit (`project_uas/`)
Menggunakan dataset UTS (`Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx`) untuk membangun dua eksperimen *supervised machine learning* yang valid, bebas *data leakage*, dan dapat direproduksi (`train:test = 80:20`, `random_state=42`):

- **Proyek A — Klasifikasi Preferensi Belajar (50%):**
  - Memilih **1 framework** sebagai fitur `X` (VARK / Kolb / Felder–Silverman / Honey–Mumford) dan menghitung 1 kolom target kategori `y` sesuai aturan skoring panduan.
  - Membandingkan **Support Vector Machine (SVM)** dan **Random Forest Classifier**.
  - Evaluasi pada test set: **Accuracy**, **Macro-F1**, **Confusion Matrix**, serta analisis kesalahan prediksi.
  - Output: `Notebook_A_Klasifikasi.ipynb`, `Dataset_klasifikasi.csv`, `Model_klasifikasi.joblib`.

- **Proyek B — Regresi Prediksi IPK (50%):**
  - Memilih **1 framework** sebagai fitur numerik `X` untuk memprediksi **IPK numerik kontinu** (kolom `DL`) sebagai target `y`.
  - Membandingkan **Linear Regression** dan **Random Forest Regressor**.
  - Evaluasi pada test set: **MAE**, **RMSE**, **$R^2$**, grafik Aktual vs Prediksi / Residual, serta analisis error pada skala IPK.
  - Output: `Notebook_B_Regresi_IPK.ipynb`, `Dataset_regresi.csv`, `Model_regresi.joblib`.

- **Aplikasi Streamlit Bersama (`app.py`):**
  - Memuat kembali `Model_klasifikasi.joblib` dan `Model_regresi.joblib` (tanpa hasil *hard-coded*).
  - Terdiri dari **Tab Klasifikasi** (prediksi kategori + penjelasan) dan **Tab Regresi** (prediksi IPK + *disclaimer* bukan nilai resmi + validasi rentang `0.00–4.00`).

---

## Catatan Privasi
- Data pribadi responden (PII) tidak digunakan maupun dipublikasikan.
- Aplikasi Streamlit tidak meminta identitas responden dan hanya menerima input jawaban survei sesuai skema framework terpilih.# UAS-ML-TEAM