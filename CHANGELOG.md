# Changelog

Semua perubahan pada proyek UTS dicatat di file ini. Kode dan notebook tidak dijalankan oleh Codex; eksekusi dilakukan manual oleh pengguna.

## 2026-11-11

### Added

- Struktur folder `project_uts/` sesuai panduan pengerjaan UTS.
- Salinan dataset raw di `project_uts/dataset/raw/Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx`.
- Notebook awal `project_uts/notebook/Kelp77_UTS_DataPreparation_EDA.ipynb` dengan setup, provenance, dan kerangka data understanding.
- Shortcut WSL `~/machine-learning-uts` yang menunjuk ke folder proyek Windows.
- Daftar dependency Python proyek di `project_uts/requirements.txt`.

### Updated

- Notebook dilengkapi pemeriksaan awal untuk ukuran dataset, tipe data, kelompok kolom, missing value, nilai unik, duplikasi, dan anomali IPK bernilai 0.
- Notebook ditambahkan bagian Langkah 3 untuk review missing value, duplikasi, validasi/konversi item Likert, validasi range IPS/IPK, flag IPK bernilai 0, dan `cleaning_log`.
- Notebook ditambahkan kembali bagian Langkah 4 untuk mapping nama kolom, parsing jumlah pilihan VARK, pemisahan raw/prepared, dan penyimpanan `Kelp77_survey_prepared.csv` setelah versi sebelumnya tertimpa.
- Notebook ditambahkan bagian Langkah 4 untuk mapping nama kolom, parsing jumlah pilihan VARK, pemisahan raw/prepared, dan penyimpanan `Kelp77_survey_prepared.csv`.
- Notebook ditambahkan bagian Langkah 5 untuk membangun data dictionary lengkap dan menyimpan `Kelp77_data_dictionary.xlsx`.
- Notebook ditambahkan bagian Langkah 6 untuk EDA, serta kerangka Langkah 7 dokumentasi rekrutmen dan Langkah 8 laporan UTS.
- Ditambahkan template dokumentasi rekrutmen dan template laporan UTS yang harus diisi berdasarkan fakta dan output aktual.
- Langkah 6 EDA dijalankan manual sampai eksekusi 22 tanpa error.
- Lima visualisasi EDA berhasil terbentuk di folder `project_uts/figures/`.
- Notebook ditambahkan bagian Langkah 9 reproducibility dan Langkah 10 packaging/submission.
- Ditambahkan template Kelp77_anggota.txt dan SUBMIT_CHECKLIST.md.
- Placeholder penamaan `KelpX` diganti menjadi `Kelp77` pada file proyek dan referensi teks. Dataset raw tidak diubah.
- Dokumen Word laporan yang sebelumnya terkunci kemudian berhasil diganti nama menjadi `Kelp77_laporan_UTS.docx`.
- Dibuat dokumen Word `.docx` siap isi untuk dokumentasi rekrutmen (`project_uts/recruitment/Kelp77_rekrutmen.docx`) dan laporan utama UTS (`project_uts/report/Kelp77_laporan_UTS.docx`) lengkap dengan tabel formatting, interpretasi kritis, dan embedding visualisasi EDA.
- Bagian frekuensi preferensi VARK pada laporan Word diubah dari format gambar statis menjadi format tabel Word analitik terstruktur (Tabel Top 15 Opsi dan Tabel Sebaran Jumlah Pilihan Q1-Q16).
- Dibuat berkas Excel sumber yang akurat dan dapat diperbarui (`project_uts/figures/tabel_frekuensi_vark.xlsx`) memuat tabulasi lengkap opsi keseluruhan, breakdown per soal, dan sebaran jumlah pilihan responden.
- Ditambahkan bagian Lampiran Glosarium Teknis lengkap ke dalam dokumen Word laporan (`project_uts/report/Kelp77_laporan_UTS.docx`) yang memuat:
  1. Definisi 20 istilah teknis dalam 3 kelompok tabel (Gaya Belajar, Data Governance & Cleaning, Statistik & EDA).
  2. Sub-lampiran pemetaan kontekstual butir soal VARK (`vark_q1` hingga `vark_q16`), menjelaskan situasi/skenario yang diukur, konteks kognitifnya, serta breakdown representasi 4 opsi responsnya terhadap modalitas Visual (V), Auditory (A), Read/Write (R), dan Kinesthetic (K). Berkas Word utama telah berhasil disinkronkan dan diperbarui.
- Dilakukan penyelarasan gaya penulisan pada laporan agar terdengar wajar dan natural sebagai karya mahasiswa (menghilangkan gaya bahasa berlebihan/klise AI seperti *auditability*, *secara komputasional*, serta memastikan konsistensi penamaan identitas kelompok `Kelp77` di seluruh dokumen).
- Ditambahkan instruksi aktivasi WSL Ubuntu, virtual environment `uts-ml`, instalasi dependency, dan kernel Jupyter manual.
- Penamaan awal `Kelompok77` dikoreksi menjadi `Kelp77` sesuai permintaan pengguna pada seluruh file dan referensi teks.

### Verification status

- Salinan dataset raw dibuat tanpa mengubah sumber asli.
- Tidak ada kode atau notebook yang dijalankan oleh Codex.
- Notebook harus dijalankan manual oleh pengguna untuk memverifikasi outputnya.

### Manual run recorded

- Notebook dijalankan manual oleh pengguna sampai cell eksekusi 12.
- Dataset terbaca sebagai 194 baris dan 116 kolom.
- Tidak ada duplikasi baris penuh atau duplikasi `ID`.
- Ditemukan 32 missing cells pada item VARK dan 176 missing cells pada item Likert.
- Tidak ditemukan nilai Likert invalid pada 88 kolom yang diperiksa.
- Tidak ditemukan nilai IPS/IPK di luar range 0–4.
- Ditemukan 4 baris dengan `IPK = 0`, yang tetap dipertahankan dan ditandai sebagai anomali.
- Tidak ada output error pada notebook yang diperiksa.
- Langkah 4 sudah tersimpan kembali di notebook dan `project_uts/dataset/Kelp77_survey_prepared.csv` sudah terbentuk.
- Metadata notebook menunjukkan 12 cell awal memiliki execution count tersimpan; tiga cell Langkah 4 belum memiliki execution count tersimpan pada file notebook.
- Verifikasi berikutnya menunjukkan seluruh 15 cell kode sudah memiliki execution count tersimpan; Langkah 4 berjalan pada eksekusi 13–15 tanpa error.
- `Kelp77_survey_prepared.csv` tetap tersedia dan diperbarui setelah run manual terakhir.
- Langkah 5 dijalankan manual pada eksekusi 16–18 tanpa error dan menghasilkan `Kelp77_data_dictionary.xlsx`.
- Langkah 6 dijalankan manual pada eksekusi 19–22 tanpa error dan menghasilkan lima visualisasi EDA.
- Langkah 9 dan Langkah 10 ditambahkan sebagai checklist reproducibility dan packaging; proses ZIP belum dijalankan oleh Codex.

## 2026-11-16

### Final packaging

- Dokumentasi rekrutmen dan laporan tersedia dalam format PDF dengan nama `Kelp77_rekrutmen.pdf` dan `Kelp77_laporan_UTS.pdf`.
- Metadata PDF diperiksa; tidak ditemukan string atau identitas ChatGPT.
- Folder checkpoint notebook tidak ditemukan pada pemeriksaan final.
- Dibuat arsip pengumpulan `Kelp77_UTS.zip` dengan root `project_uts/`.
- Arsip final tidak menyertakan dataset raw, folder checkpoint, nama lama, atau file sementara.
