# FastAPI User API

A small FastAPI application that creates, lists, and deletes users stored in a local SQLite database (`test.db`). SQLite generates each user's `id` when the user is created.

## Requirements

- Python
- FastAPI CLI and its standard dependencies

Install FastAPI in the project's active virtual environment:

```bash
python -m pip install "fastapi[standard]"
```

## Run the application

From the project directory, start the development server with:

```bash
fastapi dev .\main.py
```

On macOS or Linux, use `fastapi dev ./main.py`.

The interactive API docs are at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs); ReDoc is at [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc).

## User data

The create endpoint expects a name and age. Do not include `id`; the database assigns it.

```json
{
  "name": "Darshan",
  "age": 30
}
```

User objects returned by the API include the generated ID:

```json
{
  "id": 1,
  "name": "Darshan",
  "age": 30
}
```

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/add` | Create a user and return the created user, including its ID |
| `GET` | `/users/all` | Return all users, including their IDs |
| `DELETE` | `/user/{id}` | Delete the user with the given ID |

### Create a user

`POST /add`

Example success response:

```json
{
  "success": true,
  "message": "User created successfully",
  "user": {
    "id": 1,
    "name": "Darshan",
    "age": 30
  }
}
```

### List users

`GET /users/all`

The response contains a `users` array. Each item has `id`, `name`, and `age`.

### Delete a user by ID

`DELETE /user/1`

On success, the response has `success: true` and `user: null`. If the ID does not exist, it has `success: false` and the message `User not found`.

The database file is created in the application's current working directory when the app starts.
