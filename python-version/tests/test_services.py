import pytest
from app.models.schemas import EmployeeCreate, EmployeeUpdate
from app.utils.exceptions import (
    EmployeeNotFoundError,
    ValidationError,
    InvalidManagerError,
    CircularReferenceError
)


class TestEmployeeService:
    """Test EmployeeService class."""
    
    def test_create_employee_success(self, employee_service):
        """Test successful employee creation."""
        employee_data = EmployeeCreate(name="John Doe", manager_id=None)
        employee = employee_service.create_employee(employee_data)
        
        assert employee.name == "John Doe"
        assert employee.manager_id is None
        assert employee.id is not None
    
    def test_create_employee_with_manager(self, employee_service):
        """Test creating employee with valid manager."""
        # Create manager first
        manager_data = EmployeeCreate(name="Manager", manager_id=None)
        manager = employee_service.create_employee(manager_data)
        
        # Create employee with manager
        employee_data = EmployeeCreate(name="Employee", manager_id=manager.id)
        employee = employee_service.create_employee(employee_data)
        
        assert employee.manager_id == manager.id
    
    def test_create_employee_invalid_manager(self, employee_service):
        """Test creating employee with invalid manager."""
        employee_data = EmployeeCreate(name="Employee", manager_id=999)
        
        with pytest.raises(InvalidManagerError):
            employee_service.create_employee(employee_data)
    
    def test_create_employee_empty_name(self, employee_service):
        """Test creating employee with empty name."""
        employee_data = EmployeeCreate(name="", manager_id=None)
        
        with pytest.raises(ValidationError):
            employee_service.create_employee(employee_data)
    
    def test_get_employee_success(self, employee_service):
        """Test getting employee by ID."""
        # Create employee first
        employee_data = EmployeeCreate(name="John Doe", manager_id=None)
        created_employee = employee_service.create_employee(employee_data)
        
        # Get employee
        employee = employee_service.get_employee(created_employee.id)
        assert employee.id == created_employee.id
        assert employee.name == "John Doe"
    
    def test_get_employee_not_found(self, employee_service):
        """Test getting non-existent employee."""
        with pytest.raises(EmployeeNotFoundError):
            employee_service.get_employee(999)
    
    def test_get_all_employees(self, employee_service):
        """Test getting all employees."""
        # Create multiple employees
        emp1 = employee_service.create_employee(EmployeeCreate(name="Emp1", manager_id=None))
        emp2 = employee_service.create_employee(EmployeeCreate(name="Emp2", manager_id=None))
        
        employees = employee_service.get_all_employees()
        assert len(employees) >= 2
        names = [emp.name for emp in employees]
        assert "Emp1" in names
        assert "Emp2" in names
    
    def test_update_employee_success(self, employee_service):
        """Test successful employee update."""
        # Create employee
        employee_data = EmployeeCreate(name="Original Name", manager_id=None)
        employee = employee_service.create_employee(employee_data)
        
        # Update employee
        update_data = EmployeeUpdate(name="Updated Name")
        updated_employee = employee_service.update_employee(employee.id, update_data)
        
        assert updated_employee.name == "Updated Name"
        assert updated_employee.id == employee.id
    
    def test_update_employee_not_found(self, employee_service):
        """Test updating non-existent employee."""
        update_data = EmployeeUpdate(name="Updated Name")
        
        with pytest.raises(EmployeeNotFoundError):
            employee_service.update_employee(999, update_data)
    
    def test_delete_employee_success(self, employee_service):
        """Test successful employee deletion."""
        # Create employee
        employee_data = EmployeeCreate(name="To Delete", manager_id=None)
        employee = employee_service.create_employee(employee_data)
        
        # Delete employee
        result = employee_service.delete_employee(employee.id)
        assert result is True
        
        # Verify employee is deleted
        with pytest.raises(EmployeeNotFoundError):
            employee_service.get_employee(employee.id)
    
    def test_delete_employee_with_subordinates(self, employee_service):
        """Test deleting employee with subordinates."""
        # Create manager
        manager = employee_service.create_employee(EmployeeCreate(name="Manager", manager_id=None))
        
        # Create subordinates
        emp1 = employee_service.create_employee(EmployeeCreate(name="Emp1", manager_id=manager.id))
        emp2 = employee_service.create_employee(EmployeeCreate(name="Emp2", manager_id=manager.id))
        
        # Delete manager
        employee_service.delete_employee(manager.id)
        
        # Verify subordinates still exist but have no manager
        emp1_updated = employee_service.get_employee(emp1.id)
        emp2_updated = employee_service.get_employee(emp2.id)
        assert emp1_updated.manager_id is None
        assert emp2_updated.manager_id is None
    
    def test_get_employees_by_manager(self, employee_service):
        """Test getting employees by manager."""
        # Create manager
        manager = employee_service.create_employee(EmployeeCreate(name="Manager", manager_id=None))
        
        # Create subordinates
        emp1 = employee_service.create_employee(EmployeeCreate(name="Emp1", manager_id=manager.id))
        emp2 = employee_service.create_employee(EmployeeCreate(name="Emp2", manager_id=manager.id))
        
        # Get subordinates
        subordinates = employee_service.get_employees_by_manager(manager.id)
        assert len(subordinates) == 2
        names = [emp.name for emp in subordinates]
        assert "Emp1" in names
        assert "Emp2" in names
    
    def test_get_root_employees(self, employee_service):
        """Test getting root employees (no manager)."""
        # Create root employees
        emp1 = employee_service.create_employee(EmployeeCreate(name="Root1", manager_id=None))
        emp2 = employee_service.create_employee(EmployeeCreate(name="Root2", manager_id=None))
        
        # Create non-root employee
        manager = employee_service.create_employee(EmployeeCreate(name="Manager", manager_id=None))
        emp3 = employee_service.create_employee(EmployeeCreate(name="Emp3", manager_id=manager.id))
        
        # Get root employees
        root_employees = employee_service.get_root_employees()
        names = [emp.name for emp in root_employees]
        assert "Root1" in names
        assert "Root2" in names
        assert "Manager" in names
        assert "Emp3" not in names


