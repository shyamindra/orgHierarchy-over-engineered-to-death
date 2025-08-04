package interfaces

import (
	"encoding/json"
	"net/http"
	"strconv"

	"org-hierarchy/internal/application"
)

// HTTPServer handles HTTP requests
type HTTPServer struct {
	commandBus   *application.CommandBus
	queryHandler *application.QueryHandler
}

// NewHTTPServer creates a new HTTP server
func NewHTTPServer(commandBus *application.CommandBus, queryHandler *application.QueryHandler) *HTTPServer {
	return &HTTPServer{
		commandBus:   commandBus,
		queryHandler: queryHandler,
	}
}

// Router returns the HTTP router with all endpoints
func (s *HTTPServer) Router() http.Handler {
	mux := http.NewServeMux()

	// Employee endpoints
	mux.HandleFunc("POST /employees", s.createEmployee)
	mux.HandleFunc("GET /employees", s.getAllEmployees)
	mux.HandleFunc("GET /employees/{id}", s.getEmployee)
	mux.HandleFunc("PUT /employees/{id}", s.updateEmployee)
	mux.HandleFunc("DELETE /employees/{id}", s.deleteEmployee)

	// Hierarchy endpoints
	mux.HandleFunc("GET /hierarchy", s.getHierarchy)
	mux.HandleFunc("GET /hierarchy/text", s.getHierarchyText)
	mux.HandleFunc("GET /employees/{id}/path", s.getEmployeePath)
	mux.HandleFunc("GET /employees/{id}/subordinates", s.getSubordinates)

	// Validation endpoint
	mux.HandleFunc("GET /validate", s.validateHierarchy)

	// Events endpoint
	mux.HandleFunc("GET /events", s.getEvents)

	// Health check
	mux.HandleFunc("GET /health", s.healthCheck)

	return mux
}

// createEmployee handles POST /employees
func (s *HTTPServer) createEmployee(w http.ResponseWriter, r *http.Request) {
	var cmd application.CreateEmployeeCommand
	if err := json.NewDecoder(r.Body).Decode(&cmd); err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}

	employee, err := s.commandBus.HandleCreateEmployee(cmd)
	if err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(http.StatusCreated)
	json.NewEncoder(w).Encode(employee)
}

// getAllEmployees handles GET /employees
func (s *HTTPServer) getAllEmployees(w http.ResponseWriter, r *http.Request) {
	employees, err := s.queryHandler.HandleGetAllEmployees(application.GetAllEmployeesQuery{})
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(employees)
}

// getEmployee handles GET /employees/{id}
func (s *HTTPServer) getEmployee(w http.ResponseWriter, r *http.Request) {
	idStr := r.PathValue("id")
	id, err := strconv.Atoi(idStr)
	if err != nil {
		http.Error(w, "Invalid employee ID", http.StatusBadRequest)
		return
	}

	employee, err := s.queryHandler.HandleGetEmployee(application.GetEmployeeQuery{ID: id})
	if err != nil {
		http.Error(w, err.Error(), http.StatusNotFound)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(employee)
}

// updateEmployee handles PUT /employees/{id}
func (s *HTTPServer) updateEmployee(w http.ResponseWriter, r *http.Request) {
	idStr := r.PathValue("id")
	id, err := strconv.Atoi(idStr)
	if err != nil {
		http.Error(w, "Invalid employee ID", http.StatusBadRequest)
		return
	}

	var cmd application.UpdateEmployeeCommand
	if err := json.NewDecoder(r.Body).Decode(&cmd); err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}
	cmd.ID = id

	employee, err := s.commandBus.HandleUpdateEmployee(cmd)
	if err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(employee)
}

// deleteEmployee handles DELETE /employees/{id}
func (s *HTTPServer) deleteEmployee(w http.ResponseWriter, r *http.Request) {
	idStr := r.PathValue("id")
	id, err := strconv.Atoi(idStr)
	if err != nil {
		http.Error(w, "Invalid employee ID", http.StatusBadRequest)
		return
	}

	err = s.commandBus.HandleDeleteEmployee(application.DeleteEmployeeCommand{ID: id})
	if err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}

	w.WriteHeader(http.StatusNoContent)
}

// getHierarchy handles GET /hierarchy
func (s *HTTPServer) getHierarchy(w http.ResponseWriter, r *http.Request) {
	hierarchy, err := s.queryHandler.HandleGetHierarchy(application.GetHierarchyQuery{Format: "json"})
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(hierarchy)
}

// getHierarchyText handles GET /hierarchy/text
func (s *HTTPServer) getHierarchyText(w http.ResponseWriter, r *http.Request) {
	text, err := s.queryHandler.HandleGetHierarchy(application.GetHierarchyQuery{Format: "text"})
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}

	w.Header().Set("Content-Type", "text/plain")
	w.Write([]byte(text.(string)))
}

// getEmployeePath handles GET /employees/{id}/path
func (s *HTTPServer) getEmployeePath(w http.ResponseWriter, r *http.Request) {
	idStr := r.PathValue("id")
	id, err := strconv.Atoi(idStr)
	if err != nil {
		http.Error(w, "Invalid employee ID", http.StatusBadRequest)
		return
	}

	path, err := s.queryHandler.HandleGetEmployeePath(application.GetEmployeePathQuery{EmployeeID: id})
	if err != nil {
		http.Error(w, err.Error(), http.StatusNotFound)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(path)
}

// getSubordinates handles GET /employees/{id}/subordinates
func (s *HTTPServer) getSubordinates(w http.ResponseWriter, r *http.Request) {
	idStr := r.PathValue("id")
	id, err := strconv.Atoi(idStr)
	if err != nil {
		http.Error(w, "Invalid employee ID", http.StatusBadRequest)
		return
	}

	subordinates, err := s.queryHandler.HandleGetSubordinates(application.GetSubordinatesQuery{ManagerID: id})
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(subordinates)
}

// validateHierarchy handles GET /validate
func (s *HTTPServer) validateHierarchy(w http.ResponseWriter, r *http.Request) {
	err := s.queryHandler.HandleValidateHierarchy(application.ValidateHierarchyQuery{})
	if err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(map[string]string{"status": "valid"})
}

// getEvents handles GET /events
func (s *HTTPServer) getEvents(w http.ResponseWriter, r *http.Request) {
	employeeIDStr := r.URL.Query().Get("employee_id")
	var employeeID *int

	if employeeIDStr != "" {
		id, err := strconv.Atoi(employeeIDStr)
		if err != nil {
			http.Error(w, "Invalid employee ID", http.StatusBadRequest)
			return
		}
		employeeID = &id
	}

	events, err := s.queryHandler.HandleGetEvents(application.GetEventsQuery{EmployeeID: employeeID})
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(events)
}

// healthCheck handles GET /health
func (s *HTTPServer) healthCheck(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(map[string]string{"status": "healthy"})
}
