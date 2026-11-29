
import streamlit as st
import random

# Konfigurasi halaman
st.set_page_config(
    page_title="Web Saya Orang Baik",
    page_icon="😎",
    layout="centered"
)

# CSS tampilan
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #141e30, #243b55);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton > button {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #ff512f;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Judul
st.title("😎 WEB SAYA ORANG BAIK")
st.subheader("Apakah Saya Ganteng?")

st.write("Selamat datang di aplikasi pengecekan kegantengan!")
st.write("Isi nama kamu dan buktikan sendiri.")

# Input nama
nama = st.text_input("Masukkan nama kamu:", placeholder="Contoh: Yudha")

# Tombol cek
if st.button("🔍 CEK SAYA SEKARANG"):

    if nama.strip() == "":
        st.warning("Silakan masukkan nama terlebih dahulu!")

    else:
        st.balloons()

        st.success(f"Halo, {nama}! 👋")

        st.markdown("### ❤️ Apakah Kamu Orang Baik?")
        st.success("100% ORANG BAIK! Jangan lupa berbuat baik.")

        st.markdown("### 😎 Apakah Kamu Ganteng?")

        nilai = random.randint(85, 100)

        st.metric(
            label="Skor kegantengan versi aplikasi",
            value=f"{nilai}%"
        )

        if nilai >= 95:
            st.write("🔥 WADUH! GANTENGNYA KETERLALUAN!")
        elif nilai >= 90:
            st.write("😍 GANTENG BANGET! BIKIN SALTING!")
        else:
            st.write("😎 GANTENG DAN PENUH KARISMA!")

        st.markdown("---")
        st.info("Ingat! Kebaikan hati jauh lebih penting daripada penampilan.")

# Footer
st.markdown("---")
st.caption("© 2026 | Dibuat dengan Python & Streamlit ❤️")
