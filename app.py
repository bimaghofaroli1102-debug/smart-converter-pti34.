
import streamlit as st

st.set_page_config(
    page_title="Smart Converter",
    page_icon="🔄",
    layout="centered"
)

UNITS = {
    "Panjang": {
        "Kilometer (km)": 1000,
        "Meter (m)": 1,
        "Centimeter (cm)": 0.01,
        "Milimeter (mm)": 0.001,
        "Inci (inch)": 0.0254,
        "Kaki (ft)": 0.3048,
        "Yard (yd)": 0.9144,
        "Mil (mile)": 1609.344
    },
    "Berat": {
        "Ton": 1000,
        "Kilogram (kg)": 1,
        "Gram (g)": 0.001,
        "Miligram (mg)": 0.000001,
        "Pon (lb)": 0.45359237,
        "Ons (oz)": 0.028349523125
    },
    "Waktu": {
        "Hari": 86400,
        "Jam": 3600,
        "Menit": 60,
        "Detik": 1,
        "Milidetik (ms)": 0.001,
        "Minggu": 604800
    }
}

st.title("🔄 SMART CONVERTER")
st.subheader("Aplikasi Konversi Satuan")

st.write(
    "Aplikasi untuk mengubah satuan "
    "panjang, berat, dan waktu dengan mudah."
)

kategori = st.selectbox(
    "Pilih kategori:",
    list(UNITS.keys())
)

satuan = list(UNITS[kategori].keys())

col1, col2 = st.columns(2)

with col1:
    dari = st.selectbox("Dari satuan:", satuan)

with col2:
    ke = st.selectbox(
        "Ke satuan:",
        satuan,
        index=1 if len(satuan) > 1 else 0
    )

nilai = st.number_input(
    "Masukkan nilai:",
    min_value=0.0,
    value=1.0,
    step=1.0
)

if st.button("🔄 KONVERSI SEKARANG",
             use_container_width=True):

    hasil_dasar = nilai * UNITS[kategori][dari]
    hasil = hasil_dasar / UNITS[kategori][ke]

    st.success("Konversi berhasil!")

    st.metric(
        label="Hasil Konversi",
        value=f"{hasil:,.10g}"
    )

    st.write(
        f"{nilai:g} {dari} = {hasil:,.10g} {ke}"
    )

st.divider()

st.subheader("📚 Contoh Konversi")

st.write("1 Kilometer = 1.000 Meter")
st.write("1 Kilogram = 1.000 Gram")
st.write("1 Jam = 3.600 Detik")

st.divider()

st.subheader("Tentang Aplikasi")

st.write(
    "Smart Converter merupakan aplikasi "
    "konversi satuan panjang, berat, dan waktu "
    "yang dibuat menggunakan bahasa Python "
    "dan framework Streamlit."
)

st.caption("Tugas PTI 12 - Nomor Urut 34")
