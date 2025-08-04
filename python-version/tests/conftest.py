import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.main import app
from app.database.session import Base, get_db
from app.models.employee import Employee
from app.services.employee_service import EmployeeService
from app.services.hierarchy_service import HierarchyService
from app.services.validation_service import ValidationService


# Create in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing."""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


# Override the database dependency
app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function")
def db_session():
    """Create a fresh database session for each test."""
    # Create tables
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Drop tables
        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


@pytest.fixture
def sample_employees(db_session):
    """Create sample employees for testing."""
    employees = [
        Employee(name="Jamie", manager_id=None),  # CEO
        Employee(name="Alan", manager_id=150),    # Will be updated
        Employee(name="Martin", manager_id=100),  # Will be updated
        Employee(name="Alex", manager_id=100),    # Will be updated
        Employee(name="Steve", manager_id=150),   # Will be updated
        Employee(name="David", manager_id=400),   # Will be updated
    ]
    
    for emp in employees:
        db_session.add(emp)
    db_session.commit()
    
    # Update manager IDs to actual IDs
    jamie = db_session.query(Employee).filter(Employee.name == "Jamie").first()
    alan = db_session.query(Employee).filter(Employee.name == "Alan").first()
    martin = db_session.query(Employee).filter(Employee.name == "Martin").first()
    alex = db_session.query(Employee).filter(Employee.name == "Alex").first()
    steve = db_session.query(Employee).filter(Employee.name == "Steve").first()
    david = db_session.query(Employee).filter(Employee.name == "David").first()
    
    # Update manager references
    alan.manager_id = jamie.id
    martin.manager_id = alan.id
    alex.manager_id = alan.id
    steve.manager_id = jamie.id
    david.manager_id = steve.id
    
    db_session.commit()
    return employees


@pytest.fixture
def employee_service(db_session):
    """Create employee service instance."""
    return EmployeeService(db_session)


@pytest.fixture
def hierarchy_service(db_session):
    """Create hierarchy service instance."""
    return HierarchyService(db_session)


@pytest.fixture
def validation_service(db_session):
    """Create validation service instance."""
    return ValidationService(db_session) 