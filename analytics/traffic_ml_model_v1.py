import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

os.makedirs('models', exist_ok=True)

df = pd.read_csv('data/clean/traffic_smartcity_clean_v1.csv')

df['datetime'] = pd.to_datetime(df['datetime'])
df['hour'] = df['datetime'].dt.hour
df['day'] = df['datetime'].dt.dayofweek
df['lag1'] = df['traffic'].shift(1) 

df = df.dropna()

X = df[['hour', 'day', 'lag1']]
y = df['traffic']

print("🧠 Sedang melatih model AI... (Tunggu sebentar)")
model = RandomForestRegressor(random_state=42)
model.fit(X, y)

joblib.dump(model, 'models/traffic_model_v1.pkl')
print("✅ Model Machine Learning berhasil dilatih dan disimpan!")