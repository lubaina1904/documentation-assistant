import asyncio
import json
import ast
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, asdict
import mcp.types as types
from mcp.server import Server
from mcp.server.stdio import stdio_server

@dataclass
class FunctionInfo:
    name: str
    docstring: Optional[str]
    params: List[str]
    returns: Optional[str]
    line_number: int
    
@dataclass
class ClassInfo:
    name: str
    docstring: Optional[str]
    methods: List[FunctionInfo]
    line_number: int

@dataclass
class ModuleInfo:
    path: str
    docstring: Optional[str]
    functions: List[FunctionInfo]
    classes: List[ClassInfo]
    imports: List[str]

class CodeAnalyzer:
    
    @staticmethod
    def extract_docstring(node) -> Optional[str]:
        """Extract docstring from AST node"""
        if (isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Module)) and 
            node.body and isinstance(node.body[0], ast.Expr) and 
            isinstance(node.body[0].value, ast.Constant)):
            return node.body[0].value.value
        return None
    
    @staticmethod
    def get_function_signature(node: ast.FunctionDef) -> tuple:
        params = [arg.arg for arg in node.args.args]
        returns = ast.unparse(node.returns) if node.returns else None
        return params, returns
    
    def analyze_file(self, filepath: Path) -> Optional[ModuleInfo]:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            tree = ast.parse(content)
            
            # Extract module docstring
            module_docstring = self.extract_docstring(tree)
            
            # Extract imports
            imports = []
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports.extend([alias.name for alias in node.names])
                elif isinstance(node, ast.ImportFrom):
                    imports.append(f"{node.module}.{node.names[0].name}")
            
            # Extract functions
            functions = []
            for node in tree.body:
                if isinstance(node, ast.FunctionDef):
                    params, returns = self.get_function_signature(node)
                    functions.append(FunctionInfo(
                        name=node.name,
                        docstring=self.extract_docstring(node),
                        params=params,
                        returns=returns,
                        line_number=node.lineno
                    ))
            
            # Extract classes
            classes = []
            for node in tree.body:
                if isinstance(node, ast.ClassDef):
                    methods = []
                    for item in node.body:
                        if isinstance(item, ast.FunctionDef):
                            params, returns = self.get_function_signature(item)
                            methods.append(FunctionInfo(
                                name=item.name,
                                docstring=self.extract_docstring(item),
                                params=params,
                                returns=returns,
                                line_number=item.lineno
                            ))
                    
                    classes.append(ClassInfo(
                        name=node.name,
                        docstring=self.extract_docstring(node),
                        methods=methods,
                        line_number=node.lineno
                    ))
            
            return ModuleInfo(
                path=str(filepath),
                docstring=module_docstring,
                functions=functions,
                classes=classes,
                imports=imports
            )
        except Exception as e:
            print(f"Error analyzing {filepath}: {e}")
            return None

