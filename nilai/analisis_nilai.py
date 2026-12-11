
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Konfigurasi halaman
st.set_page_config(
    page_title="Analisis Nilai Mahasiswa",
    page_icon="🎓",
    layout="wide"
)

# Judul aplikasi
st.title("🎓 Dashboard Analisis Nilai Mahasiswa")
st.write("Aplikasi untuk menganalisis nilai UTS dan UAS mahasiswa.")

# Membaca data CSV
try:
    df = pd.read_csv("nilai.csv")

    # Menghitung nilai akhir
    df["nilai_akhir"] = (
        0.4 * df["nilai_uts"] +
        0.6 * df["nilai_uas"]
    )

    # Filter program studi
    st.sidebar.header("Filter Data")

    daftar_prodi = sorted(df["prodi"].unique())

    prodi_pilihan = st.sidebar.multiselect(
        "Pilih Program Studi",
        options=daftar_prodi,
        default=daftar_prodi
    )

    # Filter dataframe
    data = df[df["prodi"].isin(prodi_pilihan)]

    # KPI
    st.subheader("📊 Ringkasan Nilai")

    if not data.empty:

        rata_rata = data["nilai_akhir"].mean()
        nilai_tertinggi = data["nilai_akhir"].max()

        persentase_lulus = (
            (data["nilai_akhir"] >= 60).sum()
            / len(data)
        ) * 100

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Rata-rata Nilai",
            f"{rata_rata:.2f}"
        )

        col2.metric(
            "Nilai Tertinggi",
            f"{nilai_tertinggi:.2f}"
        )

        col3.metric(
            "Persentase Nilai ≥ 60",
            f"{persentase_lulus:.2f}%"
        )

        # Tabel data mahasiswa
        st.subheader("📋 Data Nilai Mahasiswa")

        st.dataframe(
            data,
            use_container_width=True
        )

        # Grafik batang rata-rata per prodi
        st.subheader("📈 Rata-rata Nilai per Program Studi")

        rata_prodi = (
            data.groupby("prodi")["nilai_akhir"]
            .mean()
        )

        fig1, ax1 = plt.subplots(figsize=(9, 5))

        rata_prodi.plot(
            kind="bar",
            color="skyblue",
            edgecolor="black",
            ax=ax1
        )

        ax1.set_xlabel("Program Studi")
        ax1.set_ylabel("Rata-rata Nilai")
        ax1.set_title("Rata-rata Nilai Akhir per Prodi")
        ax1.set_ylim(0, 100)

        plt.xticks(rotation=20)
        plt.tight_layout()

        st.pyplot(fig1)

        # Histogram nilai akhir
        st.subheader("📊 Histogram Distribusi Nilai Akhir")

        fig2, ax2 = plt.subplots(figsize=(9, 5))

        ax2.hist(
            data["nilai_akhir"],
            bins=10,
            color="orange",
            edgecolor="black"
        )

        ax2.set_xlabel("Nilai Akhir")
        ax2.set_ylabel("Jumlah Mahasiswa")
        ax2.set_title("Distribusi Nilai Akhir Mahasiswa")

        plt.tight_layout()

        st.pyplot(fig2)

    else:
        st.warning("Tidak ada data untuk program studi yang dipilih.")

except FileNotFoundError:
    st.error("File nilai.csv tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")
