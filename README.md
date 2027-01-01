# Flight Booking Backend API

A RESTful backend application for managing flight bookings, users, and reservations.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- JWT Authentication
- Docker
- Pytest

## Features

- User registration and login
- JWT-based authentication
- Role-based access control
- Flight management
- Flight booking and cancellation
- Seat availability management
- Database integration
- Automated tests
- Dockerized application

## Installation

Clone the repository:

```bash
git clone https://github.com/aakashpardeshi1342005-crypto/flight-booking-backend.git
cd flight-booking-backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, open:

http://localhost:8000/docs

## Run Tests

```bash
python -m pytest tests -v
```

## Docker Setup

Configure your environment variables, then run:

```bash
docker compose --env-file .env.docker up --build
```

## Author

Aakash Pardeshi
