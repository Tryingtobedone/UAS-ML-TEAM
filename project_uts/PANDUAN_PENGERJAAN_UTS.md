# 📚 Panduan Pengerjaan Proyek UTS — Pembelajaran Mesin
> **Mata Kuliah:** Pembelajaran Mesin | **Semester:** Gasal 2026/2027  
> **Dosen:** Yohanes Sigit Purnomo, Ph.D. & Theresia Devi Indriasari, Ph.D.  
> **Deadline:** Kamis, 12 November 2026 pukul 23.59 WIB

---

## ⏱️ Timeline & Deadline Kritis

| Milestone | Deadline |
|-----------|----------|
| Rekrutmen responden survei selesai | ~~Kamis, 05 Nov 2026 pk. 12.00 WIB~~ ✅ |
| Dataset dibagikan dosen | Setelah 05 Nov 2026 |
| **Pengumpulan seluruh output UTS** | **Kamis, 12 Nov 2026 pk. 23.59 WIB** |

> [!CAUTION]
> Tahap rekrutmen sudah ditutup. Fokus sekarang adalah **data preparation, quality control, dan EDA** menggunakan dataset yang diberikan dosen — bukan dari Microsoft Forms secara mandiri.

---

## 🗂️ Konteks Dataset

Dataset yang sudah ada di folder ini: **`Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx`**

| Info | Detail |
|------|--------|
| Jumlah baris | 195 (termasuk header → **194 responden**) |
| Jumlah kolom | 116 |
| Framework | VARK (Col 2–17), Honey-Mumford (Col 18–49), Kolb/Felder-Silverman (Col 50–105) |
| Data akademik | IPS per semester 2022–2026 (Col 106–115), IPK (Col 116) |
| Identifier | Hanya `ID` (anonim), **sudah tanpa PII** |

> [!NOTE]
> Kolom VARK (2–17) berisi jawaban **multi-select teks panjang** (string dengan `;`), sedangkan kolom Honey-Mumford dan seterusnya berisi **skor Likert 1–5** dalam format string. Perhatikan konversi tipe data!

---

## ✅ Langkah-Langkah Pengerjaan

### LANGKAH 1 — Setup & Inisialisasi Notebook

**Pointer:**
- Buat notebook: `Kelp77_UTS_DataPreparation_EDA.ipynb`
- Buat struktur folder sesuai spesifikasi:
  ```
  project_uts/
  ├── recruitment/   → Kelp77_rekrutmen.pdf
  ├── dataset/       → Kelp77_survey_prepared.csv (output cleaning)
  ├── dictionary/    → Kelp77_data_dictionary.xlsx
  ├── notebook/      → Kelp77_UTS_DataPreparation_EDA.ipynb
  ├── figures/       → (export visualisasi)
  ├── report/        → Kelp77_laporan_UTS.pdf
  └── Kelp77_anggota.txt
  ```
- Bagian pertama notebook: load library, set path relatif, load dataset dengan `pd.read_excel()`
- Simpan salinan raw dataset ke `dataset/raw/` **sebelum** apapun diubah

> [!CAUTION]
> **Jangan pernah overwrite file sumber asli.** Seluruh transformasi hanya boleh terjadi di memori/kode, lalu disimpan ke file baru (`Kelp77_survey_prepared.csv`). Jika raw file tertimpa, kamu tidak bisa membuktikan provenance data.

---

### LANGKAH 2 — Data Understanding

**Pointer:**
- Tampilkan: `df.shape`, `df.head()`, `df.dtypes`, `df.describe(include='all')`
- Kelompokkan kolom secara eksplisit dalam notebook/laporan:

