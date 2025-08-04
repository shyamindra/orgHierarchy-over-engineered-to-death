import pytest
from datetime import datetime
from app.models.employee import Employee
from app.models.schemas import (
    EmployeeCreate, 
    EmployeeUpdate, 
    EmployeeResponse,
    HierarchyNode,
    HierarchyResponse
)


class TestEmployeeModel:
    """Test Employee SQLAlchemy model."""
    
    def test_employee_creation(self):
        """Test creating an employee."""
        employee = Employee(name="John Doe", manager_id=None)
        assert employee.name == "John Doe"
        assert employee.manager_id is None
        assert employee.id is None
    
    def test_employee_with_manager(self):
        """Test creating an employee with a manager."""
        employee = Employee(name="Jane Smith", manager_id=1)
        assert employee.name == "Jane Smith"
        assert employee.manager_id == 1
    
    def test_employee_to_dict(self):
        """Test converting employee to dictionary."""
        employee = Employee(name="Test Employee", manager_id=1)
        employee.id = 1
        employee.created_at = datetime(2023, 1, 1, 12, 0, 0)
        employee.updated_at = datetime(2023, 1, 1, 12, 0, 0)
        
        result = employee.to_dict()
        assert result["id"] == 1
        assert result["name"] == "Test Employee"
        assert result["manager_id"] == 1
        assert "created_at" in result
        assert "updated_at" in result
    
    def test_employee_repr(self):
        """Test employee string representation."""
        employee = Employee(name="Test Employee", manager_id=1)
        employee.id = 1
        repr_str = repr(employee)
        assert "Employee" in repr_str
        assert "Test Employee" in repr_str
        assert "1" in repr_str


class TestEmployeeSchemas:
    """Test Pydantic schemas."""
    
    def test_employee_create_valid(self):
        """Test valid employee creation schema."""
        data = {"name": "John Doe", "manager_id": None}
        employee = EmployeeCreate(**data)
        assert employee.name == "John Doe"
        assert employee.manager_id is None
    
    def test_employee_create_with_manager(self):
        """Test employee creation with manager."""
        data = {"name": "Jane Smith", "manager_id": 1}
        employee = EmployeeCreate(**data)
        assert employee.name == "Jane Smith"
        assert employee.manager_id == 1
    
    def test_employee_create_invalid_name(self):
        """Test employee creation with invalid name."""
        with pytest.raises(ValueError):
            EmployeeCreate(name="", manager_id=None)
    
    def test_employee_update_partial(self):
        """Test partial employee update."""
        data = {"name": "Updated Name"}
        update = EmployeeUpdate(**data)
        assert update.name == "Updated Name"
        assert update.manager_id is None
    
    def test_employee_response(self):
        """Test employee response schema."""
        data = {
            "id": 1,
            "name": "John Doe",
            "manager_id": None,
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
        response = EmployeeResponse(**data)
        assert response.id == 1
        assert response.name == "John Doe"


class TestHierarchySchemas:
    """Test hierarchy-related schemas."""
    
    def test_hierarchy_node(self):
        """Test hierarchy node schema."""
        node = HierarchyNode(
            id=1,
            name="CEO",
            manager_id=None,
            level=0,
            children=[]
        )
        assert node.id == 1
        assert node.name == "CEO"
        assert node.level == 0
        assert len(node.children) == 0
    
    def test_hierarchy_node_with_children(self):
        """Test hierarchy node with children."""
        child = HierarchyNode(
            id=2,
            name="Manager",
            manager_id=1,
            level=1,
            children=[]
        )
        parent = HierarchyNode(
            id=1,
            name="CEO",
            manager_id=None,
            level=0,
            children=[child]
        )
        assert len(parent.children) == 1
        assert parent.children[0].name == "Manager"
    
    def test_hierarchy_response(self):
        """Test hierarchy response schema."""
        root_node = HierarchyNode(
            id=1,
            name="CEO",
            manager_id=None,
            level=0,
            children=[]
        )
        response = HierarchyResponse(
            root_nodes=[root_node],
            total_employees=1,
            orphaned_employees=[],
            circular_references=[]
        )
        assert len(response.root_nodes) == 1
        assert response.total_employees == 1
        assert len(response.orphaned_employees) == 0
        assert len(response.circular_references) == 0 