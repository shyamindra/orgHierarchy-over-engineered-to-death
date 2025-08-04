# Organizational Hierarchy - Java Implementation

A Java implementation of the organizational hierarchy challenge with comprehensive validation, error handling, and multiple output formats.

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

This Java implementation provides:
- **Core Logic**: Pure Java implementation focusing on the hierarchy building algorithm
- **In-Memory Storage**: Efficient data structures for managing employee relationships
- **Multiple Output Formats**: JSON, plain text, and HTML hierarchy visualization
- **Comprehensive Validation**: Handles all edge cases mentioned in the challenge
- **Production Ready**: Includes error handling, logging, and comprehensive testing

## Features

- **Employee Management**: Add and manage employee records with hierarchical relationships
- **Hierarchy Building**: Automatic construction of organizational hierarchies from flat data
- **Validation**: Comprehensive validation including circular reference detection
- **Multiple Output Formats**: JSON, HTML, and plain text hierarchy visualization
- **Error Handling**: Robust exception handling with custom exceptions
- **Logging**: Structured logging with SLF4J and Logback
- **Comprehensive Testing**: Unit tests covering all functionality and edge cases
- **Maven Build**: Standard Maven project structure with proper dependency management

## Quick Start

### Prerequisites

- Java 11 or higher
- Maven 3.6 or higher

### Building the Project

1. **Navigate to the Java project**:
   ```bash
   cd java-version
   ```

2. **Build the project**:
   ```bash
   mvn clean compile
   ```

3. **Run the application**:
   ```bash
   mvn exec:java -Dexec.mainClass="com.org.hierarchy.Main"
   ```

4. **Run tests**:
   ```bash
   mvn test
   ```

5. **Create executable JAR**:
   ```bash
   mvn package
   ```

6. **Run the JAR file**:
   ```bash
   java -jar target/hierarchy-1.0.0.jar
   ```

## Usage Examples

### Running the Application

The main application demonstrates the organizational hierarchy functionality:

```bash
mvn exec:java -Dexec.mainClass="com.org.hierarchy.Main"
```

Expected output:
```
==================================================
ORGANIZATIONAL HIERARCHY
==================================================

Hierarchy (Text Format):
------------------------------
Jamie
  Alan
    Martin
    Alex
  Steve
    David

Hierarchy (JSON Format):
------------------------------
[{"id":150,"name":"Jamie","manager_id":null,"subordinates":[...]}]

Hierarchy (HTML Format):
------------------------------
<div class='hierarchy'>
<div class='employee'>
  <span class='name'>Jamie</span>
  <div class='subordinates'>
  ...
  </div>
</div>
</div>
```

### Programmatic Usage

```java
// Create hierarchy service
HierarchyService hierarchyService = new HierarchyService();

// Add employees
hierarchyService.addEmployee(new Employee(100, "Alan", 150));
hierarchyService.addEmployee(new Employee(220, "Martin", 100));
hierarchyService.addEmployee(new Employee(150, "Jamie"));
hierarchyService.addEmployee(new Employee(275, "Alex", 100));
hierarchyService.addEmployee(new Employee(400, "Steve", 150));
hierarchyService.addEmployee(new Employee(190, "David", 400));

// Build hierarchy
hierarchyService.buildHierarchy();

// Get hierarchy in different formats
String textHierarchy = hierarchyService.getHierarchyText();
String jsonHierarchy = hierarchyService.getHierarchyJson();
String htmlHierarchy = hierarchyService.getHierarchyHtml();

// Get specific information
List<Employee> subordinates = hierarchyService.getSubordinates(100);
List<Employee> pathToRoot = hierarchyService.getPathToRoot(190);
```

## Project Structure

```
java-version/
├── src/
│   ├── main/
│   │   ├── java/com/org/hierarchy/
│   │   │   ├── Main.java                 # Main application class
│   │   │   ├── model/
│   │   │   │   └── Employee.java         # Employee data model
│   │   │   ├── service/
│   │   │   │   └── HierarchyService.java # Core hierarchy logic
│   │   │   └── exception/
│   │   │       └── HierarchyException.java # Custom exceptions
│   │   └── resources/
│   │       └── logback.xml               # Logging configuration
│   └── test/
│       └── java/com/org/hierarchy/
│           └── HierarchyServiceTest.java # Comprehensive unit tests
├── pom.xml                               # Maven configuration
└── README.md                             # This file
```

## Features in Detail

### Core Algorithm

The `HierarchyService` implements the core logic for:
- **Data Structure**: Uses HashMap for O(1) employee lookup and ArrayList for subordinates
- **Hierarchy Building**: Two-phase process: add employees, then build relationships
- **Circular Reference Detection**: DFS-based algorithm to detect cycles
- **Edge Case Handling**: Invalid managers, orphaned employees, multiple roots

### Validation & Error Handling

- **Input Validation**: Null checks, duplicate ID detection
- **Business Logic Validation**: Circular reference detection, invalid manager handling
- **Custom Exceptions**: `HierarchyException` for domain-specific errors
- **Graceful Degradation**: Invalid managers become root employees

### Output Formats

- **Text Format**: Indented hierarchical display matching challenge requirements
- **JSON Format**: Structured data for API integration
- **HTML Format**: Visual representation for web display

### Testing

Comprehensive test coverage including:
- **Unit Tests**: All public methods with various scenarios
- **Edge Cases**: Null inputs, circular references, invalid data
- **Integration Tests**: End-to-end hierarchy building and display
- **Challenge Validation**: Ensures output matches expected format

## Configuration

The application uses standard Java logging with Logback:

- **Console Output**: Human-readable logs during development
- **File Output**: Structured logs for production with rotation
- **Log Levels**: Configurable via logback.xml

## Performance Characteristics

- **Time Complexity**: O(n) for hierarchy building, O(1) for employee lookup
- **Space Complexity**: O(n) for storing all employees and relationships
- **Memory Efficient**: Uses references instead of copying data

## Edge Cases Handled

1. **Circular References**: Detects and prevents circular manager relationships
2. **Invalid Managers**: Handles employees with non-existent manager references
3. **Orphaned Employees**: Identifies employees without valid managers
4. **Multiple CEOs**: Supports organizations with multiple root nodes
5. **Empty Organizations**: Gracefully handles organizations with no employees
6. **Duplicate Employees**: Prevents adding employees with duplicate IDs

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite: `mvn test`
6. Submit a pull request

## License

This project is open source and available under the MIT License. 