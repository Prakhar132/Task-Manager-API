# Task Manager API

A RESTful API for managing tasks with user authentication, built using Flask and following clean architecture principles.

## Features

- ✅ User registration and authentication (JWT)
- ✅ CRUD operations for tasks
- ✅ Task filtering by completion status
- ✅ Pagination for task lists
- ✅ User-specific task isolation (users can only access their own tasks)
- ✅ Swagger/OpenAPI documentation
- ✅ Comprehensive unit tests

## Architecture

The project follows clean architecture principles with clear separation of concerns:

```
app/
├── models/          # Database models (User, Task)
├── services/        # Business logic layer
├── controllers/     # Request/response handling
├── routers/         # API route definitions
├── middleware/      # Authentication and error handling
└── utils/           # Helper functions and validators
```

## Technology Stack

- **Framework**: Flask 3.0.0
- **ORM**: SQLAlchemy (Flask-SQLAlchemy)
- **Database**: SQLite
- **Authentication**: JWT (Flask-JWT-Extended)
- **API Documentation**: Flask-RESTX (Swagger/OpenAPI)
- **Testing**: pytest, pytest-flask

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository** (if using version control):
   ```bash
   git clone <repository-url>
   cd Zippee
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (optional):
   Create a `.env` file in the root directory:
   ```env
   JWT_SECRET_KEY=your-secret-key-here
   FLASK_DEBUG=True
   ```

5. **Initialize the database**:
   The database will be created automatically when you run the application for the first time.

## Running the Application

### Development Server

```bash
python run.py
```

The API will be available at `http://localhost:5000`

### API Documentation

Once the server is running, access the Swagger documentation at:
- **Swagger UI**: `http://localhost:5000/api/docs/`

## API Endpoints

### Authentication Endpoints

#### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "created_at": "2024-01-01T00:00:00"
  }
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "john_doe",
  "password": "password123"
}
```

**Response:**
```json
{
  "message": "Login successful",
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "created_at": "2024-01-01T00:00:00"
  }
}
```

### Task Endpoints

All task endpoints require authentication. Include the JWT token in the Authorization header:
```http
Authorization: Bearer <your_access_token>
```

#### Get All Tasks
```http
GET /api/tasks?page=1&per_page=10&completed=false
Authorization: Bearer <token>
```

**Query Parameters:**
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Items per page (default: 10, max: 100)
- `completed` (optional): Filter by completion status (true/false)

**Response:**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Complete project",
      "description": "Finish the task manager API",
      "completed": false,
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00",
      "user_id": 1
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 1,
    "pages": 1,
    "has_next": false,
    "has_prev": false
  }
}
```

#### Get Task by ID
```http
GET /api/tasks/{id}
Authorization: Bearer <token>
```

#### Create Task
```http
POST /api/tasks
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "New Task",
  "description": "Task description",
  "completed": false
}
```

#### Update Task
```http
PUT /api/tasks/{id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Updated Task",
  "description": "Updated description",
  "completed": true
}
```

**Note:** All fields are optional. Only include the fields you want to update.

#### Delete Task
```http
DELETE /api/tasks/{id}
Authorization: Bearer <token>
```

## Running Tests

The project includes comprehensive unit tests for all endpoints.

### Run all tests:
```bash
pytest
```

### Run tests with coverage:
```bash
pytest --cov=app --cov-report=html
```

### Run specific test file:
```bash
pytest tests/test_auth.py
pytest tests/test_tasks.py
```

### Test Coverage

The test suite covers:
- User registration (success, duplicate username/email, validation)
- User login (success, invalid credentials, email login)
- Task CRUD operations
- Authentication and authorization
- Pagination and filtering
- User isolation (users can only access their own tasks)

## Project Structure

```
Zippee/
├── app/
│   ├── __init__.py              # Application factory
│   ├── config.py                 # Configuration settings
│   ├── models/                   # Database models
│   │   ├── user.py
│   │   └── task.py
│   ├── services/                 # Business logic
│   │   ├── auth_service.py
│   │   └── task_service.py
│   ├── controllers/              # Request handlers
│   │   ├── auth_controller.py
│   │   └── task_controller.py
│   ├── routers/                  # API routes
│   │   ├── auth_routes.py
│   │   └── task_routes.py
│   ├── middleware/               # Middleware
│   │   ├── auth_middleware.py
│   │   └── error_handler.py
│   └── utils/                    # Utilities
│       ├── validators.py
│       └── helpers.py
├── tests/                        # Test files
│   ├── conftest.py              # Test fixtures
│   ├── test_auth.py
│   └── test_tasks.py
├── requirements.txt              # Python dependencies
├── run.py                        # Application entry point
└── README.md                     # This file
```

## Database Schema

### Users Table
- `id` (Integer, Primary Key)
- `username` (String, Unique, Not Null)
- `email` (String, Unique, Not Null)
- `password_hash` (String, Not Null)
- `created_at` (DateTime)

### Tasks Table
- `id` (Integer, Primary Key)
- `title` (String, Not Null)
- `description` (Text)
- `completed` (Boolean, Default: False)
- `created_at` (DateTime)
- `updated_at` (DateTime)
- `user_id` (Integer, Foreign Key -> users.id)

## Security Features

- Password hashing using Werkzeug's security utilities
- JWT token-based authentication
- User-specific task isolation
- Input validation and sanitization
- SQL injection protection (via SQLAlchemy ORM)

## Error Handling

The API returns appropriate HTTP status codes:
- `200` - Success
- `201` - Created
- `400` - Bad Request (validation errors)
- `401` - Unauthorized (missing/invalid token)
- `403` - Forbidden (unauthorized access)
- `404` - Not Found
- `500` - Internal Server Error

## Future Enhancements

Potential improvements for future versions:
- User roles (admin, regular user) with different permissions
- Task categories/tags
- Task due dates and reminders
- Task sharing between users
- Search functionality
- Export tasks to CSV/JSON
- Rate limiting
- Refresh tokens for JWT

## License

This project is open source and available for educational purposes.

## Author

Task Manager API - Built with Flask and clean architecture principles.

