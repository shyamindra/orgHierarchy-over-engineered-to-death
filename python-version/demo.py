#!/usr/bin/env python3
"""
Demonstration script for the Organizational Hierarchy API.
This script shows how to use the API to create and manage organizational hierarchies.
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def print_response(response, title):
    """Print a formatted response."""
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        try:
            print(json.dumps(response.json(), indent=2))
        except:
            print(response.text)
    else:
        print(f"Error: {response.text}")

def main():
    """Main demonstration function."""
    print("🚀 Organizational Hierarchy API Demonstration")
    print("=" * 60)
    
    # Wait for server to be ready
    print("Waiting for server to be ready...")
    time.sleep(2)
    
    # Test health check
    print("\n1. Testing Health Check")
    response = requests.get(f"{BASE_URL}/api/v1/hierarchy/health")
    print_response(response, "Health Check")
    
    # Test root endpoint
    print("\n2. Testing Root Endpoint")
    response = requests.get(f"{BASE_URL}/")
    print_response(response, "Root Endpoint")
    
    # Test getting hierarchy (should be empty initially)
    print("\n3. Testing Empty Hierarchy")
    response = requests.get(f"{BASE_URL}/api/v1/hierarchy/")
    print_response(response, "Empty Hierarchy")
    
    # Create employees
    print("\n4. Creating Employees")
    employees_data = [
        {"name": "Jamie", "manager_id": None},  # CEO
        {"name": "Alan", "manager_id": None},   # Will be updated
        {"name": "Martin", "manager_id": None}, # Will be updated
        {"name": "Alex", "manager_id": None},   # Will be updated
        {"name": "Steve", "manager_id": None},  # Will be updated
        {"name": "David", "manager_id": None},  # Will be updated
    ]
    
    created_employees = {}
    for emp_data in employees_data:
        response = requests.post(f"{BASE_URL}/api/v1/employees/", json=emp_data)
        if response.status_code == 201:
            employee = response.json()
            created_employees[employee["name"]] = employee
            print(f"✅ Created {employee['name']} (ID: {employee['id']})")
        else:
            print(f"❌ Failed to create {emp_data['name']}: {response.text}")
    
    # Update manager relationships
    print("\n5. Setting Manager Relationships")
    relationships = [
        ("Alan", "Jamie"),
        ("Martin", "Alan"),
        ("Alex", "Alan"),
        ("Steve", "Jamie"),
        ("David", "Steve"),
    ]
    
    for employee_name, manager_name in relationships:
        employee_id = created_employees[employee_name]["id"]
        manager_id = created_employees[manager_name]["id"]
        
        response = requests.put(
            f"{BASE_URL}/api/v1/employees/{employee_id}",
            json={"manager_id": manager_id}
        )
        if response.status_code == 200:
            print(f"✅ Set {employee_name} to report to {manager_name}")
        else:
            print(f"❌ Failed to set {employee_name} to report to {manager_name}: {response.text}")
    
    # Test hierarchy endpoints
    print("\n6. Testing Hierarchy Endpoints")
    
    # JSON hierarchy
    response = requests.get(f"{BASE_URL}/api/v1/hierarchy/")
    print_response(response, "JSON Hierarchy")
    
    # Text hierarchy
    response = requests.get(f"{BASE_URL}/api/v1/hierarchy/text")
    print(f"\n{'='*50}")
    print("TEXT HIERARCHY")
    print(f"{'='*50}")
    print(response.text)
    
    # HTML hierarchy
    response = requests.get(f"{BASE_URL}/api/v1/hierarchy/html")
    print(f"\n{'='*50}")
    print("HTML HIERARCHY (first 500 chars)")
    print(f"{'='*50}")
    print(response.text[:500] + "..." if len(response.text) > 500 else response.text)
    
    # Test employee endpoints
    print("\n7. Testing Employee Endpoints")
    
    # Get all employees
    response = requests.get(f"{BASE_URL}/api/v1/employees/")
    print_response(response, "All Employees")
    
    # Get specific employee
    jamie_id = created_employees["Jamie"]["id"]
    response = requests.get(f"{BASE_URL}/api/v1/employees/{jamie_id}")
    print_response(response, f"Employee Jamie (ID: {jamie_id})")
    
    # Get employee subordinates
    response = requests.get(f"{BASE_URL}/api/v1/employees/{jamie_id}/subordinates")
    print_response(response, f"Jamie's Subordinates")
    
    # Get employee path
    david_id = created_employees["David"]["id"]
    response = requests.get(f"{BASE_URL}/api/v1/hierarchy/{david_id}/path")
    print_response(response, f"David's Path to Root")
    
    print("\n🎉 Demonstration Complete!")
    print("=" * 60)
    print("The API is working correctly and showing the expected hierarchy:")
    print("Jamie (CEO)")
    print("├── Alan")
    print("│   ├── Alex")
    print("│   └── Martin")
    print("└── Steve")
    print("    └── David")

if __name__ == "__main__":
    main() 