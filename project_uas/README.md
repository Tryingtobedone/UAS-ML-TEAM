# Proyek UAS Pembelajaran Mesin — Kelompok 77

Implementasi *Supervised Machine Learning* (Klasifikasi Preferensi Belajar & Regresi Prediksi IPK) serta aplikasi interaktif Streamlit menggunakan dataset `Survei_Gaya_Belajar_IPS_IPK_NO_PII.xlsx`.

- **Repository:** `[URL GitHub]`
- **Live App (Streamlit):** `[URL Streamlit Community Cloud]`

---

## Ringkasan Eksperimen
| Proyek | Framework Terpilih | Fitur `X` | Target `y` | Model Dibandingkan | Model Tersimpan |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A • Klasifikasi** | `[Nama Framework]` | `[Jumlah & rentang kolom]` | `[Kategori target]` | SVM & Random Forest Classifier | `models/Model_klasifikasi.joblib` |
| **B • Regresi** | `[Nama Framework]` | `[Jumlah & rentang kolom]` | IPK (`DL`) | Linear Regression & Random Forest Regressor | `models/Model_regresi.joblib` |

---

## Cara Menjalankan Secara Lokal

1. **Aktifkan virtual environment & install dependencies:**
   ```bash
   pip install -r project_uas/requirements.txt
   ```
2. **Menjalankan Notebook:**
   - Buka dan jalankan *Restart & Run All* pada:
     - `project_uas/notebook/Notebook_A_Klasifikasi.ipynb`
     - `project_uas/notebook/Notebook_B_Regresi_IPK.ipynb`
3. **Menjalankan Aplikasi Streamlit:**
   ```bash
   streamlit run project_uas/app.py
   ```