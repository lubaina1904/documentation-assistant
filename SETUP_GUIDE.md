# Documentation Assistant - Setup Guide

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher**
- **pip package manager**
- **Git** (for version control)
- **Claude Desktop** (or compatible MCP client)

### Checking Your Python Version
```bash
python --version
# or
python3 --version
```

If you need to install Python, visit: https://www.python.org/downloads/

## Installation Steps

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/documentation-assistant.git
cd documentation-assistant
```

Or download and extract the ZIP file from GitHub.

### Step 2: Create Virtual Environment

Creating a virtual environment isolates your project dependencies.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- `mcp>=0.9.0` - Model Context Protocol SDK
- `python-dotenv>=1.0.0` - Environment variable management
- `aiohttp>=3.9.0` - Async HTTP client
- `pydantic>=2.0.0` - Data validation

### Step 4: Verify Installation

Test that everything is installed correctly:
```bash
python doc_assistant_mcp.py --help
```

If there are no errors, you're ready to configure!

## Configuration

### Option 1: Claude Desktop Integration

#### macOS Configuration

1. Open the Claude Desktop config file:
```bash
nano ~/Library/Application\ Support/Claude/claude_desktop_config.json
```

2. Add this configuration:
```json
{
  "mcpServers": {
    "documentation-assistant": {
      "command": "python",
      "args": ["/absolute/path/to/documentation-assistant/doc_assistant_mcp.py"]
    }
  }
}
```

3. Replace `/absolute/path/to/documentation-assistant/` with your actual path:
```bash
# Get your current path
pwd
# Copy the output and use it in the config
```

4. Save and close (Ctrl+X, then Y, then Enter)

#### Windows Configuration

1. Open the config file location:
```
%APPDATA%\Claude\claude_desktop_config.json
```

2. Add this configuration:
```json
{
  "mcpServers": {
    "documentation-assistant": {
      "command": "python",
      "args": ["C:\\Users\\YourName\\path\\to\\documentation-assistant\\doc_assistant_mcp.py"]
    }
  }
}
```

3. Use **full absolute path** with escaped backslashes

#### Restart Claude Desktop

After editing the config file:
1. Completely quit Claude Desktop
2. Restart the application
3. The Documentation Assistant tools should now be available

### Option 2: Standalone Usage

You can also use the MCP server directly without Claude Desktop:
```bash
python doc_assistant_mcp.py
```

Or use the test client:
```bash
python test_client.py
```

## Project Structure

After installation, your directory should look like:
```
documentation-assistant/
├── venv/                          # Virtual environment
├── doc_assistant_mcp.py          # Main MCP server
├── test_client.py                # Test suite
├── requirements.txt              # Dependencies
├── README.md                     # Main documentation
├── INTEGRATION_GUIDE.md          # Integration instructions
├── API_DOCUMENTATION.md          # Example API docs
├── SETUP_GUIDE.md               # This file
├── CONVERSATION_LOGS.md         # Usage examples
├── PROJECT_SUMMARY.md           # Technical details
└── .gitignore                   # Git ignore rules
```

## Testing Your Installation

### Test 1: Import Test
```bash
python -c "import mcp; print('MCP installed successfully')"
```

### Test 2: Run Test Client
```bash
python test_client.py
```

Choose option 2 to create an example project and test scanning.

### Test 3: Syntax Check
```bash
python -m py_compile doc_assistant_mcp.py
```

No output means success!

## Configuration Options

### Environment Variables (Optional)

Create a `.env` file in the project root:
```env
# Logging level
LOG_LEVEL=INFO

# Default project paths
DEFAULT_SCAN_PATH=/path/to/projects

# Output directory for generated docs
OUTPUT_DIR=./generated_docs
```

Load environment variables:
```python
from dotenv import load_dotenv
load_dotenv()
```

## Usage Examples

### Example 1: Scan a Repository

In Claude Desktop (after configuration):
```
Scan my Flask project at /home/user/flask-app and name it "FlaskApp"
```

### Example 2: Generate Documentation
```
Generate a README for FlaskApp
Generate API documentation for FlaskApp
Generate setup guide for FlaskApp
```

### Example 3: Explain Code
```
Explain the function "authenticate_user" in FlaskApp
```

### Example 4: List Dependencies
```
What dependencies does FlaskApp use?
```

## Troubleshooting

### Problem: "Module 'mcp' not found"

**Solution:**
```bash
# Make sure virtual environment is activated
pip install -r requirements.txt

