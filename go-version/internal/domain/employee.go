package domain

import (
	"errors"
	"time"
)

// Employee represents an employee in the organization
type Employee struct {
	ID        int    `json:"id"`
	Name      string `json:"name"`
	ManagerID *int   `json:"manager_id,omitempty"`
}

// EmployeeEvent represents an event that occurred to an employee
type EmployeeEvent struct {
	ID         string      `json:"id"`
	EmployeeID int         `json:"employee_id"`
	EventType  string      `json:"event_type"`
	Data       interface{} `json:"data"`
	Timestamp  time.Time   `json:"timestamp"`
}

// EmployeeRepository defines the interface for employee data access
type EmployeeRepository interface {
	Save(employee *Employee) error
	FindByID(id int) (*Employee, error)
	FindAll() ([]*Employee, error)
	FindByManagerID(managerID int) ([]*Employee, error)
	Delete(id int) error
}

// EmployeeService provides business logic for employee operations
type EmployeeService struct {
	repo EmployeeRepository
}

// NewEmployeeService creates a new employee service
func NewEmployeeService(repo EmployeeRepository) *EmployeeService {
	return &EmployeeService{repo: repo}
}

// CreateEmployee creates a new employee
func (s *EmployeeService) CreateEmployee(id int, name string, managerID *int) (*Employee, error) {
	if name == "" {
		return nil, errors.New("employee name cannot be empty")
	}

	if id <= 0 {
		return nil, errors.New("employee ID must be positive")
	}

	// Check if employee already exists
	existing, _ := s.repo.FindByID(id)
	if existing != nil {
		return nil, errors.New("employee with this ID already exists")
	}

	// If manager ID is provided, verify manager exists
	if managerID != nil {
		manager, err := s.repo.FindByID(*managerID)
		if err != nil || manager == nil {
			return nil, errors.New("manager not found")
		}
	}

	employee := &Employee{
		ID:        id,
		Name:      name,
		ManagerID: managerID,
	}

	err := s.repo.Save(employee)
	if err != nil {
		return nil, err
	}

	return employee, nil
}

// GetEmployee retrieves an employee by ID
func (s *EmployeeService) GetEmployee(id int) (*Employee, error) {
	return s.repo.FindByID(id)
}

// GetAllEmployees retrieves all employees
func (s *EmployeeService) GetAllEmployees() ([]*Employee, error) {
	return s.repo.FindAll()
}

// GetSubordinates retrieves all employees under a specific manager
func (s *EmployeeService) GetSubordinates(managerID int) ([]*Employee, error) {
	return s.repo.FindByManagerID(managerID)
}

// UpdateEmployee updates an existing employee
func (s *EmployeeService) UpdateEmployee(id int, name string, managerID *int) (*Employee, error) {
	employee, err := s.repo.FindByID(id)
	if err != nil || employee == nil {
		return nil, errors.New("employee not found")
	}

	if name != "" {
		employee.Name = name
	}

	if managerID != nil {
		// Verify manager exists
		manager, err := s.repo.FindByID(*managerID)
		if err != nil || manager == nil {
			return nil, errors.New("manager not found")
		}
		employee.ManagerID = managerID
	}

	err = s.repo.Save(employee)
	if err != nil {
		return nil, err
	}

	return employee, nil
}

// DeleteEmployee deletes an employee
func (s *EmployeeService) DeleteEmployee(id int) error {
	// Check if employee has subordinates
	subordinates, err := s.repo.FindByManagerID(id)
	if err != nil {
		return err
	}

	if len(subordinates) > 0 {
		return errors.New("cannot delete employee with subordinates")
	}

	return s.repo.Delete(id)
}
