# Student Management REST API

A beginner-friendly REST API built with Python, Flask, and SQLite. It demonstrates
CRUD operations, API-key authentication, JSON input validation, and HTTP status codes.

## Requirements

- Python 3.10 or newer
- Flask

## Setup

Open a terminal in this project folder and run:

```powershell
python -m pip install -r requirements.txt
```

## Run the application

```powershell
python app.py
```

Open `http://127.0.0.1:5000/` in your browser to see the API welcome message.

The SQLite database (`students.db`) and its `students` table are created automatically
when you start the application.

## Authentication

For protected endpoints, add this request header:

| Header | Value |
|---|---|
| `x-api-key` | `student123` |

This is a demo key for local practice only. Do not use hard-coded keys in production.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | List all students |
| POST | `/students` | Add a student |
| GET | `/students/1` | Get student with ID 1 |
| PUT | `/students/1` | Update student with ID 1 |
| DELETE | `/students/1` | Delete student with ID 1 |

All endpoints above require the `x-api-key` header.

## Example JSON body

Use this body for POST and PUT requests:

```json
{
  "name": "Rashmi",
  "email": "rashmi@example.com",
  "course": "CSE"
}
```

In Postman, choose **Body → raw → JSON** and add the authentication header.

## Example test

1. Start the server using `python app.py`.
2. In Postman, send `POST http://127.0.0.1:5000/students`.
3. Add header `x-api-key: student123`.
4. Add the example JSON body above.
5. Send `GET http://127.0.0.1:5000/students` with the same header.

## Notes

- SQLite uses parameterized SQL queries to safely pass user input.
- Invalid or missing fields return HTTP 400.
- Missing or incorrect API keys return HTTP 401.
- A student ID that does not exist returns HTTP 404.
- This is a learning project, not production-ready authentication.