| Grup | Kolom | Catatan |
|------|-------|---------|
| ID | `ID` | Identifier anonim, **tidak dipakai sebagai variabel analisis** |
| Item VARK | Col 2–17 | String multi-select, perlu parsing |
| Item Honey-Mumford | Col 18–49 | Likert 1–5 (string) |
| Item Felder-Silverman / Kolb | Col 50–105 | Likert 1–5 (string) |
| IPS per semester | Col 106–115 | Numerik, banyak `None` |
| IPK | Col 116 | Numerik, ada nilai `0` yang perlu diinvestigasi |

- Hitung dan tampilkan: jumlah nilai unik per kolom, range nilai numerik, format string yang muncul

> [!WARNING]
> Kolom `IPS 2026 Semester 1` (Col 115) memiliki banyak nilai `None` — ini **wajar** (mahasiswa baru/belum selesai), **bukan** error. Dokumentasikan ini di data dictionary, jangan sembarangan dihapus.

> [!CAUTION]
> Kolom `IPK` ada yang bernilai `0`. Nilai ini **sangat mencurigakan** (tidak mungkin IPK = 0 untuk mahasiswa aktif). Tandai sebagai invalid/anomali dan dokumentasikan keputusan penanganannya di cleaning log — jangan langsung dihapus tanpa alasan tercatat.

---

### LANGKAH 3 — Data Cleaning & Validasi (Quality Control)

**Pointer:**
- Buat **cleaning log** sebagai DataFrame atau dictionary di notebook, catat:
  - Nama kolom yang diproses
  - Jumlah baris **sebelum** dan **sesudah** setiap tindakan
  - Alasan tindakan

#### 3a. Missing Values
- `df.isnull().sum()` → tampilkan sebagai tabel/heatmap
- Kelompokkan kolom IPS: missing karena "semester belum terjadi" vs. benar-benar tidak terisi
- Kolom item survei (VARK, Likert): apakah ada yang kosong?

> [!CAUTION]
> **Jangan imputasi (isi nilai kosong) secara sembarangan.** UTS hanya menuntut EDA, bukan preprocessing untuk ML. Dokumentasikan missing, laporkan, dan pertimbangkan exclusion hanya jika ada alasan kuat dan tercatat.

#### 3b. Duplikasi
```python
df.duplicated().sum()          # duplikat baris penuh
df['ID'].duplicated().sum()    # duplikat ID
```
- Jika ada duplikat ID, investigasi apakah kontennya identik atau berbeda

#### 3c. Konversi Tipe Data
- Kolom Likert (Col 18–105) tersimpan sebagai **string** (`'3'`, `'4'`, dll.) → konversi ke `int` atau `float`
- Pastikan tidak ada nilai string selain angka 1–5 sebelum konversi (`df[col].unique()`)

> [!WARNING]
> Lakukan `df[col].unique()` untuk **setiap** kolom Likert sebelum konversi. Mungkin ada nilai kosong (`''`), spasi, atau teks lain yang akan menyebabkan `ValueError` saat konversi.

#### 3d. Validasi Range
- Kolom Likert: nilai valid = **1–5**. Tandai nilai di luar range
- Kolom IPS: nilai valid = **0.00–4.00**. IPK = 0 → flag
- Kolom VARK: format teks dengan `;` sebagai separator — tidak ada range numerik, tapi periksa kekosongan

#### 3e. Outlier
- **Jangan otomatis hapus outlier!** Nilai ekstrem yang valid (misal: IPK sangat tinggi atau rendah) tetap dipertahankan
- Bedakan: *nilai tidak mungkin secara logis* (IPK = 0) vs. *nilai ekstrem tapi valid*

> [!IMPORTANT]
> Setiap penghapusan baris/kolom **wajib** tercatat di cleaning log dengan: jumlah sebelum-sesudah + alasan. Dosen akan menilai evidence dari cleaning log ini (bobot 20%).

---

### LANGKAH 4 — Data Preparation

**Pointer:**

#### 4a. Penamaan Kolom
- Rename kolom yang panjang menjadi nama singkat yang deskriptif, misal:
  - `vark_q1`, `vark_q2`, ..., `vark_q16`
  - `hm_activist_1`, ..., `hm_pragmatist_8` (atau gunakan skema konsisten)
  - `ips_2022s1`, ..., `ipk`
