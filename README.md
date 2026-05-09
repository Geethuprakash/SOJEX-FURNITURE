# Furniture Shop Web Application

**MCA Final Year Project**

A comprehensive, fully functional e-commerce web application for a furniture shop. Built using Python and the Django framework, it follows the Model-View-Template (MVT) architecture and comes with a responsive, professionally designed frontend based on Bootstrap and modern CSS.

This application consists of dynamic customer-facing storefront pages and a secure, feature-rich admin dashboard for shop owners to manage products, categories, stock levels, and customer enquiries.

---

## 🛠 Features Developed

### 1. Admin Module (Shop Owner)
- Secure login using Django's built-in authentication system.
- Advanced customized Admin Dashboard (`Jazzmin` or stylized default Django Admin).
- **Product Management:** Add, edit, and delete furniture products. Upload product images. Update pricing and stock quantities.
- **Category Management:** Manage different furniture categories (e.g., Sofa, Chair, Table, Bed, Cupboard) with FontAwesome icons.
- **Enquiry Management:** Dedicated interface to view and respond to customer enquiries securely. Color-coded status badges for 'New', 'Read', and 'Replied' enquiries.
- **Statistics:** View total products, categories, and inventory status at a glance.

### 2. Product Management Module
- Comprehensive details per product: ID, Name, Category, Price, Description, Image, Stock Quantity, and Dates.
- **Stock Status Tracking:** Automatically calculates 'In Stock', 'Low Stock' (less than 5), and 'Out of Stock' based on current inventory bounds.

### 3. Customer Module (Website Visitors)
- **Dynamic Homepage:** Beautiful, responsive layout showcasing 'Featured Products' and 'Categories'.
- **Browsing & Filtering:** Dedicated category pages to filter products (e.g., all 'Chairs' or 'Beds').
- **Search System:** Search bar integration to query products by name, description, or category.
- **Product Detail Pages:** Elaborate product presentation including pricing, image previews, description, and related products suggestions.
- **No Login Barrier:** Customers can explore everything and make enquiries without needing to register.

### 4. Enquiry / Contact Module
- Persistent contact forms on the `Contact page` and specific `Product Detail pages`.
- Customers can submit their Name, Phone, Email, Message, and the relevant Product reference.
- Enquiries are instantly saved to the SQLite database and presented in the Admin dashboard.

---

## 💻 Technology Stack

- **Backend:** Python
- **Web Framework:** Django 
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5
- **Database:** SQLite (default Django testing/local dev database)
- **Image Handling:** Django `ImageField` with `Pillow`
- **Architecture:** MVT (Model-View-Template)

---

## 🗄 Database Schema Explanation

The application's relational database contains four primary models forming structured, logical associations:

1. **Category Table:**
   - Handles the organizational grouping of products.
   - `id` (Primary Key).
   - `name`, `slug` (Unique Text fields).
   - `icon` (FontAwesome classes for frontend display).
   - `description`, `created_at`.
   - *Relationship:* One `Category` has Many `Products`.

2. **Product Table:**
   - Central model storing catalog information.
   - `id` (Primary Key).
   - `category` (Foreign Key -> Category). Links the product to a specific category. Includes cascading deletions (`on_delete=models.CASCADE`).
   - `name`, `slug`, `description`, `price`.
   - `image` (File path routing to media directory).
   - `stock_quantity`, `is_featured`, `date_added`, `date_updated`.

3. **Enquiry Table:**
   - Handles customer communications and product interests.
   - `id` (Primary Key).
   - `product` (Foreign Key -> Product). Nullable, as customers might reach out about general shop queries.
   - `name`, `phone`, `email`, `message`.
   - `status` (Choices: 'new', 'read', 'replied').
   - `date_submitted`.

4. **User (Admin) Table:**
   - Django's built-in `auth_user` model handling shop owner credentials, permissions, and session management.

---

## 🚀 Step-by-Step Instructions To Run The Project

Follow these exact steps to run the Furniture Shop Web Application on your local system:

### Step 1: Install Prerequisites
Ensure you have **Python** installed on your system. You can download it from `python.org`. 
Ensure `pip` (Python package manager) is also installed.

### Step 2: Open Terminal / Command Prompt
Navigate to your project folder using your terminal:
```bash
cd Desktop\FURNITURE
```

### Step 3: Create a Virtual Environment (Optional but Recommended)
It is best practice to run Django applications inside a virtual environment.
```bash
python -m venv venv
```
Activate the virtual environment:
- **Windows:** `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

### Step 4: Install Required Packages
Install Django and Pillow (for image processing).
```bash
pip install django pillow
```

### Step 5: Make Database Migrations
Create and configure the required database tables according to the Models.
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)
Create a login ID for the shop owner to access the admin dashboard.
```bash
python manage.py createsuperuser
```
*(You will be prompted to enter a username, email address, and a password.)*

### Step 7: Populate the Database (Optional)
To instantly visualize the platform with sample products and categories without adding them manually, you can use the pre-made populate script:
```bash
python manage.py shell < populate_db.py
```

### Step 8: Run the Development Server
Start the local server.
```bash
python manage.py runserver
```

### Step 9: View the Application
Open your web browser (Chrome/Edge/Firefox) and navigate to:
- **Customer Storefront:** `http://127.0.0.1:8000/`
- **Admin Dashboard:** `http://127.0.0.1:8000/admin/`

---

## 📁 Project Folder Structure Organized
```
FURNITURE/
├── FurnitureProject/           # Core Project Configuration Directory
│   ├── settings.py             # Database, apps, static/media configurations
│   ├── urls.py                 # Main URL routing 
│   ├── asgi.py & wsgi.py       # Deployment handling
│
├── shop/                       # Main Application Directory
│   ├── models.py               # Database schemas (Category, Product, Enquiry)
│   ├── views.py                # Business logic and page controllers
│   ├── urls.py                 # Application routing setup
│   ├── admin.py                # Customized admin panel configurations
│   ├── forms.py                # Django forms (Customer Enquiry form)
│   ├── templates/shop/         # All frontend HTML templates
│       ├── base.html           # Main template with Navbar/Footer
│       ├── home.html           # Homepage layout
│       ├── product_list.html   # Product browsing 
│       ├── product_detail.html # Individual product display
│       └── ... (other pages)
│
├── static/                     # CSS, JavaScript, Fonts & Images
│   └── css/style.css           # Custom styling overrides
│
├── media/                      # Uploaded files
│   └── products/               # User-uploaded furniture images
│
├── manage.py                   # Django execution script
├── populate_db.py              # Custom script to fill database instances
└── README.md                   # Complete Documentation
```

**Developed for MCA Final Year Project.**
