# API Documentation

## Register

POST /auth/register

```json
{
  "username":"john",
  "email":"john@example.com",
  "password":"123456"
}
```

## Login

POST /auth/login

```json
{
  "email":"john@example.com",
  "password":"123456"
}
```

Returns

```json
{
  "access_token":"JWT_TOKEN"
}
```

## Tasks

Requires JWT Authentication.

- GET /tasks/
- POST /tasks/
- PUT /tasks/<id>
- DELETE /tasks/<id>