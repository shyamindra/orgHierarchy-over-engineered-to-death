#!/usr/bin/env python3
"""
Script to populate the database with sample data from the coding challenge.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database.session import SessionLocal, init_db
from app.models.employee import Employee
from app.models.schemas import EmployeeCreate, EmployeeUpdate
from app.services.employee_service import EmployeeService
from app.utils.logger import get_logger

logger = get_logger(__name__)


def populate_sample_data():
    """Populate database with sample data from the coding challenge."""
    
    # Sample data from the challenge
    sample_employees = [
        {"name": "Jamie", "manager_id": None},  # CEO
        {"name": "Alan", "manager_id": None},   # Will be updated
        {"name": "Martin", "manager_id": None}, # Will be updated
        {"name": "Alex", "manager_id": None},   # Will be updated
        {"name": "Steve", "manager_id": None},  # Will be updated
        {"name": "David", "manager_id": None},  # Will be updated
    ]
    
    db = SessionLocal()
    try:
        # Initialize database
        init_db()
        
        service = EmployeeService(db)
        
        # Create employees
        created_employees = {}
        for emp_data in sample_employees:
            employee_create = EmployeeCreate(**emp_data)
            employee = service.create_employee(employee_create)
            created_employees[employee.name] = employee
            logger.info(f"Created employee: {employee.name} (ID: {employee.id})")
        
        # Update manager relationships
        # Alan reports to Jamie
        alan = created_employees["Alan"]
        jamie = created_employees["Jamie"]
        service.update_employee(alan.id, EmployeeUpdate(manager_id=jamie.id))
        
        # Martin reports to Alan
        martin = created_employees["Martin"]
        service.update_employee(martin.id, EmployeeUpdate(manager_id=alan.id))
        
        # Alex reports to Alan
        alex = created_employees["Alex"]
        service.update_employee(alex.id, EmployeeUpdate(manager_id=alan.id))
        
        # Steve reports to Jamie
        steve = created_employees["Steve"]
        service.update_employee(steve.id, EmployeeUpdate(manager_id=jamie.id))
        
        # David reports to Steve
        david = created_employees["David"]
        service.update_employee(david.id, EmployeeUpdate(manager_id=steve.id))
        
        logger.info("Sample data populated successfully!")
        
        # Display the hierarchy
        from app.services.hierarchy_service import HierarchyService
        hierarchy_service = HierarchyService(db)
        hierarchy_text = hierarchy_service.get_hierarchy_text()
        
        print("\n" + "="*50)
        print("ORGANIZATIONAL HIERARCHY")
        print("="*50)
        print(hierarchy_text)
        print("="*50)
        
    except Exception as e:
        logger.error(f"Error populating sample data: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    populate_sample_data() 