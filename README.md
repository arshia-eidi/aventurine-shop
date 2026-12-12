# Aventurine Shop

A Persian-language shop prototype I originally built in 2021. It takes a shopper from browsing the catalogue and reading product Q&A to managing a basket, choosing a delivery address and placing a demo order.

The storefront uses right-to-left Django templates and shows Jalali dates on parts of the site. This is a portfolio demo, not a live shop: no payments, SMS or outbound email.

## Project history

Originally built in 2021; refreshed in December 2026 for my portfolio. The original author names, dates and commit messages are preserved. The public history was rewritten to remove old credentials and legacy asset copies, so the original commit hashes changed. The current version is the one to run.

## Run locally

Requirements: Python 3.12 and Git (if cloning the repository). The default database is SQLite, so no database server or API accounts are needed.

```sh
python -m venv .venv
```

Activate it with `source .venv/bin/activate` on macOS/Linux or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell, then:

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Browse and add to the cart without signing in. To place a sample order, register with fictional details and add a fictional shipping address at checkout. The seed command adds three sample products with generated images. It can be run again without duplicating them.

A new local secret is generated when the server starts unless you set `DJANGO_SECRET_KEY` in your shell. Set it to a stable random value to keep session cookies usable across restarts. Password reset emails, if triggered for a local test account with a matching email address, print to the development console.

## How it is organised

| App | Responsibility |
| --- | --- |
| `accounts` | Password sign-in, registration, profile and addresses |
| `products` | Catalogue, categories, images, comments and Q&A |
| `cart` | Basket stored in the Django session |
| `orders` | Checkout, order items and order history |

The original back end used PostgreSQL. This refresh uses Django 5.2 and defaults to SQLite for a simpler demo. PostgreSQL settings are available through `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST` and `POSTGRES_PORT`, but only the SQLite path was tested for this refresh.

## Checks

```sh
python manage.py check
python manage.py test
```

The test suite covers search, basket quantities, request methods and CSRF protection, address ownership, empty baskets and the demo checkout flow.

## Template assets

The original storefront uses third-party template assets, including fonts and images. The original footer attribution is retained. Confirm the original licence and redistribution terms or replace those assets before publishing this repository publicly.
