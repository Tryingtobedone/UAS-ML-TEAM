# Panduan & Penjelasan Soal UAS — Proyek Machine Learning (Gasal 2026/2027)

## 1. Informasi Umum & Aturan Utama

- **Mata Kuliah:** Pembelajaran Mesin (CPMK 3)
- **Dosen Pengampu:** Yohanes Sigit Purnomo, Ph.D. & Theresia Devi Indriasari, Ph.D.
- **Bentuk Tugas:** Proyek kelompok (2–3 mahasiswa/kelompok)
- **Dataset:** `Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx` (`Sheet1`) — dataset hasil UTS (tidak perlu membuat/menyebar survei baru).
- **Pembagian Bobot:** **50% Proyek A (Klasifikasi)** + **50% Proyek B (Regresi)**.

### Prinsip & Larangan Ketat
1. **Satu Framework per Proyek:** Setiap proyek menggunakan seluruh item dari **satu framework terpilih** sebagai fitur `X` (kelompok boleh memilih framework yang sama atau berbeda antara Proyek A dan Proyek B).
2. **Dilarang Data Leakage & Fitur Terlarang:**
   - Kolom `A` (ID) hanya untuk pengecekan identitas baris, **tidak boleh** masuk ke `X`.
   - Kolom `DB:DK` (IPS) dan item dari framework lain **wajib dikeluarkan** dari `X`.
   - Pada **Klasifikasi**, kolom skor penyusun label, label `y` itu sendiri, serta `DL` (IPK) **tidak boleh** masuk ke `X`.
   - Pada **Regresi**, label gaya belajar, skor ringkasan gaya belajar, dan `IPS` **tidak boleh** masuk ke `X`.
3. **EDA Mandiri:** Jumlah data valid, missing/null, duplikasi, nilai invalid, dan distribusi target sengaja tidak diberikan di soal; kelompok wajib menemukan, mencatat, dan menjustifikasi sendiri dari data.
4. **Anti-Rekayasa & Reproducibility:** Dilarang mengarang angka/output tanpa bukti notebook, dilarang menghapus baris sembarangan, dilarang mengisi target yang hilang tanpa dasar, dan notebook wajib dapat dijalankan ulang (*runnable end-to-end*).
5. **Fokus Penilaian:** Nilai tidak ditentukan oleh tingginya *accuracy* atau $R^2$ semata, melainkan oleh validitas eksperimen, pencegahan *data leakage*, kualitas proses, serta ketajaman interpretasi.

---

## 2. Pilihan Framework & Pemetaan Fitur `X`

Terdapat 4 pilihan framework pada `Sheet1` file `Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx`:

| Framework | Kolom Excel (`X`) | Bentuk & Jumlah Fitur | Target `y` (Proyek A: Klasifikasi) | Target `y` (Proyek B: Regresi) |
| :--- | :--- | :--- | :--- | :--- |
| **Felder–Silverman** | `AX:CC` | 32 item Likert (1–5) | `Active` / `Reflective` / `Setara` | IPK numerik (`DL`) |
| **Honey–Mumford** | `R:AW` | 32 item Likert (1–5) | `Activist` / `Reflector` / `Theorist` / `Pragmatist` / `Seri` | IPK numerik (`DL`) |
| **Kolb** | `CD:DA` | 24 item Likert (1–5) | `CE_RO` / `AC_RO` / `AC_AE` / `CE_AE` / `Batas` | IPK numerik (`DL`) |
| **VARK** | `B:Q` | 64 fitur biner (0/1) dari 16 skenario | `Visual` / `Aural` / `Read/Write` / `Kinesthetic` / `Seri` | IPK numerik (`DL`) |

### Aturan Pengodean Fitur & Skoring Label (Proyek A)

