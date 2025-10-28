# Growcom Development To-Do

Status last updated: 2025-10-28

This file tracks micro-tasks, decisions, and progress. Update as we build; log any course corrections with timestamps.

## Decisions & Constraints
- Project: Django 5.x scaffold `store/` already present (`manage.py` -> `store.settings`).
- First app: `core`.
- Frontend: Tailwind via `django-tailwind` (+ `django-browser-reload` in dev).
- Payments: Stripe (UK) via Checkout Session + Webhooks.
- Architecture: modular apps (core, catalog, cart, orders, payments, api), reusable templates/partials, shared styles.
- Config: `.env` via `django-environ`; keep `.env.example` checked in; never commit secrets.

## Roadmap (Phased)
1) Base setup and dependencies
2) App scaffold + settings
3) Tailwind theme + base layout
4) Core pages
5) Data models + admin + fixtures
6) Catalog features
7) Cart & checkout
8) Stripe payments
9) Orders UX
10) Tests & CI
11) Deploy prep

## Task Board
- [x] 1. Pin dependencies and base setup
  - Update `requirements.txt` to pin: Django~=5.2, django-environ, django-browser-reload, stripe
- [x] 2. Create `.env.example`
  - Keys: DJANGO_SECRET_KEY, DEBUG, ALLOWED_HOSTS, DATABASE_URL, STRIPE_SECRET_KEY, STRIPE_PUBLISHABLE_KEY, STRIPE_WEBHOOK_SECRET
- [x] 3. Configure settings for env/static/templates
  - In `store/settings.py`: load env; `TEMPLATES[0]['DIRS']=[BASE_DIR/'templates']`; `STATICFILES_DIRS=[BASE_DIR/'static']`; `MEDIA_URL`, `MEDIA_ROOT`
- [x] 4. Scaffold `core` app and URLs
  - `py manage.py startapp core`; add to `INSTALLED_APPS`; create `core/urls.py` with `app_name='core'`; include in `store/urls.py`
- [x] 5. Bootstrap setup
  - Bootstrap 5 via CDN in base.html; no Node required.
- [x] 6. Base layout and partials (Bootstrap)
  - `templates/base.html` (Bootstrap), `templates/partials/{nav.html,footer.html}`
- [x] 7. Core pages
  - Home view/template and healthcheck endpoint; routes
- [x] 8. Data models
  - Category, Product (slug, is_featured), Customer profile, CartItem, Order (payment_id,status), OrderItem; migrations; admin
- [x] 9. Fixtures and admin
  - Seed fixtures for categories/products; admin already configured
- [x] 10. Catalog features
  - List/detail/search/pagination; templates and URLs
- [ ] 11. Cart & checkout
  - Session cart endpoints (add/remove/update); totals; checkout forms
- [ ] 12. Stripe integration
  - Create Checkout Session; success/cancel views; webhook with signature verify; idempotent Order.status update
- [ ] 13. Orders UX
  - Order history; admin actions; email templates (stub)
- [ ] 14. Tests & CI
  - pytest/pytest-django; basic test suite; GitHub Actions workflow
- [ ] 15. Deploy prep
  - collectstatic; Gunicorn config; sample Nginx; prod settings
- [ ] 16. Documentation
  - Update README with dev/run flow, Stripe keys, app layout; keep this file updated

## Progress Log
- 2025-10-28: Initialized planning. Decisions recorded: first app `core`, Tailwind via django-tailwind, Stripe (UK). Created `to-do.md` and updated `.github/copilot-instructions.md` to reflect current scaffold and conventions.
- 2025-10-28: Committed docs (copilot-instructions, to-do). Started Task 1 (Pin dependencies and base setup).
- 2025-10-28: Completed Task 1 (dependencies). Added `.env.example`. Configured `store/settings.py` for env, templates/static/media, and browser reload; updated `store/urls.py`. Created `templates/`, `static/`, and `media/`.
- 2025-10-28: Scaffolded `core` app, added to `INSTALLED_APPS`, created `core/urls.py`, and included in root URLs.
- 2025-10-28: Switched frontend to Bootstrap (no Node). Added base.html and nav/footer partials; implemented Home page and healthcheck.
- 2025-10-28: Implemented data models and admin (Category, Product, Customer, CartItem, Order, OrderItem). Created migrations and applied them.
- 2025-10-28: Added catalog browsing: category list/detail (paginated), product list (search + pagination), product detail; wired URLs and templates.
- 2025-10-28: Seeded fixtures for categories and products; verified `loaddata` loads 6 categories and 12 products successfully.

## Notes
- Avoid creating an app named `store` (clashes with project package).
- Use namespaced URLs (`app_name = "core"|"catalog"|...`). Keep views thin; move business logic to `services.py`.
- Payment secrets go in `.env`; never check in real keys.
