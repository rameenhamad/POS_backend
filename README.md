# POS & E-commerce Backend API

A scalable Django REST Framework backend for a POS and E-commerce platform with JWT authentication, inventory management, order processing, payments, and analytics.

## Table of Contents

- Features
- Architecture
- Tech Stack
- Project Structure
- Installation
- Environment Variables
- Database Setup
- Running the Project
- API Documentation
- Testing
- Deployment
- Security
- Contributing
- License

## Tech Stack

Backend:

- Python
- Django
- Django REST Framework

Database:

- PostgreSQL

## Environment Variables

.env.example

## Backend Setup (DRF)

1. Clone the repository:

```bash
git clone <repository-url>

cd Backend
```

2. Create and activate a virtual environment:

```bash
python -m venv env

# Windows
env\Scripts\activate

# Linux/macOS
source env/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create a superuser (optional, for Django Admin):

```bash
python manage.py createsuperuser
```

6. Run the development server:

```bash
python manage.py runserver
```

The API will be available at:

```
http://127.0.0.1:8000/
```