1. **Felder–Silverman (`AX:CC`, 32 item Likert 1–5):**
   - Pasangan dimensi (masing-masing sisi dijumlahkan, rentang skor 4–20):
     - **Active** (`AX:BA`, Q1–4) vs **Reflective** (`BB:BE`, Q5–8)
     - **Sensing** (`BF:BI`, Q9–12) vs **Intuitive** (`BJ:BM`, Q13–16)
     - **Visual** (`BN:BQ`, Q17–20) vs **Verbal** (`BR:BU`, Q21–24)
     - **Sequential** (`BV:BY`, Q25–28) vs **Global** (`BZ:CC`, Q29–32)
   - Simpan keempat pasangan sebagai hasil eksplorasi preferensi.
   - **Target `y`:** Gunakan pasangan **Active–Reflective**. Jika `Active > Reflective` $\rightarrow$ `Active`; jika `Active < Reflective` $\rightarrow$ `Reflective`; jika sama $\rightarrow$ `Setara`.

2. **Honey–Mumford (`R:AW`, 32 item Likert 1–5):**
   - Dimensi (masing-masing jumlah 8 respons, rentang skor 8–40):
     - **Activist:** Q1–8 (`R:Y`)
     - **Reflector:** Q9–16 (`Z:AG`)
     - **Theorist:** Q17–24 (`AH:AO`)
     - **Pragmatist:** Q25–32 (`AP:AW`)
   - **Target `y`:** Nama dimensi dengan skor tertinggi yang unik. Jika $\ge 2$ dimensi memiliki skor maksimum sama persis $\rightarrow$ `Seri`.

3. **Kolb (`CD:DA`, 24 item Likert 1–5):**
   - Proses (masing-masing jumlah 6 respons, rentang skor 6–30):
     - **CE:** Q1–6 (`CD:CI`)
     - **RO:** Q7–12 (`CJ:CO`)
     - **AC:** Q13–18 (`CP:CU`)
     - **AE:** Q19–24 (`CV:DA`)
   - Hitung selisih: $d_1 = \text{AC} - \text{CE}$ dan $d_2 = \text{AE} - \text{RO}$.
   - **Target `y`:**
     - $d_1 < 0,\; d_2 < 0 \rightarrow$ `CE_RO` (*Diverging*)
     - $d_1 > 0,\; d_2 < 0 \rightarrow$ `AC_RO` (*Assimilating*)
     - $d_1 > 0,\; d_2 > 0 \rightarrow$ `AC_AE` (*Converging*)
     - $d_1 < 0,\; d_2 > 0 \rightarrow$ `CE_AE` (*Accommodating*)
     - Jika $d_1 = 0$ atau $d_2 = 0 \rightarrow$ `Batas`

4. **VARK (`B:Q`, 16 skenario $\rightarrow$ 64 fitur biner):**
   - Pecah isi sel yang dipisahkan titik koma (`;`), abaikan token kosong di akhir; urutan teks bukan kode pilihan.
   - Cocokkan tiap teks opsi dengan tabel lampiran resmi pada halaman 6–7 *Panduan Klasifikasi* (`A = V`, `B = A`, `C = R`, `D = K`).
   - Buat 4 kolom biner `0/1` per skenario (`1` jika dipilih, `0` jika tidak dipilih pada skenario yang dijawab). **Sel kosong harus disimpan sebagai *missing* untuk diperiksa**, jangan langsung diubah menjadi `0, 0, 0, 0`.
   - Jumlahkan 16 indikator per modalitas (skor V, A, R, K masing-masing 0–16).
   - **Target `y`:** Modalitas dengan skor tertinggi yang unik; jika skor tertinggi seri $\rightarrow$ `Seri`.

---

## 3. Proyek A — Klasifikasi Preferensi Belajar (50%)

- **Tujuan:** Membangun model klasifikasi dari seluruh item framework terpilih untuk memprediksi satu kategori label `y`.
- **Batas Interpretasi:** Karena `y` dihitung secara deterministik dari `X`, model pada dasarnya belajar meniru aturan skoring, bukan membuktikan kebenaran teori gaya belajar. Kategori `Setara`/`Seri`/`Batas` adalah aturan teknis tugas.