class TestValidationService:
    """Test ValidationService class."""
    
    def test_validate_employee_data_valid(self, validation_service):
        """Test valid employee data validation."""
        validation_service.validate_employee_data("John Doe", None)
        # Should not raise any exception
    
    def test_validate_employee_data_empty_name(self, validation_service):
        """Test validation with empty name."""
        with pytest.raises(ValidationError):
            validation_service.validate_employee_data("", None)
    
    def test_validate_employee_data_whitespace_name(self, validation_service):
        """Test validation with whitespace-only name."""
        with pytest.raises(ValidationError):
            validation_service.validate_employee_data("   ", None)
    
    def test_validate_manager_exists_valid(self, validation_service):
        """Test valid manager validation."""
        # Create manager first
        from app.models.employee import Employee
        manager = Employee(name="Manager", manager_id=None)
        validation_service.db.add(manager)
        validation_service.db.commit()
        
        validation_service._validate_manager_exists(manager.id)
        # Should not raise any exception
    
    def test_validate_manager_exists_invalid(self, validation_service):
        """Test invalid manager validation."""
        with pytest.raises(InvalidManagerError):
            validation_service._validate_manager_exists(999)
    
    def test_detect_circular_references_none(self, validation_service):
        """Test circular reference detection with no references."""
        refs = validation_service.detect_circular_references(1, None)
        assert len(refs) == 0
    
    def test_detect_circular_references_simple(self, validation_service):
        """Test simple circular reference detection."""
        # Create employees
        from app.models.employee import Employee
        emp1 = Employee(name="Emp1", manager_id=None)
        emp2 = Employee(name="Emp2", manager_id=emp1.id)
        validation_service.db.add(emp1)
        validation_service.db.add(emp2)
        validation_service.db.commit()
        
        # Try to create circular reference
        refs = validation_service.detect_circular_references(emp1.id, emp2.id)
        assert len(refs) > 0
    
    def test_validate_hierarchy_integrity_clean(self, validation_service):
        """Test hierarchy integrity validation with clean data."""
        # Create valid hierarchy
        from app.models.employee import Employee
        emp1 = Employee(name="Emp1", manager_id=None)
        emp2 = Employee(name="Emp2", manager_id=emp1.id)
        validation_service.db.add(emp1)
        validation_service.db.add(emp2)
        validation_service.db.commit()
        
        orphaned, circular_refs = validation_service.validate_hierarchy_integrity()
        assert len(orphaned) == 0
        assert len(circular_refs) == 0
    
    def test_validate_hierarchy_integrity_orphaned(self, validation_service):
        """Test hierarchy integrity with orphaned employees."""
        # Create employee with invalid manager
        from app.models.employee import Employee
        emp = Employee(name="Orphaned", manager_id=999)
        validation_service.db.add(emp)
        validation_service.db.commit()
        
        orphaned, circular_refs = validation_service.validate_hierarchy_integrity()
        assert len(orphaned) == 1
        assert orphaned[0].name == "Orphaned"
        assert len(circular_refs) == 0


