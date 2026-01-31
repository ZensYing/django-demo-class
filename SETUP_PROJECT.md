# 📋 Citizen Feedback Monitor - Project Setup Guide

This guide will walk you through setting up the **Citizen Feedback Monitor** Django project from scratch.

---

## 📌 Prerequisites

Before you begin, make sure you have the following installed:

- **Python 3.9+** - [Download Python](https://www.python.org/downloads/)
- **PostgreSQL 14+** - [Download PostgreSQL](https://www.postgresql.org/download/)
- **Git** - [Download Git](https://git-scm.com/downloads)

---

## 🚀 Step 1: Clone the Project

```bash
# Clone the repository
git clone <repository-url>
cd feedback_monitor
```

---

## 🐍 Step 2: Set Up Python Virtual Environment

### On macOS/Linux:
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

### On Windows:
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

---

## 📦 Step 3: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

---

## 🗄️ Step 4: Set Up PostgreSQL Database

### 4.1 Create Database

Connect to PostgreSQL and create the database:

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE citizen_monitor_db;

# Exit psql
\q
```

### 4.2 Configure Environment Variables

Create a `.env` file in the project root directory:

```bash
# Create .env file
touch .env
```

Add the following content to `.env`:

```env
DB_ENGINE=django.db.backends.postgresql
DB_NAME=citizen_monitor_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
debug=True
```

> ⚠️ **Important:** Replace `your_postgres_password` with your actual PostgreSQL password.

---

## 🔄 Step 5: Run Database Migrations

```bash
# Apply all migrations
python manage.py migrate
```

---

## 📥 Step 6: Load Database Backup (Optional)

If you have a database backup file (`citizen_monitor_db_backup.zip`):

```bash
# Unzip the backup file
unzip citizen_monitor_db_backup.zip

# Load the data into database
python manage.py loaddata citizen_monitor_db_backup.json

# Remove the JSON file after loading (optional)
rm citizen_monitor_db_backup.json
```

---

## 👤 Step 7: Create Superuser (Admin Account)

If you're setting up from scratch (without backup):

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account:
- Username: `admin`
- Email: `admin@example.com`
- Password: (choose a secure password)

---

## 📁 Step 8: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

---

## ▶️ Step 9: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://localhost:8000**

---

## 🌐 Step 10: Access the Application

| URL | Description |
|-----|-------------|
| http://localhost:8000/ | Main Application (Login Required) |
| http://localhost:8000/admin/ | Django Admin Panel |
| http://localhost:8000/citizen/ | Citizen Management Dashboard |
| http://localhost:8000/citizen/analytics/ | Analytics & Reports |
| http://localhost:8000/feedbacks/ | Feedback Management |

---

## 📂 Project Structure

```
feedback_monitor/
├── citizen/                    # Citizen Management App
│   ├── models.py              # Database Models
│   ├── views.py               # Views & API Endpoints
│   ├── forms.py               # Django Forms
│   ├── templates/citizen/     # HTML Templates
│   └── urls.py                # URL Routes
│
├── feedback/                   # Feedback Management App
│   ├── models.py
│   ├── views.py
│   └── templates/feedback/
│
├── occupation/                 # Occupation Management App
│   ├── models.py
│   ├── views.py
│   └── forms.py
│
├── templates/                  # Global Templates
├── static/                     # Static Files (CSS, JS, Images)
├── media/                      # User Uploaded Files
│
├── feedback_monitor/           # Project Settings
│   ├── settings.py            # Django Settings
│   ├── urls.py                # Main URL Configuration
│   └── wsgi.py                # WSGI Configuration
│
├── manage.py                   # Django Management Script
├── requirements.txt            # Python Dependencies
├── .env                        # Environment Variables (create this)
└── SETUP_PROJECT.md           # This file
```

---

## 🔧 Troubleshooting

### Issue: "No module named 'package_name'"
```bash
pip install -r requirements.txt
```

### Issue: Database connection error
1. Make sure PostgreSQL is running
2. Verify `.env` file has correct credentials
3. Check if the database exists

### Issue: Static files not loading
```bash
python manage.py collectstatic --noinput
```

### Issue: Permission denied on media folder
```bash
chmod -R 755 media/
```

---

## 📱 Features Overview

### Citizen Management
- ✅ Create, View, Edit, Delete citizen profiles
- ✅ Advanced search and filtering
- ✅ Photo upload support
- ✅ Occupation management
- ✅ Address management (Province → District → Commune → Village)

### Analytics Dashboard
- ✅ Population statistics
- ✅ Gender distribution charts
- ✅ Age group analysis
- ✅ Province distribution
- ✅ Real-time data with skeleton loading

### Feedback System
- ✅ Submit and track feedback
- ✅ Status management
- ✅ Category classification

---

## 🔐 Security Notes

1. **Never commit `.env` file** to version control
2. Set `debug=False` in production
3. Use strong passwords for database and admin accounts
4. Enable HTTPS in production

---

## 📞 Support

If you encounter any issues during setup, please contact:
- **Email:** soratha@example.com
- **Project:** Advanced System Analysis - Master Degree

---

## 📝 Version Information

- **Django Version:** 4.2.13
- **Python Version:** 3.9+
- **PostgreSQL Version:** 14+
- **Last Updated:** January 31, 2026

---

