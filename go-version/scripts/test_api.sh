#!/bin/bash

# Go Organizational Hierarchy API Test Script
# This script tests the complete API functionality

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
BASE_URL="http://localhost:8080"
SERVER_PID=""

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Function to check if server is running
check_server() {
    if curl -s "$BASE_URL/health" > /dev/null 2>&1; then
        return 0
    else
        return 1
    fi
}

# Function to start server
start_server() {
    print_status "Starting Go server..."
    
    # Build the application
    print_status "Building application..."
    cd "$(dirname "$0")/.."
    go build -o bin/server cmd/server/main.go
    
    # Start server in background
    ./bin/server &
    SERVER_PID=$!
    
    # Wait for server to start
    print_status "Waiting for server to start..."
    for i in {1..30}; do
        if check_server; then
            print_success "Server started successfully!"
            return 0
        fi
        sleep 1
    done
    
    print_error "Server failed to start within 30 seconds"
    return 1
}

# Function to stop server
stop_server() {
    if [ ! -z "$SERVER_PID" ]; then
        print_status "Stopping server (PID: $SERVER_PID)..."
        kill $SERVER_PID 2>/dev/null || true
        wait $SERVER_PID 2>/dev/null || true
        print_success "Server stopped"
    fi
}

# Function to make HTTP requests
make_request() {
    local method=$1
    local endpoint=$2
    local data=$3
    local expected_status=$4
    
    local url="$BASE_URL$endpoint"
    local response=""
    local status_code=""
    
    if [ "$method" = "GET" ]; then
        response=$(curl -s -w "%{http_code}" "$url")
    elif [ "$method" = "POST" ]; then
        response=$(curl -s -w "%{http_code}" -X POST -H "Content-Type: application/json" -d "$data" "$url")
    elif [ "$method" = "PUT" ]; then
        response=$(curl -s -w "%{http_code}" -X PUT -H "Content-Type: application/json" -d "$data" "$url")
    elif [ "$method" = "DELETE" ]; then
        response=$(curl -s -w "%{http_code}" -X DELETE "$url")
    fi
    
    # Extract status code (last line)
    status_code=$(echo "$response" | tail -n1)
    # Extract response body (all but last line)
    response_body=$(echo "$response" | head -n -1)
    
    if [ "$status_code" = "$expected_status" ]; then
        print_success "$method $endpoint - Status: $status_code"
        echo "$response_body" | jq . 2>/dev/null || echo "$response_body"
    else
        print_error "$method $endpoint - Expected: $expected_status, Got: $status_code"
        echo "$response_body"
        return 1
    fi
}

# Function to test health endpoint
test_health() {
    print_status "Testing health endpoint..."
    make_request "GET" "/health" "" "200"
}

# Function to test employee creation
test_create_employees() {
    print_status "Testing employee creation..."
    
    # Create Jamie (root employee)
    make_request "POST" "/employees" '{"id": 150, "name": "Jamie"}' "201"
    
    # Create Alan (reports to Jamie)
    make_request "POST" "/employees" '{"id": 100, "name": "Alan", "manager_id": 150}' "201"
    
    # Create Martin (reports to Alan)
    make_request "POST" "/employees" '{"id": 220, "name": "Martin", "manager_id": 100}' "201"
    
    # Create Alex (reports to Alan)
    make_request "POST" "/employees" '{"id": 275, "name": "Alex", "manager_id": 100}' "201"
    
    # Create Steve (reports to Jamie)
    make_request "POST" "/employees" '{"id": 400, "name": "Steve", "manager_id": 150}' "201"
    
    # Create David (reports to Steve)
    make_request "POST" "/employees" '{"id": 190, "name": "David", "manager_id": 400}' "201"
}

# Function to test getting all employees
test_get_all_employees() {
    print_status "Testing get all employees..."
    make_request "GET" "/employees" "" "200"
}

# Function to test getting individual employee
test_get_employee() {
    print_status "Testing get individual employee..."
    make_request "GET" "/employees/100" "" "200"
}

# Function to test hierarchy endpoints
test_hierarchy() {
    print_status "Testing hierarchy endpoints..."
    
    # Test JSON hierarchy
    print_status "Testing JSON hierarchy..."
    make_request "GET" "/hierarchy" "" "200"
    
    # Test text hierarchy
    print_status "Testing text hierarchy..."
    response=$(curl -s "$BASE_URL/hierarchy/text")
    if [ $? -eq 0 ]; then
        print_success "GET /hierarchy/text - Status: 200"
        echo "$response"
    else
        print_error "GET /hierarchy/text failed"
        return 1
    fi
}

# Function to test employee path
test_employee_path() {
    print_status "Testing employee path..."
    make_request "GET" "/employees/190/path" "" "200"
}

# Function to test subordinates
test_subordinates() {
    print_status "Testing subordinates..."
    make_request "GET" "/employees/100/subordinates" "" "200"
}

# Function to test validation
test_validation() {
    print_status "Testing hierarchy validation..."
    make_request "GET" "/validate" "" "200"
}

# Function to test events
test_events() {
    print_status "Testing events..."
    make_request "GET" "/events" "" "200"
}

# Function to test update employee
test_update_employee() {
    print_status "Testing employee update..."
    make_request "PUT" "/employees/100" '{"name": "Alan Updated"}' "200"
}

# Function to test error cases
test_error_cases() {
    print_status "Testing error cases..."
    
    # Test creating employee with invalid data
    make_request "POST" "/employees" '{"id": 999, "name": ""}' "400"
    
    # Test getting non-existent employee
    make_request "GET" "/employees/999" "" "404"
    
    # Test creating employee with non-existent manager
    make_request "POST" "/employees" '{"id": 888, "name": "Test", "manager_id": 999}' "400"
}

# Function to test delete employee
test_delete_employee() {
    print_status "Testing employee deletion..."
    
    # Try to delete employee with subordinates (should fail)
    make_request "DELETE" "/employees/100" "" "400"
    
    # Delete employee without subordinates (should succeed)
    make_request "DELETE" "/employees/190" "" "204"
}

# Main test function
run_tests() {
    print_status "Starting API tests..."
    
    # Test health endpoint
    test_health
    
    # Test employee creation
    test_create_employees
    
    # Test getting employees
    test_get_all_employees
    test_get_employee
    
    # Test hierarchy
    test_hierarchy
    test_employee_path
    test_subordinates
    
    # Test validation
    test_validation
    
    # Test events
    test_events
    
    # Test update
    test_update_employee
    
    # Test error cases
    test_error_cases
    
    # Test delete
    test_delete_employee
    
    print_success "All tests completed successfully!"
}

# Cleanup function
cleanup() {
    stop_server
    rm -f bin/server
}

# Set up trap to cleanup on exit
trap cleanup EXIT

# Check if jq is installed
if ! command -v jq &> /dev/null; then
    print_warning "jq is not installed. JSON responses will not be formatted."
fi

# Check if curl is installed
if ! command -v curl &> /dev/null; then
    print_error "curl is required but not installed."
    exit 1
fi

# Main execution
main() {
    print_status "Go Organizational Hierarchy API Test"
    print_status "====================================="
    
    # Start server
    if ! start_server; then
        print_error "Failed to start server"
        exit 1
    fi
    
    # Run tests
    if run_tests; then
        print_success "All tests passed!"
        exit 0
    else
        print_error "Some tests failed!"
        exit 1
    fi
}

# Run main function
main