- **Simpan mapping nama lama → nama baru** di data dictionary

#### 4b. Parsing Item VARK
- Kolom VARK berisi teks multi-select dipisah `;`. Untuk EDA, bisa dibuat kolom binary per opsi jawaban, atau cukup hitung jumlah jawaban yang dipilih per soal
- Strategi minimal: hitung berapa opsi yang dipilih responden per item VARK

> [!CAUTION]
> **Jangan membuat skor VARK sendiri dengan cut-off arbitrer.** Jika framework VARK memiliki aturan scoring resmi, gunakan hanya jika dosen menyediakan mapping-nya. Jika tidak ada, cukup laporkan distribusi jawaban per item, bukan label "V/A/R/K".

#### 4c. Scoring Honey-Mumford & Kolb (jika tersedia aturan dari dosen)
- Jika dosen memberikan kunci scoring: implementasikan secara eksplisit di kode, dokumentasikan sumber aturan
- Jika tidak: laporkan skor per dimensi sebagai rata-rata item yang relevan **dengan catatan bahwa ini hanya eksplorasi, bukan label resmi**

> [!IMPORTANT]
> Dataset ini sudah **tanpa skor/label framework** — hanya item mentah. Pastikan tidak membuat label `Activist/Reflector/Theorist/Pragmatist` atau `Converger/Diverger/etc.` tanpa aturan yang divalidasi dosen.

#### 4d. Pisahkan Raw dan Prepared
```python
df_raw = pd.read_excel(...)       # jangan diubah
df_prepared = df_raw.copy()       # semua transformasi di sini
df_prepared.to_csv('Kelp77_survey_prepared.csv', index=False)
```

---

### LANGKAH 5 — Data Dictionary

**Pointer:**
Buat `Kelp77_data_dictionary.xlsx` dengan kolom berikut per baris:

| Nama Kolom | Nama Asli | Tipe Data | Deskripsi | Range / Kategori Valid | Jenis Kolom | Catatan |
|---|---|---|---|---|---|---|
| `id` | `ID` | int | Identifier responden anonim | 1–N | Metadata | Tidak digunakan sbg variabel analisis |
| `vark_q1` | `Ketika mempelajari...` | str | Item VARK soal 1 | Teks multi-select | Raw survey item | - |
| `hm_act_1` | `Saya menikmati...` | int | Item Honey-Mumford Activist 1 | 1–5 | Raw survey item | Likert |
| ... | ... | ... | ... | ... | ... | ... |
| `ips_2022s1` | `IPS 2022 Semester 1` | float | IPS semester 1 tahun 2022 | 0.00–4.00 | Metadata akademik | Banyak missing untuk mahasiswa baru |
| `ipk` | `IPK` | float | Indeks Prestasi Kumulatif | 0.00–4.00 | Metadata akademik | IPK=0 di-flag sebagai anomali |

> [!TIP]
> Data dictionary yang lengkap adalah salah satu faktor pembeda skor 4 dan 5. Isi kolom "Jenis Kolom" (Raw/Derived/Metadata) dengan teliti — dosen secara eksplisit menilai ini.

---

### LANGKAH 6 — Exploratory Data Analysis (EDA)

**Pointer — Urutan Analisis yang Disarankan:**

#### 6a. Ringkasan Cleaning
- Tabel: data awal (194 baris) → setelah cleaning (N baris), alasan perubahan

#### 6b. Distribusi Variabel Konteks
- Distribusi IPS per semester (boxplot atau histogram) — tanpa mengungkap identitas
- Distribusi IPK (histogram + statistik deskriptif)
- Pola missing IPS per semester (heatmap missingness)

