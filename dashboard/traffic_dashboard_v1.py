import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Smart Traffic AI", layout="wide")
st.title("🚦 Smart City Traffic Dashboard (AI Powered)")

try:
    df = pd.read_csv('data/clean/traffic_smartcity_clean_v1.csv')
    model = joblib.load('models/traffic_model_v1.pkl')
except Exception as e:
    st.error("⚠️ Oops! Data atau Model belum ada. Pastikan kamu sudah menjalankan script cleaning dan ML ya!")
    st.stop()

df['datetime'] = pd.to_datetime(df['datetime'])
df['hour'] = df['datetime'].dt.hour
df['day'] = df['datetime'].dt.dayofweek
df['lag1'] = df['traffic'].shift(1)
df = df.dropna()

col1, col2 = st.columns(2)
col1.metric("🚗 Avg Traffic", int(df['traffic'].mean()))
col2.metric("🔥 Max Traffic", int(df['traffic'].max()))
st.divider()

st.subheader("📈 Traffic Trend (Data Historis)")
fig, ax = plt.subplots(figsize=(10, 3))

ax.plot(df['datetime'].tail(100), df['traffic'].tail(100).values, color='teal', marker='o', markersize=4)
ax.set_ylabel("Jumlah Kendaraan")
plt.xticks(rotation=45)
st.pyplot(fig)
st.divider()

st.subheader("🤖 Prediksi Traffic Berbasis AI")
st.write("Masukkan parameter waktu di bawah ini, dan AI akan menebak tingkat kemacetan!")

col3, col4, col5 = st.columns(3)
with col3:
    hour = st.slider("Pilih Jam (00:00 - 23:00)", 0, 23, 17)
with col4:
    day = st.slider("Pilih Hari (0=Senin, 6=Minggu)", 0, 6, 2)
with col5:
    lag1 = st.number_input("Input Traffic Sebelumnya", 50, 300, 120)

if st.button("🔮 Prediksi Sekarang"):
    
    pred = model.predict([[hour, day, lag1]])
    predikisi_angka = int(pred[0])
    
    
    if predikisi_angka > 200:
        st.error(f"🚨 Hasil Prediksi: {predikisi_angka} kendaraan (MACET PARAH!)")
    elif predikisi_angka > 100:
        st.warning(f"⚠️ Hasil Prediksi: {predikisi_angka} kendaraan (Ramai Lancar)")
    else:
        st.success(f"✅ Hasil Prediksi: {predikisi_angka} kendaraan (Lancar)")