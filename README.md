# Flask User CRUD API

A simple REST API built with Python Flask for managing users (Create, Read, Update, Delete).
Users are kept in memory (a Python list), so the data is cleared when the server restarts.

## User model

| Field | Type    | Notes                                         |
|-------|---------|-----------------------------------------------|
| id    | integer | generated automatically                       |
| name  | string  | required                                      |
| email | string  | required, unique                              |
| age   | integer | optional                                      |
| role  | string  | `student` (default), `admin` or `instructor`  |

## Setup

1. Clone the repository and open the project folder:

   ```bash
   git clone <GITHUB_REPO_URL>
   cd flask-user-crud
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Linux / macOS
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

The API is available at `http://127.0.0.1:5000`.

## Endpoints

| Method | Endpoint      | Description          | Success status |
|--------|---------------|----------------------|----------------|
| POST   | `/users`      | Create a new user    | 201 Created    |
| GET    | `/users`      | Get all users        | 200 OK         |
| GET    | `/users/<id>` | Get a user by id     | 200 OK         |
| PUT    | `/users/<id>` | Update a user        | 200 OK         |
| DELETE | `/users/<id>` | Delete a user        | 200 OK         |

Error responses are returned as JSON, for example `{"error": "User not found"}`:

- `400 Bad Request` - missing or invalid data
- `404 Not Found` - user does not exist
- `409 Conflict` - email already exists

## Example requests

```bash
curl -X POST http://127.0.0.1:5000/users -H "Content-Type: application/json" -d '{"name": "Aysel Mammadova", "email": "aysel@example.com", "age": 20, "role": "student"}'
curl http://127.0.0.1:5000/users
curl http://127.0.0.1:5000/users/1
curl -X PUT http://127.0.0.1:5000/users/1 -H "Content-Type: application/json" -d '{"name": "Aysel Mammadova", "email": "aysel@example.com", "age": 21, "role": "admin"}'
curl -X DELETE http://127.0.0.1:5000/users/1
```
## Test example

POST /users with this body:

{"name": "Aysel", "email": "aysel@example.com", "age": 20, "role": "student"}

A successful request returns 201 Created. A missing name or email returns 400 Bad Request, and an unknown id returns 404 Not Found.