# Student Fees Management System

A production-ready Django application for managing student fees with custom authentication and a modern admin dashboard.

## Features

✅ **Public Home Page** - Welcome message with login button  
✅ **Custom Login System** - Staff/superuser only authentication  
✅ **Custom Admin Dashboard** - Modern UI (NOT Django admin)  
✅ **Student Management** - Full CRUD operations  
✅ **Fee Payments** - Record and track payments  
✅ **Auto-calculation** - Pending fees calculated automatically  
✅ **Responsive Design** - Works on all devices  

## Tech Stack

- Django 5.2+
- SQLite (default)
- Bootstrap 5
- Custom CSS with modern styling

## Project Structure

```
fees_management/
├── fees_management/    # Project configuration
├── core/               # Home, login, dashboard
├── students/           # Student models & CRUD
├── fees/               # Fee payment logic
├── templates/          # HTML templates
├── static/css/         # Custom styling
├── db.sqlite3          # SQLite database
└── manage.py
```

## Setup Instructions

### 1. Clone or navigate to the project

```bash
cd o:\antigravity\feesManagement
```

### 2. Create virtual environment (optional but recommended)

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### 3. Install Django

```bash
pip install django
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create admin superuser

```bash
python manage.py createsuperuser
```

Enter username, email, and password when prompted.

### 6. Run the development server

```bash
python manage.py runserver
```

### 7. Access the application

- **Home Page**: http://localhost:8000/
- **Login**: http://localhost:8000/login/
- **Dashboard**: http://localhost:8000/dashboard/

## Default Admin Credentials

If you ran the automated setup:
- **Username**: admin
- **Password**: admin123

⚠️ **Important**: Change this password in production!

## Usage Guide

### Dashboard

After logging in, you'll see:
- **Statistics Cards**: Total students, fees collected, pending fees
- **Quick Actions**: Add student, record payment
- **Recent Payments**: Latest payment transactions

### Student Management

Navigate to **Students** from the sidebar to:
- View all students with fees status
- Add new students
- Edit student details
- Delete students
- Quick-add payments for a student

### Fee Payments

Navigate to **Payments** from the sidebar to:
- View all payment records
- Record new payments
- See payment mode and date

## Security Features

- ✅ CSRF protection on all forms
- ✅ Staff-only access to dashboard
- ✅ Session-based authentication
- ✅ Protected routes with login required
- ✅ No public access to admin features

## API Endpoints

| URL | View | Description |
|-----|------|-------------|
| `/` | Home | Public landing page |
| `/login/` | Login | Staff authentication |
| `/logout/` | Logout | Clear session |
| `/dashboard/` | Dashboard | Main dashboard |
| `/dashboard/students/` | Student List | View all students |
| `/dashboard/students/add/` | Add Student | Create new student |
| `/dashboard/students/<pk>/edit/` | Edit Student | Update student |
| `/dashboard/students/<pk>/delete/` | Delete Student | Remove student |
| `/dashboard/payments/` | Payment List | View all payments |
| `/dashboard/payments/add/` | Record Payment | Add new payment |

## License

This project is for educational purposes.
