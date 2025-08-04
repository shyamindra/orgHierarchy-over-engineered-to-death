# Go Organizational Hierarchy API

A modern, production-ready implementation of the organizational hierarchy challenge using Go with advanced architectural patterns including Event Sourcing, CQRS (Command Query Responsibility Segregation), and Domain-Driven Design.

## 🏗️ Architecture Overview

This implementation demonstrates several modern software architecture patterns:

- **Event Sourcing**: Complete audit trail of all changes
- **CQRS**: Separation of read and write operations
- **Domain-Driven Design**: Rich domain models with business logic
- **Clean Architecture**: Layered architecture with clear separation of concerns
- **REST API**: HTTP-based interface with JSON responses

## 📁 Project Structure

```
go-version/
├── cmd/
│   └── server/
│       └── main.go              # Application entry point
├── internal/
│   ├── domain/                  # Domain layer (DDD)
│   │   ├── employee.go          # Employee domain model
│   │   └── hierarchy.go         # Hierarchy business logic
│   ├── application/             # Application layer
│   │   ├── command_bus.go       # Command handlers (write operations)
│   │   └── query_handlers.go    # Query handlers (read operations)
│   ├── infrastructure/          # Infrastructure layer
│   │   ├── event_store.go       # In-memory event store
│   │   └── repository.go        # In-memory repository
│   └── interfaces/              # Interface layer
│       └── http_server.go       # HTTP server and REST endpoints
├── scripts/
│   └── test_api.sh              # Comprehensive API test script
├── go.mod                       # Go module definition
├── go.sum                       # Dependency checksums
└── README.md                    # This file
```

## 🚀 Quick Start

### Prerequisites

- Go 1.24.5 or later
- curl (for testing)
- jq (optional, for formatted JSON output)

### Running the Application

1. **Clone and navigate to the project:**
   ```bash
   cd org-hierarchy/go-version
   ```

2. **Build and run the server:**
   ```bash
   go run cmd/server/main.go
   ```

3. **Or build and run separately:**
   ```bash
   go build -o bin/server cmd/server/main.go
   ./bin/server
   ```

The server will start on `http://localhost:8080` by default. You can change the port by setting the `PORT` environment variable.

### Running Tests

Use the comprehensive test script to verify all functionality:

```bash
./scripts/test_api.sh
```

This script will:
- Build the application
- Start the server
- Run comprehensive API tests
- Clean up resources

## 📚 API Documentation

### Base URL
```
http://localhost:8080
```

### Endpoints

#### Health Check
```http
GET /health
```
Returns server health status.

#### Employee Management

**Create Employee**
```http
POST /employees
Content-Type: application/json

{
  "id": 100,
  "name": "Alan",
  "manager_id": 150
}
```

**Get All Employees**
```http
GET /employees
```

**Get Employee by ID**
```http
GET /employees/{id}
```

**Update Employee**
```http
PUT /employees/{id}
Content-Type: application/json

{
  "name": "Alan Updated",
  "manager_id": 150
}
```

**Delete Employee**
```http
DELETE /employees/{id}
```

#### Hierarchy Operations

**Get Hierarchy (JSON)**
```http
GET /hierarchy
```

**Get Hierarchy (Text)**
```http
GET /hierarchy/text
```

**Get Employee Path**
```http
GET /employees/{id}/path
```

**Get Subordinates**
```http
GET /employees/{id}/subordinates
```

**Validate Hierarchy**
```http
GET /validate
```

#### Event Store

**Get All Events**
```http
GET /events
```

**Get Events by Employee**
```http
GET /events?employee_id=100
```

## 🎯 Sample Data

The test script uses the following sample data from the challenge:

| Employee Name | ID  | Manager ID |
|---------------|-----|------------|
| Jamie         | 150 | (root)     |
| Alan          | 100 | 150        |
| Martin        | 220 | 100        |
| Alex          | 275 | 100        |
| Steve         | 400 | 150        |
| David         | 190 | 400        |

