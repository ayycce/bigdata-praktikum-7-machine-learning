import pandas as pd
import os

os.makedirs('data/clean', exist_ok=True)

# Membaca data mentah
df = pd.read_csv('data/raw/traffic_smartcity_v1.csv')

# Mengubah kolom datetime menjadi format waktu pandas
df['datetime'] = pd.to_datetime(df['datetime'])

# Mengurutkan data berdasarkan waktu
df = df.sort_values('datetime')

# Menghapus data yang kosong (Missing Values)
df = df.dropna()

# Menyimpan data yang sudah bersih ke folder clean
df.to_csv('data/clean/traffic_smartcity_clean_v1.csv', index=False)
print("✅ Data cleaning selesai dan berhasil disimpan!")