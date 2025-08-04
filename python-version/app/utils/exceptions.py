from typing import Any, Dict, Optional


class HierarchyException(Exception):
    """Base exception for hierarchy-related errors."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.message = message
        self.details = details or {}


class EmployeeNotFoundError(HierarchyException):
    """Raised when an employee is not found."""
    pass


class InvalidManagerError(HierarchyException):
    """Raised when a manager reference is invalid."""
    pass


class CircularReferenceError(HierarchyException):
    """Raised when a circular reference is detected in the hierarchy."""
    pass


class ValidationError(HierarchyException):
    """Raised when data validation fails."""
    pass


class DatabaseError(HierarchyException):
    """Raised when database operations fail."""
    pass 