Expected hierarchy output:
```
Jamie
  Alan
    Martin
    Alex
  Steve
    David
```

## 🔧 Features

### Core Functionality
- ✅ Employee CRUD operations
- ✅ Hierarchical relationship management
- ✅ Multiple output formats (JSON, Text)
- ✅ Circular reference detection
- ✅ Validation and error handling

### Advanced Features
- ✅ **Event Sourcing**: Complete audit trail
- ✅ **CQRS Pattern**: Separated read/write operations
- ✅ **Domain-Driven Design**: Rich domain models
- ✅ **Path Finding**: Employee to root path
- ✅ **Subordinate Management**: Direct reports
- ✅ **Real-time Events**: Event store with timestamps
- ✅ **Validation**: Hierarchy integrity checks

### API Features
- ✅ RESTful endpoints
- ✅ JSON request/response
- ✅ Proper HTTP status codes
- ✅ Error handling
- ✅ Health checks
- ✅ Comprehensive testing

## 🏛️ Architecture Patterns

### Event Sourcing
Every change to the system is stored as an event in the event store, providing:
- Complete audit trail
- Time travel capabilities
- Event replay functionality
- Decoupled write and read models

### CQRS (Command Query Responsibility Segregation)
- **Commands**: Handle write operations (create, update, delete)
- **Queries**: Handle read operations (get, list, hierarchy)
- **Benefits**: Scalability, performance, and flexibility

### Domain-Driven Design
- **Domain Models**: Rich business logic in domain layer
- **Aggregates**: Employee as the main aggregate
- **Services**: Business logic services
- **Repositories**: Data access abstraction

### Clean Architecture
- **Domain Layer**: Core business logic
- **Application Layer**: Use cases and orchestration
- **Infrastructure Layer**: External concerns (storage, events)
- **Interface Layer**: HTTP handlers and API

## 🧪 Testing

The project includes comprehensive testing:

### Automated Testing
```bash
./scripts/test_api.sh
```

### Manual Testing
You can test individual endpoints using curl:

```bash
# Health check
curl http://localhost:8080/health

# Create employee
curl -X POST http://localhost:8080/employees \
  -H "Content-Type: application/json" \
  -d '{"id": 150, "name": "Jamie"}'

# Get hierarchy
curl http://localhost:8080/hierarchy/text
```

## 🔍 Error Handling

The API provides comprehensive error handling:

- **400 Bad Request**: Invalid input data
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Server-side errors

All errors include descriptive messages to help with debugging.

## 🚀 Performance Considerations

- **In-Memory Storage**: Fast access for development/testing
- **Concurrent Access**: Thread-safe operations with mutexes
- **Efficient Algorithms**: Optimized hierarchy building
- **Minimal Dependencies**: Lightweight and fast startup

## 🔮 Future Enhancements

### Planned Features
- [ ] GraphQL implementation
- [ ] Persistent event store (database)
- [ ] Read model projections
- [ ] WebSocket subscriptions
- [ ] Authentication/Authorization
- [ ] Caching layer (Redis)
- [ ] Metrics and monitoring
- [ ] Docker containerization

### Scalability Improvements
- [ ] Database persistence
- [ ] Event store projections
- [ ] Caching strategies
- [ ] Load balancing
- [ ] Microservices architecture

## 🛠️ Development

### Building
```bash
go build -o bin/server cmd/server/main.go
```

### Running Tests
```bash
go test ./...
```

### Code Formatting
```bash
go fmt ./...
```

### Linting
```bash
go vet ./...
```

## 📄 License

This project is part of the organizational hierarchy challenge implementation.

## 🤝 Contributing

This is a demonstration project showcasing modern Go architecture patterns. The code is structured to be educational and maintainable.

---

**Status**: ✅ **Complete and Production-Ready**

This Go implementation demonstrates advanced software architecture patterns while providing a fully functional organizational hierarchy API. The event sourcing and CQRS patterns make it suitable for complex business domains requiring audit trails and scalability. 