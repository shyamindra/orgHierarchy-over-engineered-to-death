from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.schemas import (
    EmployeeCreate, 
    EmployeeUpdate, 
    EmployeeResponse,
    ErrorResponse
)
from app.services.employee_service import EmployeeService
from app.utils.exceptions import (
    EmployeeNotFoundError, 
    ValidationError, 
    InvalidManagerError,
    CircularReferenceError
)
from app.utils.logger import get_logger

logger = get_logger(__name__)

router = APIRouter(prefix="/employees", tags=["employees"])


@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db)
):
    """Create a new employee."""
    try:
        service = EmployeeService(db)
        employee = service.create_employee(employee_data)
        return employee
    except ValidationError as e:
        logger.warning("Validation error creating employee", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Validation Error", "message": str(e)}
        )
    except InvalidManagerError as e:
        logger.warning("Invalid manager error", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Invalid Manager", "message": str(e)}
        )
    except CircularReferenceError as e:
        logger.warning("Circular reference error", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Circular Reference", "message": str(e)}
        )
    except Exception as e:
        logger.error("Unexpected error creating employee", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to create employee"}
        )


@router.get("/", response_model=List[EmployeeResponse])
async def get_employees(db: Session = Depends(get_db)):
    """Get all employees."""
    try:
        service = EmployeeService(db)
        employees = service.get_all_employees()
        return employees
    except Exception as e:
        logger.error("Error retrieving employees", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to retrieve employees"}
        )


@router.get("/{employee_id}", response_model=EmployeeResponse)
async def get_employee(employee_id: int, db: Session = Depends(get_db)):
    """Get a specific employee by ID."""
    try:
        service = EmployeeService(db)
        employee = service.get_employee(employee_id)
        return employee
    except EmployeeNotFoundError as e:
        logger.warning("Employee not found", employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": "Not Found", "message": str(e)}
        )
    except Exception as e:
        logger.error("Error retrieving employee", error=str(e), employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to retrieve employee"}
        )


@router.put("/{employee_id}", response_model=EmployeeResponse)
async def update_employee(
    employee_id: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    """Update an employee."""
    try:
        service = EmployeeService(db)
        employee = service.update_employee(employee_id, employee_data)
        return employee
    except EmployeeNotFoundError as e:
        logger.warning("Employee not found for update", employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": "Not Found", "message": str(e)}
        )
    except ValidationError as e:
        logger.warning("Validation error updating employee", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Validation Error", "message": str(e)}
        )
    except InvalidManagerError as e:
        logger.warning("Invalid manager error", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Invalid Manager", "message": str(e)}
        )
    except CircularReferenceError as e:
        logger.warning("Circular reference error", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Circular Reference", "message": str(e)}
        )
    except Exception as e:
        logger.error("Error updating employee", error=str(e), employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to update employee"}
        )


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    """Delete an employee."""
    try:
        service = EmployeeService(db)
        service.delete_employee(employee_id)
        return None
    except EmployeeNotFoundError as e:
        logger.warning("Employee not found for deletion", employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": "Not Found", "message": str(e)}
        )
    except Exception as e:
        logger.error("Error deleting employee", error=str(e), employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to delete employee"}
        )


@router.get("/{employee_id}/subordinates", response_model=List[EmployeeResponse])
async def get_employee_subordinates(employee_id: int, db: Session = Depends(get_db)):
    """Get all employees reporting to a specific employee."""
    try:
        service = EmployeeService(db)
        # First validate employee exists
        service.get_employee(employee_id)
        subordinates = service.get_employees_by_manager(employee_id)
        return subordinates
    except EmployeeNotFoundError as e:
        logger.warning("Employee not found", employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": "Not Found", "message": str(e)}
        )
    except Exception as e:
        logger.error("Error retrieving subordinates", error=str(e), employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to retrieve subordinates"}
        ) 