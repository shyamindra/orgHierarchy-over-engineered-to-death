from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.models.schemas import HierarchyNode, HierarchyResponse
from app.services.validation_service import ValidationService
from app.utils.logger import get_logger

logger = get_logger(__name__)


class HierarchyService:
    """Service for building and displaying organizational hierarchies."""
    
    def __init__(self, db: Session):
        self.db = db
        self.validation_service = ValidationService(db)
    
    def build_hierarchy(self) -> HierarchyResponse:
        """Build the complete organizational hierarchy."""
        try:
            # Get all employees
            all_employees = self.db.query(Employee).all()
            
            # Validate hierarchy integrity
            orphaned, circular_refs = self.validation_service.validate_hierarchy_integrity()
            
            # Build hierarchy tree
            root_nodes = self._build_hierarchy_tree(all_employees)
            
            logger.info(
                "Hierarchy built successfully",
                total_employees=len(all_employees),
                root_nodes_count=len(root_nodes),
                orphaned_count=len(orphaned),
                circular_refs_count=len(circular_refs)
            )
            
            return HierarchyResponse(
                root_nodes=root_nodes,
                total_employees=len(all_employees),
                orphaned_employees=orphaned,
                circular_references=circular_refs
            )
            
        except Exception as e:
            logger.error("Failed to build hierarchy", error=str(e))
            raise
    
    def _build_hierarchy_tree(self, employees: List[Employee]) -> List[HierarchyNode]:
        """Build hierarchy tree from flat employee list."""
        # Create employee lookup
        employee_map = {emp.id: emp for emp in employees}
        
        # Initialize nodes
        nodes = {}
        for emp in employees:
            nodes[emp.id] = HierarchyNode(
                id=emp.id,
                name=emp.name,
                manager_id=emp.manager_id,
                level=0,
                children=[]
            )
        
        # Build tree structure
        root_nodes = []
        for emp in employees:
            node = nodes[emp.id]
            
            if emp.manager_id is None:
                # Root node (CEO)
                root_nodes.append(node)
            else:
                # Add to parent's children
                if emp.manager_id in nodes:
                    parent_node = nodes[emp.manager_id]
                    parent_node.children.append(node)
                    # Calculate level
                    node.level = parent_node.level + 1
        
        # Sort children by name for consistent output
        self._sort_hierarchy_nodes(root_nodes)
        
        return root_nodes
    
    def _sort_hierarchy_nodes(self, nodes: List[HierarchyNode]) -> None:
        """Sort hierarchy nodes recursively by name."""
        nodes.sort(key=lambda x: x.name)
        for node in nodes:
            self._sort_hierarchy_nodes(node.children)
    
    def get_hierarchy_text(self) -> str:
        """Get hierarchy as formatted text output."""
        hierarchy = self.build_hierarchy()
        return self._format_hierarchy_text(hierarchy.root_nodes)
    
    def _format_hierarchy_text(self, nodes: List[HierarchyNode], level: int = 0) -> str:
        """Format hierarchy nodes as text with proper indentation."""
        result = []
        indent = "  " * level
        
        for node in nodes:
            result.append(f"{indent}{node.name}")
            if node.children:
                result.append(self._format_hierarchy_text(node.children, level + 1))
        
        return "\n".join(result)
    
    def get_hierarchy_html(self) -> str:
        """Get hierarchy as HTML output."""
        hierarchy = self.build_hierarchy()
        return self._format_hierarchy_html(hierarchy)
    
    def _format_hierarchy_html(self, hierarchy: HierarchyResponse) -> str:
        """Format hierarchy as HTML."""
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Organizational Hierarchy</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                .hierarchy { margin: 20px 0; }
                .node { margin: 10px 0; }
                .children { margin-left: 30px; border-left: 2px solid #ccc; padding-left: 10px; }
                .name { font-weight: bold; color: #333; }
                .level-0 { color: #2c3e50; font-size: 18px; }
                .level-1 { color: #34495e; font-size: 16px; }
                .level-2 { color: #7f8c8d; font-size: 14px; }
                .level-3 { color: #95a5a6; font-size: 12px; }
                .stats { background: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0; }
                .error { color: #e74c3c; }
                .warning { color: #f39c12; }
            </style>
        </head>
        <body>
            <h1>Organizational Hierarchy</h1>
        """
        
        # Add statistics
        html += f"""
            <div class="stats">
                <h3>Statistics</h3>
                <p><strong>Total Employees:</strong> {hierarchy.total_employees}</p>
                <p><strong>Root Nodes:</strong> {len(hierarchy.root_nodes)}</p>
                <p><strong>Orphaned Employees:</strong> {len(hierarchy.orphaned_employees)}</p>
                <p><strong>Circular References:</strong> {len(hierarchy.circular_references)}</p>
            </div>
        """
        
        # Add hierarchy tree
        html += '<div class="hierarchy">'
        html += self._format_nodes_html(hierarchy.root_nodes)
        html += '</div>'
        
        # Add orphaned employees
        if hierarchy.orphaned_employees:
            html += '<h3 class="warning">Orphaned Employees</h3><ul>'
            for emp in hierarchy.orphaned_employees:
                html += f'<li>{emp.name} (ID: {emp.id}) - Invalid Manager ID: {emp.manager_id}</li>'
            html += '</ul>'
        
        # Add circular references
        if hierarchy.circular_references:
            html += '<h3 class="error">Circular References</h3><ul>'
            for ref in hierarchy.circular_references:
                html += f'<li>Employee {ref["employee_id"]} -> Manager {ref["manager_id"]} (Path: {" -> ".join(map(str, ref["cycle_path"]))})</li>'
            html += '</ul>'
        
        html += """
        </body>
        </html>
        """
        
        return html
    
    def _format_nodes_html(self, nodes: List[HierarchyNode]) -> str:
        """Format nodes as HTML recursively."""
        html = ""
        for node in nodes:
            html += f'<div class="node">'
            html += f'<div class="name level-{min(node.level, 3)}">{node.name}</div>'
            if node.children:
                html += '<div class="children">'
                html += self._format_nodes_html(node.children)
                html += '</div>'
            html += '</div>'
        return html
    
    def get_employee_path(self, employee_id: int) -> List[Employee]:
        """Get the path from root to a specific employee."""
        try:
            employee = self.validation_service.validate_employee_exists(employee_id)
            path = []
            current = employee
            
            # Build path from employee to root
            while current:
                path.insert(0, current)
                if current.manager_id:
                    current = self.db.query(Employee).filter(Employee.id == current.manager_id).first()
                else:
                    break
            
            logger.debug("Employee path retrieved", employee_id=employee_id, path_length=len(path))
            return path
            
        except Exception as e:
            logger.error("Failed to get employee path", error=str(e), employee_id=employee_id)
            raise 