#### 6c. Distribusi Item Survei per Framework
- Honey-Mumford: hitung rata-rata per dimensi (Activist, Reflector, Theorist, Pragmatist) → bar chart
- Felder-Silverman/Kolb: sama, distribusi per dimensi
- VARK: distribusi frekuensi pilihan per soal

> [!WARNING]
> Setiap grafik **wajib** memiliki: judul, label sumbu, legend (jika >1 seri), dan **interpretasi singkat** di bawahnya dalam Markdown cell. Grafik tanpa narasi = tidak dinilai maksimal.

#### 6d. Missingness & Data Quality
- Heatmap missing values (`seaborn.heatmap(df.isnull())`)
- Persentase missing per kolom
- Apakah missing berkorelasi dengan variabel lain? (misal: mahasiswa angkatan tertentu punya lebih banyak missing IPS?)

#### 6e. Distribusi Label / Class Imbalance
- Jika ada kolom kategorikal target (misal hasil scoring framework): cek distribusi kelas
- Laporkan ketidakseimbangan jika ada

#### 6f. Korelasi Antarvariabel
- Korelasi antar skor dimensi Honey-Mumford: `df[hm_cols].corr()` → heatmap
- Korelasi skor framework dengan IPK: scatter plot + korelasi Pearson/Spearman (sesuai normalitas data)
- **Jangan pakai korelasi numerik untuk variabel nominal/ordinal tanpa justifikasi**

> [!IMPORTANT]
> Pilih metode korelasi yang tepat:
> - Data numerik normal → **Pearson**
> - Data ordinal / tidak normal → **Spearman**
> - Nominal vs numerik → **ANOVA / Kruskal-Wallis**
> Salah pilih metode → skor EDA turun.

#### 6g. Analisis Antar-Framework (jika relevan)
- Apakah dimensi Honey-Mumford berkorelasi dengan dimensi Kolb?
- Laporkan dengan hati-hati bahwa framework yang berbeda mungkin mengukur konstruk yang berbeda

> [!NOTE]
> Spesifikasi menyebutkan: *"tanpa mengasumsikan bahwa seluruh framework mengukur konstruk yang identik."* Tambahkan caveat ini di interpretasi analisis antar-framework.

---

### LANGKAH 7 — Dokumentasi Rekrutmen

**Pointer:**
Buat dokumen `Kelp77_rekrutmen.pdf` berisi:
- Metode rekrutmen (WhatsApp grup, tatap muka, dll.)
- Target: ~40–50 responden per anggota
- Cakupan: prodi/angkatan yang berhasil dijangkau (tanpa menyebut nama)
- Kendala yang dihadapi
- Screenshot ajakan (crop identitas pribadi jika ada)

> [!CAUTION]
> **Jangan cantumkan nama/NPM/kontak siapapun dalam dokumentasi rekrutmen.** Cukup "mahasiswa Teknik Informatika angkatan 2023" dll. Ini termasuk dalam penilaian Data Governance (10%).

---

### LANGKAH 8 — Laporan UTS

**Pointer:**
File: `Kelp77_laporan_UTS.pdf` atau `.docx`, wajib memuat:

1. **Data Understanding** — struktur dataset, pengelompokan variabel, provenance
2. **Cleaning Log** — tabel sebelum-sesudah setiap operasi cleaning
3. **Langkah Preparation** — penjelasan transformasi, encoding, penamaan ulang
4. **EDA** — temuan utama, visualisasi kunci, interpretasi
5. **Keterbatasan** — apa yang tidak bisa disimpulkan dari data ini?
6. **Pembagian Tugas** — siapa mengerjakan apa (harus konsisten dengan `Kelp77_anggota.txt`)

> [!TIP]
> Laporan bisa mengambil output dari notebook. Pastikan **narasi laporan konsisten dengan isi notebook** — dosen akan mencocokkan keduanya.

---

### LANGKAH 9 — Reproducibility Check

