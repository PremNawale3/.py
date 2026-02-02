🐍 Project-Django

**Project-Django** is a simple Django web application developed by *Prem Nawale*.  
It provides basic product management functionality, including adding, editing, deleting, and viewing products through a clean web interface. :contentReference[oaicite:1]{index=1}

 📌 Features

 🛒 **Add New Products**  
 ✏️ **Edit Existing Products**  
 ❌ **Delete Products**  
 📋 **List and Display Products**  
 🧩 Built using Django forms and templates  
 🗄️ Uses SQLite database by default :contentReference[oaicite:2]{index=2}
 
 🛠️ Technology Stack

Language: Python  
Framework: Django  
Frontend:Django Templates (HTML)  
Database: SQLite (default)  
Version Control: Git & GitHub :contentReference[oaicite:3]{index=3}

 🚀 Installation

Follow these steps to run the project locally:
 1.Clone the Repository
git clone https://github.com/PremNawale3/Project-Django.git
cd Project-Django 
2.Create & Activate Virtual Environment
On Windows:
python -m venv venv
venv\Scripts\activate
On Linux/macOS:
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
If a requirements.txt file exists:
pip install -r requirements.txt
If not, install Django manually:
pip install django
4. Apply Migrations
python manage.py makemigrations
python manage.py migrate
5. Run the Development Server
python manage.py runserver
6. Open in Web Browser

Visit:
http://127.0.0.1:8000/ 

Structure:
Project-Django/
├── manage.py
├── db.sqlite3
├── <app_name>/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/
│       ├── home.html
│       ├── edit_product.html
│       └── delete_product.html
├── <project_name>/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── README.md
└── requirements.txt (optional)

📈 Usage
Once the server is running:
Navigate to the home page to see product listings.
Use the Add Product form to enter new product details.
On the listings page, options are available to edit or delete products.
Form validations help ensure data integrity.

🧠 Learnings / Skills Demonstrated
This project demonstrates your understanding of:
Django MVC structure
URL routing
Database migrations
Django forms & templates
CRUD (Create, Read, Update, Delete) operations
Deployment-ready application basics

🚀 Next Steps (Optional Enhancements)
You can enhance this project further by adding:
🔐 Authentication (login/signup)
📦 Pagination on product lists
⚙️ Search functionality
🖼️ Image upload for products
🧪 Unit tests for views and models
📦 Deployment to platforms like Heroku / Render / Railway

📫 Contact
Author: Prem Nawale
GitHub: https://github.com/PremNawale3

