import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#buat judul dashboard
st.title("Dashboard Pengguna Sepeda Harian 🚲📊" )
st.write("Menampilkan tren pengguna sepeda harian berdasarkan data Bike Sharing.")
 

#memuat data hour.csv
@st.cache_data #supaya data tidak dimuat ulang setiap interaksi
def load_data():
    df = pd.read_csv("all_data_bike.csv")
    return df
df = load_data()

#menampilkan data
st.subheader("Data Pengguna Sepeda")
st.dataframe(df.head(10))

#mebuat komponen filter tanggal sidebar
st.sidebar.subheader("Filter Data")
min_date = pd.to_datetime(df['dteday']).min()
max_date = pd.to_datetime(df['dteday']).max()
start_date, end_date = st.sidebar.date_input(
    "Pilih rentang tanggal:",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date
)
#memfilter data berdasarkan tanggal
filtered_data = df[(pd.to_datetime(df['dteday']) >= pd.to_datetime(start_date)) & 
                   (pd.to_datetime(df['dteday']) <= pd.to_datetime(end_date))]

#visualisasi tren pengguna sepeda harian
st.subheader("Tren Pengguna Sepeda Harian📈🚲")
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=filtered_data, x='dteday', y='cnt', ax=ax)
ax.set_title("Tren Pengguna Sepeda Harian")
ax.set_xlabel("Tanggal")
ax.set_ylabel("Jumlah Pengguna Sepeda")
st.pyplot(fig)

#menampilkan statistik ringkas
st.subheader("Statistik Ringkas 📊")
st.metric("Rata-rata Pengguna Harian", f"{filtered_data['cnt'].mean():.2f}")
st.metric("Pengguna Tertinggi", f"{filtered_data['cnt'].max():,.2f}")
st.metric("Pengguna Terendah", f"{filtered_data['cnt'].min():,.2f}")
