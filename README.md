# FreshRoute

A food delivery platform built with Django. Customers order from local restaurants, owners run their menu and kitchen, couriers claim and deliver orders, and staff oversee the whole platform.

This was a three-person student project. This repository is my personal copy; the original is [AlisherOP/FreshRoute](https://github.com/AlisherOP/FreshRoute).

## Features

**Customers**
- Search restaurants, browse menus by category, and order from a session-based cart
- Check out with a saved address and pay the courier by cash or card
- Follow order status, cancel before cooking starts, and review delivered orders

**Restaurant owners**
- Manage dishes, photos, categories and opening hours
- Handle incoming orders on a kitchen page that refreshes every 5 seconds
- See ratings and reviews

**Couriers**
- Claim available orders and move them through to delivery
- See their own earnings separately from cash owed to restaurants

**Platform staff**
- Approve restaurants, assign couriers and handle complaints from an operations dashboard

## My contributions

I worked across the backend and the interface. My main pieces were:

- **Ordering flow:** cart, checkout, payment on delivery, customer cancellation, and the courier claim-and-deliver process
- **Restaurant tools:** owner dashboard, menu management with image uploads, opening hours, and the incoming orders page
- **Role-based access:** separate navigation and landing pages for customers, owners, couriers and staff
- **Reviews and search:** ratings limited to delivered and paid orders, and restaurant search
- **Performance:** a compiled Tailwind build, self-hosted fonts, and faster password hashing with Argon2
- **Interface:** shared layout and page redesigns
- **Tests and demo data:** tests for checkout, roles, menus, cancellations and reviews, plus commands that seed realistic menus and reviews

## Technical highlights

- **Controlled order lifecycle:** an order can only move between allowed statuses, so a delivered order can't return to the kitchen.
- **Safe courier claims:** a conditional database update means two couriers can't claim the same order.
- **Rules in the database:** check constraints reject negative totals and discounts larger than the subtotal.

The full data model is in the [ER diagram](database_er_diagram.md).

## Tech stack

- **Backend:** Python, Django 6
- **Database:** PostgreSQL, or SQLite for local use
- **Frontend:** Django templates, Tailwind CSS, htmx, JavaScript

## Run it locally

You need Python 3.12 or newer. The commands below are for Windows PowerShell.

```powershell
git clone https://github.com/Rustijan/food-delivery-ordering-system.git
cd food-delivery-ordering-system
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

The example `.env` uses SQLite, so there is no database to set up. Create the tables, load the demo data and start the server:

```powershell
python manage.py migrate
python manage.py populate_demo_data
python manage.py seed_reviews
python manage.py runserver
```

Open http://127.0.0.1:8000. You can sign up as a customer, or log in as a demo restaurant owner with `owner_marco` / `pass1234`. To use the staff pages, create an admin with `python manage.py createsuperuser`.

The demo accounts and default settings are for local development only.

To put it online, see [Deploying to PythonAnywhere](PYTHONANYWHERE_DEPLOY.md).

## Run the tests

```powershell
python manage.py test
```

## Team

- [Rustijan](https://github.com/Rustijan)
- [Alisher](https://github.com/AlisherOP)
- Mehrovar Bozidov
