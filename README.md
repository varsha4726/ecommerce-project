# Full Stack E-Commerce Web Application

##  Project Overview

This is a full stack e-commerce web application developed using **Django (backend)** and **HTML, CSS, JavaScript (frontend)**.
The application allows users to browse products, add them to cart or wishlist, and complete checkout with a simulated payment system.

---

##  Features

###  User Side

* User Registration & Login
---
![register] (frontend/screenshots/regi1.png)
(frontend/screenshots/regi2.png)
---
* Product Listing (Dynamic from Backend)
* Add to Cart
* Wishlist (using Local Storage)
* Checkout Page with Total Calculation
* Payment Simulation with Success Message

###  Admin Side

* Admin Login (Django Admin Panel)
* Add / Edit / Delete Products
* View Orders (after checkout)
* Acts as Notification System for Orders

---

##  Tech Stack

###  Frontend

* HTML5
* CSS3
* JavaScript (Fetch API)

###  Backend

* Python
* Django Framework

###  Database

* SQLite (default Django database)

---

##  Frontend & Backend Integration

Frontend communicates with backend using **REST APIs**.
JavaScript `fetch()` is used to send HTTP requests (GET, POST) to Django APIs, and responses are returned in JSON format.

---

##  Project Structure

ecommerce/
│
├── api/                # Django App (Backend logic)
├── ecommerce/          # Project settings
├── frontend/           # HTML, CSS, JS files
│   ├── login.html
│   ├── register.html
│   ├── products.html
│   ├── cart.html
│   ├── wishlist.html
│   └── checkout.html
│
├── manage.py
└── db.sqlite3

---

##  How to Run This Project

### 1️ Clone the Repository

git clone https://github.com/varsha4726/ecommerce-project.git

### 2️ Navigate to Project Folder

cd ecommerce

### 3️ Install Dependencies

pip install django
pip install django-cors-headers

### 4️ Apply Migrations

python manage.py migrate

### 5️ Create Admin User

python manage.py createsuperuser

### 6️ Run the Server

python manage.py runserver

---

##  Access the Application

###  Frontend

Open manually:
frontend/login.html
(or use VS Code Live Server)

###  Backend (Admin Panel)

http://127.0.0.1:8000/admin/

Note: This works only when the Django server is running locally.

---

##  Order Notification System

When a user completes checkout:

* Cart items are stored as orders in database
* Orders are visible in Django admin panel
* This acts as a notification system for admin

---

##  Security Note

Admin credentials are not shared publicly.
Please create your own admin account using:
python manage.py createsuperuser

---

##  Author

**Varsha**
Full Stack Developer (Django + Frontend)

---

##  Conclusion

This project demonstrates full stack development skills including:

* API development
* Frontend-backend integration
* UI/UX design
* Debugging and problem solving

---