class TestHierarchyService:
    """Test HierarchyService class."""
    
    def test_build_hierarchy_simple(self, hierarchy_service):
        """Test building simple hierarchy."""
        # Create simple hierarchy
        from app.models.employee import Employee
        ceo = Employee(name="CEO", manager_id=None)
        manager = Employee(name="Manager", manager_id=ceo.id)
        employee = Employee(name="Employee", manager_id=manager.id)
        
        hierarchy_service.db.add(ceo)
        hierarchy_service.db.add(manager)
        hierarchy_service.db.add(employee)
        hierarchy_service.db.commit()
        
        hierarchy = hierarchy_service.build_hierarchy()
        assert hierarchy.total_employees == 3
        assert len(hierarchy.root_nodes) == 1
        assert hierarchy.root_nodes[0].name == "CEO"
        assert len(hierarchy.root_nodes[0].children) == 1
        assert hierarchy.root_nodes[0].children[0].name == "Manager"
    
    def test_build_hierarchy_multiple_roots(self, hierarchy_service):
        """Test building hierarchy with multiple root nodes."""
        # Create multiple CEOs
        from app.models.employee import Employee
        ceo1 = Employee(name="CEO1", manager_id=None)
        ceo2 = Employee(name="CEO2", manager_id=None)
        
        hierarchy_service.db.add(ceo1)
        hierarchy_service.db.add(ceo2)
        hierarchy_service.db.commit()
        
        hierarchy = hierarchy_service.build_hierarchy()
        assert hierarchy.total_employees == 2
        assert len(hierarchy.root_nodes) == 2
        names = [node.name for node in hierarchy.root_nodes]
        assert "CEO1" in names
        assert "CEO2" in names
    
    def test_get_hierarchy_text(self, hierarchy_service):
        """Test getting hierarchy as text."""
        # Create simple hierarchy
        from app.models.employee import Employee
        ceo = Employee(name="CEO", manager_id=None)
        manager = Employee(name="Manager", manager_id=ceo.id)
        
        hierarchy_service.db.add(ceo)
        hierarchy_service.db.add(manager)
        hierarchy_service.db.commit()
        
        text = hierarchy_service.get_hierarchy_text()
        assert "CEO" in text
        assert "Manager" in text
    
    def test_get_employee_path(self, hierarchy_service):
        """Test getting employee path."""
        # Create hierarchy
        from app.models.employee import Employee
        ceo = Employee(name="CEO", manager_id=None)
        manager = Employee(name="Manager", manager_id=ceo.id)
        employee = Employee(name="Employee", manager_id=manager.id)
        
        hierarchy_service.db.add(ceo)
        hierarchy_service.db.add(manager)
        hierarchy_service.db.add(employee)
        hierarchy_service.db.commit()
        
        path = hierarchy_service.get_employee_path(employee.id)
        assert len(path) == 3
        assert path[0].name == "CEO"
        assert path[1].name == "Manager"
        assert path[2].name == "Employee" 