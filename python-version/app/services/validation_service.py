from typing import List, Dict, Set, Tuple, Optional
from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.utils.exceptions import (
    ValidationError, 
    CircularReferenceError, 
    InvalidManagerError,
    EmployeeNotFoundError
)
from app.utils.logger import get_logger

logger = get_logger(__name__)


class ValidationService:
    """Service for validating employee data and hierarchy integrity."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def validate_employee_data(self, name: str = None, manager_id: Optional[int] = None) -> None:
        """Validate employee data before creation/update."""
        if name is not None and (not name or not name.strip()):
            raise ValidationError("Employee name cannot be empty")
        
        if manager_id is not None:
            self._validate_manager_exists(manager_id)
    
    def _validate_manager_exists(self, manager_id: int) -> None:
        """Validate that the manager exists."""
        manager = self.db.query(Employee).filter(Employee.id == manager_id).first()
        if not manager:
            raise InvalidManagerError(f"Manager with ID {manager_id} does not exist")
    
    def detect_circular_references(self, employee_id: Optional[int], new_manager_id: Optional[int]) -> List[Dict]:
        """Detect circular references in the hierarchy."""
        if new_manager_id is None:
            return []
        
        # If employee_id is None, we're creating a new employee, so we can't have circular references yet
        if employee_id is None:
            return []
        
        visited = set()
        path = []
        circular_refs = []
        
        def dfs(current_id: int, target_id: int) -> bool:
            if current_id in visited:
                return False
            
            visited.add(current_id)
            path.append(current_id)
            
            if current_id == target_id:
                return True
            
            employee = self.db.query(Employee).filter(Employee.id == current_id).first()
            if employee and employee.manager_id:
                if dfs(employee.manager_id, target_id):
                    return True
            
            path.pop()
            return False
        
        # Check if setting new_manager_id as manager of employee_id creates a cycle
        if dfs(new_manager_id, employee_id):
            circular_refs.append({
                "employee_id": employee_id,
                "manager_id": new_manager_id,
                "cycle_path": path.copy()
            })
            logger.warning(
                "Circular reference detected",
                employee_id=employee_id,
                manager_id=new_manager_id,
                cycle_path=path
            )
        
        return circular_refs
    
    def validate_hierarchy_integrity(self) -> Tuple[List[Employee], List[Dict]]:
        """Validate the entire hierarchy for orphaned employees and circular references."""
        orphaned = []
        circular_refs = []
        
        # Find orphaned employees (invalid manager references)
        all_employees = self.db.query(Employee).all()
        valid_ids = {emp.id for emp in all_employees}
        
        for employee in all_employees:
            if employee.manager_id and employee.manager_id not in valid_ids:
                orphaned.append(employee)
                logger.warning(
                    "Orphaned employee found",
                    employee_id=employee.id,
                    employee_name=employee.name,
                    invalid_manager_id=employee.manager_id
                )
        
        # Detect circular references
        for employee in all_employees:
            if employee.manager_id:
                refs = self.detect_circular_references(employee.id, employee.manager_id)
                circular_refs.extend(refs)
        
        return orphaned, circular_refs
    
    def validate_employee_exists(self, employee_id: int) -> Employee:
        """Validate that an employee exists."""
        employee = self.db.query(Employee).filter(Employee.id == employee_id).first()
        if not employee:
            raise EmployeeNotFoundError(f"Employee with ID {employee_id} not found")
        return employee 