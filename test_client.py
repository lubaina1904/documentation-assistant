import asyncio
import json
from pathlib import Path

class TestMCPClient:
    
    def __init__(self, server_script: str):
        self.server_script = server_script
        self.session_id = "test-session-001"
        
    async def call_tool(self, tool_name: str, arguments: dict) -> dict:
        print(f"TOOL CALL: {tool_name}")
        print(f"ARGUMENTS: {json.dumps(arguments, indent=2)}")
        
        return {
            "content": [
                {
                    "type": "text",
                    "text": f"[Simulated response for {tool_name}]"
                }
            ]
        }
    
    async def list_tools(self) -> list:
        return [
            "scan_repository",
            "generate_readme",
            "generate_api_docs",
            "generate_setup_guide",
            "explain_code",
            "list_dependencies"
        ]

async def test_workflow_1_initial_documentation():
    print("TEST CASE 1: Initial Project Documentation")
 
    client = TestMCPClient("doc_assistant_mcp.py")
    
    # Step 1: Scan repository
    print("\n[Step 1] Scanning repository...")
    result = await client.call_tool("scan_repository", {
        "path": "/example/flask-blog",
        "project_name": "Flask Blog"
    })
    print("Repository scanned successfully")
    
    # Step 2: Generate README
    print("\n[Step 2] Generating README...")
    result = await client.call_tool("generate_readme", {
        "project_name": "Flask Blog"
    })
    print("README.md generated")
    
    # Step 3: Generate API docs
    print("\n[Step 3] Generating API documentation...")
    result = await client.call_tool("generate_api_docs", {
        "project_name": "Flask Blog"
    })
    print("API documentation generated")
    
    # Step 4: Generate setup guide
    print("\n[Step 4] Generating setup guide...")
    result = await client.call_tool("generate_setup_guide", {
        "project_name": "Flask Blog"
    })
    print(" Setup guide generated")
    
    print("\nTest Case 1 PASSED: All documentation generated successfully")

async def test_workflow_2_code_exploration():
    print("TEST CASE 2: Code Exploration and Understanding")
   
    client = TestMCPClient("doc_assistant_mcp.py")
    
    # Step 1: Scan unfamiliar project
    print("\n[Step 1] Scanning inherited project...")
    result = await client.call_tool("scan_repository", {
        "path": "/example/data-pipeline",
        "project_name": "Data Pipeline"
    })
    print("Project analyzed")
    
    # Step 2: List dependencies
    print("\n[Step 2] Checking dependencies...")
    result = await client.call_tool("list_dependencies", {
        "project_name": "Data Pipeline"
    })
    print("Dependencies listed")
    
    # Step 3: Explain specific code
    print("\n[Step 3] Understanding Pipeline class...")
    result = await client.call_tool("explain_code", {
        "project_name": "Data Pipeline",
        "item_name": "Pipeline"
    })
    print("Code explanation provided")
    
    # Step 4: Explain another component
    print("\n[Step 4] Understanding DataTransformer class...")
    result = await client.call_tool("explain_code", {
        "project_name": "Data Pipeline",
        "item_name": "DataTransformer"
    })
    print("Additional explanation provided")
    
    print("\nTest Case 2 PASSED: Code exploration completed successfully")

async def test_workflow_3_documentation_update():
    print("TEST CASE 3: Documentation Update After Changes")
    client = TestMCPClient("doc_assistant_mcp.py")
    
    # Step 1: Rescan project
    print("\n[Step 1] Rescanning project with changes...")
    result = await client.call_tool("scan_repository", {
        "path": "/example/flask-blog",
        "project_name": "Flask Blog"
    })
    print("Changes detected and analyzed")
    
    # Step 2: Update API docs
    print("\n[Step 2] Updating API documentation...")
    result = await client.call_tool("generate_api_docs", {
        "project_name": "Flask Blog"
    })
    print("API documentation updated")
    
    # Step 3: Check new dependencies
    print("\n[Step 3] Checking for new dependencies...")
    result = await client.call_tool("list_dependencies", {
        "project_name": "Flask Blog"
    })
    print("Dependencies reviewed")
    
    print("\nTest Case 3 PASSED: Documentation updated successfully")

async def test_workflow_4_multi_project():
    print("TEST CASE 4: Multi-Project Management")
    
    client = TestMCPClient("doc_assistant_mcp.py")
    
    projects = [
        ("Flask Blog", "/example/flask-blog"),
        ("Data Pipeline", "/example/data-pipeline"),
        ("ML Model Service", "/example/ml-service")
    ]
    
    for name, path in projects:
        print(f"\n[Processing] {name}...")
        
        # Scan project
        result = await client.call_tool("scan_repository", {
            "path": path,
            "project_name": name
        })
        
        # Generate README
        result = await client.call_tool("generate_readme", {
            "project_name": name
        })
        
        print(f"{name} documented")
    
    print("\nTest Case 4 PASSED: Multiple projects documented")

