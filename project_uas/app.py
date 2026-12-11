from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


# ---------------------------------------------------------------------
# Konfigurasi aplikasi
# ---------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"
CLASSIFICATION_MODEL_PATH = MODEL_DIR / "Model_klasifikasi.joblib"
REGRESSION_MODEL_PATH = MODEL_DIR / "Model_regresi.joblib"

st.set_page_config(
    page_title="Preferensi Belajar & Prediksi IPK",
    page_icon="📘",
    layout="wide",
)

DIMENSIONS = {
    "Activist": (0, 8),
    "Reflector": (8, 16),
    "Theorist": (16, 24),
    "Pragmatist": (24, 32),
}

LIKERT_OPTIONS = [1, 2, 3, 4, 5]

CLASS_DESCRIPTIONS = {
    "Activist": (
        "Dalam kerangka operasional kuesioner ini, kecenderungan Activist "
        "berkaitan dengan keterlibatan langsung, mencoba pengalaman baru, "
        "dan belajar melalui aktivitas."
    ),
    "Reflector": (
        "Kecenderungan Reflector berkaitan dengan mengamati pengalaman, "
        "mempertimbangkan beberapa sudut pandang, dan melakukan refleksi "
        "sebelum mengambil kesimpulan."
    ),
    "Theorist": (
        "Kecenderungan Theorist berkaitan dengan memahami konsep, "
        "mencari penjelasan yang logis, dan menyusun informasi secara sistematis."
    ),
    "Pragmatist": (
        "Kecenderungan Pragmatist berkaitan dengan penerapan ide, "
        "pengujian kegunaan konsep, dan pencarian solusi praktis."
    ),
    "Seri": (
        "Label Seri digunakan dalam aturan skoring proyek ketika terdapat "
        "dua atau lebih dimensi dengan skor tertinggi yang sama. Dalam aplikasi, "
        "Seri adalah kelas yang diprediksi oleh model."
    ),
}


@st.cache_resource
def load_models():
    """Memuat model dan memvalidasi kesesuaian fitur."""
    classifier = joblib.load(CLASSIFICATION_MODEL_PATH)
    regression_artifact = joblib.load(REGRESSION_MODEL_PATH)

    # Klasifikasi disimpan sebagai estimator langsung.
    # Regresi disimpan sebagai dictionary/artifact.
    regressor = regression_artifact["model"]

    classification_features = list(classifier.feature_names_in_)
    regression_features = list(regression_artifact["feature_columns"])

    if len(classification_features) != 32 or len(regression_features) != 32:
        raise ValueError("Kedua model harus menggunakan tepat 32 fitur.")

    if classification_features != regression_features:
        raise ValueError(
            "Urutan fitur klasifikasi dan regresi tidak sama. "
            "Periksa kembali artifact model."
        )

    return classifier, regressor, classification_features, regression_artifact


def reset_questionnaire():
    """Mengembalikan seluruh jawaban ke Netral dan menghapus hasil prediksi."""
    for index in range(32):
        st.session_state[f"answer_{index}"] = 3
    st.session_state.pop("prediction_result", None)


# ---------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------
st.title("Prediksi Preferensi Belajar dan IPK")
st.caption("Proyek UAS Pembelajaran Mesin · Framework Honey–Mumford")

st.markdown(
    """
    Isi 32 pernyataan berdasarkan kebiasaan atau preferensi belajar Anda.
    Satu kali pengisian dapat digunakan untuk menjalankan model klasifikasi
    gaya belajar dan model regresi prediksi IPK.
    """
)

try:
    classifier, regressor, feature_columns, regression_artifact = load_models()
except FileNotFoundError as exc:
    st.error(
        "File model tidak ditemukan. Pastikan kedua file berada di "
        "`project_uas/models/`."
    )
    st.code(str(exc))
    st.stop()
except Exception as exc:
    st.error(f"Gagal memuat atau memvalidasi model: {exc}")
    st.stop()


# ---------------------------------------------------------------------
# Informasi pengisian
# ---------------------------------------------------------------------
with st.expander("Petunjuk pengisian skala Likert", expanded=True):
    likert_cols = st.columns(5)
    likert_labels = [
        "1 · Sangat Tidak Setuju",
        "2 · Tidak Setuju",
        "3 · Netral",
        "4 · Setuju",
        "5 · Sangat Setuju",
    ]
    for col, label in zip(likert_cols, likert_labels):
        col.markdown(f"**{label}**")

    st.caption(
        "Pilih satu angka untuk setiap pernyataan. Semua pertanyaan perlu "
        "dijawab. Jawaban awal ditetapkan pada angka 3 (Netral); ubah sesuai "
        "jawaban Anda."
    )


# ---------------------------------------------------------------------
# Formulir kuesioner
# ---------------------------------------------------------------------
st.subheader("Kuesioner Honey–Mumford")
st.caption("32 pernyataan · 4 dimensi · Skala 1–5")

with st.form("honey_mumford_questionnaire", border=True):
    answers = []

    for dimension, (start, end) in DIMENSIONS.items():
        with st.expander(
            f"{dimension} · Pertanyaan {start + 1}–{end}",
            expanded=(dimension == "Activist"),
        ):
            for feature_index in range(start, end):
                question = feature_columns[feature_index]
                answer = st.select_slider(
                    label=f"{feature_index + 1}. {question}",
                    options=LIKERT_OPTIONS,
                    value=3,
                    key=f"answer_{feature_index}",
                )
                answers.append(int(answer))

    submit_col, reset_col = st.columns([3, 1])
    with submit_col:
        submitted = st.form_submit_button(
            "Proses kedua prediksi",
            type="primary",
            use_container_width=True,
        )
    with reset_col:
        st.form_submit_button(
            "Reset semua jawaban",
            on_click=reset_questionnaire,
            use_container_width=True,
            help="Mengembalikan 32 jawaban ke nilai awal 3 dan menghapus hasil sebelumnya.",
        )


