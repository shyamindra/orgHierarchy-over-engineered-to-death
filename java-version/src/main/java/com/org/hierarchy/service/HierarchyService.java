package com.org.hierarchy.service;

import com.org.hierarchy.model.Employee;
import com.org.hierarchy.exception.HierarchyException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.*;
import java.util.stream.Collectors;

/**
 * Service class for managing organizational hierarchies.
 */
public class HierarchyService {
    private static final Logger logger = LoggerFactory.getLogger(HierarchyService.class);
    
    private final Map<Integer, Employee> employeesById = new HashMap<>();
    private final List<Employee> rootEmployees = new ArrayList<>();

    /**
     * Adds an employee to the hierarchy.
     */
    public void addEmployee(Employee employee) {
        if (employee == null) {
            throw new HierarchyException("Employee cannot be null");
        }
        
        if (employeesById.containsKey(employee.getId())) {
            throw new HierarchyException("Employee with ID " + employee.getId() + " already exists");
        }
        
        employeesById.put(employee.getId(), employee);
        logger.info("Added employee: {} (ID: {})", employee.getName(), employee.getId());
    }

    /**
     * Builds the hierarchical relationships between employees.
     */
    public void buildHierarchy() {
        logger.info("Building hierarchy for {} employees", employeesById.size());
        
        // Clear existing relationships
        rootEmployees.clear();
        employeesById.values().forEach(emp -> {
            emp.setManager(null);
            emp.getSubordinates().clear();
        });
        
        // Build relationships
        for (Employee employee : employeesById.values()) {
            if (employee.getManagerId() == null) {
                // This is a root employee (CEO)
                rootEmployees.add(employee);
                logger.debug("Found root employee: {}", employee.getName());
            } else {
                // This employee has a manager
                Employee manager = employeesById.get(employee.getManagerId());
                if (manager == null) {
                    logger.warn("Employee {} has invalid manager ID: {}", 
                              employee.getName(), employee.getManagerId());
                    // Treat as root employee if manager doesn't exist
                    rootEmployees.add(employee);
                } else {
                    manager.addSubordinate(employee);
                    logger.debug("{} reports to {}", employee.getName(), manager.getName());
                }
            }
        }
        
        // Validate for circular references
        validateCircularReferences();
        
        logger.info("Hierarchy built successfully. Root employees: {}", 
                   rootEmployees.stream().map(Employee::getName).collect(Collectors.joining(", ")));
    }

    /**
     * Validates that there are no circular references in the hierarchy.
     */
    private void validateCircularReferences() {
        Set<Employee> visited = new HashSet<>();
        Set<Employee> recursionStack = new HashSet<>();
        
        // Check all employees, not just root employees
        for (Employee employee : employeesById.values()) {
            if (!visited.contains(employee)) {
                if (hasCircularReference(employee, visited, recursionStack)) {
                    throw new HierarchyException("Circular reference detected in hierarchy");
                }
            }
        }
    }

    /**
     * DFS to detect circular references.
     */
    private boolean hasCircularReference(Employee employee, Set<Employee> visited, Set<Employee> recursionStack) {
        if (recursionStack.contains(employee)) {
            return true; // Circular reference found
        }
        
        if (visited.contains(employee)) {
            return false; // Already processed
        }
        
        visited.add(employee);
        recursionStack.add(employee);
        
        for (Employee subordinate : employee.getSubordinates()) {
            if (hasCircularReference(subordinate, visited, recursionStack)) {
                return true;
            }
        }
        
        recursionStack.remove(employee);
        return false;
    }

    /**
     * Gets the hierarchy as a formatted text string.
     */
    public String getHierarchyText() {
        if (rootEmployees.isEmpty()) {
            return "No employees in hierarchy";
        }
        
        StringBuilder sb = new StringBuilder();
        for (Employee root : rootEmployees) {
            buildHierarchyText(root, 0, sb);
        }
        return sb.toString();
    }

    /**
     * Recursively builds the text representation of the hierarchy.
     */
    private void buildHierarchyText(Employee employee, int depth, StringBuilder sb) {
        // Add indentation
        for (int i = 0; i < depth; i++) {
            sb.append("  ");
        }
        sb.append(employee.getName()).append("\n");
        
        // Add subordinates
        for (Employee subordinate : employee.getSubordinates()) {
            buildHierarchyText(subordinate, depth + 1, sb);
        }
    }

    /**
     * Gets the hierarchy as HTML.
     */
    public String getHierarchyHtml() {
        if (rootEmployees.isEmpty()) {
            return "<div>No employees in hierarchy</div>";
        }
        
        StringBuilder sb = new StringBuilder();
        sb.append("<div class='hierarchy'>\n");
        for (Employee root : rootEmployees) {
            buildHierarchyHtml(root, sb);
        }
        sb.append("</div>");
        return sb.toString();
    }

    /**
     * Recursively builds the HTML representation of the hierarchy.
     */
    private void buildHierarchyHtml(Employee employee, StringBuilder sb) {
        sb.append("<div class='employee'>\n");
        sb.append("  <span class='name'>").append(employee.getName()).append("</span>\n");
        
        if (!employee.getSubordinates().isEmpty()) {
            sb.append("  <div class='subordinates'>\n");
            for (Employee subordinate : employee.getSubordinates()) {
                buildHierarchyHtml(subordinate, sb);
            }
            sb.append("  </div>\n");
        }
        
        sb.append("</div>\n");
    }

    /**
     * Gets the hierarchy as a JSON string.
     */
    public String getHierarchyJson() {
        try {
            com.fasterxml.jackson.databind.ObjectMapper mapper = new com.fasterxml.jackson.databind.ObjectMapper();
            String json = mapper.writeValueAsString(rootEmployees);
            logger.debug("Generated JSON: {}", json);
            return json;
        } catch (Exception e) {
            logger.error("Error serializing hierarchy to JSON", e);
            throw new HierarchyException("Failed to serialize hierarchy to JSON", e);
        }
    }

    /**
     * Gets all employees as a list.
     */
    public List<Employee> getAllEmployees() {
        return new ArrayList<>(employeesById.values());
    }

    /**
     * Gets an employee by ID.
     */
    public Employee getEmployeeById(int id) {
        Employee employee = employeesById.get(id);
        if (employee == null) {
            throw new HierarchyException("Employee with ID " + id + " not found");
        }
        return employee;
    }

    /**
     * Gets all root employees (CEOs).
     */
    public List<Employee> getRootEmployees() {
        return new ArrayList<>(rootEmployees);
    }

    /**
     * Gets subordinates of an employee.
     */
    public List<Employee> getSubordinates(int employeeId) {
        Employee employee = employeesById.get(employeeId);
        if (employee == null) {
            throw new HierarchyException("Employee with ID " + employeeId + " not found");
        }
        return new ArrayList<>(employee.getSubordinates());
    }

    /**
     * Gets the path from an employee to the root.
     */
    public List<Employee> getPathToRoot(int employeeId) {
        Employee employee = employeesById.get(employeeId);
        if (employee == null) {
            throw new HierarchyException("Employee with ID " + employeeId + " not found");
        }
        
        List<Employee> path = new ArrayList<>();
        Employee current = employee;
        
        while (current != null) {
            path.add(0, current); // Add to beginning to maintain order
            current = current.getManager();
        }
        
        return path;
    }

    /**
     * Clears all data.
     */
    public void clear() {
        employeesById.clear();
        rootEmployees.clear();
        logger.info("Hierarchy data cleared");
    }

    /**
     * Gets the total number of employees.
     */
    public int getEmployeeCount() {
        return employeesById.size();
    }
} 