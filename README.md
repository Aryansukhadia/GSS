# Gryffindor Sky Scythes

A Django website for a fictional Quidditch team, built during the **WMC 4.0** competition. Fans can see matches, request tickets and order merchandise.

**Live site:** [gss-six.vercel.app](https://gss-six.vercel.app)

## Features

**For fans**
- Upcoming matches, loaded from the database
- Previous matches and team pages
- Ticket booking form
- Merchandise page with an order form
- Contact, sign-up and login forms

**For admins**
- Django admin panel for matches, teams, ticket requests, merchandise orders and contact messages

## Built with

- Python and Django 4.2
- SQLite
- django-material for the admin theme
- HTML and CSS templates

## Run locally

```bash
git clone https://github.com/Aryansukhadia/GSS.git
cd GSS
pip install "django==4.2.*" django-material
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000 for the site and http://127.0.0.1:8000/admin for the admin panel.

## Project structure

```
home/            Models, views and URLs for the site
contactenquiry/  Unused early version of the contact form
mysite/          Django project settings
templates/       HTML pages
static/          Static files
```

## Known limitations

This is a competition prototype and is not ready for real users.

- **No payments.** Ticket and merchandise forms save a request, and the team would contact the customer.
- **Login is not real authentication.** The login and sign-up forms only save what was typed, and passwords are not hashed. Do not enter a real password.

## Ideas for later

- Payment gateway
- Django's built-in authentication
- Social sharing, live streaming and a fan forum
