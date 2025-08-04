package application

import (
	"org-hierarchy/internal/domain"
	"org-hierarchy/internal/infrastructure"
)

// QueryHandler handles read operations
type QueryHandler struct {
	eventStore *infrastructure.InMemoryEventStore
	repo       domain.EmployeeRepository
}

// NewQueryHandler creates a new query handler
func NewQueryHandler(eventStore *infrastructure.InMemoryEventStore) *QueryHandler {
	repo := infrastructure.NewInMemoryEmployeeRepository()
	return &QueryHandler{
		eventStore: eventStore,
		repo:       repo,
	}
}

// GetEmployeeQuery represents a query to get an employee
type GetEmployeeQuery struct {
	ID int `json:"id"`
}

// HandleGetEmployee handles the get employee query
func (qh *QueryHandler) HandleGetEmployee(query GetEmployeeQuery) (*domain.Employee, error) {
	service := domain.NewEmployeeService(qh.repo)
	return service.GetEmployee(query.ID)
}

// GetAllEmployeesQuery represents a query to get all employees
type GetAllEmployeesQuery struct{}

// HandleGetAllEmployees handles the get all employees query
func (qh *QueryHandler) HandleGetAllEmployees(query GetAllEmployeesQuery) ([]*domain.Employee, error) {
	service := domain.NewEmployeeService(qh.repo)
	return service.GetAllEmployees()
}

// GetSubordinatesQuery represents a query to get subordinates
type GetSubordinatesQuery struct {
	ManagerID int `json:"manager_id"`
}

// HandleGetSubordinates handles the get subordinates query
func (qh *QueryHandler) HandleGetSubordinates(query GetSubordinatesQuery) ([]*domain.Employee, error) {
	service := domain.NewEmployeeService(qh.repo)
	return service.GetSubordinates(query.ManagerID)
}

// GetHierarchyQuery represents a query to get the hierarchy
type GetHierarchyQuery struct {
	Format string `json:"format"` // "json" or "text"
}

// HandleGetHierarchy handles the get hierarchy query
func (qh *QueryHandler) HandleGetHierarchy(query GetHierarchyQuery) (interface{}, error) {
	employeeService := domain.NewEmployeeService(qh.repo)
	hierarchyService := domain.NewHierarchyService(employeeService)

	if query.Format == "text" {
		return hierarchyService.GetHierarchyText()
	}

	return hierarchyService.GetHierarchyJSON()
}

// GetEmployeePathQuery represents a query to get employee path
type GetEmployeePathQuery struct {
	EmployeeID int `json:"employee_id"`
}

// HandleGetEmployeePath handles the get employee path query
func (qh *QueryHandler) HandleGetEmployeePath(query GetEmployeePathQuery) ([]*domain.Employee, error) {
	employeeService := domain.NewEmployeeService(qh.repo)
	hierarchyService := domain.NewHierarchyService(employeeService)
	return hierarchyService.GetEmployeePath(query.EmployeeID)
}

// ValidateHierarchyQuery represents a query to validate hierarchy
type ValidateHierarchyQuery struct{}

// HandleValidateHierarchy handles the validate hierarchy query
func (qh *QueryHandler) HandleValidateHierarchy(query ValidateHierarchyQuery) error {
	employeeService := domain.NewEmployeeService(qh.repo)
	hierarchyService := domain.NewHierarchyService(employeeService)
	return hierarchyService.ValidateHierarchy()
}

// GetEventsQuery represents a query to get events
type GetEventsQuery struct {
	EmployeeID *int `json:"employee_id,omitempty"`
}

// HandleGetEvents handles the get events query
func (qh *QueryHandler) HandleGetEvents(query GetEventsQuery) ([]domain.EmployeeEvent, error) {
	if query.EmployeeID != nil {
		return qh.eventStore.GetEventsByEmployeeID(*query.EmployeeID), nil
	}
	return qh.eventStore.GetEvents(), nil
}
