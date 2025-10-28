# Copilot instructions for Growcom

This repo contains a Django project scaffold named `store` (created with `django-admin startproject store Growcom`) plus a high-level build plan in `README.md`. Use the patterns below to be productive immediately.

## Big picture (from README.md)
- Goal: Indian grocery e-commerce with browsing, cart/checkout, and online payments.
- Stack: Django 5.x, Bootstrap (no Node), SQLite for dev, Postgres/MySQL for prod; payments via Stripe (UK); deploy on Nginx + Gunicorn.

## Current code layout
- `manage.py` — Django entry point using `DJANGO_SETTINGS_MODULE=store.settings`.
- `store/` — project package: `settings.py`, `urls.py`, `wsgi.py`, `asgi.py`.
- `core/` — first app scaffold with namespaced `urls.py`.
- `templates/`, `static/`, `media/` — top-level directories wired in settings.
- `requirements.txt` — Django 5.2.x, django-environ, django-browser-reload, stripe.

## Conventions and gotchas
- Do NOT create an app named `store` (would clash with project package). Use `catalog`, `shop`, or `core` for the main app.
- Namespaced URLs for each app (set `app_name = "catalog"` etc.). Keep views thin; business logic can go in `services.py`.
- Templates/static/media dirs at repo root: `templates/`, `static/`, `media/`.
- Models to implement (from README): Category, Product, Customer, CartItem, Order, OrderItem. Include `slug` and `is_featured` where noted.
- Secrets/config via `.env` (per README). Prefer `django-environ` and keep a `.env.example` checked in.

## Minimal setup and run (Windows PowerShell)
- Ensure virtual environment is active
  - Create once (if missing):
    - `py -m venv .venv`
  - Activate for current session:
    - `./.venv/Scripts/Activate.ps1`
  - Install deps:
    - `pip install -r requirements.txt`
- Create app and wire it (already done for `core`):
  - New apps: `py manage.py startapp catalog` then add to `INSTALLED_APPS` and include URLs.
- Project settings tweaks (already applied in `store/settings.py`):
  - `TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates']`
  - `STATICFILES_DIRS = [BASE_DIR / 'static']`, `MEDIA_URL = 'media/'`, `MEDIA_ROOT = BASE_DIR / 'media'`
  - Optional dev: `django-browser-reload` enabled in DEBUG at `__reload__/`
- Run locally:
  - `py manage.py migrate`
  - `py manage.py runserver`
- Tests:
  - `py manage.py test`

## Payment and external integrations
- Keep `Order.payment_id` and `Order.status`. Handle Stripe webhooks to update status idempotently.
- Store Stripe keys in `.env`: `STRIPE_SECRET_KEY`, `STRIPE_PUBLISHABLE_KEY`, `STRIPE_WEBHOOK_SECRET`. Never hardcode secrets.

## Examples from this codebase
- Settings module is `store.settings` (see `manage.py`). Adjust any scripts or tooling accordingly.
- URL entry point is `store/urls.py`; add `include('catalog.urls')` there when creating your first app.
- Database defaults to SQLite at `BASE_DIR / 'db.sqlite3'` (see `store/settings.py`).

## Frontend (Bootstrap, no Node)
- Use Bootstrap 5 via CDN in `templates/base.html`.
- Structure templates with blocks (`{% block content %}{% endblock %}`) and partials in `templates/partials/`.

## Phase-driven development (mirror README)
Implement in thin, working slices: browse/search, cart/checkout, then payments and order management. Prefer admin configuration early for Category/Product CRUD.
