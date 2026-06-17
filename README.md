# FitTrack Hub

## Overview
Fitness Studio Booking Platform using Django Admin + FastAPI API.

## Technologies
- Django
- FastAPI
- MySQL
- SQLAlchemy
- JWT Authentication

## Installation

### Clone Repository

git clone <repo-url>

### Create Virtual Environment

python -m venv venv

### Activate Environment

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Run Django

python manage.py runserver

### Run FastAPI

uvicorn main:app --reload

## API Endpoints

POST /auth/register

POST /auth/login

GET /branches

GET /classes

POST /reservations

GET /user/reservations

PATCH /reservations/{id}/cancel

## Database

MySQL

## Author

Sharankumar Choudhary