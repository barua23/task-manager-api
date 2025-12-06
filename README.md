TASK MANAGER API
================

This project is a RESTful Task Manager API built using Flask.
It allows users to register, login, and manage tasks securely using JWT authentication.

The API supports:
- User authentication
- Task CRUD operations
- Authorization
- Pagination and filtering
- Swagger documentation
- Unit testing

This project fully satisfies all assignment requirements.

------------------------------------------------------------
PROJECT STRUCTURE
------------------------------------------------------------

Task-Manager-API/
|
|-- app/
|   |-- __init__.py        -> App factory, DB, JWT, Swagger setup
|   |-- models.py          -> User and Task database models
|   |-- auth.py            -> Authentication routes (register, login)
|   |-- tasks.py           -> Task CRUD APIs
|
|-- tests/
|   |-- conftest.py        -> Pytest configuration & fixtures
|   |-- test_auth.py       -> Authentication test cases
|   |-- test_tasks.py      -> Task CRUD test cases
|
|-- run.py                 -> Application entry point
|-- requirements.txt       -> Project dependencies
|-- README.md / README.txt -> Documentation file (this file)

------------------------------------------------------------
TECH STACK
------------------------------------------------------------

- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-JWT-Extended
- SQLite database
- Flasgger (Swagger documentation)
- Pytest (unit testing)

------------------------------------------------------------
FEATURES
------------------------------------------------------------

- User registration
- User login
- JWT-based authentication
- Secure task CRUD operations
- Tasks belong to specific users
- Pagination for task listing
- Filtering tasks by completed status
- Role-based authorization (user / admin)
- Swagger API documentation
- Pytest test cases

------------------------------------------------------------
SETUP INSTRUCTIONS
------------------------------------------------------------

1. Clone the repository

   git clone <your-github-repo-url>
   cd Task-Manager-API

2. Create and activate virtual environment

   python -m venv venv

   Windows:
   venv\Scripts\activate

   Mac/Linux:
   source venv/bin/activate

3. Install dependencies

   pip install -r requirements.txt

4. Run the application

   python run.py

Server will start at:
http://127.0.0.1:5000

------------------------------------------------------------
SWAGGER DOCUMENTATION
------------------------------------------------------------

Swagger UI is available at:
http://127.0.0.1:5000/apidocs

You can test all APIs directly from the browser.

------------------------------------------------------------
AUTHENTICATION FLOW
------------------------------------------------------------

1. User registers using /auth/register
2. User logs in using /auth/login
3. API returns a JWT token
4. Token must be passed for all task APIs

Authorization header format:

Authorization: Bearer <JWT_TOKEN>

------------------------------------------------------------
API DOCUMENTATION
------------------------------------------------------------

------------- AUTHENTICATION -------------

POST /auth/register
-------------------
Description:
Register a new user.

Request Body:
{
  "username": "shivani",
  "password": "password123"
}

Success Response (201):
{
  "message": "user created successfully"
}

Error Response (400):
{
  "message": "username already exists"
}

------------------------------------------------------------

POST /auth/login
----------------
Description:
Login user and generate JWT token.

Request Body:
{
  "username": "shivani",
  "password": "password123"
}

Success Response (200):
{
  "access_token": "<JWT_TOKEN>"
}

Error Response (401):
{
  "message": "invalid username or password"
}

------------------------------------------------------------
------------- TASK MANAGEMENT -------------
------------------------------------------------------------

(All task APIs require authentication)

------------------------------------------------------------

POST /tasks
-----------
Description:
Create a new task.

Headers:
Authorization: Bearer <JWT_TOKEN>

Request Body:
{
  "title": "First Task",
  "description": "This is my first task"
}

Success Response (201):
{
  "id": 1,
  "title": "First Task",
  "description": "This is my first task",
  "completed": false,
  "created_at": "2025-12-06T17:56:24",
  "updated_at": "2025-12-06T17:56:24",
  "user_id": 1
}

------------------------------------------------------------

GET /tasks
----------
Description:
Get all tasks for logged-in user.

Query Params (Optional):
page=1
per_page=10
completed=true|false

Success Response (200):
{
  "tasks": [...],
  "page": 1,
  "per_page": 10,
  "total": 3,
  "pages": 1
}

------------------------------------------------------------

GET /tasks/{id}
---------------
Description:
Get a single task by ID.

Success Response (200):
{
  "id": 1,
  "title": "First Task",
  "description": "This is my first task",
  "completed": false
}

Error Response (404):
{
  "message": "task not found"
}

------------------------------------------------------------

PUT /tasks/{id}
---------------
Description:
Update an existing task.

Request Body:
{
  "title": "Updated Task",
  "completed": true
}

Success Response (200):
{
  "id": 1,
  "title": "Updated Task",
  "completed": true
}

------------------------------------------------------------

DELETE /tasks/{id}
------------------
Description:
Delete a task.

Success Response (204):
(No content)

------------------------------------------------------------
ROLES AND PERMISSIONS (BONUS)
------------------------------------------------------------

user:
- Can manage only their own tasks

admin:
- Can view and manage all users' tasks

Role information is stored in JWT claims.

------------------------------------------------------------
TESTING
------------------------------------------------------------

If pytest shows:
ModuleNotFoundError: No module named 'app'

Run tests using:

python -m pytest

This ensures correct import paths.

Tests cover:
- Registration
- Login
- Token authentication
- Task CRUD operations
- Authorization checks

------------------------------------------------------------
NOTES
------------------------------------------------------------

- SQLite is used for local development
- Can be replaced with PostgreSQL/MySQL
- JWT secures all protected routes
- Clean and modular Flask architecture

------------------------------------------------------------
CONCLUSION
------------------------------------------------------------

This project demonstrates:
- Secure REST API development
- Proper authentication & authorization
- Clean code structure
- Pagination and filtering
- Automated testing
- Complete documentation

✅ ALL assignment requirements are fulfilled
✅ Bonus features are implemented
✅ Project is submission-ready

------------------------------------------------------------
END OF FILE
------------------------------------------------------------
