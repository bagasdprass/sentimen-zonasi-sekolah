from pathlib import Path
import joblib
import pandas as pd
import streamlit as st
from praproses import bersih

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Sentimen Sistem Zonasi Sekolah", page_icon="📚")
st.title("Bagaimana komentar ini menilai Sistem Zonasi Sekolah?")
st.caption("Prediksi sikap terhadap Sistem Zonasi Sekolah dari teks komentar YouTube.")
hasil = ROOT / "hasil.csv"
if not hasil.exists():
    st.info("Jalankan notebook pelatihan dan gunakan isi aplikasi_terlatih.zip untuk mengaktifkan prediksi.")
    st.stop()

@st.cache_resource
def muat(nama):
    return joblib.load(ROOT / (nama + ".joblib"))

nama = st.selectbox("Model prediksi", ["Naive Bayes", "Logistic Regression"])
teks = st.text_area("Komentar berbahasa Indonesia", max_chars=5000)
if st.button("Prediksi sentimen"):
    if bersih(teks):
        st.write("Hasil prediksi", muat(nama).predict([bersih(teks)])[0])
    else:
        st.warning("Masukkan komentar yang mengandung kata.")
st.subheader("Perbandingan tiga model pada data uji")
st.dataframe(pd.read_csv(hasil), hide_index=True)
st.caption("Precision, recall, dan F1 menggunakan rata-rata makro. Prediksi interaktif memakai dua model klasik. Evaluasi juga mencakup IndoBERT.")
