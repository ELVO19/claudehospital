# 🏥 MediCare Hospital — Django Website

A full-featured hospital website with patient portal, doctor profiles, appointment booking, and admin dashboard.

## Features
- 🏠 Public homepage with departments & doctors
- 👨‍⚕️ Doctor profiles with filtering by department
- 📅 Patient appointment booking
- 📋 Medical records management
- 📊 Admin dashboard with stats
- 👤 Patient self-service portal
- 🔐 User registration & login

## Setup Instructions

### 1. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run migrations
```bash
python manage.py migrate
```

### 4. Seed sample data (optional but recommended)
```bash
python manage.py seed_data
```
This creates departments, doctors, and an admin account:
- **Admin login**: `admin` / `admin123`

### 5. Start the development server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

---

## Pages

| URL | Description |
|-----|-------------|
| `/` | Homepage |
| `/doctors/` | Doctor listing |
| `/doctors/<id>/` | Doctor detail |
| `/accounts/register/` | Register |
| `/accounts/login/` | Login |
| `/dashboard/` | Patient or Admin dashboard |
| `/book-appointment/` | Book appointment |
| `/profile/` | Patient profile |
| `/patients/` | All patients (admin only) |
| `/admin/` | Django admin panel |

## Project Structure
```
hospital_project/
├── hospital/          # Main app (models, views, templates)
├── accounts/          # Auth app (login, register)
├── hospital_site/     # Project settings & URLs
├── manage.py
└── requirements.txt
```
