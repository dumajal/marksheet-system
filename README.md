# Django Student Marksheet System

A full-featured **Django web application** for managing student marksheets with separate **Student** and **Admin** access. The project demonstrates key Django concepts including requests & responses, forms, sessions, templating, middleware, ORM, authentication, authorization, and CRUD operations.

---

## Features

### Student
- Register with username, email, and password
- Login to access marksheet
- View and download marksheet
- Session-based authentication
- Cannot modify marks

### Admin
- Login as superuser
- Add students and enter marks
- Update marks
- Delete students
- View all students and marksheets
- Full CRUD access

### General
- Beautiful CSS styling for better UI
- Middleware logging request time
- Secure password storage
- Template inheritance for consistent design
- SQLite database integration (relational DB)
- Print/download marksheet as PDF-like page

---

## Concepts Demonstrated

- Handling requests & responses
- Form data handling and validation
- Sessions and cookies for authentication
- URL routing
- Template inheritance and context rendering
- Database integration (ORM with SQLite)
- CRUD operations (Create, Read, Update, Delete)
- Authentication & authorization
- Middleware for logging and security
- Basic error handling

---

## Installation & Setup

### Prerequisites
- Python 3.x
- Django installed
- Git (optional for version control)

### Steps

1. Clone the repository:
```bash
git clone https://github.com/yourusername/marksheet-system.git
cd marksheet-system
