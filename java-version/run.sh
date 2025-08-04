#!/bin/bash

# Organizational Hierarchy Java CLI Application Runner

echo "=========================================="
echo "Organizational Hierarchy - Java CLI App"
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

echo "Building and running the application..."
echo ""

# Run the application
mvn exec:java -Dexec.mainClass="com.org.hierarchy.Main"

echo ""
echo "=========================================="
echo "Application completed!"
echo "==========================================" 