class DocumentationGenerator:
    
    
    @staticmethod
    def generate_readme(project_name: str, modules: List[ModuleInfo]) -> str:
        
        readme = f"# {project_name}\n\n"
        readme += "## Overview\n\n"
        readme += "Auto-generated documentation for the project.\n\n"
        
        readme += "## Installation\n\n"
        readme += "```bash\n"
        readme += "pip install -r requirements.txt\n"
        readme += "```\n\n"
        
        readme += "## Modules\n\n"
        for module in modules:
            module_name = Path(module.path).stem
            readme += f"### {module_name}\n\n"
            if module.docstring:
                readme += f"{module.docstring}\n\n"
            
            if module.functions:
                readme += "Functions:\n"
                for func in module.functions:
                    readme += f"- `{func.name}({', '.join(func.params)})`\n"
                readme += "\n"
            
            if module.classes:
                readme += "Classes:\n"
                for cls in module.classes:
                    readme += f"- `{cls.name}`\n"
                readme += "\n"
        
        readme += "Usage\n\n"
        readme += "```python\n"
        readme += "# Example usage\n"
        readme += "import module_name\n"
        readme += "```\n\n"
        
        readme += "License\n\n"
        readme += "MIT License\n"
        
        return readme
    
    @staticmethod
    def generate_api_docs(modules: List[ModuleInfo]) -> str:
        docs = "# API Documentation\n\n"
        
        for module in modules:
            module_name = Path(module.path).stem
            docs += f"Module: {module_name}\n\n"
            
            if module.docstring:
                docs += f"{module.docstring}\n\n"
            
            # Document classes
            for cls in module.classes:
                docs += f"Class: `{cls.name}`\n\n"
                if cls.docstring:
                    docs += f"{cls.docstring}\n\n"
                
                docs += "Methods:\n\n"
                for method in cls.methods:
                    docs += f"`{method.name}({', '.join(method.params)})`\n\n"
                    if method.docstring:
                        docs += f"{method.docstring}\n\n"
                    
                    docs += "Parameters:\n"
                    for param in method.params:
                        docs += f"- `{param}`\n"
                    docs += "\n"
                    
                    if method.returns:
                        docs += f"Returns:`{method.returns}`\n\n"
                    
                    docs += "---\n\n"
            
            # Document functions
            for func in module.functions:
                docs += f"Function: `{func.name}({', '.join(func.params)})`\n\n"
                if func.docstring:
                    docs += f"{func.docstring}\n\n"
                
                docs += "Parameters:\n"
                for param in func.params:
                    docs += f"- `{param}`\n"
                docs += "\n"
                
                if func.returns:
                    docs += f"Returns: `{func.returns}`\n\n"
                
                docs += "---\n\n"
        
        return docs
    
    @staticmethod
    def generate_setup_guide(project_name: str, modules: List[ModuleInfo]) -> str:
        
        guide = f" {project_name} Setup Guide\n\n"
        
        guide += "Prerequisites\n\n"
        guide += "- Python 3.8 or higher\n"
        guide += "- pip package manager\n\n"
        
        guide += "Installation Steps\n\n"
        guide += "1. Clone the repository:\n"
        guide += "```bash\n"
        guide += f"git clone <repository-url>\n"
        guide += f"cd {project_name}\n"
        guide += "```\n\n"
        
        guide += "2. Create virtual environment:\n"
        guide += "```bash\n"
        guide += "python -m venv venv\n"
        guide += "source venv/bin/activate  # On Windows: venv\\Scripts\\activate\n"
        guide += "```\n\n"
        
        guide += "3. Install dependencies:\n"
        guide += "```bash\n"
        guide += "pip install -r requirements.txt\n"
        guide += "```\n\n"
        
        # Extract unique imports
        all_imports = set()
        for module in modules:
            all_imports.update(module.imports)
        
        if all_imports:
            guide += "Dependencies\n\n"
            guide += "The project uses the following packages:\n"
            for imp in sorted(all_imports):
                guide += f"- {imp}\n"
            guide += "\n"
        
        guide += "Configuration\n\n"
        guide += "1. Copy the example configuration:\n"
        guide += "```bash\n"
        guide += "cp config.example.py config.py\n"
        guide += "```\n\n"
        
        guide += "2. Edit `config.py` with your settings\n\n"
        
        guide += "Running the Project\n\n"
        guide += "```bash\n"
        guide += "python main.py\n"
        guide += "```\n\n"
        
        guide += "Troubleshooting\n\n"
        guide += "Common Issues\n\n"
        guide += "Import Errors:\n"
        guide += "- Ensure all dependencies are installed\n"
        guide += "- Check Python version compatibility\n\n"
        
        guide += "Permission Errors:\n"
        guide += "- Run with appropriate permissions\n"
        guide += "- Check file ownership\n\n"
        
        return guide

# MCP Server Implementation
app = Server("documentation-assistant")

