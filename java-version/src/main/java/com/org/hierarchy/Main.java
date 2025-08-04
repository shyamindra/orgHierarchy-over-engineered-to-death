package com.org.hierarchy;

import com.org.hierarchy.model.Employee;
import com.org.hierarchy.service.HierarchyService;
import com.org.hierarchy.exception.HierarchyException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Main application class for the Organizational Hierarchy challenge.
 */
public class Main {
    private static final Logger logger = LoggerFactory.getLogger(Main.class);

    public static void main(String[] args) {
        logger.info("Starting Organizational Hierarchy Application");
        
        try {
            // Create hierarchy service
            HierarchyService hierarchyService = new HierarchyService();
            
            // Add sample employees from the coding challenge
            addSampleEmployees(hierarchyService);
            
            // Build the hierarchy
            hierarchyService.buildHierarchy();
            
            // Display results
            displayResults(hierarchyService);
            
            // Demonstrate additional features
            demonstrateAdditionalFeatures(hierarchyService);
            
        } catch (Exception e) {
            logger.error("Application error", e);
            System.err.println("Error: " + e.getMessage());
            System.exit(1);
        }
        
        logger.info("Application completed successfully");
    }

    /**
     * Adds the sample employees from the coding challenge.
     */
    private static void addSampleEmployees(HierarchyService hierarchyService) {
        logger.info("Adding sample employees from the coding challenge");
        
        // Sample data from the challenge
        hierarchyService.addEmployee(new Employee(100, "Alan", 150));
        hierarchyService.addEmployee(new Employee(220, "Martin", 100));
        hierarchyService.addEmployee(new Employee(150, "Jamie"));
        hierarchyService.addEmployee(new Employee(275, "Alex", 100));
        hierarchyService.addEmployee(new Employee(400, "Steve", 150));
        hierarchyService.addEmployee(new Employee(190, "David", 400));
        
        logger.info("Added {} employees", hierarchyService.getEmployeeCount());
    }

    /**
     * Displays the hierarchy in different formats.
     */
    private static void displayResults(HierarchyService hierarchyService) {
        System.out.println("\n" + "=".repeat(50));
        System.out.println("ORGANIZATIONAL HIERARCHY");
        System.out.println("=".repeat(50));
        
        // Display as text (matches challenge output)
        System.out.println("\nHierarchy (Text Format):");
        System.out.println("-".repeat(30));
        System.out.println(hierarchyService.getHierarchyText());
        
        // Display as JSON
        System.out.println("\nHierarchy (JSON Format):");
        System.out.println("-".repeat(30));
        System.out.println(hierarchyService.getHierarchyJson());
        
        // Display as HTML
        System.out.println("\nHierarchy (HTML Format):");
        System.out.println("-".repeat(30));
        System.out.println(hierarchyService.getHierarchyHtml());
        
        System.out.println("=".repeat(50));
    }

    /**
     * Demonstrates additional features of the hierarchy service.
     */
    private static void demonstrateAdditionalFeatures(HierarchyService hierarchyService) {
        System.out.println("\n" + "=".repeat(50));
        System.out.println("ADDITIONAL FEATURES DEMONSTRATION");
        System.out.println("=".repeat(50));
        
        // Show all employees
        System.out.println("\nAll Employees:");
        hierarchyService.getAllEmployees().forEach(emp -> 
            System.out.printf("  %s (ID: %d, Manager: %s)%n", 
                emp.getName(), emp.getId(), 
                emp.getManagerId() != null ? emp.getManagerId().toString() : "None"));
        
        // Show subordinates of specific employees
        System.out.println("\nSubordinates of Alan (ID: 100):");
        hierarchyService.getSubordinates(100).forEach(emp -> 
            System.out.println("  " + emp.getName()));
        
        System.out.println("\nSubordinates of Jamie (ID: 150):");
        hierarchyService.getSubordinates(150).forEach(emp -> 
            System.out.println("  " + emp.getName()));
        
        // Show path to root for specific employees
        System.out.println("\nPath to root for David (ID: 190):");
        hierarchyService.getPathToRoot(190).forEach(emp -> 
            System.out.println("  " + emp.getName()));
        
        System.out.println("\nPath to root for Martin (ID: 220):");
        hierarchyService.getPathToRoot(220).forEach(emp -> 
            System.out.println("  " + emp.getName()));
        
        // Show root employees (CEOs)
        System.out.println("\nRoot Employees (CEOs):");
        hierarchyService.getRootEmployees().forEach(emp -> 
            System.out.println("  " + emp.getName()));
        
        System.out.println("=".repeat(50));
    }

    /**
     * Demonstrates error handling with invalid data.
     */
    public static void demonstrateErrorHandling() {
        System.out.println("\n" + "=".repeat(50));
        System.out.println("ERROR HANDLING DEMONSTRATION");
        System.out.println("=".repeat(50));
        
        HierarchyService service = new HierarchyService();
        
        try {
            // Try to add null employee
            service.addEmployee(null);
        } catch (HierarchyException e) {
            System.out.println("Caught expected error: " + e.getMessage());
        }
        
        try {
            // Try to add duplicate employee
            service.addEmployee(new Employee(1, "John"));
            service.addEmployee(new Employee(1, "Jane")); // Same ID
        } catch (HierarchyException e) {
            System.out.println("Caught expected error: " + e.getMessage());
        }
        
        try {
            // Try to get employee that doesn't exist
            service.getEmployeeById(999);
        } catch (HierarchyException e) {
            System.out.println("Caught expected error: " + e.getMessage());
        }
        
        System.out.println("=".repeat(50));
    }
} 