### Ketentuan Teknis Proyek A
1. **EDA & Cleaning:**
   - Periksa ukuran data, nama/tipe kolom, contoh respons, missing/null, duplikasi, nilai Likert di luar rentang 1–5, dan teks VARK yang tidak cocok dengan panduan.
   - Catat temuan **sebelum dan sesudah cleaning** beserta alasan keputusan. Respons yang label `y`-nya tidak dapat dihitung tidak boleh dipaksakan.
   - Verifikasi perhitungan skor dan target `y` pada beberapa contoh baris secara manual (tampilkan buktinya).
   - Buat tabel frekuensi `y` dan minimal satu grafik distribusi kelas; bahas kelas mayoritas/minoritas serta dampaknya ke stratifikasi, metrik, dan error.
2. **Split & Pipeline:**
   - Bagi data `train:test = 80:20` dengan `random_state = 42`.
   - Pertimbangkan `stratify=y` (jika ada kelas terlalu kecil sehingga gagal stratifikasi, jelaskan keputusan & keterbatasannya).
   - Semua transformasi yang belajar dari data (imputasi, scaling, dll.) **wajib di-fit pada `train` saja** lalu diterapkan ke `test`.
   - Gunakan split data yang identik untuk kedua algoritma.
3. **Model Wajib:**
   - **Support Vector Machine (SVM)**
   - **Random Forest Classifier**
   - Catat parameter/setelan utama, lakukan pemilihan konfigurasi hanya pada data `train`, dan bandingkan secara adil.
4. **Evaluasi Wajib (pada Test Set):**
   - Hitung **Accuracy**, **Macro-F1**, dan tampilkan **Confusion Matrix**.
   - Bandingkan kedua model dan baseline, sertakan minimal satu contoh/pola salah klasifikasi serta kaitkan dengan kelas minoritas, fitur, atau kedekatan skor.
5. **Simpan Model:** Simpan model terpilih + preprocessing pipeline ke `Model_klasifikasi.joblib`.

### Rubrik Penilaian Proyek A (Skor 0–5 per Aspek)
| Kode | Aspek Penilaian | Bobot | Fokus Bukti untuk Skor 5 |
| :--- | :--- | :---: | :--- |
| **A1** | Data & X/y | 10% | Pemetaan framework, seluruh item X, satu target y tepat, verifikasi contoh manual, ID/IPS/IPK dikeluarkan. |
| **A2** | Preprocessing & Cleaning | 15% | Validasi format Likert/VARK, cek missing/duplikasi/invalid, keputusan & alasan cleaning tercatat sebelum-sesudah. |
| **A3** | EDA | 10% | Distribusi target, identifikasi kelas minoritas, grafik berlabel jelas, interpretasi terkait modeling. |
| **A4** | Split & Pipeline | 15% | Split 80:20 (`random_state=42`), pertimbangan stratifikasi, fit transformasi hanya di training, split sama. |
| **A5** | Implementasi Model | 20% | SVM & Random Forest berjalan baik, setelan dan hasil dibandingkan secara adil. |
| **A6** | Evaluasi & Error | 20% | Accuracy, Macro-F1, Confusion Matrix, perbandingan model, contoh salah prediksi & keterbatasan dijelaskan. |
| **A7** | Reproducibility & Streamlit | 10% | Notebook runnable, model `.joblib` dimuat tab Klasifikasi Streamlit, laporan, dependencies & tautan lengkap. |

---

## 4. Proyek B — Regresi Prediksi IPK (50%)

- **Tujuan:** Memprediksi nilai IPK numerik kontinu (`DL`) dari jawaban survei satu framework terpilih. **Dilarang** mengubah IPK menjadi kelas (tinggi/sedang/rendah).
- **Batas Interpretasi:** Model hanya menguji apakah jawaban survei membantu memperkirakan IPK pada data tersedia, bukan membuktikan hubungan sebab-akibat maupun prediksi prospektif/dini tanpa kejelasan urutan waktu survei dan IPK.

### Ketentuan Teknis Proyek B
1. **EDA & Cleaning:**
   - Periksa ukuran data, tipe kolom, statistik deskriptif IPK dan fitur, missing/null, duplikasi, respons kuesioner invalid, serta nilai IPK di luar rentang wajar (misal `< 0` atau `> 4`) atau bernilai `0` (bedakan nilai `0` asli vs kode data belum tersedia).
   - **Dilarang keras mengisi IPK target yang hilang dengan rerata atau hasil prediksi.** Jika target IPK invalid/hilang, kecualikan baris tersebut disertai alasan yang jelas.
   - Sajikan tabel jumlah kondisi bermasalah, grafik distribusi IPK, dan visualisasi hubungan beberapa fitur dengan IPK + interpretasi.
