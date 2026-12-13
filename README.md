# FastAPI User API

A small FastAPI application for creating users, listing users, and deleting the most recently added user. User data is stored in an in-memory list, so it resets whenever the application restarts.

## Requirements

- Python
- FastAPI with its standard extras

Install the dependency:

```bash
pip install "fastapi[standard]"
pip install pydantic
```

Pydantic is installed as a dependency of FastAPI, so it does not need a separate install.

## Run the application

From the project directory:

```bash
fastapi run main.py
```

For local development with automatic reload:

```bash
fastapi dev main.py
```

Open swagger in browser
```bash
http://127.0.0.1:8000/docs
```

FastAPI's interactive API documentation is available at `/docs` on the server, and the alternative documentation is at `/redoc`.

## User model

Requests use this JSON shape:

```json
{
  "name": "Ada",
  "age": 36
}
```

Both fields are required. `name` must be a string and `age` must be an integer.

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/name` | Create a user |
| `GET` | `/users/all` | Return all users |
| `DELETE` | `/users/last_delete` | Remove and return the last user |

Successful responses include `success`, `message`, and either `user` or `users`. For example, a successful create response has this shape:

```json
{
  "success": true,
  "message": "User created successfully",
  "user": {
    "name": "Ada",
    "age": 36
  }
}
```

## Implementation note

The current `POST /name` handler calls `users.insert(user)` without the required list index, so it raises an error instead of creating a user. The delete endpoint also raises an error when the list is empty. These behaviors should be corrected in `main.py` for the documented operations to work as intended.
