package com.org.hierarchy;

import com.org.hierarchy.model.Employee;
import com.org.hierarchy.service.HierarchyService;
import com.org.hierarchy.exception.HierarchyException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.DisplayName;
import static org.junit.jupiter.api.Assertions.*;

import java.util.List;

/**
 * Unit tests for HierarchyService.
 */
class HierarchyServiceTest {

    private HierarchyService hierarchyService;

    @BeforeEach
    void setUp() {
        hierarchyService = new HierarchyService();
    }

    @Test
    @DisplayName("Should add employee successfully")
    void testAddEmployee() {
        Employee employee = new Employee(1, "John");
        hierarchyService.addEmployee(employee);
        
        assertEquals(1, hierarchyService.getEmployeeCount());
        assertEquals(employee, hierarchyService.getEmployeeById(1));
    }

    @Test
    @DisplayName("Should throw exception when adding null employee")
    void testAddNullEmployee() {
        assertThrows(HierarchyException.class, () -> {
            hierarchyService.addEmployee(null);
        });
    }

    @Test
    @DisplayName("Should throw exception when adding duplicate employee")
    void testAddDuplicateEmployee() {
        Employee employee1 = new Employee(1, "John");
        Employee employee2 = new Employee(1, "Jane");
        
        hierarchyService.addEmployee(employee1);
        
        assertThrows(HierarchyException.class, () -> {
            hierarchyService.addEmployee(employee2);
        });
    }

    @Test
    @DisplayName("Should build simple hierarchy correctly")
    void testBuildSimpleHierarchy() {
        // CEO
        Employee ceo = new Employee(1, "CEO");
        // Manager
        Employee manager = new Employee(2, "Manager", 1);
        // Employee
        Employee employee = new Employee(3, "Employee", 2);
        
        hierarchyService.addEmployee(ceo);
        hierarchyService.addEmployee(manager);
        hierarchyService.addEmployee(employee);
        
        hierarchyService.buildHierarchy();
        
        List<Employee> rootEmployees = hierarchyService.getRootEmployees();
        assertEquals(1, rootEmployees.size());
        assertEquals("CEO", rootEmployees.get(0).getName());
        
        List<Employee> ceoSubordinates = hierarchyService.getSubordinates(1);
        assertEquals(1, ceoSubordinates.size());
        assertEquals("Manager", ceoSubordinates.get(0).getName());
        
        List<Employee> managerSubordinates = hierarchyService.getSubordinates(2);
        assertEquals(1, managerSubordinates.size());
        assertEquals("Employee", managerSubordinates.get(0).getName());
    }

    @Test
    @DisplayName("Should build challenge hierarchy correctly")
    void testBuildChallengeHierarchy() {
        // Add sample employees from the challenge
        hierarchyService.addEmployee(new Employee(100, "Alan", 150));
        hierarchyService.addEmployee(new Employee(220, "Martin", 100));
        hierarchyService.addEmployee(new Employee(150, "Jamie"));
        hierarchyService.addEmployee(new Employee(275, "Alex", 100));
        hierarchyService.addEmployee(new Employee(400, "Steve", 150));
        hierarchyService.addEmployee(new Employee(190, "David", 400));
        
        hierarchyService.buildHierarchy();
        
        // Check root employees
        List<Employee> rootEmployees = hierarchyService.getRootEmployees();
        assertEquals(1, rootEmployees.size());
        assertEquals("Jamie", rootEmployees.get(0).getName());
        
        // Check Jamie's subordinates
        List<Employee> jamieSubordinates = hierarchyService.getSubordinates(150);
        assertEquals(2, jamieSubordinates.size());
        assertTrue(jamieSubordinates.stream().anyMatch(e -> e.getName().equals("Alan")));
        assertTrue(jamieSubordinates.stream().anyMatch(e -> e.getName().equals("Steve")));
        
        // Check Alan's subordinates
        List<Employee> alanSubordinates = hierarchyService.getSubordinates(100);
        assertEquals(2, alanSubordinates.size());
        assertTrue(alanSubordinates.stream().anyMatch(e -> e.getName().equals("Martin")));
        assertTrue(alanSubordinates.stream().anyMatch(e -> e.getName().equals("Alex")));
        
        // Check Steve's subordinates
        List<Employee> steveSubordinates = hierarchyService.getSubordinates(400);
        assertEquals(1, steveSubordinates.size());
        assertEquals("David", steveSubordinates.get(0).getName());
    }