# ---------------------------------------------------------------------
# Prediksi
# ---------------------------------------------------------------------
if submitted:
    if len(answers) != 32:
        st.error("Jumlah jawaban tidak lengkap. Pastikan 32 pertanyaan tersedia.")
        st.stop()

    # Nama dan urutan fitur mengikuti persis metadata model saat training.
    input_df = pd.DataFrame([answers], columns=feature_columns)

    try:
        predicted_class = str(classifier.predict(input_df)[0])
        class_probabilities = classifier.predict_proba(input_df)[0]
        predicted_ipk = float(regressor.predict(input_df)[0])

        st.session_state["prediction_result"] = {
            "class": predicted_class,
            "probabilities": {
                str(label): float(probability)
                for label, probability in zip(
                    classifier.classes_, class_probabilities
                )
            },
            "ipk": predicted_ipk,
        }
    except Exception as exc:
        st.error(f"Prediksi gagal dijalankan: {exc}")
        st.stop()


# ---------------------------------------------------------------------
# Hasil prediksi
# ---------------------------------------------------------------------
st.divider()
st.subheader("Hasil Prediksi")

result = st.session_state.get("prediction_result")

tab_classification, tab_regression = st.tabs(
    ["Klasifikasi Gaya Belajar", "Prediksi IPK"]
)

with tab_classification:
    st.markdown("#### Hasil klasifikasi")
    if result is None:
        st.info(
            "Hasil belum tersedia. Isi kuesioner, lalu tekan "
            "**Proses kedua prediksi**."
        )
    else:
        metric_col, description_col = st.columns([1, 2])
        with metric_col:
            st.metric("Prediksi gaya belajar", result["class"])
        with description_col:
            st.write(CLASS_DESCRIPTIONS.get(
                result["class"],
                "Deskripsi kelas tidak tersedia."
            ))

        st.markdown("#### Distribusi probabilitas keluaran model")
        probability_df = pd.DataFrame(
            {
                "Gaya belajar": list(result["probabilities"].keys()),
                "Probabilitas": list(result["probabilities"].values()),
            }
        ).sort_values("Probabilitas", ascending=False)

        st.bar_chart(
            probability_df.set_index("Gaya belajar"),
            y="Probabilitas",
        )

        st.caption(
            "Probabilitas merupakan keluaran estimasi Random Forest. "
            "Angka tersebut bukan ukuran kepastian psikologis dan tidak "
            "membuktikan validitas teori gaya belajar."
        )

with tab_regression:
    st.markdown("#### Hasil regresi")
    if result is None:
        st.info(
            "Hasil belum tersedia. Isi kuesioner, lalu tekan "
            "**Proses kedua prediksi**."
        )
    else:
        predicted_ipk = result["ipk"]
        st.metric("Estimasi IPK", f"{predicted_ipk:.3f}")

        if predicted_ipk < 0 or predicted_ipk > 4:
            st.warning(
                "Hasil prediksi berada di luar rentang IPK 0–4. "
                "Nilai ditampilkan apa adanya dan tidak dipotong (clipped)."
            )

        st.warning(
            "Prediksi ini merupakan estimasi berdasarkan pola pada data "
            "pelatihan, bukan nilai akademik resmi atau jaminan capaian IPK."
        )


# ---------------------------------------------------------------------
# Informasi model dan batasan
# ---------------------------------------------------------------------
with st.expander("Informasi model dan hasil evaluasi notebook"):
    st.markdown("**Framework:** Honey–Mumford")
    st.markdown("**Fitur:** 32 jawaban Likert (1–5)")
    st.markdown("**Model klasifikasi:** Random Forest Classifier Tuned")
    st.markdown("**Model regresi:** Random Forest Regressor Tuned")

    st.markdown("**Evaluasi klasifikasi pada test set:**")
    metric_cols = st.columns(2)
    metric_cols[0].metric("Accuracy", "0,5897")
    metric_cols[1].metric("Macro-F1", "0,6243")

    st.markdown("**Evaluasi regresi pada test set:**")
    metric_cols = st.columns(3)
    metric_cols[0].metric("MAE", "0,3432")
    metric_cols[1].metric("RMSE", "0,4326")
    metric_cols[2].metric("R²", "0,0401")

    st.caption(
        "Metrik tersebut berasal dari evaluasi test set pada notebook UAS, "
        "bukan hasil pengujian langsung terhadap input pengguna aplikasi."
    )

    st.markdown(
        """
        **Batasan interpretasi**

        - Label klasifikasi dibentuk dari aturan skoring jawaban kuesioner.
          Model mempelajari pemetaan jawaban ke label operasional tersebut,
          bukan memvalidasi gaya belajar sebagai diagnosis atau karakter
          psikologis yang tetap.
        - Hasil regresi memiliki kemampuan prediksi terbatas. Nilai R² test
          yang rendah menunjukkan bahwa model hanya menjelaskan sebagian
          kecil variasi IPK pada data pengujian.
        - Prediksi IPK bukan nilai resmi dan tidak boleh digunakan sebagai
          dasar tunggal untuk keputusan akademik.
        """
    )

st.divider()
st.caption(
    "Aplikasi UAS Pembelajaran Mesin · Model Honey–Mumford · "
    "Hasil prediksi memiliki keterbatasan sesuai ukuran dan karakteristik dataset."
)
