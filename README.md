# AchaBazar Backend

Django REST API for an e-commerce store (KachaBazar style).

## Features
- Categories and products (multiple images per product)
- Search, price filter, category filter, ordering, pagination
- JWT signup and login
- Cart (per user)
- Checkout and orders (Cash on Delivery)
- Django admin to manage products and orders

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
python manage.py runserver
```

Admin panel: http://127.0.0.1:8000/admin/ (add categories first, then products)

## API Endpoints

Base URL: `http://127.0.0.1:8000/api/`

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| GET | `categories/` | No | List categories |
| GET | `products/` | No | List products (paginated) |
| GET | `products/<uid>/` | No | Product detail |
| POST | `auth/register/` | No | Signup (username, email, password) |
| POST | `auth/login/` | No | Login, returns `access` and `refresh` tokens |
| POST | `auth/refresh/` | No | Get a new access token |
| GET | `auth/me/` | Yes | Current user |
| GET | `cart/` | Yes | View cart |
| POST | `cart/add/` | Yes | Add item (product, quantity) |
| PATCH | `cart/items/<uid>/` | Yes | Change quantity |
| DELETE | `cart/items/<uid>/` | Yes | Remove item |
| POST | `orders/checkout/` | Yes | Place order (full_name, phone, address, city) |
| GET | `orders/` | Yes | My orders |
| GET | `orders/<uid>/` | Yes | Order detail |

Protected endpoints need this header:

```
Authorization: Bearer <access_token>
```

## Product query params

- `?search=apple`
- `?ordering=price` (or `-price`)
- `?min_price=100`
- `?max_price=500`
- `?category=<category_uid>`
- `?page=2`
