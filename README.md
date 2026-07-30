# 💊 MediFinder - Cloud-Based Medicine Finder

## 📌 Project Overview

MediFinder is a cloud-based web application that helps users quickly locate medicines available at nearby pharmacies. Instead of visiting multiple medical stores, users can search for a medicine online and instantly view its availability, pharmacy details, stock quantity, and price.

The system is built using Flask and Firebase Firestore, providing a fast, secure, and scalable solution for medicine inventory management.

---

## ✨ Features

- 🔍 Search medicines by name
- 🏥 View pharmacy details
- 📦 Check medicine stock availability
- 💰 View medicine prices
- 📋 Manage medicine inventory
- 📦 Create and manage orders
- 🚚 Supplier management
- 📊 Dashboard with pharmacy statistics
- 📄 Generate reports
- 🌍 English and Arabic language support
- 🔐 Firebase Authentication
- ☁️ Cloud-based Firestore database

---

## 🛠️ Technology Stack

### Frontend
- HTML5
- CSS3
- JavaScript
- Jinja2 Templates

### Backend
- Python
- Flask

### Database
- Firebase Firestore

### Authentication
- Firebase Authentication

### Cloud Platform
- Google Firebase

---

## 📂 Project Structure

```
MediFinder/
│
├── app.py
├── firebase_config.py
├── firebase_client.py
├── translations.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── medicines.html
│   ├── inventory.html
│   ├── orders.html
│   ├── suppliers.html
│   ├── reports.html
│   └── ...
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── credentials/
```

---

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/medifinder.git

cd medifinder
```

---

### 2. Create Virtual Environment

#### Windows

```powershell
python -m venv .venv

.\.venv\Scripts\activate
```

#### Linux/macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Firebase

1. Create a Firebase Project.
2. Enable Firestore Database.
3. Generate a Firebase Service Account Key.
4. Download the JSON key.
5. Place the JSON file inside the `credentials` folder.
6. Rename it to:

```
serviceAccountKey.json
```

or set the environment variable:

#### Windows

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\serviceAccountKey.json"
```

#### Linux/macOS

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/serviceAccountKey.json"
```

---

### 5. Run the Project

```bash
python app.py
```

---

### 6. Open in Browser

```
http://127.0.0.1:5000
```

---

## 📋 Modules

### Dashboard

- Medicine statistics
- Inventory summary
- Order overview
- Reports

### Medicine Finder

- Search medicine
- View availability
- Pharmacy information
- Price details

### Inventory

- Add medicines
- Update stock
- Low stock monitoring

### Orders

- Create orders
- Update order status
- Track purchases

### Suppliers

- Add suppliers
- Edit supplier information
- View supplier details

### Reports

- Generate pharmacy reports
- Medicine reports
- Inventory reports

---

## ☁️ Cloud Features

- Firebase Firestore Database
- Cloud Authentication
- Secure Data Storage
- Real-time Data Access
- Scalable Architecture

---

## 🔒 Security

- Firebase Authentication
- Secure Sessions
- Environment Variables
- Service Account Protection
- Firestore Security Rules

---

## 🎯 Future Enhancements

- AI Medicine Recommendation
- Nearby Pharmacy Location using Maps
- Medicine Reservation
- Online Medicine Ordering
- Email Notifications
- QR Code Support
- Mobile Application
- AI Chatbot Assistance

---

## 📚 Requirements

- Python 3.9+
- Flask
- Firebase Admin SDK
- Google Cloud Firestore
- HTML
- CSS
- JavaScript

---

## 👨‍💻 Developed By

**Nikita Balwani
    &
 Humera Khilji**

BCA (Hons) – Artificial Intelligence & Machine Learning

Faculty of Technology & Computer Science

Parul University

---

## 📄 License

This project is developed for educational purposes as a Cloud Computing Tiny Project.
