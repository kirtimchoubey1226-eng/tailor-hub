# Tailor Hub

A web app that connects tailors and customers. Tailors list their shop and manage orders; customers find a tailor, send a request, negotiate a price and track the order. Built with Python and Django, with AI assistance.

## Features

**For customers**
- Search tailors by area and view their services, facilities and new arrivals
- Send a stitching request and follow it on a progress thread (Requested to Delivered)
- Accept the tailor's quote or make one counter-offer
- Ask for a change after ordering, and book a pickup time
- Delete their own account

**For tailors**
- Create a shop profile with services, facilities and new arrivals
- Quote prices, record advance payments and set due dates
- Accept or decline counter-offers and update order status
- Daily planner: a goal for the day, prioritised tasks (Urgent, Normal, Later) and a progress bar
- Delete their own account

## Technologies

Python, Django 5.2, SQLite, HTML, CSS, SVG animation, a web app manifest and service worker.

## Screenshots

![Home page](screenshots/home.png)
![Today planner](screenshots/today.png)
![Orders](screenshots/orders.png)

## Run it locally

```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000. Sign up once as a tailor (tick "I am a tailor") and once as a customer to try the full flow.

## What I learned

- Designing database models (users, shops, orders, tasks) and the relations between them
- Role-based access: only the right person can update or delete an order
- Protecting forms with CSRF tokens and checking passwords before account deletion

## Planned improvements

- Photos of new arrivals
- Online payments
- Hosting the app online
