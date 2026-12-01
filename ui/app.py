
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==============================
# KONFIGURASI HALAMAN
# ==============================
st.set_page_config(
    page_title="Prediksi Churn Pelanggan",
    page_icon="📊",
    layout="wide"
)

# ==============================
# DESAIN TAMPILAN
# ==============================
st.markdown("""
<style>
.main {
    background-color: #f5f8fc;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.header-box {
    background: linear-gradient(120deg, #102b46, #176b87);
    padding: 30px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}
.header-box h1 {
    color: white;
    margin-bottom: 8px;
}
.header-box p {
    color: #dcecf5;
    font-size: 16px;
}
.section-title {
    color: #173b57;
    font-size: 21px;
    font-weight: 700;
    margin-top: 10px;
}
.result-box {
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    margin-top: 15px;
}
.result-yes {
    background-color: #fff3e8;
    border: 1px solid #f4c38d;
}
.result-no {
    background-color: #eaf8f0;
    border: 1px solid #9bd5b1;
}
.result-box h2 {
    margin-bottom: 8px;
}
.small-note {
    color: #64748b;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# ==============================
# MEMUAT MODEL
# ==============================
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "api" / "model.joblib"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except Exception as e:
    st.error(f"Gagal memuat model: {e}")
    st.stop()

# ==============================
# HEADER
# ==============================
st.markdown("""
<div class="header-box">
    <h1>📊 Prediksi Churn Pelanggan</h1>
    <p>
        Sistem prediksi untuk mengetahui kemungkinan pelanggan
        berhenti menggunakan layanan berdasarkan karakteristik
        dan riwayat berlangganan.
    </p>
</div>
""", unsafe_allow_html=True)

# ==============================
# INFORMASI APLIKASI
# ==============================
col1, col2, col3 = st.columns(3)

with col1:
    st.info("🤖 **Algoritma**\n\nRandom Forest")

with col2:
    st.info("🎯 **Jenis Model**\n\nKlasifikasi")

with col3:
    st.info("📁 **Dataset**\n\nData Pelanggan Telco")

st.divider()

# ==============================
# FORMULIR INPUT
# ==============================
st.markdown(
    '<p class="section-title">📝 Data Pelanggan</p>',
    unsafe_allow_html=True
)

st.write(
    "Lengkapi informasi berikut untuk mendapatkan hasil prediksi."
)

with st.form("form_prediksi"):

    st.markdown("#### 👤 Informasi Pribadi")

    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox(
            "Jenis Kelamin",
            ["Female", "Male"],
            format_func=lambda x: "Perempuan" if x == "Female" else "Laki-laki"
        )

    with col2:
        senior = st.selectbox(
            "Pelanggan Lansia",
            [0, 1],
            format_func=lambda x: "Tidak" if x == 0 else "Ya"
        )

    with col3:
        partner = st.selectbox(
            "Memiliki Pasangan",
            ["Yes", "No"],
            format_func=lambda x: "Ya" if x == "Yes" else "Tidak"
        )

    dependents = st.selectbox(
        "Memiliki Tanggungan",
        ["Yes", "No"],
        format_func=lambda x: "Ya" if x == "Yes" else "Tidak"
    )

    st.divider()
    st.markdown("#### 📱 Informasi Layanan")

    col1, col2 = st.columns(2)

    with col1:
        tenure = st.number_input(
            "Lama Berlangganan (bulan)",
            min_value=0,
            max_value=100,
            value=12
        )

        phone = st.selectbox(
            "Layanan Telepon",
            ["Yes", "No"],
            format_func=lambda x: "Ya" if x == "Yes" else "Tidak"
        )

        multiple = st.selectbox(
            "Beberapa Saluran Telepon",
            ["Yes", "No", "No phone service"],
            format_func=lambda x: {
                "Yes": "Ya",
                "No": "Tidak",
                "No phone service": "Tidak memiliki layanan telepon"
            }[x]
        )

        internet = st.selectbox(
            "Jenis Layanan Internet",
            ["DSL", "Fiber optic", "No"],
            format_func=lambda x: {
                "DSL": "DSL",
                "Fiber optic": "Fiber Optik",
                "No": "Tidak ada"
            }[x]
        )

        security = st.selectbox(
            "Keamanan Online",
            ["Yes", "No", "No internet service"],
            format_func=lambda x: {
                "Yes": "Ya",
                "No": "Tidak",
                "No internet service": "Tidak ada layanan internet"
            }[x]
        )

        backup = st.selectbox(
            "Cadangan Online",
            ["Yes", "No", "No internet service"],
            format_func=lambda x: {
                "Yes": "Ya",
                "No": "Tidak",
                "No internet service": "Tidak ada layanan internet"
            }[x]
        )

        device = st.selectbox(
            "Perlindungan Perangkat",
            ["Yes", "No", "No internet service"],
            format_func=lambda x: {
                "Yes": "Ya",
                "No": "Tidak",
                "No internet service": "Tidak ada layanan internet"
            }[x]
        )

    with col2:
        tech = st.selectbox(
            "Dukungan Teknis",
            ["Yes", "No", "No internet service"],
            format_func=lambda x: {
                "Yes": "Ya",
                "No": "Tidak",
                "No internet service": "Tidak ada layanan internet"
            }[x]
        )

        tv = st.selectbox(
            "Layanan Streaming TV",
            ["Yes", "No", "No internet service"],
            format_func=lambda x: {
                "Yes": "Ya",
                "No": "Tidak",
                "No internet service": "Tidak ada layanan internet"
            }[x]
        )

        movies = st.selectbox(
            "Layanan Streaming Film",
            ["Yes", "No", "No internet service"],
            format_func=lambda x: {
                "Yes": "Ya",
                "No": "Tidak",
                "No internet service": "Tidak ada layanan internet"
            }[x]
        )

        contract = st.selectbox(
            "Jenis Kontrak",
            ["Month-to-month", "One year", "Two year"],
            format_func=lambda x: {
                "Month-to-month": "Bulanan",
                "One year": "Satu Tahun",
                "Two year": "Dua Tahun"
            }[x]
        )

        paperless = st.selectbox(
            "Tagihan Tanpa Kertas",
            ["Yes", "No"],
            format_func=lambda x: "Ya" if x == "Yes" else "Tidak"
        )

        payment = st.selectbox(
            "Metode Pembayaran",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ],
            format_func=lambda x: {
                "Electronic check": "Cek Elektronik",
                "Mailed check": "Cek Melalui Pos",
                "Bank transfer (automatic)": "Transfer Bank Otomatis",
                "Credit card (automatic)": "Kartu Kredit Otomatis"
            }[x]
        )

    st.divider()
    st.markdown("#### 💰 Informasi Keuangan")

    col1, col2 = st.columns(2)

    with col1:
        monthly = st.number_input(
            "Biaya Bulanan ($)",
            min_value=0.0,
            value=70.0,
            step=1.0
        )

    with col2:
        total = st.number_input(
            "Total Biaya Berlangganan ($)",
            min_value=0.0,
            value=840.0,
            step=1.0
        )

    submitted = st.form_submit_button(
        "🔍 Prediksi Sekarang",
        type="primary",
        use_container_width=True
    )

# ==============================
# PROSES PREDIKSI
# ==============================
if submitted:

    data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": device,
        "TechSupport": tech,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    try:
        prediction = model.predict(data)[0]

        classes = list(model.classes_)
        yes_index = classes.index("Yes")
        probability = model.predict_proba(data)[0][yes_index]

        st.divider()
        st.markdown(
            '<p class="section-title">📈 Hasil Prediksi Pelanggan</p>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:
            if prediction == "Yes":
                st.markdown("""
                <div class="result-box result-yes">
                    <h2>⚠️ Berpotensi Churn</h2>
                    <p>Pelanggan diprediksi berpotensi berhenti berlangganan.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="result-box result-no">
                    <h2>✅ Tidak Berpotensi Churn</h2>
                    <p>Pelanggan diprediksi tidak berhenti berlangganan.</p>
                </div>
                """, unsafe_allow_html=True)

        with col2:
            st.metric(
                "Probabilitas Churn",
                f"{probability * 100:.2f}%"
            )

            st.progress(float(probability))

            st.caption(
                "Persentase probabilitas prediksi pelanggan churn."
            )

        if prediction == "Yes":
            st.warning(
                "Rekomendasi: Perusahaan dapat mempertimbangkan "
                "pendekatan retensi, seperti evaluasi layanan dan "
                "penawaran yang sesuai dengan kebutuhan pelanggan."
            )
        else:
            st.success(
                "Rekomendasi: Pertahankan kualitas layanan dan "
                "hubungan baik dengan pelanggan."
            )

    except Exception as e:
        st.error(f"Terjadi kesalahan saat melakukan prediksi: {e}")

# ==============================
# FOOTER
# ==============================
st.divider()

st.markdown("""
<div style="text-align:center; color:#64748b; padding:10px;">
    <b>Customer Churn Prediction</b><br>
    Implementasi Machine Learning dengan Algoritma Random Forest
    <br><small>Prediksi merupakan estimasi model, bukan kepastian pelanggan akan berhenti.</small>
</div>
""", unsafe_allow_html=True)
