# Flight Booking Backend API

A RESTful backend application built using FastAPI and PostgreSQL to manage users, flights, bookings, and reservations.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- JWT Authentication
- Docker
- Pytest
- Alembic
- pg8000

## Features

- User registration and login
- JWT-based authentication
- Role-based access control (RBAC)
- Flight creation and management
- Flight booking and cancellation
- Seat availability management
- Automatic seat restoration after cancellation
- PostgreSQL database integration
- SQLAlchemy ORM
- Automated API testing
- Dockerized application
- API documentation using Swagger UI

## Project Structure

```text
flight_booking/
├── app/
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── create_admin.py
└── test_concurrency.py
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/aakashpardeshi1342005-crypto/flight-booking-backend.git
cd flight-booking-backend
```

### 2. Create virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create your local environment configuration and set the required database and JWT variables.

Never commit real passwords, tokens, or secret keys to GitHub.

## Run the Application

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, open:

**Swagger UI:**

http://localhost:8000/docs

**ReDoc:**

http://localhost:8000/redoc

## Run Tests

```bash
python -m pytest tests -v
```

## Docker Setup

Configure the required variables in your local `.env.docker` file, then run:

```bash
docker compose --env-file .env.docker up --build -d
```

Check running containers:

```bash
docker compose --env-file .env.docker ps
```

Stop containers:

```bash
docker compose --env-file .env.docker down
```

## Authentication

The API uses JWT-based authentication for protected endpoints and role-based access control for admin operations.

## Author

**Aakash Pardeshi**

GitHub: https://github.com/aakashpardeshi1342005-crypto

---

*Built as a backend engineering project to practice REST API development, authentication, database management, testing, and containerization.*
