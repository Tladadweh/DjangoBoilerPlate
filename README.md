# DjangoBoilerPlate

Reusable Django 5.2 boilerplate project built during Mada training.

The project provides a simple starting point for future Django backend projects without adding unnecessary business-specific features.

## Features

- Django 5.2.20
- Django REST Framework
- Custom user model
- Django Admin integration
- JWT authentication
- Session authentication
- User registration
- Login and logout
- Refresh tokens
- Current user endpoint
- Change password
- Password reset
- Email verification
- Django Groups and Permissions
- Filtering
- Searching
- Ordering
- Pagination
- API versioning
- Custom exception handler
- CORS configuration
- Production security settings
- Environment variables
- Logging
- Request ID tracking
- Email configuration
- Media configuration
- File size validation
- Basic authentication tests

## Project Structure

```text
DjangoBoilerPlate/
├── apps/
│   ├── core/
│   └── users/
│
├── djangoboilerplate/
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── local.py
│   │   ├── production.py
│   │   └── testing.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.14+
- Django 5.2.20
- pip
- Git

## Setup

Clone the repository:

```bash
git clone https://github.com/Tladadweh/DjangoBoilerPlate.git
cd DjangoBoilerPlate
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file based on `.env.example`.

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

Run migrations:

```bash
python manage.py migrate
```

Create a superuser:

```bash
python manage.py createsuperuser
```

Run the development server:

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

## Environment Variables

The project reads environment-specific values from the `.env` file.

Current variables:

```env
SECRET_KEY=
DEBUG=
ALLOWED_HOSTS=
```

The real `.env` file should not be committed to Git.

Use `.env.example` as a template when setting up the project in a new environment.

## Settings

The project uses separate settings files:

```text
base.py
development.py
local.py
production.py
testing.py
```

`base.py` contains shared settings.

The other files contain environment-specific configuration.

The local development environment currently uses:

```text
djangoboilerplate.settings.local
```

## Authentication API

Base URL:

```text
/api/users/
```

Available endpoints:

```text
POST /api/users/register/
POST /api/users/login/
POST /api/users/token/refresh/
GET  /api/users/me/
POST /api/users/change-password/
POST /api/users/logout/
POST /api/users/password-reset/
POST /api/users/password-reset/confirm/
POST /api/users/email-verification/
GET  /api/users/email-verification/confirm/
```

Protected API endpoints use JWT authentication.

Example header:

```text
Authorization: Bearer <access_token>
```

Session authentication is also available.

## Registration

New users are created as inactive users.

They must verify their email before they can log in.

## Email Verification

After registration, a verification token is generated and a verification link is sent by email.

In the local environment, Django uses the console email backend, so emails are printed in the terminal.

After opening the verification link, the user becomes active and can log in.

## Password Reset

Users can request a password reset using their email address.

A reset link containing a UID and token is generated and sent by email.

The UID, token, and new password are then used to confirm the password reset.

## Filtering and Pagination

Django REST Framework is configured with:

- DjangoFilterBackend
- SearchFilter
- OrderingFilter
- PageNumberPagination

Default page size:

```text
10
```

## Security

The project includes basic production security settings such as:

- `DEBUG = False` in production
- HTTPS redirect
- Secure session cookies
- Secure CSRF cookies
- HSTS
- Content type nosniff
- X-Frame-Options
- CORS configuration
- Django password validators

Production settings can be reviewed using:

```bash
python manage.py check --deploy --settings=djangoboilerplate.settings.production
```

## Logging

The project uses Django and Python logging with console output.

Each request also receives a unique Request ID.

The Request ID is:

- Added to the request
- Added to the response as `X-Request-ID`
- Included in request logs

Example:

```text
GET /api/users/me/ 200 request_id=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
```

## Email

The local environment uses Django's console email backend:

```text
django.core.mail.backends.console.EmailBackend
```

This allows email verification and password reset emails to be tested without configuring a real SMTP server.

SMTP configuration can be added later for production environments.

## Media Files

Media files are configured using:

```text
MEDIA_URL
MEDIA_ROOT
```

During development, Django serves media files when `DEBUG=True`.

The project also contains a reusable file size validator with a default maximum size of 5 MB.

## Running Tests

Run all tests:

```bash
python manage.py test
```

Run only the user authentication tests:

```bash
python manage.py test apps.users.tests
```

Current tests cover:

- User registration
- JWT login
- Protected endpoint without authentication
- Protected endpoint with JWT
- Change password

## Reusing the Boilerplate

To use this boilerplate for a new Django project:

1. Clone the repository.
2. Create a new `.env` file.
3. Install the dependencies.
4. Configure the database if needed.
5. Run migrations.
6. Create a superuser.
7. Add new Django apps for the project's business requirements.
8. Keep shared functionality inside the existing `core` and `users` apps only when appropriate.

Business-specific apps such as products, orders, bookings, or payments should be added only in the new project when needed.

## Notes

The boilerplate intentionally avoids unnecessary infrastructure and abstractions.

Celery, Redis, RabbitMQ, custom service layers, signals, advanced caching, and other optional components are not included by default.

They should only be added when a real project requires them.