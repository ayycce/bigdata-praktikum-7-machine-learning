# 🤖 Praktikum 7: Machine Learning untuk Prediksi Traffic
> Smart City AI - Adaptive Traffic Control System

---

## 📌 Gambaran Proyek
Repositori ini berisi implementasi **Praktikum 7** untuk mata kuliah **Big Data Technology**. Proyek ini mendemonstrasikan penggunaan **Machine Learning** untuk melakukan prediksi volume *traffic* (lalu lintas) dalam konteks **Smart City** 

Sistem ini mensimulasikan bagaimana data historis dapat diproses menjadi model kecerdasan buatan untuk mendukung *Adaptive Traffic Control System* dan *Smart Routing* secara *real-time*

---

## 🛠️ Technology Stack
- ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) **Python 3.10+** (Data Processing & Machine Learning)
- ![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=flat&logo=scikit-learn&logoColor=white) **Scikit-Learn** (Random Forest Regressor untuk Prediksi)
- ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) **Pandas** (Feature Engineering & Time-Series Data Cleaning)
- ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) **Streamlit** (Modern UI Interactive Dashboard)

---

## 📁 Struktur Direktori

```text
bigdata-project-1/
├── analytics/             
│   └── traffic_ml_model_v1.py     # Script pelatihan model ML
├── dashboard/             
│   └── traffic_dashboard_v1.py    # UI Dashboard prediksi
├── data/
│   ├── clean/                     # Data yang sudah diproses (CSV)
│   └── raw/                       # Data mentah awal (CSV)
├── models/                        
│   └── traffic_model_v1.pkl       # Otak AI yang sudah dilatih (Joblib)
├── scripts/               
│   └── traffic_data_cleaning_v1.py # Script pembersihan data
├── .gitignore             
└── README.md
```

---

## ⚙️ Cara Menjalankan (How to Run)

Jalankan 3 komponen ini secara berurutan di terminal yang telah mengaktifkan Virtual Environment:

### 1️⃣ Data Cleaning
Ketik di Terminal 1:

```bash
python scripts/traffic_data_cleaning_v1.py
```

---

### 2️⃣ Melatih Model ML
Ketik di Terminal 2:
```bash
python analytics/traffic_ml_model_v1.py
```

---

### 3️⃣ Menjalankan Dashboard
Ketik di Terminal 3:

```bash
streamlit run dashboard/traffic_dashboard_v1.py
```


---

## 🎯 Insigh
- Machine Learning sangat powerful untuk memprediksi traffic perkotaan .
- Feature sederhana dari ekstraksi waktu (jam dan hari) sudah cukup kuat untuk memberikan akurasi yang baik pada model Supervised Learning.
- Pipeline data yang baik adalah kunci keberhasilan implementasi AI dalam skala Big Data.

---


## 👨‍💻 Author
Aisyahhhh :D
Dibuat untuk memenuhi tugas praktikum mata kuliah Big Data.

---

## ⭐ Catatan
