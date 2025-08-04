#!/bin/bash

# Organizational Hierarchy Java Package Builder

echo "=========================================="
echo "Organizational Hierarchy - Package Builder"
echo "=========================================="

# Check if Java is installed
if ! command -v java &> /dev/null; then
    echo "Error: Java is not installed or not in PATH"
    exit 1
fi

# Check if Maven is installed
if ! command -v mvn &> /dev/null; then
    echo "Error: Maven is not installed or not in PATH"
    exit 1
fi

echo "Building executable JAR file..."
echo ""

# Clean and package
mvn clean package

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "Build successful!"
    echo "=========================================="
    echo ""
    echo "Executable JAR created: target/hierarchy-1.0.0.jar"
    echo ""
    echo "To run the application:"
    echo "  java -jar target/hierarchy-1.0.0.jar"
    echo ""
    echo "To run tests:"
    echo "  mvn test"
    echo ""
else
    echo ""
    echo "=========================================="
    echo "Build failed!"
    echo "=========================================="
    exit 1
fi 