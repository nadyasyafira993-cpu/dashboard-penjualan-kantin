import streamlit as st
import pandas as pd

st.title("Dashboard Penjualan Kantin Per Hari")
file = st.sidebar.file_uploader(
    "Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)
    kategori = st.sidebar.selectbox(
        "Kategori", df["kategori"].unique())
    data = df[df["kategori"] == kategori].copy()

    # NGEBENERIN INDEX BIAR MULAI DARI 1
    data = data.reset_index(drop=True)
    data.index = data.index + 1

    kol1, kol2 = st.columns(2)
    kol1.metric("Jumlah jajanan", len(data))
    rata = round(data["jumlah laku"].mean(), 1)
    kol2.metric("Rata-rata laku", rata)

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])
    tab1.dataframe(data, use_container_width=True)
    tab2.bar_chart(data, x="nama jajanan", y="jumlah laku")
else:
    st.info("Unggah CSV: nama jajanan, kategori, jumlah laku")