# Feedback Monitor System

A comprehensive feedback management and citizen profile system developed for the Kingdom of Cambodia (Gov KH).

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- **Python 3.9+**
- **Git**
- **Docker & Docker Compose** (Optional, for production deployment)

---

## 🚀 Getting Started (Local Development)

Follow these steps to set up the project locally on your machine.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/feedback_monitor.git
cd feedback_monitor
```

### 2. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

The project uses SQLite by default. The database file `db.sqlite3` is included in the repository, so data should already be present. If you need to initialize it from scratch:

```bash
python manage.py migrate
```

### 5. Create a Superuser (Admin)

To access the system (Login is required), you need a user account.

```bash
python manage.py createsuperuser
```
Follow the prompts to set a username and password.

### 6. Run the Server

```bash
python manage.py runserver
```

Access the application at: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🐳 Running with Docker (Production / VPS)

For deploying to a VPS or running in a containerized environment.

### 1. Build and Run

```bash
docker-compose up --build -d
```

- This will start the application using `gunicorn` (production server).
- The web server will be available at port **8000**.

### 2. Check Status

```bash
docker-compose ps
```

### 3. View Logs

```bash
docker-compose logs -f
```

---

## 🌍 Data Management

### Import Location Data (Provinces, Districts, Communes)

If the location data is missing, you can import it using the custom management command included in the project:

```bash
python manage.py import_locations
```
*Note: This reads from `static/datasource/data-Dr22vH_4.json`.*

---

## 🔐 Accounts

- **Login URL**: `/accounts/login/`
- **Admin Dashboard**: `/admin/`

To log in, use the superuser account you created in Step 5.

---

## 🛠 Tech Stack

- **Backend**: Django 4.2
- **Frontend**: HTML5, TailwindCSS, Kantumruy Pro Font (Khmer)
- **Database**: SQLite (Configurable to PostgreSQL via settings)
- **Deployment**: Docker, Gunicorn, WhiteNoise

---

## 📝 License

Government of Cambodia - Internal Use Only.