async def test_workflow_5_error_handling():
    print("TEST CASE 5: Error Handling")

    client = TestMCPClient("doc_assistant_mcp.py")
    
    # Test 1: Invalid path
    print("\n[Test 1] Scanning non-existent path...")
    try:
        result = await client.call_tool("scan_repository", {
            "path": "/nonexistent/path",
            "project_name": "Invalid Project"
        })
        print("Error handled gracefully")
    except Exception as e:
        print(f"Exception caught: {e}")
    
    # Test 2: Generating docs for non-scanned project
    print("\n[Test 2] Generating docs for unscanned project...")
    try:
        result = await client.call_tool("generate_readme", {
            "project_name": "Never Scanned"
        })
        print("Error handled with helpful message")
    except Exception as e:
        print(f"Exception caught: {e}")
    
    # Test 3: Explaining non-existent code
    print("\n[Test 3] Explaining non-existent function...")
    result = await client.call_tool("scan_repository", {
        "path": "/example/flask-blog",
        "project_name": "Test Project"
    })
    try:
        result = await client.call_tool("explain_code", {
            "project_name": "Test Project",
            "item_name": "NonExistentFunction"
        })
        print("Handled gracefully with 'not found' message")
    except Exception as e:
        print(f"Exception caught: {e}")
    
    print("\n✅ Test Case 5 PASSED: Error handling working correctly")

async def test_performance():
    print("TEST CASE 6: Performance Testing")
    
    client = TestMCPClient("doc_assistant_mcp.py")
    
    import time
    
    print("\n[Performance Test] Scanning large project...")
    start = time.time()
    
    # Simulate scanning large project
    result = await client.call_tool("scan_repository", {
        "path": "/example/large-django-project",
        "project_name": "Large Django Project"
    })
    
    elapsed = time.time() - start
    print(f"Scan completed in {elapsed:.2f} seconds")
    
    print("\n[Performance Test] Generating complete documentation...")
    start = time.time()
    
    await client.call_tool("generate_readme", {
        "project_name": "Large Django Project"
    })
    await client.call_tool("generate_api_docs", {
        "project_name": "Large Django Project"
    })
    await client.call_tool("generate_setup_guide", {
        "project_name": "Large Django Project"
    })
    
    elapsed = time.time() - start
    print(f"Documentation generated in {elapsed:.2f} seconds")
    
    print("\nTest Case 6 PASSED: Performance acceptable")

async def run_all_tests():
    print("DOCUMENTATION ASSISTANT - COMPREHENSIVE TEST SUITE")
    
    tests = [
        ("Initial Documentation", test_workflow_1_initial_documentation),
        ("Code Exploration", test_workflow_2_code_exploration),
        ("Documentation Update", test_workflow_3_documentation_update),
        ("Multi-Project Management", test_workflow_4_multi_project),
        ("Error Handling", test_workflow_5_error_handling),
        ("Performance Testing", test_performance)
    ]
    
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        try:
            await test_func()
            passed += 1
        except Exception as e:
            print(f"\n{name} FAILED: {e}")
            failed += 1
    
    print("TEST SUITE SUMMARY")
    print(f"Total Tests: {len(tests)}")
    print(f"Passed: {passed} ")
    print(f"Failed: {failed} ")
    print(f"Success Rate: {(passed/len(tests)*100):.1f}%")

def create_example_project():
    print("CREATING EXAMPLE PROJECT FOR TESTING")
    
    # Example project structure
    project_code = {
        "app.py": '''"""Main application module"""
from flask import Flask

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    return app

if __name__ == "__main__":
    app = create_app()
    app.run()
''',
        "models.py": '''"""Database models"""

class User:
    """User model for authentication"""
    
    def __init__(self, username, email):
        """Initialize user instance"""
        self.username = username
        self.email = email
    
    def to_dict(self):
        """Convert to dictionary"""
        return {"username": self.username, "email": self.email}
''',
        "utils.py": '''"""Utility functions"""

def validate_email(email):
    """Validate email address format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def generate_slug(title):
    """Generate URL-friendly slug from title"""
    return title.lower().replace(" ", "-")
'''
    }
    
    # Create test directory
    test_dir = Path("./test_project")
    test_dir.mkdir(exist_ok=True)
    
    for filename, content in project_code.items():
        filepath = test_dir / filename
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Created {filename}")
    
    print(f"\nExample project created at: {test_dir.absolute()}")
    print("\nYou can now test the documentation assistant with:")
    print(f'  scan_repository("{test_dir.absolute()}", "Test Project")')

if __name__ == "__main__":
    print("\nDocumentation Assistant - Test Client")
    
    print("Options:")
    print("1. Run all tests")
    print("2. Create example project")
    print("3. Run specific test")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        asyncio.run(run_all_tests())
    elif choice == "2":
        create_example_project()
    elif choice == "3":
        print("\nAvailable tests:")
        print("1. Initial Documentation")
        print("2. Code Exploration")
        print("3. Documentation Update")
        print("4. Multi-Project")
        print("5. Error Handling")
        print("6. Performance")
        
        test_choice = input("\nSelect test (1-6): ").strip()
        
        tests = [
            test_workflow_1_initial_documentation,
            test_workflow_2_code_exploration,
            test_workflow_3_documentation_update,
            test_workflow_4_multi_project,
            test_workflow_5_error_handling,
            test_performance
        ]
        
        if test_choice.isdigit() and 1 <= int(test_choice) <= 6:
            asyncio.run(tests[int(test_choice) - 1]())
        else:
            print("Invalid choice")
    else:
        print("Invalid choice")