# WatchVerse – Online Watch Shopping Platform

## About the Project

WatchVerse is a Python Django-based e-commerce web application developed for online watch shopping.

Users can browse watches, view product details, add products to their cart, place orders, and view their order history.

The project also includes Django REST Framework APIs and a Django Admin panel for managing application data.

## Features

- Browse available watches
- Search products by name
- Filter products by brand
- View individual product details
- User authentication
- Add products to cart
- Remove products from cart
- Calculate cart total
- Checkout and place orders
- View order history
- Manage products and orders through Django Admin

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| HTML | Web page structure |
| CSS | Styling |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control |

## Project Structure

```text
WatchVerse/
│
├── manage.py
├── requirements.txt
├── .gitignore
│
├── store/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   └── views.py
│
└── watchverse/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Megaraaj/WatchVerse.git
```

### 2. Navigate to the project folder

```bash
cd WatchVerse
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an admin account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

Django Admin:

http://127.0.0.1:8000/admin/

## API Development

The project uses Django REST Framework to provide API endpoints for product and cart data.

## Future Enhancements

- Online payment integration
- Product reviews and ratings
- Improved user dashboard
- Order tracking
- Responsive UI improvements

## Developer

**Megaraaj**

GitHub: https://github.com/Megaraaj

---

*WatchVerse – Your Destination for Online Watch Shopping.*
