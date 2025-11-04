# app.py
import streamlit as st
from inference_derma import predict_image

st.set_page_config(page_title="DERMA-AI", page_icon="🩺")

st.title("DERMA-AI 🩺")
st.write("Upload foto kulitmu, sistem akan membantu mengklasifikasikan jenis lesi. Ini bukan pengganti diagnosis dokter ya ✨")

uploaded = st.file_uploader("Pilih gambar kulit (JPG/PNG)", type=["jpg","jpeg","png"])

if uploaded is not None:
    # tampilkan gambar
    st.image(uploaded, caption="Gambar yang kamu upload", width="stretch")
    
    with st.spinner("Sedang menganalisis gambar..."):
        result = predict_image(uploaded)

    st.subheader("Hasil Deteksi")
    st.write(f"**Lesi terdeteksi:** {result['class_name']}")
    st.write(f"**Confidence:** {result['confidence']*100:.2f}%")

    # aturan threshold
    THRESHOLD = 0.80
    if result["confidence"] >= THRESHOLD:
        st.warning("Confidence tinggi. Disarankan konsultasi ke dokter kulit / tenaga medis.")
    else:
        st.info("Confidence masih rendah. Coba foto ulang dengan pencahayaan lebih bagus atau konsultasi jika ada keluhan.")

    # edukasi singkat (bisa kamu tarik ke file terpisah)
    EDU = {
        "Melanoma": "Melanoma adalah kanker kulit yang agresif. Deteksi dini penting banget.",
        "Basal cell carcinoma": "Biasanya tumbuh pelan, tapi tetap perlu dicek.",
        "Benign keratosis": "Cenderung jinak.",
    }
    st.markdown("### Info Lesi")
    st.write(EDU.get(result["class_name"], "Belum ada info detail untuk jenis ini."))
else:
    st.info("Silakan upload gambar dulu.")