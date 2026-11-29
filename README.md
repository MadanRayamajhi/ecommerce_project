# Nepali Shop

<div align="center">

**A full-stack e-commerce website built with Django and Django REST Framework**

Browse products, manage a shopping cart, place orders, and interact with a REST API through a responsive Nepali-themed interface.

[Features](#features) • [Tech Stack](#tech-stack) • [Quick Start](#quick-start) • [API](#api) • [Project Structure](#project-structure) • [Admin](#django-admin)

</div>

---

## Features

### Storefront
- Responsive Bootstrap 5 product catalog
- Category-based product browsing
- Product detail pages
- Active-stock and out-of-stock indicators
- Nepali-themed, mobile-friendly design

### Accounts
- User registration and login
- Django-authenticated sessions
- User profile with optional phone and address fields
- Logout support

### Shopping and Orders
- One cart per authenticated user
- Add, update, and remove cart items
- Automatic cart totals
- Checkout and order history
- Order status tracking: pending, processing, shipped, delivered, or cancelled

### REST API
- Read-only category and product endpoints
- Authenticated cart endpoints
- Authenticated order endpoints
- Token and session authentication
- Pagination and category filtering

### Administration
- Django Admin for products, categories, users, carts, and orders
- Product image uploads
- Stock and active-status management

---

## Tech Stack

| Area | Technology |
|---|---|
| Backend | Python, Django |
| API | Django REST Framework, django-filter |
| Database | SQLite (development) |
| Frontend | Django templates, HTML, CSS, Bootstrap 5 |
| Media | Pillow |
| Authentication | Django authentication, DRF token authentication |

---

## Quick Start

### 1. Prerequisites

- Python 3.10 or newer
- pip
- Virtual environment support

### 2. Clone the Repository

```bash
git clone https://github.com/MadanRayamajhi/ecommerce_project.git
cd ecommerce_project
```

### 3. Create and Activate a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 7. Seed Example Products (Optional)

```bash
python manage.py shell -c "exec(open('store/seed_products.py', encoding='utf-8').read())"
```

The seed script creates an Electronics category and four example products.

### 8. Start the Development Server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

---

## Main Routes

| Route | Description |
|---|---|
| `/` | Store home page |
| `/products/` | Product catalog |
| `/category/<slug>/` | Products by category |
| `/product/<slug>/` | Product details |
| `/cart/` | Shopping cart |
| `/orders/checkout/` | Checkout |
| `/orders/my-orders/` | Order history |
| `/accounts/register/` | Create an account |
| `/accounts/login/` | Log in |
| `/accounts/logout/` | Log out |
| `/admin/` | Django administration |

---

## API

The REST API is available under `/api/`.

| Endpoint | Method | Access |
|---|---|---|
| `/api/categories/` | `GET` | Public |
| `/api/products/` | `GET` | Public |
| `/api/products/?category=<id>` | `GET` | Public |
| `/api/token-auth/` | `POST` | Username and password |
| `/api/cart/` | `GET` | Authenticated |
| `/api/cart/add/` | `POST` | Authenticated |
| `/api/cart/<id>/remove_item/` | `DELETE` | Authenticated |
| `/api/orders/` | `GET`, `POST` | Authenticated |

Example: obtain a token

```bash
curl -X POST http://127.0.0.1:8000/api/token-auth/ \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"YOUR_USERNAME\",\"password\":\"YOUR_PASSWORD\"}"
```

Use the returned token in subsequent authenticated requests:

```bash
curl http://127.0.0.1:8000/api/cart/ \
  -H "Authorization: Token YOUR_TOKEN"
```

Full API endpoints can also be explored through Django REST Framework's browsable API at [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/).

---

## Project Structure

```text
ecommerce_project/
├── ecommerce_project/       # Django project settings and root URLs
├── accounts/                # Registration, login, logout, and profiles
├── store/                  # Categories, products, storefront, and seed script
├── cart/                   # User carts and cart items
├── orders/                 # Checkout and order models/views
├── api/                    # Django REST Framework endpoints
├── templates/              # Shared base template
├── static/
│   ├── css/                # Store styling
│   └── js/                 # Frontend JavaScript
├── media/                  # Uploaded product images
├── db.sqlite3              # Local development database
├── manage.py
└── requirements.txt
```

---

## Django Admin

Log in at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) using the superuser credentials created by `createsuperuser`.

The admin area supports:
- Creating and editing categories
- Adding products and uploading images
- Updating stock and availability
- Reviewing carts and order items
- Changing order statuses

---

## Media and Static Files

Product images are uploaded to `media/products/`. Static assets are stored in `static/`, while Django serves uploaded media during development.

For production deployment:

```bash
python manage.py collectstatic
python manage.py check --deploy
```

Configure a production database, a persistent media storage provider, `ALLOWED_HOSTS`, `SECRET_KEY`, HTTPS, and static-file hosting before deployment.

---

## Development Checks

Run Django's system checks and tests:

```bash
python manage.py check
python manage.py test
```

When changing models, create and apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Production Notes

This project is configured for local development (`DEBUG=True`, SQLite, and a development secret key). It is not production-ready until the following are handled:

- Move secrets and environment-specific settings into environment variables
- Set a strong, unique `SECRET_KEY`
- Set `DEBUG=False`
- Configure production `ALLOWED_HOSTS`
- Replace SQLite with a production database if needed
- Configure HTTPS and persistent static/media storage
- Implement a real payment and delivery workflow if required

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature
   ```
3. Commit your changes
4. Push the branch
5. Open a Pull Request

Please run `python manage.py check` before submitting changes.

---

## License

No license file is currently included. Add a license before distributing or deploying the project publicly.