**Pointer — Lakukan sebelum submit:**
- Restart kernel → Run All → apakah notebook berjalan dari awal ke akhir tanpa error?
- Apakah path file menggunakan path relatif (bukan `C:\Users\NamaKamu\...`)?
- Apakah semua library yang diimport tersedia? Tambahkan cell instalasi atau `requirements.txt`

> [!CAUTION]
> **Path absolut = skor Reproducibility jatuh.** Gunakan selalu path relatif:
> ```python
> import os
> BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # atau cukup '../dataset/'
> df = pd.read_excel('../dataset/raw/Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx')
> ```

---

### LANGKAH 10 — Packaging & Submit

**Pointer:**
- Buat `Kelp77_anggota.txt`: nama, NPM, dan pembagian tugas tiap anggota
- Kompres seluruh folder `project_uts/` menjadi ZIP sesuai format penamaan di LMS
- Cek checklist di bawah sebelum upload

> [!WARNING]
> **Jangan ikutkan dataset mentah asli** di dalam ZIP jika dosen tidak memerintahkan. Kalau ikut disertakan, pastikan sudah berupa versi yang aman (sudah tanpa PII — file yang ada sudah `NO_PII` ✅).

---

## 🧾 Output Wajib — Checklist Final

| File | Nama | Status |
|------|------|--------|
| Dokumentasi rekrutmen | `Kelp77_rekrutmen.pdf` | ☐ |
| Notebook Python | `Kelp77_UTS_DataPreparation_EDA.ipynb` | ☐ |
| Dataset prepared | `Kelp77_survey_prepared.csv` | ☐ |
| Data dictionary | `Kelp77_data_dictionary.xlsx` | ☐ |
| Laporan UTS | `Kelp77_laporan_UTS.pdf` / `.docx` | ☐ |
| Daftar anggota & tugas | `Kelp77_anggota.txt` | ☐ |
| **ZIP final** | Sesuai format LMS | ☐ |

---

## 📊 Rubrik & Distribusi Bobot

| Komponen | Bobot | Kunci Skor Tinggi |
|----------|-------|-------------------|
| Respondent Recruitment & Compliance | **20%** | Dokumentasi jelas, form resmi, etis |
| Data Understanding & Data Governance | **10%** | Identifier tidak dipakai, provenance dijelaskan |
| Data Cleaning & Quality Control | **20%** | Cleaning log lengkap, keputusan beralasan |
| Data Preparation & Data Dictionary | **20%** | Raw vs prepared dipisah, dict lengkap |
| EDA & Interpretation | **20%** | Visualisasi tepat + interpretasi kritis |
| Reproducibility, Report & Team Contribution | **10%** | Notebook run all, laporan konsisten, tugas jelas |

---

## ⚠️ Daftar Hal yang Sering Menjadi Kesalahan Fatal

> [!CAUTION]
> Hindari hal-hal berikut — dapat menyebabkan **skor sangat kurang (1)**:

1. ❌ Membuat skor/label VARK, Kolb, Felder-Silverman, atau Honey-Mumford dengan **cut-off sendiri** tanpa aturan dari dosen
2. ❌ Menggunakan kolom `ID` atau info lain yang bisa mengidentifikasi responden dalam analisis
3. ❌ Notebook tidak bisa dijalankan ulang (path absolut, cell tidak berurutan, error)
4. ❌ Tidak ada cleaning log sama sekali
5. ❌ Menghapus outlier tanpa alasan yang tercatat
6. ❌ Data dictionary kosong atau tidak memadai
7. ❌ Menggunakan dataset selain yang dibagikan dosen (misal: mengunduh sendiri dari Forms)
8. ❌ Grafik EDA tanpa interpretasi/narasi
9. ❌ Pembagian tugas tidak konsisten antara laporan dan `anggota.txt`
10. ❌ Menyertakan PII responden dalam output apapun

---

*Panduan ini dibuat berdasarkan analisis spesifikasi PDF dan dataset `Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx` (194 responden, 116 kolom).*  
*Diperbarui: 11 November 2026*
