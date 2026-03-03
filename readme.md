# 💊 MedDeal - Medicine Price & Availability Tracker

A Python REST API capstone project that helps users find medicine prices,
generic alternatives, and nearby pharmacies.

---

## 📁 Project Structure
```
MedDeal/
├── app.py                  # Streamlit frontend
├── main.py                 # Terminal version
├── medicine_search.py      # OpenFDA API - search medicine
├── alternatives.py         # RxNorm API - generic alternatives
├── pharmacy_finder.py      # Overpass API - nearby pharmacies
├── alert_manager.py        # Save & check price alerts
├── notification_manager.py # Email notifications
├── price_database.py       # Local medicine price data
├── alerts.json             # Saved user alerts
└── .env                    # API credentials
```

---

## ⚙️ Setup

### 1. Install dependencies
```bash
pip install requests streamlit python-dotenv
```

### 2. Create `.env` file
```
MEDICINE_SEARCH_ENDPOINT=https://api.fda.gov/drug/label.json?search=openfda.brand_name:
EMAIL=yourgmail@gmail.com
EMAIL_PASSWORD=your_app_password
```

### 3. Gmail App Password
- Go to myaccount.google.com
- Search "App Passwords"
- Generate and paste into `.env`

---

## ▶️ Run

### Terminal version
```bash
python main.py
```

### Web UI (Streamlit)
```bash
streamlit run app.py
```

---

## 🔗 APIs Used

| Feature | API | Key Required |
|---|---|---|
| Medicine Search | OpenFDA | ❌ No |
| Generic Alternatives | RxNorm | ❌ No |
| Nearby Pharmacies | Overpass (OpenStreetMap) | ❌ No |
| Auto Location | ipinfo.io | ❌ No |
| Email Alerts | Gmail SMTP | ✅ App Password |

---

## ✨ Features

- 🔍 Search any medicine by name
- 💰 View price in INR from local database
- 💊 Find generic alternatives via RxNorm
- 🏪 Locate nearby pharmacies within 5km
- 🔔 Set price alerts and get email notifications

---

## 👨‍💻 Built With

- Python 3.13
- Streamlit
- requests
- OpenFDA API
- RxNorm API