2. **Konversi Fitur Numerik:**
   - Likert: ubah angka atau string `"1"`–`"5"` menjadi numerik `1–5` (jawaban kosong tidak otomatis menjadi `0`).
   - VARK: sama dengan aturan 64 indikator biner `0/1` (sel kosong dicatat sebagai missing).
3. **Split & Pipeline:**
   - Bagi data `train:test = 80:20` dengan `random_state = 42` sebelum melakukan imputasi/scaling.
   - Transformasi yang belajar dari data **hanya fit pada `train`**. Split identik untuk kedua model.
4. **Model Wajib:**
   - **Linear Regression**
   - **Random Forest Regressor**
   - Dokumentasikan parameter penting; tuning/pemilihan parameter hanya menggunakan data `train`.
5. **Evaluasi Wajib (pada Test Set):**
   - Hitung **MAE** (poin IPK), **RMSE**, dan **$R^2$**.
   - Sajikan tabel perbandingan kedua model, grafik **IPK Aktual vs Prediksi** atau **Grafik Residual**, serta analisis kesalahan terbesar pada skala IPK.
6. **Simpan Model:** Simpan model regresi terbaik + preprocessing ke `Model_regresi.joblib`.

### Rubrik Penilaian Proyek B (Skor 0–5 per Aspek)
| Kode | Aspek Penilaian | Bobot | Fokus Bukti untuk Skor 5 |
| :--- | :--- | :---: | :--- |
| **B1** | Data & X/y | 10% | X hanya item satu framework, `y` = IPK numerik (`DL`), validasi tipe/rentang, ID & IPS dikecualikan. |
| **B2** | Preprocessing & Cleaning | 15% | Pengodean benar, missing/duplikasi/IPK mencurigakan diperiksa, justifikasi cleaning kuat, target tidak diimputasi sembarang. |
| **B3** | EDA | 10% | Missing, distribusi & statistik IPK, nilai ekstrem, ringkasan fitur, grafik hubungan fitur–IPK + interpretasi. |
| **B4** | Split & Pipeline | 15% | Split 80:20 (`random_state=42`), split sama untuk dua model, fit imputasi/scaling hanya di training. |
| **B5** | Implementasi Model | 20% | Linear Regression & Random Forest Regressor berjalan baik, parameter dan hasil dibandingkan. |
| **B6** | Evaluasi & Error | 20% | MAE, RMSE, $R^2$, grafik aktual-vs-prediksi/residual, perbandingan model, analisis error skala IPK. |
| **B7** | Reproducibility & Streamlit | 10% | Notebook runnable, model `.joblib` dimuat tab Regresi Streamlit, laporan, dependencies & tautan lengkap. |

---

## 5. Spesifikasi Aplikasi Streamlit Bersama (`app.py`)

Satu aplikasi terintegrasi yang memuat `Model_klasifikasi.joblib` dan `Model_regresi.joblib` (bukan aturan statis / *hard-coded*), tidak meminta identitas responden (tanpa PII), dan di-deploy ke **Streamlit Community Cloud** (atau platform setara yang disetujui dosen):

1. **Tab Klasifikasi:**
   - Input seluruh pertanyaan sesuai framework terpilih pada Proyek A, dengan *encoding* identik dengan notebook.
   - Menampilkan kategori prediksi, nama framework, dan penjelasan singkat kategori.
