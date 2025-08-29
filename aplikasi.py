import streamlit as st

# Judul Aplikasi
st.set_page_config(page_title="Aplikasi Multifungsi", page_icon="🧮", layout="centered")
st.title("Aplikasi Multifungsi dengan Streamlit")

# Sidebar untuk memilih fitur
menu = st.sidebar.radio(
    "Pilih Fitur",
    ("Kalkulator Sederhana", "Konversi Suhu", "Deret Fibonacci")
)

# ------------------------------------------------------
# 1. Fitur Kalkulator Sederhana
# ------------------------------------------------------
if menu == "Kalkulator Sederhana":
    st.header("🧮 Kalkulator Sederhana")

    # Input angka
    angka1 = st.number_input("Masukkan Angka Pertama:", value=0.0)
    angka2 = st.number_input("Masukkan Angka Kedua:", value=0.0)

    # Pilihan operator
    operator = st.selectbox("Pilih Operator:", ["+", "-", "×", "÷"])

    # Tombol hitung
    if st.button("Hitung"):
        if operator == "+":
            hasil = angka1 + angka2
        elif operator == "-":
            hasil = angka1 - angka2
        elif operator == "×":
            hasil = angka1 * angka2
        elif operator == "÷":
            if angka2 != 0:
                hasil = angka1 / angka2
            else:
                hasil = "Tidak bisa dibagi nol"
        st.success(f"Hasil: {hasil}")

# ------------------------------------------------------
# 2. Fitur Konversi Suhu
# ------------------------------------------------------
elif menu == "Konversi Suhu":
    st.header("🌡️ Konversi Suhu")

    # Pilihan satuan asal dan target
    satuan_asal = st.selectbox("Pilih Satuan Asal:", ["Celcius", "Reamur", "Fahrenheit"])
    satuan_tujuan = st.selectbox("Pilih Satuan Tujuan:", ["Celcius", "Reamur", "Fahrenheit"])
    nilai = st.number_input(f"Masukkan Suhu dalam {satuan_asal}:", value=0.0)

    # Fungsi konversi suhu
    def konversi_suhu(nilai, asal, tujuan):
        # Ubah ke Celcius dulu
        if asal == "Celcius":
            c = nilai
        elif asal == "Reamur":
            c = nilai * 5/4
        elif asal == "Fahrenheit":
            c = (nilai - 32) * 5/9
        # Konversi ke satuan tujuan
        if tujuan == "Celcius":
            return c
        elif tujuan == "Reamur":
            return c * 4/5
        elif tujuan == "Fahrenheit":
            return c * 9/5 + 32

    # Tombol konversi
    if st.button("Konversi"):
        hasil = konversi_suhu(nilai, satuan_asal, satuan_tujuan)
        st.success(f"Hasil: {hasil:.2f} {satuan_tujuan}")

# ------------------------------------------------------
# 3. Fitur Deret Fibonacci
# ------------------------------------------------------
elif menu == "Deret Fibonacci":
    st.header("🔢 Deret Fibonacci")

    n = st.number_input("Masukkan jumlah bilangan Fibonacci:", min_value=1, value=5)

    def fibonacci(n):
        hasil = [0, 1]
        for i in range(2, n):
            hasil.append(hasil[i-1] + hasil[i-2])
        return hasil[:n]

    if st.button("Generate"):
        deret = fibonacci(n)
        st.success(f"Deret Fibonacci ({n} bilangan):")
        st.write(deret)
