
import streamlit as st
import pandas as pd

# Pengaturan halaman
st.set_page_config(
    page_title="Perpustakaan",
    layout="wide"
)

# Judul dashboard
st.title("📚 Dashboard Perpustakaan")
st.write("Informasi Peminjaman Buku Perpustakaan")

# Membaca data CSV
df = pd.read_csv("Data_Perpustakaan.csv")

# Mengubah kolom tanggal
df["Tanggal"] = pd.to_datetime(df["Tanggal"])

# Sidebar
st.sidebar.header("Filter Data")

kategori = st.sidebar.multiselect(
    "Pilih Kategori Buku",
    df["Kategori"].unique(),
    default=df["Kategori"].unique()
)

judul = st.sidebar.multiselect(
    "Pilih Judul Buku",
    df["Judul_Buku"].unique(),
    default=df["Judul_Buku"].unique()
)

# Filter data
data_filter = df[
    (df["Kategori"].isin(kategori)) &
    (df["Judul_Buku"].isin(judul))
]

# Menghitung metric
total_buku = data_filter["Jumlah"].sum()

total_peminjam = data_filter["Peminjam"].nunique()

# Menampilkan metric
kolom1, kolom2 = st.columns(2)

with kolom1:
    st.metric(
        "Total Buku Dipinjam",
        f"{total_buku} Buku"
    )

with kolom2:
    st.metric(
        "Jumlah Peminjam",
        f"{total_peminjam} Orang"
    )

# Grafik peminjaman
st.subheader("Grafik Peminjaman Buku Per Hari")

grafik = data_filter.groupby("Tanggal")["Jumlah"].sum()

st.bar_chart(grafik)

# Tabel data
st.subheader("Data Peminjaman Buku")

st.dataframe(
    data_filter,
    use_container_width=True
)
