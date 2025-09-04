# Restaurant Reservation App 

This is a **Flask** application for managing customers and reservations in a restaurant.  
It uses **PostgreSQL** as the database and exposes REST APIs for customer and reservation management.

---

# Features
- Manage customers (add, fetch by ID).
- Manage reservations (add, fetch by ID).
- Random assignment of available tables (1–30).
- Prevent duplicate customers by email/phone.
- PostgreSQL persistence with SQLAlchemy.

---

# Tech Stack
- **Python 3.10+**
- **Flask**
- **Flask SQLAlchemy**
- **Flask Migrate**
- **psycopg2** (PostgreSQL driver)

---

# Prerequisites
Make sure you have the following installed locally:
- [Python 3.10+](https://www.python.org/downloads/)
- [pip](https://pip.pypa.io/en/stable/installation/)
- [PostgreSQL 14+](https://www.postgresql.org/download/)
- [pgAdmin](https://www.pgadmin.org/) (optional, for DB management)

---

#  Database Setup
1. Start PostgreSQL.
2. Create a database:
   ```sql
   CREATE DATABASE restaurant_db;

3.   Create a user (if not using the default postgres):

   CREATE USER root WITH PASSWORD 'root';
    GRANT ALL PRIVILEGES ON DATABASE restaurant_db TO root;

## Project Setup

1. Clone the repository:
        git clone  https://github.com/MChikuruwo/restaurant-flask.git

        cd restaurant-flask

2. Create and activate a virtual environment:

   python -m venv venv
 source venv/bin/activate   # On macOS/Linux
 venv\Scripts\activate      # On Windows

3. Install dependencies:

   pip install -r requirements.txt

4. Configure database connection in .env file:
   
   DATABASE_URL=postgresql://root:root@localhost:5432/restaurant_db
   FLASK_ENV=development

## Running the Application

1. Apply database migrations:

flask db init
flask db migrate -m "Initial migration"
flask db upgrade


2. Start the Flask server

    flask run

## API Endpoints

1. Customers

- POST /api/v1/customers → Add a new customer
Example request:

                {
  "firstName": "John",
  "lastName": "Doe",
  "email": "john.doe@mail.com",
  "phoneNumber": "1234567890",
  "isNewsLetterSignedUp": true
}

- GET /api/v1/customers/<id> → Get customer by ID

2. Reservations

- POST /api/v1/reservations → Add a new reservation
Example request:

                {
  "userId": 1,
  "timeSlot": "2025-09-04T19:30:00"
}


- GET /api/v1/reservations/<id> → Get reservation by ID-

## Notes

- Tables are managed with Flask-Migrate (Alembic).

- Max 30 tables are available; if all are occupied, reservation creation fails.

- Duplicate emails/phone numbers are not allowed.