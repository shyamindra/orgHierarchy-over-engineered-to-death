package application

import (
	"org-hierarchy/internal/domain"
	"org-hierarchy/internal/infrastructure"
)

// CommandBus handles write operations
type CommandBus struct {
	eventStore *infrastructure.InMemoryEventStore
	repo       domain.EmployeeRepository
}

// NewCommandBus creates a new command bus
func NewCommandBus(eventStore *infrastructure.InMemoryEventStore) *CommandBus {
	repo := infrastructure.NewInMemoryEmployeeRepository()
	return &CommandBus{
		eventStore: eventStore,
		repo:       repo,
	}
}

// CreateEmployeeCommand represents a command to create an employee
type CreateEmployeeCommand struct {
	ID        int    `json:"id"`
	Name      string `json:"name"`
	ManagerID *int   `json:"manager_id,omitempty"`
}

// HandleCreateEmployee handles the create employee command
func (cb *CommandBus) HandleCreateEmployee(cmd CreateEmployeeCommand) (*domain.Employee, error) {
	// Create employee using domain service
	service := domain.NewEmployeeService(cb.repo)
	employee, err := service.CreateEmployee(cmd.ID, cmd.Name, cmd.ManagerID)
	if err != nil {
		return nil, err
	}

	// Store event
	event := domain.EmployeeEvent{
		EmployeeID: employee.ID,
		EventType:  "EmployeeCreated",
		Data:       employee,
	}
	cb.eventStore.AppendEvent(event)

	return employee, nil
}

// UpdateEmployeeCommand represents a command to update an employee
type UpdateEmployeeCommand struct {
	ID        int    `json:"id"`
	Name      string `json:"name,omitempty"`
	ManagerID *int   `json:"manager_id,omitempty"`
}

// HandleUpdateEmployee handles the update employee command
func (cb *CommandBus) HandleUpdateEmployee(cmd UpdateEmployeeCommand) (*domain.Employee, error) {
	// Update employee using domain service
	service := domain.NewEmployeeService(cb.repo)
	employee, err := service.UpdateEmployee(cmd.ID, cmd.Name, cmd.ManagerID)
	if err != nil {
		return nil, err
	}

	// Store event
	event := domain.EmployeeEvent{
		EmployeeID: employee.ID,
		EventType:  "EmployeeUpdated",
		Data:       employee,
	}
	cb.eventStore.AppendEvent(event)

	return employee, nil
}

// DeleteEmployeeCommand represents a command to delete an employee
type DeleteEmployeeCommand struct {
	ID int `json:"id"`
}

// HandleDeleteEmployee handles the delete employee command
func (cb *CommandBus) HandleDeleteEmployee(cmd DeleteEmployeeCommand) error {
	// Delete employee using domain service
	service := domain.NewEmployeeService(cb.repo)
	err := service.DeleteEmployee(cmd.ID)
	if err != nil {
		return err
	}

	// Store event
	event := domain.EmployeeEvent{
		EmployeeID: cmd.ID,
		EventType:  "EmployeeDeleted",
		Data:       map[string]interface{}{"id": cmd.ID},
	}
	cb.eventStore.AppendEvent(event)

	return nil
}
