# TEXORA Textile Wholesale Platform

A responsive Django B2B textile website based on the supplied Stitch design. It includes Home, About Us, Products, Product Details, Manufacturing, Bulk Orders, Gallery, and Contact pages.

## Stack

- HTML, CSS and vanilla JavaScript
- Python and Django 5.2
- MySQL with PyMySQL
- Django Admin for managing categories, products and submitted enquiries

## Local setup

Install Python 3.12 and MySQL 8, then open PowerShell in this folder.

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
~~~

Create a MySQL database named `texora` and a database user with access to it. For example, run the following in a MySQL client as an administrator, replacing the password.

~~~sql
CREATE DATABASE texora CHARACTER SET utf8mb4;
CREATE USER 'texora_user'@'localhost' IDENTIFIED BY 'replace-with-your-password';
GRANT ALL PRIVILEGES ON texora.* TO 'texora_user'@'localhost';
~~~

Set the matching database credentials in `.env`. Set a unique `DJANGO_SECRET_KEY`. The example enables debug mode for local use. Keep `.env` private.

~~~powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
~~~

Open http://127.0.0.1:8000/ and http://127.0.0.1:8000/admin/.

The initial data migration creates six illustrative products and their categories. Edit them in Admin. Bulk enquiries and contact messages are stored in the database and visible in Admin. No email is sent automatically. Contact details, capacity figures and testimonials are fictional demo content.

## Tests

Tests can run with SQLite without a local MySQL server.

~~~powershell
$env:DJANGO_DEBUG = '1'
$env:DB_ENGINE = 'sqlite'
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py check
Remove-Item Env:DB_ENGINE
Remove-Item Env:DJANGO_DEBUG
~~~

MySQL is the default when `DB_ENGINE` is unset. SQLite is available for local development by setting `DB_ENGINE=sqlite` in `.env`.

## Project layout

- `texora/` — Django settings and root URLs
- `catalogue/` — models, views, forms, admin, migrations and tests
- `templates/` — reusable page templates
- `static/` — CSS, JavaScript and supplied textile photography

For deployment, configure a production secret, allowed hosts, HTTPS and a managed MySQL database. Run migrations and collect static files with `manage.py collectstatic`. Configure a production WSGI server and static file hosting for your platform.