# Store analyzed data
code_database: Dict[str, List[ModuleInfo]] = {}

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="scan_repository",
            description="Scan a repository and analyze all Python files",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path to the repository root"
                    },
                    "project_name": {
                        "type": "string",
                        "description": "Name of the project"
                    }
                },
                "required": ["path", "project_name"]
            }
        ),
        types.Tool(
            name="generate_readme",
            description="Generate README.md for a scanned project",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_name": {
                        "type": "string",
                        "description": "Name of the project"
                    }
                },
                "required": ["project_name"]
            }
        ),
        types.Tool(
            name="generate_api_docs",
            description="Generate API documentation for a scanned project",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_name": {
                        "type": "string",
                        "description": "Name of the project"
                    }
                },
                "required": ["project_name"]
            }
        ),
        types.Tool(
            name="generate_setup_guide",
            description="Generate setup guide for a scanned project",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_name": {
                        "type": "string",
                        "description": "Name of the project"
                    }
                },
                "required": ["project_name"]
            }
        ),
        types.Tool(
            name="explain_code",
            description="Explain a specific function or class from the codebase",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_name": {
                        "type": "string",
                        "description": "Name of the project"
                    },
                    "item_name": {
                        "type": "string",
                        "description": "Name of the function or class"
                    }
                },
                "required": ["project_name", "item_name"]
            }
        ),
        types.Tool(
            name="list_dependencies",
            description="List all dependencies for a scanned project",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_name": {
                        "type": "string",
                        "description": "Name of the project"
                    }
                },
                "required": ["project_name"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[types.TextContent]:
    if name == "scan_repository":
        path = arguments["path"]
        project_name = arguments["project_name"]
        
        analyzer = CodeAnalyzer()
        modules = []
        
        # Scan all Python files
        repo_path = Path(path)
        if not repo_path.exists():
            return [types.TextContent(
                type="text",
                text=f"Error: Path {path} does not exist"
            )]
        
        for py_file in repo_path.rglob("*.py"):
            module_info = analyzer.analyze_file(py_file)
            if module_info:
                modules.append(module_info)
        
        # Store in database
        code_database[project_name] = modules
        
        summary = f"Scanned {len(modules)} Python files\n\n"
        summary += f"Found:\n"
        total_functions = sum(len(m.functions) for m in modules)
        total_classes = sum(len(m.classes) for m in modules)
        summary += f"- {total_functions} functions\n"
        summary += f"- {total_classes} classes\n"
        
        return [types.TextContent(type="text", text=summary)]
    
    elif name == "generate_readme":
        project_name = arguments["project_name"]
        
        if project_name not in code_database:
            return [types.TextContent(
                type="text",
                text=f"Project {project_name} not found. Please scan it first."
            )]
        
        generator = DocumentationGenerator()
        readme = generator.generate_readme(project_name, code_database[project_name])
        
        return [types.TextContent(type="text", text=readme)]
    
    elif name == "generate_api_docs":
        project_name = arguments["project_name"]
        
        if project_name not in code_database:
            return [types.TextContent(
                type="text",
                text=f"Project {project_name} not found. Please scan it first."
            )]
        
        generator = DocumentationGenerator()
        docs = generator.generate_api_docs(code_database[project_name])
        
        return [types.TextContent(type="text", text=docs)]
    
    elif name == "generate_setup_guide":
        project_name = arguments["project_name"]
        
        if project_name not in code_database:
            return [types.TextContent(
                type="text",
                text=f"Project {project_name} not found. Please scan it first."
            )]
        
        generator = DocumentationGenerator()
        guide = generator.generate_setup_guide(project_name, code_database[project_name])
        
        return [types.TextContent(type="text", text=guide)]
    
    elif name == "explain_code":
        project_name = arguments["project_name"]
        item_name = arguments["item_name"]
        
        if project_name not in code_database:
            return [types.TextContent(
                type="text",
                text=f"Project {project_name} not found. Please scan it first."
            )]
        
        # Search for the item
        explanation = f"Explanation: {item_name}\n\n"
        found = False
        
        for module in code_database[project_name]:
            # Check functions
            for func in module.functions:
                if func.name == item_name:
                    found = True
                    explanation += f"Function in {Path(module.path).name}\n\n"
                    explanation += f"Signature: `{func.name}({', '.join(func.params)})`\n\n"
                    if func.docstring:
                        explanation += f"Description: {func.docstring}\n\n"
                    if func.returns:
                        explanation += f"Returns: `{func.returns}`\n\n"
                    explanation += f"Location: Line {func.line_number}\n\n"
            
            # Check classes
            for cls in module.classes:
                if cls.name == item_name:
                    found = True
                    explanation += f"Class in {Path(module.path).name}\n\n"
                    explanation += f"Name: `{cls.name}`\n\n"
                    if cls.docstring:
                        explanation += f"cd Desktop/documentation-assistantDescription:{cls.docstring}\n\n"
                    explanation += f"Methods: {len(cls.methods)}\n\n"
                    explanation += f"Location: Line {cls.line_number}\n\n"
        
        if not found:
            explanation = f"Item '{item_name}' not found in project {project_name}"
        
        return [types.TextContent(type="text", text=explanation)]
    
    elif name == "list_dependencies":
        project_name = arguments["project_name"]
        
        if project_name not in code_database:
            return [types.TextContent(
                type="text",
                text=f"Project {project_name} not found. Please scan it first."
            )]
        
        all_imports = set()
        for module in code_database[project_name]:
            all_imports.update(module.imports)
        
        deps = f"Dependencies for {project_name}\n\n"
        deps += "The following packages are imported:\n\n"
        for imp in sorted(all_imports):
            deps += f"- {imp}\n"
        
        return [types.TextContent(type="text", text=deps)]
    
    return [types.TextContent(type="text", text="Unknown tool")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())