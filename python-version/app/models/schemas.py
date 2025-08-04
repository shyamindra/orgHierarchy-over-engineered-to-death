from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime


class EmployeeBase(BaseModel):
    """Base employee schema."""
    name: str = Field(..., min_length=1, max_length=255, description="Employee name")
    manager_id: Optional[int] = Field(None, description="ID of the employee's manager")


class EmployeeCreate(EmployeeBase):
    """Schema for creating a new employee."""
    pass


class EmployeeUpdate(BaseModel):
    """Schema for updating an employee."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    manager_id: Optional[int] = None


class EmployeeResponse(EmployeeBase):
    """Schema for employee response."""
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class HierarchyNode(BaseModel):
    """Schema for hierarchy tree node."""
    id: int
    name: str
    manager_id: Optional[int]
    level: int = Field(..., description="Hierarchy level (0 for CEO)")
    children: List["HierarchyNode"] = []
    
    class Config:
        from_attributes = True


class HierarchyResponse(BaseModel):
    """Schema for hierarchy response."""
    root_nodes: List[HierarchyNode]
    total_employees: int
    orphaned_employees: List[EmployeeResponse] = Field(
        default_factory=list, 
        description="Employees with invalid manager references"
    )
    circular_references: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Detected circular references"
    )


class ErrorResponse(BaseModel):
    """Schema for error responses."""
    error: str
    message: str
    details: Optional[Dict[str, Any]] = None


class HealthResponse(BaseModel):
    """Schema for health check response."""
    status: str
    timestamp: datetime
    version: str
    database_status: str


# Update forward references
HierarchyNode.model_rebuild() 