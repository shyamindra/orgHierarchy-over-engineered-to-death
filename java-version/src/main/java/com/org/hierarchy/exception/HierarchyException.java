package com.org.hierarchy.exception;

/**
 * Custom exception for hierarchy-related errors.
 */
public class HierarchyException extends RuntimeException {
    
    public HierarchyException(String message) {
        super(message);
    }
    
    public HierarchyException(String message, Throwable cause) {
        super(message, cause);
    }
    
    public HierarchyException(Throwable cause) {
        super(cause);
    }
} 