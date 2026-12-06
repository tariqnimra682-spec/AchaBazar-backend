# AchaBazar Backend

Django REST API for an e-commerce store (KachaBazar style).

## Features
- Categories and products (multiple images per product)
- Search, price filter, category filter, ordering, pagination
- JWT signup and login
- Customer profile (name, phone, address, city, avatar)
- Cart (per user)
- Checkout and orders (Cash on Delivery)
- Product reviews and ratings (average rating on every product)
- Admin-only API (dashboard stats, all orders, change order status)
- Django admin to manage products, categories, orders and reviews

## Setup

```bash
git clone https://github.com/tariqnimra682-spec/AchaBazar-backend.git
cd AchaBazar-backend
py -m venv venv
source venv/Scripts/activate      # Git Bash
# .\venv\Scripts\Activate.ps1     # PowerShell
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_categories  # creates 10 sample categories with placeholder images
python manage.py runserver
```

Admin panel: http://127.0.0.1:8000/admin/ (add products after the categories exist)

Note: `db.sqlite3` and `media/` are not in Git, so every developer starts with an empty database.

## API Endpoints

Base URL: `http://127.0.0.1:8000/api/`

### Public

| Method | Endpoint | Description |
|---|---|---|
| GET | `categories/` | List categories |
| GET | `products/` | List products (paginated) |
| GET | `products/<uid>/` | Product detail |
| GET | `products/<uid>/reviews/` | Reviews of a product |
| POST | `auth/register/` | Signup (username, email, password) |
| POST | `auth/login/` | Login, returns `access` and `refresh` tokens |
| POST | `auth/refresh/` | Get a new access token |

### Logged-in customer

| Method | Endpoint | Description |
|---|---|---|
| GET | `auth/me/` | Current user |
| GET / PATCH | `auth/profile/` | View or update profile (avatar upload supported) |
| GET | `cart/` | View cart |
| POST | `cart/add/` | Add item (product, quantity) |
| PATCH | `cart/items/<uid>/` | Change quantity |
| DELETE | `cart/items/<uid>/` | Remove item |
| POST | `orders/checkout/` | Place order (full_name, phone, address, city) |
| GET | `orders/` | My orders |
| GET | `orders/<uid>/` | Order detail |
| POST | `products/<uid>/reviews/` | Add a review (rating 1-5, comment). One review per product |
| GET | `my-reviews/` | My reviews |
| PATCH / DELETE | `reviews/<uid>/` | Edit or delete my review |

### Admin only (staff users)

| Method | Endpoint | Description |
|---|---|---|
| GET | `admin/dashboard/` | Totals (orders, revenue, customers, products) and recent orders |
| GET | `admin/orders/` | All orders (`?status=pending`, `?search=name`) |
| PATCH | `admin/orders/<uid>/status/` | Change order status (pending, processing, shipped, delivered, cancelled) |

Protected endpoints need this header:

```
Authorization: Bearer <access_token>
```

## Product query params

- `?search=apple`
- `?ordering=price` (or `-price`, `-avg_rating`)
- `?min_price=100`
- `?max_price=500`
- `?category=<category_uid>`
- `?page=2`

Products list returns `avg_rating` and `review_count` for each product.
