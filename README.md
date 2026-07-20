# Task Manager API

A RESTful API built with Flask.

## Features

- User Registration
- User Login with JWT Authentication
- CRUD Operations for Tasks
- SQLAlchemy Database
- Marshmallow Serialization

## Installation

```bash
pip install -r requirements.txt
```

Run the application

```bash
python run.py
```

## API Endpoints

### Authentication

POST /auth/register

POST /auth/login

### Users

GET /users/

### Tasks

GET /tasks/

POST /tasks/

PUT /tasks/<id>

DELETE /tasks/<id>