2. **Tab Regresi:**
   - Input seluruh pertanyaan sesuai framework terpilih pada Proyek B, dengan *encoding* identik dengan notebook.
   - Menampilkan prediksi IPK numerik dalam skala benar.
   - **Wajib menyertakan *disclaimer*** bahwa hasil prediksi bukan IPK resmi maupun jaminan akademik.
   - **Validasi batas output:** Periksa jika prediksi model berada di luar rentang `0.00–4.00` (misal `< 0` atau `> 4`) dan tampilkan peringatan/*alert*.

---

## 6. Output / Berkas yang Wajib Dikumpulkan

Dikumpulkan dalam satu file **ZIP** sesuai format penamaan di LMS (wajib diunggah semua anggota sesuai ketentuan mata kuliah, dan tidak mempublikasikan data pribadi/respons mentah yang dilarang di repository publik):

| Nama Berkas | Deskripsi Isi |
| :--- | :--- |
| `Notebook_A_Klasifikasi.ipynb` | Alur lengkap Proyek A: EDA $\rightarrow$ preprocessing $\rightarrow$ skor/label $\rightarrow$ training $\rightarrow$ evaluasi. |
| `Notebook_B_Regresi_IPK.ipynb` | Alur lengkap Proyek B: EDA $\rightarrow$ preprocessing $\rightarrow$ target IPK $\rightarrow$ training $\rightarrow$ evaluasi. |
| `Dataset_klasifikasi.csv` | Dataset bersih siap model untuk Proyek A (tanpa identifier langsung). |
| `Dataset_regresi.csv` | Dataset bersih siap model untuk Proyek B (tanpa identifier langsung). |
| `Model_klasifikasi.joblib` | Model klasifikasi terpilih beserta seluruh pipeline preprocessing. |
| `Model_regresi.joblib` | Model regresi terbaik beserta seluruh pipeline preprocessing. |
| `app.py` | Kode aplikasi Streamlit dengan minimal 2 tab (Klasifikasi & Regresi). |
| `requirements.txt` | Daftar library/dependencies dengan versi yang konsisten untuk notebook & Streamlit. |
| `README.md` | Ringkasan proyek dan petunjuk menjalankan aplikasi/notebook. |
| `Laporan_UAS.pdf` | Laporan gabungan ±4–6 halaman (sumber data, alasan pilih framework, EDA, cleaning, perbandingan 2 model + baseline, metrik, grafik, analisis error, keterbatasan, kontribusi anggota). |
| `anggota_dan_tautan.txt` | Nama & NIM anggota, pembagian tugas, URL repository kode, dan URL deployment Streamlit. |

---

## 7. Checkpoint Pengerjaan UAS (Step-by-Step)

### Tahap 1 — Persiapan & Pemilihan Framework
- [x] **CP-1.1:** Baca `Sheet1` dari `Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx`, verifikasi struktur kolom (`A` sampai `DL`), tipe data, dan jumlah baris awal.
- [x] **CP-1.2:** Tentukan framework yang dipilih untuk **Proyek A** dan **Proyek B** beserta alasan pemilihannya.
- [x] **CP-1.3:** Pisahkan dan pastikan kolom `A` (ID), `DB:DK` (IPS), dan framework lain tidak masuk ke fitur `X`.

### Tahap 2 — Checkpoint Proyek A (Klasifikasi)
- [x] **CP-2.1 (EDA Awal & Validasi):** Cek missing/null, duplikasi baris/ID, nilai Likert di luar `1–5` atau opsi VARK invalid; buat tabel ringkasan temuan *sebelum cleaning*.
- [x] **CP-2.2 (Cleaning & Encoding):** Terapkan keputusan cleaning yang logis dan terdokumentasi; kodekan item menjadi fitur numerik (1–5 atau 64 fitur biner VARK); catat jumlah data *sesudah cleaning*.
- [x] **CP-2.3 (Skoring & Verifikasi Target `y`):** Hitung skor dimensi dan label `y` sesuai panduan framework; tampilkan bukti verifikasi perhitungan manual pada beberapa baris contoh. Simpan `Dataset_klasifikasi.csv`.
- [x] **CP-2.4 (EDA Distribusi Kelas):** Buat tabel frekuensi `y` dan grafik distribusi kelas; analisis ketimpangan kelas (mayoritas vs minoritas) dan dampaknya terhadap pemodelan.
- [x] **CP-2.5 (Split & Pipeline):** Lakukan `train_test_split` 80:20 (`random_state=42`, pertimbangkan `stratify=y`); buat pipeline preprocessing yang hanya di-`fit` pada `X_train`.
- [x] **CP-2.6 (Training & Evaluasi):** Latih **SVM** dan **Random Forest Classifier** pada split yang sama; bandingkan dengan baseline; hitung **Accuracy**, **Macro-F1**, **Confusion Matrix** di test set, dan analisis contoh salah klasifikasi + keterbatasan model.
- [x] **CP-2.7 (Ekspor Model A):** Simpan pipeline/model terbaik ke `Model_klasifikasi.joblib` dan uji *load* ulang untuk memastikan prediksi berjalan tanpa training ulang.

### Tahap 3 — Checkpoint Proyek B (Regresi IPK)
- [ ] **CP-3.1 (EDA Awal & Validasi IPK):** Cek missing/null, duplikasi, validitas respons survei, nilai IPK di luar rentang `0–4`, dan nilai IPK `0` (asli vs missing code); catat kondisi *sebelum cleaning*.
- [ ] **CP-3.2 (Cleaning & Target IPK):** Eksklusikan baris dengan target IPK yang tidak valid/hilang disertai justifikasi (jangan imputasi target); kodekan fitur numerik `X`; catat kondisi *sesudah cleaning*. Simpan `Dataset_regresi.csv`.
- [ ] **CP-3.3 (EDA Hubungan Fitur & IPK):** Sajikan statistik deskriptif IPK, grafik distribusi IPK, analisis nilai ekstrem, dan visualisasi hubungan beberapa fitur terhadap IPK + interpretasi.
- [ ] **CP-3.4 (Split & Pipeline):** Lakukan `train_test_split` 80:20 (`random_state=42`); bangun pipeline preprocessing yang hanya di-`fit` pada `X_train`.
- [ ] **CP-3.5 (Training & Evaluasi):** Latih **Linear Regression** dan **Random Forest Regressor** pada split yang sama; hitung **MAE**, **RMSE**, dan **$R^2$** di test set; buat grafik **Aktual vs Prediksi** atau **Residual**; uraikan kesalahan terbesar pada skala IPK dan batas interpretasi.
- [ ] **CP-3.6 (Ekspor Model B):** Simpan pipeline/model terbaik ke `Model_regresi.joblib` dan uji *load* ulang untuk prediksi tanpa training ulang.

### Tahap 4 — Checkpoint Streamlit & Deployment
- [ ] **CP-4.1:** Bangun `app.py` dengan dua tab (**Tab Klasifikasi** & **Tab Regresi**) yang me-load `Model_klasifikasi.joblib` dan `Model_regresi.joblib`.
- [ ] **CP-4.2:** Pastikan form input UI sesuai dengan seluruh pertanyaan framework terpilih, encoding identik dengan notebook, dan **tidak meminta data pribadi/identitas**.
- [ ] **CP-4.3:** Tambahkan penjelasan kategori pada Tab Klasifikasi, serta **disclaimer IPK bukan nilai resmi** dan **alert jika prediksi IPK `< 0` atau `> 4`** pada Tab Regresi.
- [ ] **CP-4.4:** Siapkan `requirements.txt` & `README.md`, uji aplikasi secara lokal (`streamlit run app.py`), lalu deploy ke **Streamlit Community Cloud**.

### Tahap 5 — Checkpoint Finalisasi & Pengumpulan
- [ ] **CP-5.1:** Jalankan ulang (*Restart & Run All*) `Notebook_A_Klasifikasi.ipynb` dan `Notebook_B_Regresi_IPK.ipynb` dari awal hingga akhir untuk memastikan bebas error.
- [ ] **CP-5.2:** Susun `Laporan_UAS.pdf` (gabungan Proyek A + Proyek B, ±4–6 halaman) mencakup semua bukti rubrik A1–A7 dan B1–B7 serta kontribusi masing-masing anggota.
- [ ] **CP-5.3:** Lengkapi `anggota_dan_tautan.txt` (anggota, pembagian tugas, link repo GitHub, link Streamlit).
- [ ] **CP-5.4:** Verifikasi privasi (tidak ada data mentah terlarang/PII di repo publik), kemas seluruh 11 berkas ke dalam satu file ZIP sesuai format LMS, dan pastikan seluruh anggota mengunggahnya.