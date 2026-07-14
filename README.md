# Karthik Shop - E-commerce Web Application

A sleek, lightweight, and modern full-stack retail e-commerce application built with a robust Python backend and responsive frontend.

This project integrates the **Django ORM** and database management capabilities (including its famous Admin Console) with **FastAPI's** high-performance asynchronous routing, data validation, and template delivery.

---

## 🚀 Key Features

* 🔐 **Secure User Login Gate:** Gated storefront access with credential authentication handled directly against the Django User database.
* 📦 **Product Catalog Grid:** Dynamically fetches and displays high-quality products from the SQLite database via a REST GET API.
* 🔍 **Product Detail Page:** Dynamic routing based on product ID, displaying comprehensive item specs, unique star ratings, review counts, and instant checkout pathways.
* 💳 **Real-time Billing Checkout:** Responsive forms collecting customer details, coupled with dynamic total pricing calculators matching the product quantity.
* 🛠️ **Django Admin Dashboard:** Mounted directly under the same server port to manage product items and customer order records.
* 🎨 **Premium Styling System:** Custom CSS stylesheet inspired by modern e-commerce visual structures, using a Slate, Indigo, and Emerald design system.

---

## 🛠️ Technology Stack

* **Backend DB & Admin panel:** Django 6.x
* **API Layer & Page Delivery:** FastAPI
* **Development Server:** Uvicorn
* **Database:** SQLite
* **Frontend:** HTML5, CSS3 (variables, grid, flexbox), and ES6 Vanilla JavaScript (Fetch API, DOM manipulation)

---

## 📂 Project Directory Structure

```text
d:\django_project_4\
├── core/                       # Django Project Root Config
│   ├── settings.py             # Django settings (configured database & static files)
│   ├── urls.py                 # Django URLs (remapped root to support admin WSGI)
│   └── wsgi.py
├── shop/                       # Django E-commerce App
│   ├── models.py               # Product and Order Database Models
│   └── admin.py                # Admin site registration for models
├── static/
│   └── css/
│       └── style.css           # Custom Slate, Indigo, & Emerald CSS Design
├── templates/
│   ├── login.html              # Login Gate Page (first page loaded)
│   ├── index.html              # Storefront Homepage (product grid, served at /home)
│   ├── product_detail.html     # Product Detail Page
│   └── billing.html            # Billing Form / Checkout Page
├── db.sqlite3                  # SQLite Database
├── main.py                     # FastAPI Application Instance & Routing Layer
├── seed.py                     # Database Seeding & Admin creation script
└── README.md                   # Project Documentation
```

---

## ⚙️ Installation & Setup

Follow these steps to run the application locally:

### 1. Install Dependencies
Make sure you have Python 3.10+ installed. Install the necessary packages:
```bash
pip install fastapi uvicorn django
```

### 2. Run Database Migrations
Create the SQLite database and generate the tables for products and orders:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Seed Database & Create Admin Account
Populate the database with sample electronics/retail products and set up the default admin superuser:
```bash
python seed.py
```

### 4. Start the Server
Launch the application using Uvicorn:
```bash
uvicorn main:app --port 8000
```

---

## 🔑 Access Details & Credentials

* **Storefront Login URL:** `http://127.0.0.1:8000/` (Redirects to `/home` upon successful login)
* **Django Admin URL:** `http://127.0.0.1:8000/admin/`
* **Demo Access Credentials:**
  * **Username:** `admin`
  * **Password:** `adminpass`