    @Test
    @DisplayName("Should handle employee with invalid manager")
    void testEmployeeWithInvalidManager() {
        Employee employee = new Employee(1, "Employee", 999); // Invalid manager ID
        
        hierarchyService.addEmployee(employee);
        hierarchyService.buildHierarchy();
        
        // Employee should become a root employee
        List<Employee> rootEmployees = hierarchyService.getRootEmployees();
        assertEquals(1, rootEmployees.size());
        assertEquals("Employee", rootEmployees.get(0).getName());
    }

    @Test
    @DisplayName("Should detect circular reference")
    void testCircularReference() {
        Employee emp1 = new Employee(1, "Emp1", 2);
        Employee emp2 = new Employee(2, "Emp2", 1); // Circular reference
        
        hierarchyService.addEmployee(emp1);
        hierarchyService.addEmployee(emp2);
        
        assertThrows(HierarchyException.class, () -> {
            hierarchyService.buildHierarchy();
        });
    }

    @Test
    @DisplayName("Should generate correct text hierarchy")
    void testGetHierarchyText() {
        // Build simple hierarchy
        hierarchyService.addEmployee(new Employee(1, "CEO"));
        hierarchyService.addEmployee(new Employee(2, "Manager", 1));
        hierarchyService.addEmployee(new Employee(3, "Employee", 2));
        
        hierarchyService.buildHierarchy();
        
        String expected = "CEO\n  Manager\n    Employee\n";
        assertEquals(expected, hierarchyService.getHierarchyText());
    }

    @Test
    @DisplayName("Should generate correct HTML hierarchy")
    void testGetHierarchyHtml() {
        hierarchyService.addEmployee(new Employee(1, "CEO"));
        hierarchyService.addEmployee(new Employee(2, "Manager", 1));
        
        hierarchyService.buildHierarchy();
        
        String html = hierarchyService.getHierarchyHtml();
        assertTrue(html.contains("<div class='hierarchy'>"));
        assertTrue(html.contains("<span class='name'>CEO</span>"));
        assertTrue(html.contains("<span class='name'>Manager</span>"));
    }

    @Test
    @DisplayName("Should generate valid JSON hierarchy")
    void testGetHierarchyJson() {
        hierarchyService.addEmployee(new Employee(1, "CEO"));
        hierarchyService.addEmployee(new Employee(2, "Manager", 1));
        
        hierarchyService.buildHierarchy();
        
        String json = hierarchyService.getHierarchyJson();
        assertNotNull(json);
        assertTrue(json.contains("CEO"));
        assertTrue(json.contains("Manager"));
    }

    @Test
    @DisplayName("Should get correct path to root")
    void testGetPathToRoot() {
        hierarchyService.addEmployee(new Employee(1, "CEO"));
        hierarchyService.addEmployee(new Employee(2, "Manager", 1));
        hierarchyService.addEmployee(new Employee(3, "Employee", 2));
        
        hierarchyService.buildHierarchy();
        
        List<Employee> path = hierarchyService.getPathToRoot(3);
        assertEquals(3, path.size());
        assertEquals("CEO", path.get(0).getName());
        assertEquals("Manager", path.get(1).getName());
        assertEquals("Employee", path.get(2).getName());
    }

    @Test
    @DisplayName("Should throw exception for non-existent employee")
    void testGetNonExistentEmployee() {
        assertThrows(HierarchyException.class, () -> {
            hierarchyService.getEmployeeById(999);
        });
    }

    @Test
    @DisplayName("Should clear all data")
    void testClear() {
        hierarchyService.addEmployee(new Employee(1, "Employee"));
        assertEquals(1, hierarchyService.getEmployeeCount());
        
        hierarchyService.clear();
        assertEquals(0, hierarchyService.getEmployeeCount());
    }

    @Test
    @DisplayName("Should handle empty hierarchy")
    void testEmptyHierarchy() {
        hierarchyService.buildHierarchy();
        
        assertEquals(0, hierarchyService.getRootEmployees().size());
        assertEquals("No employees in hierarchy", hierarchyService.getHierarchyText());
    }

    @Test
    @DisplayName("Should handle multiple root employees")
    void testMultipleRootEmployees() {
        hierarchyService.addEmployee(new Employee(1, "CEO1"));
        hierarchyService.addEmployee(new Employee(2, "CEO2"));
        hierarchyService.addEmployee(new Employee(3, "Manager", 1));
        
        hierarchyService.buildHierarchy();
        
        List<Employee> rootEmployees = hierarchyService.getRootEmployees();
        assertEquals(2, rootEmployees.size());
        assertTrue(rootEmployees.stream().anyMatch(e -> e.getName().equals("CEO1")));
        assertTrue(rootEmployees.stream().anyMatch(e -> e.getName().equals("CEO2")));
    }
} 