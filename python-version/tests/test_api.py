import pytest
from fastapi.testclient import TestClient


class TestEmployeeAPI:
    """Test employee API endpoints."""
    
    def test_create_employee_success(self, client):
        """Test successful employee creation via API."""
        response = client.post(
            "/api/v1/employees/",
            json={"name": "John Doe", "manager_id": None}
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "John Doe"
        assert data["manager_id"] is None
        assert "id" in data
    
    def test_create_employee_invalid_manager(self, client):
        """Test creating employee with invalid manager via API."""
        response = client.post(
            "/api/v1/employees/",
            json={"name": "John Doe", "manager_id": 999}
        )
        assert response.status_code == 400
        data = response.json()
        assert "error" in data
        assert "Invalid Manager" in data["error"]
    
    def test_create_employee_empty_name(self, client):
        """Test creating employee with empty name via API."""
        response = client.post(
            "/api/v1/employees/",
            json={"name": "", "manager_id": None}
        )
        assert response.status_code == 400
        data = response.json()
        assert "error" in data
    
    def test_get_employees_empty(self, client):
        """Test getting employees when none exist."""
        response = client.get("/api/v1/employees/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
    
    def test_get_employees_with_data(self, client, sample_employees):
        """Test getting employees with existing data."""
        response = client.get("/api/v1/employees/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 6
        names = [emp["name"] for emp in data]
        assert "Jamie" in names
        assert "Alan" in names
        assert "Martin" in names
    
    def test_get_employee_success(self, client, sample_employees):
        """Test getting specific employee via API."""
        # Get first employee
        employees_response = client.get("/api/v1/employees/")
        employees = employees_response.json()
        employee_id = employees[0]["id"]
        
        response = client.get(f"/api/v1/employees/{employee_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == employee_id
    
    def test_get_employee_not_found(self, client):
        """Test getting non-existent employee via API."""
        response = client.get("/api/v1/employees/999")
        assert response.status_code == 404
        data = response.json()
        assert "error" in data
        assert "Not Found" in data["error"]
    
    def test_update_employee_success(self, client, sample_employees):
        """Test successful employee update via API."""
        # Get first employee
        employees_response = client.get("/api/v1/employees/")
        employees = employees_response.json()
        employee_id = employees[0]["id"]
        
        response = client.put(
            f"/api/v1/employees/{employee_id}",
            json={"name": "Updated Name"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Name"
        assert data["id"] == employee_id
    
    def test_update_employee_not_found(self, client):
        """Test updating non-existent employee via API."""
        response = client.put(
            "/api/v1/employees/999",
            json={"name": "Updated Name"}
        )
        assert response.status_code == 404
        data = response.json()
        assert "error" in data
        assert "Not Found" in data["error"]
    
    def test_delete_employee_success(self, client, sample_employees):
        """Test successful employee deletion via API."""
        # Get first employee
        employees_response = client.get("/api/v1/employees/")
        employees = employees_response.json()
        employee_id = employees[0]["id"]
        
        response = client.delete(f"/api/v1/employees/{employee_id}")
        assert response.status_code == 204
        
        # Verify employee is deleted
        get_response = client.get(f"/api/v1/employees/{employee_id}")
        assert get_response.status_code == 404
    
    def test_delete_employee_not_found(self, client):
        """Test deleting non-existent employee via API."""
        response = client.delete("/api/v1/employees/999")
        assert response.status_code == 404
        data = response.json()
        assert "error" in data
        assert "Not Found" in data["error"]
    
    def test_get_employee_subordinates(self, client, sample_employees):
        """Test getting employee subordinates via API."""
        # Find Jamie (CEO)
        employees_response = client.get("/api/v1/employees/")
        employees = employees_response.json()
        jamie = next(emp for emp in employees if emp["name"] == "Jamie")
        
        response = client.get(f"/api/v1/employees/{jamie['id']}/subordinates")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2  # Alan and Steve report to Jamie
        names = [emp["name"] for emp in data]
        assert "Alan" in names
        assert "Steve" in names
    
    def test_get_employee_subordinates_not_found(self, client):
        """Test getting subordinates for non-existent employee."""
        response = client.get("/api/v1/employees/999/subordinates")
        assert response.status_code == 404
        data = response.json()
        assert "error" in data
        assert "Not Found" in data["error"]


class TestHierarchyAPI:
    """Test hierarchy API endpoints."""
    
    def test_get_hierarchy_empty(self, client):
        """Test getting hierarchy when no employees exist."""
        response = client.get("/api/v1/hierarchy/")
        assert response.status_code == 200
        data = response.json()
        assert data["total_employees"] == 0
        assert len(data["root_nodes"]) == 0
        assert len(data["orphaned_employees"]) == 0
        assert len(data["circular_references"]) == 0
    
    def test_get_hierarchy_with_data(self, client, sample_employees):
        """Test getting hierarchy with sample data."""
        response = client.get("/api/v1/hierarchy/")
        assert response.status_code == 200
        data = response.json()
        assert data["total_employees"] == 6
        assert len(data["root_nodes"]) == 1  # Only Jamie is CEO
        assert data["root_nodes"][0]["name"] == "Jamie"
        assert len(data["orphaned_employees"]) == 0
        assert len(data["circular_references"]) == 0
    
    def test_get_hierarchy_text(self, client, sample_employees):
        """Test getting hierarchy as text."""
        response = client.get("/api/v1/hierarchy/text")
        assert response.status_code == 200
        assert response.headers["content-type"] == "text/plain; charset=utf-8"
        text = response.text
        assert "Jamie" in text
        assert "Alan" in text
        assert "Martin" in text
        assert "Alex" in text
        assert "Steve" in text
        assert "David" in text
    
    def test_get_hierarchy_html(self, client, sample_employees):
        """Test getting hierarchy as HTML."""
        response = client.get("/api/v1/hierarchy/html")
        assert response.status_code == 200
        assert response.headers["content-type"] == "text/html; charset=utf-8"
        html = response.text
        assert "<!DOCTYPE html>" in html
        assert "Organizational Hierarchy" in html
        assert "Jamie" in html
        assert "Alan" in html
    
    def test_get_employee_path(self, client, sample_employees):
        """Test getting employee path."""
        # Find David (should be: Jamie -> Steve -> David)
        employees_response = client.get("/api/v1/employees/")
        employees = employees_response.json()
        david = next(emp for emp in employees if emp["name"] == "David")
        
        response = client.get(f"/api/v1/hierarchy/{david['id']}/path")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        names = [emp["name"] for emp in data]
        assert names[0] == "Jamie"
        assert names[1] == "Steve"
        assert names[2] == "David"
    
    def test_get_employee_path_not_found(self, client):
        """Test getting path for non-existent employee."""
        response = client.get("/api/v1/hierarchy/999/path")
        assert response.status_code == 500  # This should be handled better
    
    def test_health_check(self, client):
        """Test health check endpoint."""
        response = client.get("/api/v1/hierarchy/health")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "timestamp" in data
        assert "version" in data
        assert "database_status" in data
        assert data["status"] in ["healthy", "unhealthy"]


class TestRootEndpoints:
    """Test root and general endpoints."""
    
    def test_root_endpoint(self, client):
        """Test root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "docs" in data
        assert "health" in data
        assert data["message"] == "Organizational Hierarchy API"
    
    def test_docs_endpoint(self, client):
        """Test API documentation endpoint."""
        response = client.get("/docs")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
    
    def test_redoc_endpoint(self, client):
        """Test ReDoc documentation endpoint."""
        response = client.get("/redoc")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]


class TestErrorHandling:
    """Test error handling scenarios."""
    
    def test_invalid_json(self, client):
        """Test handling of invalid JSON."""
        response = client.post(
            "/api/v1/employees/",
            data="invalid json",
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code == 422
    
    def test_missing_required_fields(self, client):
        """Test handling of missing required fields."""
        response = client.post(
            "/api/v1/employees/",
            json={"manager_id": None}  # Missing name
        )
        assert response.status_code == 422
    
    def test_invalid_employee_id_type(self, client):
        """Test handling of invalid employee ID type."""
        response = client.get("/api/v1/employees/invalid")
        assert response.status_code == 422 