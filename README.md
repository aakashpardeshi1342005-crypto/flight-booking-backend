# Flight Booking Backend API

A RESTful backend application built using **Python, FastAPI, and PostgreSQL** to manage users, flights, bookings, and reservations.

This project demonstrates practical backend engineering concepts, including REST API development, JWT authentication, role-based access control, database management, transaction handling, automated testing, and Docker containerization.

## Live Deployment

**Live Backend API:**  
https://flight-booking-backend-cc6e.onrender.com

**Swagger API Documentation:**  
https://flight-booking-backend-cc6e.onrender.com/docs

**ReDoc Documentation:**  
https://flight-booking-backend-cc6e.onrender.com/redoc

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy ORM | Database operations |
| JWT | Authentication |
| Alembic | Database migrations |
| pg8000 | PostgreSQL driver |
| Pytest | Automated testing |
| Docker | Application containerization |
| Render | Backend deployment |
| Git & GitHub | Version control |

## Features

### 1. User Authentication
- User registration and login.
- JWT-based authentication.
- Secure password hashing.
- Protected API endpoints.
- Role-based access control.

### 2. Flight Management
- Create new flights (Admin only).
- View all available flights.
- Search and filter flights.
- Retrieve flight details by ID.
- Update flight information (Admin only).
- Delete flights (Admin only).

### 3. Booking Management
- Book available flights.
- Automatically calculate total booking price.
- Validate seat availability before booking.
- View personal booking history.
- Retrieve booking details.
- Cancel bookings.
- Automatically restore seats after cancellation.

### 4. Database Management
- PostgreSQL database integration.
- SQLAlchemy ORM.
- Database transactions.
- Rollback handling.
- Row-level locking for concurrent booking protection.

### 5. Testing and Deployment
- Automated API testing using Pytest.
- Dockerized application.
- Swagger API documentation.
- Live deployment using Render.

## Role-Based Access Control

| Functionality | Admin | User |
|---|---|---|
| Register account | No special role assignment | Yes |
| Login | Yes | Yes |
| Create flights | Yes | No |
| View flights | Yes | Yes |
| Search flights | Yes | Yes |
| Update flights | Yes | No |
| Delete flights | Yes | No |
| Book flights | Yes | Yes |
| View own bookings | Yes | Yes |
| Cancel own bookings | Yes | Yes |

**Note:** Administrative flight management endpoints are protected using role-based authorization. Users can access and manage their own bookings.

## Project Structure

```text
flight_booking/
│
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── database.py
│   └── main.py
│
├── tests/
│
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── create_admin.py
└── test_concurrency.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aakashpardeshi1342005-crypto/flight-booking-backend.git

cd flight-booking-backend
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Configure your PostgreSQL database URL and JWT secret key:

```env
DATABASE_URL=your_postgresql_database_url
SECRET_KEY=your_secure_secret_key
```

Use your own database credentials and a securely generated secret key.

**Security:** Never upload `.env` files, database passwords, or secret keys to GitHub.

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

After running the application, open:

**Swagger UI:**  
http://localhost:8000/docs

**ReDoc:**  
http://localhost:8000/redoc

## Run Automated Tests

Execute the test suite:

```bash
python -m pytest tests -v
```

## Docker Setup

### 1. Configure Environment Variables

Create the required `.env.docker` file and configure your database and authentication settings.

### 2. Build and Start the Application

```bash
docker compose --env-file .env.docker up --build -d
```

### 3. Check Running Containers

```bash
docker compose --env-file .env.docker ps
```

### 4. Stop Containers

```bash
docker compose --env-file .env.docker down
```

## Authentication and Authorization

The application uses JWT-based authentication to protect private endpoints.

Users must register and log in before accessing booking-related operations.

Role-based access control separates administrative flight management from regular user operations.

### Admin Demo Access

Admin access is restricted to authorized administrator accounts.

For demonstration purposes, recruiters can contact the project author to request temporary Admin access credentials.

**Live Swagger Documentation:**  
https://flight-booking-backend-cc6e.onrender.com/docs

**Admin Login Endpoint:**  
`POST /users/login`

**Admin Features:**
- Create new flights.
- Update existing flights.
- Delete flights.

### User Demo Access

Recruiters can create their own User account using:

`POST /users/register`

After registration, they can log in and test:

- View and search flights.
- Book flights.
- Check personal bookings.
- Cancel their bookings.

## Key Backend Concepts Implemented

- RESTful API architecture.
- CRUD operations.
- JWT authentication.
- Role-based authorization.
- SQL database modelling.
- SQLAlchemy ORM.
- Database transactions.
- Exception handling.
- Concurrent booking protection.
- Seat availability management.
- Automated API testing.
- Docker containerization.
- Backend deployment.

## Author

**Aakash Pardeshi**

**GitHub Profile:**  
https://github.com/aakashpardeshi1342005-crypto

**Project Repository:**  
https://github.com/aakashpardeshi1342005-crypto/flight-booking-backend

For project-related queries or Admin demonstration access, please contact the author through GitHub.

---

*Built to demonstrate practical backend development skills using Python, FastAPI, PostgreSQL, SQLAlchemy, JWT authentication, automated testing, and Docker.*
