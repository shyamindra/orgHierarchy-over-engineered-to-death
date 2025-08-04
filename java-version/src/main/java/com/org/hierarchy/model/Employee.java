package com.org.hierarchy.model;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonProperty;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

/**
 * Represents an employee in the organizational hierarchy.
 */
public class Employee {
    private int id;
    private String name;
    private Integer managerId;
    
    @JsonIgnore
    private Employee manager;
    
    @JsonIgnore
    private List<Employee> subordinates = new ArrayList<>();

    // Default constructor for JSON deserialization
    public Employee() {}

    public Employee(int id, String name, Integer managerId) {
        this.id = id;
        this.name = name;
        this.managerId = managerId;
    }

    public Employee(int id, String name) {
        this.id = id;
        this.name = name;
        this.managerId = null;
    }

    // Getters and Setters
    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    @JsonProperty("manager_id")
    public Integer getManagerId() {
        return managerId;
    }

    public void setManagerId(Integer managerId) {
        this.managerId = managerId;
    }

    @JsonIgnore
    public Employee getManager() {
        return manager;
    }

    @JsonProperty("subordinates")
    public List<Employee> getSubordinatesForJson() {
        return subordinates;
    }

    public void setManager(Employee manager) {
        this.manager = manager;
    }

    public List<Employee> getSubordinates() {
        return subordinates;
    }

    public void setSubordinates(List<Employee> subordinates) {
        this.subordinates = subordinates;
    }

    public void addSubordinate(Employee subordinate) {
        if (subordinate != null) {
            subordinates.add(subordinate);
            subordinate.setManager(this);
        }
    }

    public void removeSubordinate(Employee subordinate) {
        if (subordinates.remove(subordinate)) {
            subordinate.setManager(null);
        }
    }

    @JsonIgnore
    public boolean isCEO() {
        return managerId == null;
    }

    @JsonIgnore
    public boolean hasSubordinates() {
        return !subordinates.isEmpty();
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Employee employee = (Employee) o;
        return id == employee.id;
    }

    @Override
    public int hashCode() {
        return Objects.hash(id);
    }

    @Override
    public String toString() {
        return "Employee{" +
                "id=" + id +
                ", name='" + name + '\'' +
                ", managerId=" + managerId +
                '}';
    }
} 