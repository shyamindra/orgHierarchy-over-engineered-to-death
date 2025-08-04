from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Response
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime
from app.database.session import get_db
from app.models.schemas import (
    HierarchyResponse,
    HealthResponse,
    EmployeeResponse
)
from app.services.hierarchy_service import HierarchyService
from app.services.employee_service import EmployeeService
from app.utils.logger import get_logger
from app.config import settings

logger = get_logger(__name__)

router = APIRouter(prefix="/hierarchy", tags=["hierarchy"])


@router.get("/", response_model=HierarchyResponse)
async def get_hierarchy(db: Session = Depends(get_db)):
    """Get the complete organizational hierarchy."""
    try:
        service = HierarchyService(db)
        hierarchy = service.build_hierarchy()
        return hierarchy
    except Exception as e:
        logger.error("Error building hierarchy", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to build hierarchy"}
        )


@router.get("/text", response_class=Response)
async def get_hierarchy_text(db: Session = Depends(get_db)):
    """Get hierarchy as formatted text output."""
    try:
        service = HierarchyService(db)
        text_output = service.get_hierarchy_text()
        return Response(content=text_output, media_type="text/plain")
    except Exception as e:
        logger.error("Error generating hierarchy text", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to generate hierarchy text"}
        )


@router.get("/html", response_class=HTMLResponse)
async def get_hierarchy_html(db: Session = Depends(get_db)):
    """Get hierarchy as HTML output."""
    try:
        service = HierarchyService(db)
        html_output = service.get_hierarchy_html()
        return HTMLResponse(content=html_output)
    except Exception as e:
        logger.error("Error generating hierarchy HTML", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to generate hierarchy HTML"}
        )


@router.get("/{employee_id}/path", response_model=List[EmployeeResponse])
async def get_employee_path(employee_id: int, db: Session = Depends(get_db)):
    """Get the path from root to a specific employee."""
    try:
        service = HierarchyService(db)
        path = service.get_employee_path(employee_id)
        return path
    except Exception as e:
        logger.error("Error getting employee path", error=str(e), employee_id=employee_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Internal Server Error", "message": "Failed to get employee path"}
        )


@router.get("/health", response_model=HealthResponse)
async def health_check(db: Session = Depends(get_db)):
    """Health check endpoint."""
    try:
        # Test database connection
        db.execute(text("SELECT 1"))
        database_status = "healthy"
    except Exception as e:
        logger.error("Database health check failed", error=str(e))
        database_status = "unhealthy"
    
    return HealthResponse(
        status="healthy" if database_status == "healthy" else "unhealthy",
        timestamp=datetime.utcnow(),
        version=settings.api_version,
        database_status=database_status
    ) 