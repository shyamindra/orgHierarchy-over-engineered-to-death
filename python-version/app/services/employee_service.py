from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.models.schemas import EmployeeCreate, EmployeeUpdate
from app.services.validation_service import ValidationService
from app.utils.exceptions import EmployeeNotFoundError, ValidationError
from app.utils.logger import get_logger

logger = get_logger(__name__)


class EmployeeService:
    """Service for employee CRUD operations."""
    
    def __init__(self, db: Session):
        self.db = db
        self.validation_service = ValidationService(db)
    
    def create_employee(self, employee_data: EmployeeCreate) -> Employee:
        """Create a new employee."""
        try:
            # Validate input data
            self.validation_service.validate_employee_data(
                employee_data.name, 
                employee_data.manager_id
            )
            
            # Check for circular references
            if employee_data.manager_id:
                circular_refs = self.validation_service.detect_circular_references(
                    None, employee_data.manager_id
                )
                if circular_refs:
                    raise ValidationError("Circular reference detected in hierarchy")
            
            # Create employee
            employee = Employee(
                name=employee_data.name,
                manager_id=employee_data.manager_id
            )
            
            self.db.add(employee)
            self.db.commit()
            self.db.refresh(employee)
            
            logger.info(
                "Employee created successfully",
                employee_id=employee.id,
                employee_name=employee.name,
                manager_id=employee.manager_id
            )
            
            return employee
            
        except Exception as e:
            self.db.rollback()
            logger.error(
                "Failed to create employee",
                error=str(e),
                employee_data=employee_data.model_dump()
            )
            raise
    
    def get_employee(self, employee_id: int) -> Employee:
        """Get employee by ID."""
        employee = self.validation_service.validate_employee_exists(employee_id)
        logger.debug("Employee retrieved", employee_id=employee_id)
        return employee
    
    def get_all_employees(self) -> List[Employee]:
        """Get all employees."""
        employees = self.db.query(Employee).all()
        logger.debug("All employees retrieved", count=len(employees))
        return employees
    
    def update_employee(self, employee_id: int, employee_data: EmployeeUpdate) -> Employee:
        """Update an employee."""
        try:
            employee = self.validation_service.validate_employee_exists(employee_id)
            
            # Validate new data
            if employee_data.name is not None:
                self.validation_service.validate_employee_data(employee_data.name)
            
            if employee_data.manager_id is not None:
                self.validation_service.validate_employee_data(manager_id=employee_data.manager_id)
                # Check for circular references
                circular_refs = self.validation_service.detect_circular_references(
                    employee_id, employee_data.manager_id
                )
                if circular_refs:
                    raise ValidationError("Circular reference detected in hierarchy")
            
            # Update fields
            if employee_data.name is not None:
                employee.name = employee_data.name
            if employee_data.manager_id is not None:
                employee.manager_id = employee_data.manager_id
            
            self.db.commit()
            self.db.refresh(employee)
            
            logger.info(
                "Employee updated successfully",
                employee_id=employee_id,
                updated_fields=employee_data.model_dump(exclude_unset=True)
            )
            
            return employee
            
        except Exception as e:
            self.db.rollback()
            logger.error(
                "Failed to update employee",
                error=str(e),
                employee_id=employee_id,
                update_data=employee_data.model_dump(exclude_unset=True)
            )
            raise
    
    def delete_employee(self, employee_id: int) -> bool:
        """Delete an employee."""
        try:
            employee = self.validation_service.validate_employee_exists(employee_id)
            
            # Check if employee has subordinates
            subordinates = self.db.query(Employee).filter(
                Employee.manager_id == employee_id
            ).all()
            
            if subordinates:
                # Update subordinates to have no manager
                for subordinate in subordinates:
                    subordinate.manager_id = None
                logger.info(
                    "Updated subordinates after manager deletion",
                    manager_id=employee_id,
                    subordinates_count=len(subordinates)
                )
            
            self.db.delete(employee)
            self.db.commit()
            
            logger.info("Employee deleted successfully", employee_id=employee_id)
            return True
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to delete employee", error=str(e), employee_id=employee_id)
            raise
    
    def get_employees_by_manager(self, manager_id: int) -> List[Employee]:
        """Get all employees reporting to a specific manager."""
        employees = self.db.query(Employee).filter(Employee.manager_id == manager_id).all()
        logger.debug(
            "Employees retrieved by manager",
            manager_id=manager_id,
            count=len(employees)
        )
        return employees
    
    def get_root_employees(self) -> List[Employee]:
        """Get all employees with no manager (CEOs)."""
        employees = self.db.query(Employee).filter(Employee.manager_id.is_(None)).all()
        logger.debug("Root employees retrieved", count=len(employees))
        return employees 