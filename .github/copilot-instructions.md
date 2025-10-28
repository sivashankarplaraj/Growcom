# Copilot instructions for Growcom

This repo contains a Django project scaffold named `store` (created with `django-admin startproject store Growcom`) plus a high-level build plan in `README.md`. Use the patterns below to be productive immediately.

## Big picture (from README.md)
- Goal: Indian grocery e-commerce with browsing, cart/checkout, and online payments.
- Stack: Django 5.x, Tailwind or Bootstrap, SQLite for dev, Postgres/MySQL for prod; payments via Razorpay/Stripe; deploy on Nginx + Gunicorn.

## Current code layout
- `manage.py` — Django entry point using `DJANGO_SETTINGS_MODULE=store.settings`.
- `store/` — project package: `settings.py`, `urls.py`, `wsgi.py`, `asgi.py`.
- `requirements.txt` — currently only `Django`.

## Conventions and gotchas
- Do NOT create an app named `store` (would clash with project package). Use `catalog`, `shop`, or `core` for the main app.
- Namespaced URLs for each app (set `app_name = "catalog"` etc.). Keep views thin; business logic can go in `services.py`.
- Templates/static/media dirs at repo root: `templates/`, `static/`, `media/`.
- Models to implement (from README): Category, Product, Customer, CartItem, Order, OrderItem. Include `slug` and `is_featured` where noted.
- Secrets/config via `.env` (per README). Prefer `django-environ` and keep a `.env.example` checked in.

## Minimal setup and run (Windows PowerShell)
- Create app and wire it:
  - `py manage.py startapp catalog`
  - In `store/settings.py`: add `'catalog'` to `INSTALLED_APPS`.
  - In `store/urls.py`: include `path('', include('catalog.urls'))`.
- Project settings tweaks (in `store/settings.py`):
  - `TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates']`
  - `STATIC_URL = 'static/'` and `STATICFILES_DIRS = [BASE_DIR / 'static']`
  - `MEDIA_URL = 'media/'` and `MEDIA_ROOT = BASE_DIR / 'media'`
- Run locally:
  - `py manage.py migrate`
  - `py manage.py runserver`
- Tests:
  - `py manage.py test`

## Payment and external integrations
- Keep `Order.payment_id` and `Order.status`. Handle payment callbacks/webhooks to update status idempotently.
- Store payment keys in `.env` (e.g., `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET` or `STRIPE_SECRET_KEY`). Never hardcode secrets.

## Examples from this codebase
- Settings module is `store.settings` (see `manage.py`). Adjust any scripts or tooling accordingly.
- URL entry point is `store/urls.py`; add `include('catalog.urls')` there when creating your first app.
- Database defaults to SQLite at `BASE_DIR / 'db.sqlite3'` (see `store/settings.py`).

## Phase-driven development (mirror README)
Implement in thin, working slices: browse/search, cart/checkout, then payments and order management. Prefer admin configuration early for Category/Product CRUD.
