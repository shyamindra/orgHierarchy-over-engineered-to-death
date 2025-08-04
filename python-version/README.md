# Organizational Hierarchy API

A production-ready REST API for managing organizational hierarchies with comprehensive validation, error handling, and multiple output formats.

## Problem Statement

Below is employee data of a small company. It represents the hierarchical relationship among employees. CEO of the company doesn't have a manager.

| Employee Name | id | Manager id |
|---------------|----|------------|
| Alan          | 100| 150        |
| Martin        | 220| 100        |
| Jamie         | 150|            |
| Alex          | 275| 100        |
| Steve         | 400| 150        |
| David         | 190| 400        |

### Challenge Requirements

Design a suitable representation of this data. Feel free to choose any database (RDBMS, in-memory database etc), file system or even a data structure like List or Map. Then write code (in any language and framework) that displays the organisation hierarchy as below:

```
Jamie
  Alan
    Martin
    Alex
  Steve
    David
```

The result can be simply displayed on the console, or HTML page or even a file; whatever suits you.

### Edge Cases to Handle

Try to cover all the possible scenarios, for example:
- An employee with no manager
- A manager who is not a valid employee
- Circular references in the hierarchy
- Orphaned employees

### Focus Areas

Pay more attention on writing the actual logic of representing the employee tabular data into the hierarchical format.

### Solution Approach

This implementation provides:
- **RESTful API**: FastAPI-based API for managing employee hierarchies
- **Database Storage**: SQLite database with SQLAlchemy ORM
- **Multiple Output Formats**: JSON, plain text, and HTML hierarchy visualization
- **Comprehensive Validation**: Handles all edge cases mentioned in the challenge
- **Production Ready**: Includes error handling, logging, and Docker support

## Features

- **CRUD Operations**: Full Create, Read, Update, Delete operations for employees
- **Hierarchy Management**: Build and visualize organizational hierarchies
- **Validation**: Comprehensive validation including circular reference detection
- **Multiple Output Formats**: JSON, HTML, and plain text hierarchy visualization
- **Production Ready**: Structured logging, error handling, health checks, Docker support
- **Comprehensive Testing**: Unit tests, integration tests, and API tests
- **Documentation**: Auto-generated API documentation with Swagger/OpenAPI

## Quick Start

### Using Docker (Recommended)

1. **Clone and navigate to the project**:
   ```bash
   cd org-hierarchy
   ```

2. **Build and run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

3. **Access the API**:
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/api/v1/hierarchy/health

### Local Development

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment**:
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

3. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoints

### Employees

- `POST /api/v1/employees/` - Create a new employee
- `GET /api/v1/employees/` - Get all employees
- `GET /api/v1/employees/{id}` - Get specific employee
- `PUT /api/v1/employees/{id}` - Update employee
- `DELETE /api/v1/employees/{id}` - Delete employee
- `GET /api/v1/employees/{id}/subordinates` - Get employee subordinates

### Hierarchy

- `GET /api/v1/hierarchy/` - Get complete hierarchy (JSON)
- `GET /api/v1/hierarchy/text` - Get hierarchy as text
- `GET /api/v1/hierarchy/html` - Get hierarchy as HTML
- `GET /api/v1/hierarchy/{id}/path` - Get employee path to root
- `GET /api/v1/hierarchy/health` - Health check

## Usage Examples

### Creating the Sample Hierarchy

Using the sample data from the coding challenge:

```bash
# Create Jamie (CEO)
curl -X POST "http://localhost:8000/api/v1/employees/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Jamie", "manager_id": null}'

# Create Alan (reports to Jamie)
curl -X POST "http://localhost:8000/api/v1/employees/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Alan", "manager_id": 1}'

# Create Martin (reports to Alan)
curl -X POST "http://localhost:8000/api/v1/employees/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Martin", "manager_id": 2}'

# Create Alex (reports to Alan)
curl -X POST "http://localhost:8000/api/v1/employees/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Alex", "manager_id": 2}'

# Create Steve (reports to Jamie)
curl -X POST "http://localhost:8000/api/v1/employees/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Steve", "manager_id": 1}'

# Create David (reports to Steve)
curl -X POST "http://localhost:8000/api/v1/employees/" \
  -H "Content-Type: application/json" \
  -d '{"name": "David", "manager_id": 5}'
```

### Viewing the Hierarchy

```bash
# Get hierarchy as JSON
curl "http://localhost:8000/api/v1/hierarchy/"

# Get hierarchy as text (matches challenge output)
curl "http://localhost:8000/api/v1/hierarchy/text"

# Get hierarchy as HTML (visual representation)
curl "http://localhost:8000/api/v1/hierarchy/html"
```

Expected text output:
```
Jamie
  Alan
    Martin
    Alex
  Steve
    David
```

## Testing

### Run all tests:
```bash
pytest
```

### Run with coverage:
```bash
pytest --cov=app --cov-report=html
```

### Run specific test categories:
```bash
# Unit tests
pytest tests/test_models.py
pytest tests/test_services.py

# API tests
pytest tests/test_api.py
```

## Project Structure

```
org-hierarchy/
├── app/
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py              # Configuration management
│   ├── models/                # Data models and schemas
│   ├── services/              # Business logic services
│   ├── api/routes/            # API endpoints
│   ├── database/              # Database configuration
│   └── utils/                 # Utilities and helpers
├── tests/                     # Comprehensive test suite
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Production Docker configuration
├── docker-compose.yml         # Development environment
├── env.example               # Environment configuration template
└── README.md                 # This file
```

## Features in Detail

### Validation & Error Handling

- **Input Validation**: All inputs are validated using Pydantic schemas
- **Business Logic Validation**: Custom validation for hierarchy integrity
- **Circular Reference Detection**: Prevents circular manager relationships
- **Orphaned Employee Detection**: Identifies employees with invalid managers
- **Comprehensive Error Responses**: Detailed error messages with proper HTTP status codes

### Logging

- **Structured Logging**: JSON-formatted logs for production
- **Request/Response Logging**: Automatic logging of all API requests
- **Performance Metrics**: Request timing and performance tracking
- **Error Tracking**: Detailed error logging with stack traces

### Production Features

- **Health Checks**: Built-in health check endpoint
- **CORS Support**: Configurable CORS settings
- **Security**: Non-root Docker user, input sanitization
- **Documentation**: Auto-generated OpenAPI/Swagger documentation
- **Docker Support**: Production-ready containerization
- **Environment Configuration**: Flexible configuration management

## Edge Cases Handled

1. **Circular References**: Detects and prevents circular manager relationships
2. **Invalid Managers**: Handles employees with non-existent manager references
3. **Orphaned Employees**: Identifies employees without valid managers
4. **Multiple CEOs**: Supports organizations with multiple root nodes
5. **Manager Deletion**: Properly handles subordinates when managers are deleted
6. **Empty Organizations**: Gracefully handles organizations with no employees

## Configuration

The application can be configured through environment variables:

- `DATABASE_URL`: Database connection string
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR)
- `LOG_FORMAT`: Log format (json, console)
- `SECRET_KEY`: Secret key for security features
- `ALLOWED_ORIGINS`: CORS allowed origins

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is open source and available under the MIT License. 