# Or install manually
pip install mcp
```

### Problem: "Python not found"

**Solution:**
- Ensure Python is in your PATH
- Try using `python3` instead of `python`
- Reinstall Python with "Add to PATH" option checked

### Problem: Tools not appearing in Claude Desktop

**Solutions:**
1. Check config file path is correct
2. Verify JSON syntax (use a JSON validator)
3. Use absolute paths, not relative paths
4. Restart Claude Desktop completely
5. Check Claude Desktop logs:
   - macOS: `~/Library/Logs/Claude/`
   - Windows: `%APPDATA%\Claude\logs\`

### Problem: "Permission denied" on macOS

**Solution:**
```bash
chmod +x doc_assistant_mcp.py
```

### Problem: Virtual environment won't activate on Windows

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem: Import errors in code

**Solution:**
```bash
# Reinstall all dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

## Advanced Configuration

### Custom Code Analyzers

Extend the `CodeAnalyzer` class to support additional languages:
```python
class JavaScriptAnalyzer(CodeAnalyzer):
    def analyze_file(self, filepath: Path):
        # Custom JavaScript parsing logic
        pass
```

### Custom Documentation Templates

Modify `DocumentationGenerator` methods:
```python
def generate_readme(self, project_name, modules):
    # Your custom README template
    return custom_template
```

### Adding New Tools

Add new tools to the MCP server:
```python
@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        # ... existing tools ...
        types.Tool(
            name="your_new_tool",
            description="Description",
            inputSchema={...}
        )
    ]
```

## Performance Optimization

### For Large Codebases

1. **Parallel Processing:**
```python
import concurrent.futures

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(analyze_file, f) for f in files]
```

2. **Caching:**
```python
# Cache analyzed modules
cached_modules = {}
```

3. **Incremental Scanning:**
Only scan modified files based on timestamps.

## Security Considerations

### File Access

The tool requires read access to your source code. Ensure:
- Only scan trusted directories
- Review generated documentation before sharing
- Don't scan directories with sensitive data

### Credentials

Never commit:
- API keys
- Passwords
- Private tokens
- `.env` files with secrets

Add to `.gitignore`:
```
.env
secrets/
credentials.json
```

## Getting Help

### Documentation Resources

- **README.md**: Quick start and overview
- **INTEGRATION_GUIDE.md**: Detailed integration steps
- **API_DOCUMENTATION.md**: Example generated docs
- **CONVERSATION_LOGS.md**: Real usage examples
- **PROJECT_SUMMARY.md**: Technical architecture

### Common Commands
```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Deactivate virtual environment
deactivate

# Update dependencies
pip install --upgrade -r requirements.txt

# Check installed packages
pip list

# Run tests
python test_client.py
```

### Support Channels

1. Check troubleshooting section above
2. Review conversation logs for examples
3. Open an issue on GitHub
4. Contact project maintainer

## Updating the Tool

### Pull Latest Changes
```bash
git pull origin main
pip install -r requirements.txt
```

### Upgrade Dependencies
```bash
pip install --upgrade mcp python-dotenv aiohttp pydantic
```

## Uninstallation

### Remove Virtual Environment
```bash
deactivate
rm -rf venv/  # macOS/Linux
rmdir /s venv  # Windows
```

### Remove from Claude Desktop

1. Open config file
2. Remove the "documentation-assistant" entry
3. Restart Claude Desktop

### Delete Project
```bash
cd ..
rm -rf documentation-assistant/
```

## Next Steps

After successful installation:

1. ✅ Run test client to verify functionality
2. ✅ Scan a sample project
3. ✅ Generate documentation
4. ✅ Explore all available tools
5. ✅ Customize for your workflow

## Appendix: System Requirements

### Minimum Requirements
- Python 3.8+
- 512 MB RAM
- 100 MB disk space
- Internet connection (for pip)

### Recommended Requirements
- Python 3.10+
- 1 GB RAM
- 500 MB disk space
- SSD storage

### Supported Platforms
- ✅ Windows 10/11
- ✅ macOS 10.15+
- ✅ Linux (Ubuntu 20.04+, Debian, Fedora)

## License

MIT License - See LICENSE file for details

## Version Information

**Current Version:** 1.0.0
**Release Date:** November 2024
**Python Compatibility:** 3.8+
**MCP Version:** 0.9.0+

---

**Congratulations!** You've successfully set up the Documentation Assistant. Start by scanning your first project! 🎉