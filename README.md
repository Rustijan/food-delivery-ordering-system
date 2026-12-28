<div align="center">

<img src="static/img/freshroute-mark.svg" alt="FreshRoute logo" width="96">

# FreshRoute

**A full-stack food delivery platform that connects customers, restaurants and couriers.**

[![Live demo](https://img.shields.io/badge/Live_demo-Open_the_site-ff5625?style=for-the-badge)](https://rustijan.pythonanywhere.com)

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1-092E20?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-supported-4169E1?logo=postgresql&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.4-06B6D4?logo=tailwindcss&logoColor=white)
![htmx](https://img.shields.io/badge/htmx-2.0-3366CC?logo=htmx&logoColor=white)

[Try it](#try-it-live) · [Screenshots](#screenshots) · [Features](#features) · [My contributions](#my-contributions) · [How it works](#how-it-works) · [Run it locally](#run-it-locally)

<a href="https://rustijan.pythonanywhere.com"><img src="docs/screenshots/home.jpg" alt="FreshRoute home page with the headline Delicious food, delivered to your door in minutes" width="100%"></a>

</div>

## About

FreshRoute covers the whole journey of a food order. A customer orders, the restaurant cooks, a courier delivers and collects payment, and staff keep an eye on everything. Each role has its own pages and permissions.

It was built by a team of three students. This is my personal copy of the [original team repository](https://github.com/AlisherOP/FreshRoute).

## Try it live

**[rustijan.pythonanywhere.com](https://rustijan.pythonanywhere.com)**

You can browse without an account, or log in with a demo account to see each side of the platform. The password for all three is `pass1234`.

| Role | Username | What to look at |
| --- | --- | --- |
| Customer | `customer_emily` | Order food and follow its status |
| Restaurant owner | `owner_marco` | Edit the menu and run the kitchen page |
| Courier | `courier_alex` | Claim orders and check earnings |

> [!TIP]
> Restaurants follow real opening hours in Bishkek time (UTC+6). If most are closed, order from **Artisan Burger & Greens**, which is open all day.

## Screenshots

### Customer

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/restaurants.jpg" alt="Restaurant list with photos, ratings and open status"><br><b>Find a restaurant</b> by name or dish</td>
    <td width="50%"><img src="docs/screenshots/menu.jpg" alt="Pizza restaurant menu grouped by category"><br><b>Browse the menu</b> by category</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/checkout.jpg" alt="Checkout page with saved address, payment choice and order summary"><br><b>Check out</b> with a saved address</td>
    <td width="50%"><img src="docs/screenshots/order-tracking.jpg" alt="Order page with progress bars from sent to delivered"><br><b>Follow the order</b> step by step</td>
  </tr>
</table>

### Restaurant, courier and staff

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/kitchen.jpg" alt="Kitchen page showing three active orders"><br><b>Kitchen:</b> incoming orders, refreshed every 5 seconds</td>
    <td width="50%"><img src="docs/screenshots/menu-editor.jpg" alt="Menu editor with categories and dish photos"><br><b>Menu editor:</b> dishes, photos and categories</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/courier.jpg" alt="Courier dashboard with earnings and an active delivery"><br><b>Courier:</b> deliveries, earnings and cash to hand over</td>
    <td width="50%"><img src="docs/screenshots/operations.jpg" alt="Operations dashboard with key numbers, approvals and active orders"><br><b>Operations:</b> approvals, dispatch and complaints</td>
  </tr>
</table>

### Mobile

<p align="center">
  <img src="docs/screenshots/mobile-home.jpg" alt="Home page on a phone" width="30%">
  &nbsp;&nbsp;&nbsp;
  <img src="docs/screenshots/mobile-menu.jpg" alt="Restaurant menu on a phone" width="30%">
</p>

## Features

| Role | What they can do |
| --- | --- |
| **Customers** | Search restaurants and dishes, fill a cart, save addresses, pay the courier by cash or card, cancel before cooking starts, and review delivered orders |
| **Restaurant owners** | Manage dishes, photos, categories and opening hours, process incoming orders, and see their ratings |
| **Couriers** | Claim available orders, move them through to delivery, and see their own earnings separately from cash owed to restaurants |
| **Platform staff** | Approve restaurants, assign couriers, handle complaints, and view the day's orders and revenue |

## My contributions

I worked on both the backend and the interface. My main pieces were:

- **Ordering, end to end:** the cart, checkout, payment on delivery, customer cancellation, and the courier claim-and-deliver process
- **Restaurant tools:** the owner dashboard, menu management with image uploads, opening hours, and the incoming orders page
- **Role-based access:** separate navigation and landing pages for customers, owners, couriers and staff
- **Reviews and search:** ratings limited to delivered and paid orders, plus restaurant and dish search
- **Performance:** a compiled Tailwind build, self-hosted fonts, and faster password hashing with Argon2
- **Interface:** the shared layout, page redesigns and animations
- **Tests and demo data:** tests for checkout, roles, menus, cancellations and reviews, plus commands that create realistic demo content

## How it works

An order can only move along these paths, so a delivered order can never go back to the kitchen:

```mermaid
flowchart LR
    A[Pending] --> B[Accepted] --> C[Preparing] --> D[Ready] --> E[Out for delivery] --> F[Delivered]
    A --> X[Cancelled]
    B --> X
```

Some of the decisions behind it:

- **Two couriers can't claim the same order.** The claim is a single conditional database update, so only the first one succeeds.
- **The database protects the money.** Check constraints reject negative totals and discounts larger than the subtotal.
- **Earnings stay separate.** The courier keeps the delivery fee, and the rest of each payment belongs to the restaurant.
- **Behaviour is tested.** 77 automated tests cover the main flows for each role.

The full data model is in the [ER diagram](database_er_diagram.md).

### Project structure

| Folder | Responsibility |
| --- | --- |
| [`accounts`](accounts) | Users, roles, login and sign-up |
| [`customers`](customers) | Customer profiles and saved addresses |
| [`restaurants`](restaurants) | Restaurants, menus and opening hours |
| [`orders`](orders) | Cart, checkout, order status, coupons and reviews |
| [`delivery`](delivery) | Couriers, delivery zones and the courier dashboard |
| [`dashboard`](dashboard) | Staff operations and complaints |

## Run it locally

You need Python 3.12 or newer. These commands are for Windows PowerShell.

**1. Download and install**

```powershell
git clone https://github.com/Rustijan/food-delivery-ordering-system.git
cd food-delivery-ordering-system
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

**2. Create the database and demo data**

The example settings use SQLite, so there is no database server to set up.

```powershell
python manage.py migrate
python manage.py populate_demo_data
python manage.py seed_reviews
```

**3. Start the site**

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000 and log in with any of the [demo accounts](#try-it-live). For the staff pages, create an admin with `python manage.py createsuperuser`.

**Run the tests**

```powershell
python manage.py test
```

To put the site online, follow the [PythonAnywhere deployment guide](PYTHONANYWHERE_DEPLOY.md).

## Team

| | |
| --- | --- |
| **Rustijan** | [@Rustijan](https://github.com/Rustijan) |
| **Alisher** | [@AlisherOP](https://github.com/AlisherOP) |
| **Mehrovar Bozidov** | |
