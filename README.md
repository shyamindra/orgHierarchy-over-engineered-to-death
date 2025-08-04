# Organizational Hierarchy Challenge

This repository contains implementations of the organizational hierarchy coding challenge in three different languages and architectural patterns.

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

## Implementations

### 🐍 Python Implementation (`python-version/`)

A production-ready REST API built with FastAPI that provides:

- **RESTful API**: Full CRUD operations for employee management
- **Database Storage**: SQLite with SQLAlchemy ORM
- **Multiple Output Formats**: JSON, HTML, and plain text hierarchy visualization
- **Production Features**: Docker support, comprehensive testing, API documentation
- **Advanced Features**: Health checks, structured logging, validation

**Quick Start:**
```bash
cd python-version
docker-compose up --build
```

**Features:**
- Full REST API with Swagger documentation
- Database persistence
- Docker containerization
- Comprehensive test suite
- Production-ready logging and error handling

### ☕ Java Implementation (`java-version/`)

A focused Java implementation emphasizing the core algorithm:

- **Core Logic**: Pure Java implementation focusing on hierarchy building
- **In-Memory Storage**: Efficient data structures for employee relationships
- **Multiple Output Formats**: JSON, HTML, and plain text visualization
- **Comprehensive Testing**: Unit tests covering all scenarios and edge cases
- **Maven Build**: Standard Java project structure

**Quick Start:**
```bash
cd java-version
mvn clean compile
mvn exec:java -Dexec.mainClass="com.org.hierarchy.Main"
```

**Features:**
- Efficient in-memory data structures
- Circular reference detection
- Comprehensive validation
- Multiple output formats
- Extensive unit testing

### 🚀 Go Implementation (`go-version/`)

A cutting-edge implementation featuring advanced architectural patterns:

- **GraphQL + Event Sourced CQRS**: Modern architecture with separated read/write operations
- **Event Sourcing**: Complete audit trail of all organizational changes
- **Domain-Driven Design**: Clean, maintainable code with clear boundaries
- **Real-time Capabilities**: GraphQL subscriptions for live updates
- **Time Travel**: View organizational structure at any point in history

**Quick Start:**
```bash
cd go-version
go mod tidy
go run cmd/server/main.go
```

**Features:**
- Event sourcing with complete audit trail
- CQRS pattern for optimal performance
- GraphQL API with real-time subscriptions
- Multiple output formats (JSON, text, HTML)
- Time travel and event replay capabilities
- Domain-driven design architecture

## Comparison

| Feature | Python (FastAPI) | Java (Core) | Go (GraphQL + CQRS) |
|---------|------------------|-------------|---------------------|
| **Approach** | Production REST API | Core algorithm focus | Modern architecture |
| **Storage** | SQLite database | In-memory structures | Event store |
| **Output** | JSON, HTML, Text | JSON, HTML, Text | JSON, HTML, Text |
| **Architecture** | REST API | CLI application | GraphQL + Event Sourcing |
| **Real-time** | No | No | GraphQL subscriptions |
| **Audit Trail** | Basic logging | No | Complete event history |
| **Validation** | Pydantic schemas | Custom validation |
| **Testing** | API + Unit tests | Comprehensive unit tests |
| **Deployment** | Docker container | JAR file |
| **Complexity** | Full-stack application | Algorithm-focused |

## Common Features

Both implementations provide:

✅ **Core Algorithm**: Converting flat employee data to hierarchical structure  
✅ **Multiple Output Formats**: Text, JSON, and HTML visualization  
✅ **Edge Case Handling**: Circular references, invalid managers, orphaned employees  
✅ **Validation**: Comprehensive input and business logic validation  
✅ **Testing**: Extensive test coverage for all scenarios  
✅ **Error Handling**: Robust exception handling with custom exceptions  
✅ **Logging**: Structured logging for debugging and monitoring  

## Getting Started

Choose your preferred implementation:

- **For API/Web Development**: Use the Python FastAPI version
- **For Algorithm Study**: Use the Java core implementation
- **For Learning**: Study both to understand different approaches

Each implementation includes detailed documentation in its respective README file.

## Project Structure

```
org-hierarchy/
├── python-version/          # FastAPI REST API implementation
│   ├── app/                # FastAPI application
│   ├── tests/              # Test suite
│   ├── requirements.txt    # Python dependencies
│   ├── Dockerfile          # Container configuration
│   └── README.md           # Python implementation docs
├── java-version/           # Java core implementation
│   ├── src/                # Java source code
│   ├── pom.xml             # Maven configuration
│   └── README.md           # Java implementation docs
└── README.md               # This file
```

## Contributing

Both implementations are open source and welcome contributions. Please refer to the specific README files in each implementation directory for contribution guidelines.

## License

This project is open source and available under the MIT License. 