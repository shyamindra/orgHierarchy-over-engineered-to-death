package infrastructure

import (
	"errors"
	"sync"

	"org-hierarchy/internal/domain"
)

// InMemoryEmployeeRepository implements an in-memory employee repository
type InMemoryEmployeeRepository struct {
	employees map[int]*domain.Employee
	mutex     sync.RWMutex
}

// NewInMemoryEmployeeRepository creates a new in-memory employee repository
func NewInMemoryEmployeeRepository() *InMemoryEmployeeRepository {
	return &InMemoryEmployeeRepository{
		employees: make(map[int]*domain.Employee),
	}
}

// Save saves an employee to the repository
func (r *InMemoryEmployeeRepository) Save(employee *domain.Employee) error {
	r.mutex.Lock()
	defer r.mutex.Unlock()

	r.employees[employee.ID] = employee
	return nil
}

// FindByID finds an employee by ID
func (r *InMemoryEmployeeRepository) FindByID(id int) (*domain.Employee, error) {
	r.mutex.RLock()
	defer r.mutex.RUnlock()

	employee, exists := r.employees[id]
	if !exists {
		return nil, errors.New("employee not found")
	}

	return employee, nil
}

// FindAll returns all employees
func (r *InMemoryEmployeeRepository) FindAll() ([]*domain.Employee, error) {
	r.mutex.RLock()
	defer r.mutex.RUnlock()

	employees := make([]*domain.Employee, 0, len(r.employees))
	for _, employee := range r.employees {
		employees = append(employees, employee)
	}

	return employees, nil
}

// FindByManagerID finds all employees under a specific manager
func (r *InMemoryEmployeeRepository) FindByManagerID(managerID int) ([]*domain.Employee, error) {
	r.mutex.RLock()
	defer r.mutex.RUnlock()

	var result []*domain.Employee
	for _, employee := range r.employees {
		if employee.ManagerID != nil && *employee.ManagerID == managerID {
			result = append(result, employee)
		}
	}

	return result, nil
}

// Delete removes an employee from the repository
func (r *InMemoryEmployeeRepository) Delete(id int) error {
	r.mutex.Lock()
	defer r.mutex.Unlock()

	if _, exists := r.employees[id]; !exists {
		return errors.New("employee not found")
	}

	delete(r.employees, id)
	return nil
}

// Clear removes all employees (useful for testing)
func (r *InMemoryEmployeeRepository) Clear() {
	r.mutex.Lock()
	defer r.mutex.Unlock()

	r.employees = make(map[int]*domain.Employee)
}
