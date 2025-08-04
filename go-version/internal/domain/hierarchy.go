package domain

import (
	"errors"
	"fmt"
	"sort"
	"strings"
)

// HierarchyNode represents a node in the organizational hierarchy
type HierarchyNode struct {
	Employee *Employee        `json:"employee"`
	Children []*HierarchyNode `json:"children"`
	Level    int              `json:"level"`
}

// HierarchyService provides business logic for hierarchy operations
type HierarchyService struct {
	employeeService *EmployeeService
}

// NewHierarchyService creates a new hierarchy service
func NewHierarchyService(employeeService *EmployeeService) *HierarchyService {
	return &HierarchyService{employeeService: employeeService}
}

// BuildHierarchy builds the complete organizational hierarchy
func (s *HierarchyService) BuildHierarchy() (*HierarchyNode, error) {
	employees, err := s.employeeService.GetAllEmployees()
	if err != nil {
		return nil, err
	}

	if len(employees) == 0 {
		return nil, errors.New("no employees found")
	}

	// Create a map for quick lookup
	employeeMap := make(map[int]*Employee)
	for _, emp := range employees {
		employeeMap[emp.ID] = emp
	}

	// Find root employees (those without managers)
	var rootEmployees []*Employee
	for _, emp := range employees {
		if emp.ManagerID == nil {
			rootEmployees = append(rootEmployees, emp)
		}
	}

	if len(rootEmployees) == 0 {
		return nil, errors.New("no root employee found (employee without manager)")
	}

	if len(rootEmployees) > 1 {
		return nil, errors.New("multiple root employees found - hierarchy must have a single root")
	}

	// Build hierarchy starting from root
	root := s.buildHierarchyNode(rootEmployees[0], employeeMap, 0)
	return root, nil
}

// buildHierarchyNode recursively builds the hierarchy tree
func (s *HierarchyService) buildHierarchyNode(employee *Employee, employeeMap map[int]*Employee, level int) *HierarchyNode {
	node := &HierarchyNode{
		Employee: employee,
		Children: []*HierarchyNode{},
		Level:    level,
	}

	// Find all subordinates
	for _, emp := range employeeMap {
		if emp.ManagerID != nil && *emp.ManagerID == employee.ID {
			child := s.buildHierarchyNode(emp, employeeMap, level+1)
			node.Children = append(node.Children, child)
		}
	}

	// Sort children by name for consistent output
	sort.Slice(node.Children, func(i, j int) bool {
		return node.Children[i].Employee.Name < node.Children[j].Employee.Name
	})

	return node
}

// GetHierarchyText returns the hierarchy as formatted text
func (s *HierarchyService) GetHierarchyText() (string, error) {
	root, err := s.BuildHierarchy()
	if err != nil {
		return "", err
	}

	var result strings.Builder
	s.buildTextRecursive(root, &result, 0)
	return result.String(), nil
}

// buildTextRecursive recursively builds the text representation
func (s *HierarchyService) buildTextRecursive(node *HierarchyNode, result *strings.Builder, indent int) {
	// Add indentation
	indentStr := strings.Repeat("  ", indent)
	result.WriteString(indentStr)
	result.WriteString(node.Employee.Name)
	result.WriteString("\n")

	// Add children
	for _, child := range node.Children {
		s.buildTextRecursive(child, result, indent+1)
	}
}

// GetHierarchyJSON returns the hierarchy as JSON
func (s *HierarchyService) GetHierarchyJSON() (*HierarchyNode, error) {
	return s.BuildHierarchy()
}

// GetEmployeePath returns the path from an employee to the root
func (s *HierarchyService) GetEmployeePath(employeeID int) ([]*Employee, error) {
	employees, err := s.employeeService.GetAllEmployees()
	if err != nil {
		return nil, err
	}

	// Create a map for quick lookup
	employeeMap := make(map[int]*Employee)
	for _, emp := range employees {
		employeeMap[emp.ID] = emp
	}

	// Find the target employee
	target, exists := employeeMap[employeeID]
	if !exists {
		return nil, fmt.Errorf("employee with ID %d not found", employeeID)
	}

	// Build the path
	var path []*Employee
	current := target

	for current != nil {
		path = append([]*Employee{current}, path...) // Prepend to get root->target order

		if current.ManagerID == nil {
			break
		}

		manager, exists := employeeMap[*current.ManagerID]
		if !exists {
			return nil, fmt.Errorf("manager with ID %d not found", *current.ManagerID)
		}

		current = manager
	}

	return path, nil
}

// ValidateHierarchy validates the hierarchy for circular references
func (s *HierarchyService) ValidateHierarchy() error {
	employees, err := s.employeeService.GetAllEmployees()
	if err != nil {
		return err
	}

	// Create a map for quick lookup
	employeeMap := make(map[int]*Employee)
	for _, emp := range employees {
		employeeMap[emp.ID] = emp
	}

	// Check for circular references
	visited := make(map[int]bool)
	recStack := make(map[int]bool)

	for _, emp := range employees {
		if !visited[emp.ID] {
			if s.hasCycle(emp.ID, employeeMap, visited, recStack) {
				return errors.New("circular reference detected in hierarchy")
			}
		}
	}

	return nil
}

// hasCycle checks for cycles in the hierarchy using DFS
func (s *HierarchyService) hasCycle(employeeID int, employeeMap map[int]*Employee, visited, recStack map[int]bool) bool {
	visited[employeeID] = true
	recStack[employeeID] = true

	employee := employeeMap[employeeID]
	if employee.ManagerID != nil {
		managerID := *employee.ManagerID

		if !visited[managerID] {
			if s.hasCycle(managerID, employeeMap, visited, recStack) {
				return true
			}
		} else if recStack[managerID] {
			return true
		}
	}

	recStack[employeeID] = false
	return false
}
