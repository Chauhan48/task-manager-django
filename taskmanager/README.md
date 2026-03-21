# Task Manager API (Django + DRF)

A RESTful API built using Django and Django REST Framework with JWT authentication.

---

## Features

- User Registration (Signup)
- JWT Authentication (Login / Refresh)
- CRUD operations for Tasks
- User-specific task management
- Protected APIs
- Clean function-based views

---

## Tech Stack

- Python
- Django
- Django REST Framework
- Simple JWT

---

## Setup Instructions

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd taskmanager
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run Server

```bash
python manage.py runserver
```

---

## API Endpoint

### Auth

| Method | Endpoint            | Description   |
| ------ | ------------------- | ------------- |
| POST   | /api/register/      | Register user |
| POST   | /api/token/         | Login         |
| POST   | /api/token/refresh/ | Refresh token |

### Register

```http
POST /api/register/
```

Body:

```json
{
  "username": "user1",
  "password": "123456"
}
```

---

### Login

```http
POST /api/token/
```

Response:

```json
{
  "access": "ACCESS_TOKEN",
  "refresh": "REFRESH_TOKEN"
}
```

---

### Use Token

Add header to all protected APIs:

```http
Authorization: Bearer ACCESS_TOKEN
```

### Tasks
| Method | Endpoint         | Description     |
| ------ | ---------------- | --------------- |
| GET    | /api/tasks/      | Get all tasks   |
| POST   | /api/tasks/      | Create task     |
| GET    | /api/tasks/<id>/ | Get single task |
| PUT    | /api/tasks/<id>/ | Update task     |
| DELETE | /api/tasks/<id>/ | Delete task     |

### Get all tasks

```http
GET /api/tasks/
```

---

### Create task

```http
POST /api/tasks/
```

Body:

```json
{
  "title": "Task 1",
  "description": "Test task",
  "completed": false
}
```

---

### Get single task

```http
GET /api/tasks/<id>/
```

---

### Update task

```http
PUT /api/tasks/<id>/
```

---

### Delete task

```http
DELETE /api/tasks/<id>/
```