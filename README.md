# Recruitment Job Application Management API

## Overview

Recruitment Job Application Management API is a production-ready backend application developed using Python, Django, Django REST Framework, and PostgreSQL.

The project provides secure REST APIs for managing recruiters, companies, job postings, candidate profiles, job applications, interview scheduling, and offer management with JWT-based authentication and role-based access control.

---

## Features

- JWT Authentication
- Role-Based Access Control
- Recruiter & Candidate Registration
- Company Management
- Job Posting Management
- Candidate Profile Management
- Job Application Management
- Interview Scheduling
- Offer Management
- Search & Filtering
- Pagination
- Input Validation
- RESTful API Design
- Interactive API Documentation using Swagger (drf-spectacular)

---

## Technology Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- Simple JWT
- drf-spectacular
- Git
- GitHub

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Abhishek-Pandey07/Recruitment-Job-Application-Management-API.git
```

### Move to Project Directory

```bash
cd Recruitment-Job-Application-Management-API
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure PostgreSQL Database

Update the database configuration in the Django settings before running the project.

### Apply Migrations

```bash
python manage.py migrate
```

### Run Development Server

```bash
python manage.py runserver
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/swagger/
```

ReDoc

```
http://127.0.0.1:8000/redoc/
```

---

## Main Modules

- Authentication
- User Management
- Company Management
- Job Management
- Candidate Profiles
- Job Applications
- Interview Scheduling
- Offer Management

---

## Project Structure

```
Recruitment-Job-Application-Management-API
│
├── accounts
├── companies
├── jobs
├── applications
├── interviews
├── offers
├── profiles
├── config
├── manage.py
├── requirements.txt
└── README.md
```

---

## Future Improvements

- Email Verification
- Password Reset
- Docker Support
- Unit Testing
- CI/CD Pipeline
- Deployment on AWS

---

## Author

**Abhishek Kumar Pandey**

Python | Django | Django REST Framework | PostgreSQL

GitHub: https://github.com/Abhishek-Pandey07