# Comprehensive MCP Toolset

A comprehensive Model Context Protocol (MCP) toolset with various functionalities for file operations, archive management, data conversion, text processing, system information retrieval, HTTP requests, JSON operations, and mathematical calculations.

## Features

### File Operations
- Read, write, copy, move, delete, and list files and directories
- Support for both single files and directories

### Archive Operations
- Compress files and directories into ZIP, TAR, GZ, and 7Z formats
- Decompress archives in various formats
- Support for password-protected archives (future enhancement)

### Data Conversion
- Convert between JSON, XML, CSV, YAML, and plain text formats
- Support for complex data structures

### Text Processing
- Split, join, replace, search, extract, and transform text
- Support for regular expressions

### System Information
- Retrieve CPU, memory, disk, network, and OS information
- List running processes
- Real-time system monitoring (future enhancement)

### HTTP Requests
- Make GET, POST, PUT, DELETE, and PATCH requests
- Support for custom headers and request bodies
- Handle various response formats

### JSON Operations
- Parse, stringify, get, set, delete, and merge JSON data
- Support for JSONPath notation

### Mathematical Operations
- Basic arithmetic operations (add, subtract, multiply, divide)
- Advanced operations (power, square root, absolute value)
- Rounding and truncation functions

## Getting Started

### Prerequisites

- Python 3.7 or higher
- Required Python packages:
  - `requests` for HTTP operations
  - `psutil` for system information (optional)
  - `py7zr` for 7Z archive operations (optional)
  - `PyYAML` for YAML conversion (optional)

### Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install requests psutil py7zr pyyaml
   ```

### Usage

#### Using the Python Implementation

```python
from mcp_toolset_implementation import MCPToolset

# Initialize the toolset
mcp = MCPToolset()

# Example: List files in current directory
result = mcp.execute_tool('file_operations', {
    'operation': 'list',
    'source_path': '.'
})

print(result)

# Example: Make an HTTP GET request
result = mcp.execute_tool('http_request', {
    'method': 'GET',
    'url': 'https://jsonplaceholder.typicode.com/todos/1'
})

print(result)
```

#### Using the JSON Configuration

The `mcp_toolset.json` file contains the complete toolset configuration that can be imported into MCP-compatible systems.

### Tool Configuration

Each tool in the toolset has a standard configuration structure:

```json
{
  "name": "tool_name",
  "description": "Tool description",
  "category": "tool_category",
  "version": "1.0.0",
  "parameters": {
    "type": "object",
    "properties": {
      "parameter1": {
        "type": "string",
        "description": "Parameter description"
      }
    },
    "required": ["parameter1"]
  },
  "handler": "tool_handler_function"
}
```

## Examples

### File Operations

```python
# Read a file
result = mcp.execute_tool('file_operations', {
    'operation': 'read',
    'source_path': 'example.txt'
})

# Write to a file
result = mcp.execute_tool('file_operations', {
    'operation': 'write',
    'source_path': 'output.txt',
    'destination_path': 'output.txt',
    'content': 'Hello, World!'
})
```

### Archive Operations

```python
# Compress a directory
result = mcp.execute_tool('archive_operations', {
    'operation': 'compress',
    'source_path': 'my_directory',
    'destination_path': 'archive',
    'format': 'zip'
})

# Decompress an archive
result = mcp.execute_tool('archive_operations', {
    'operation': 'decompress',
    'source_path': 'archive.zip',
    'destination_path': 'extracted_files',
    'format': 'zip'
})
```

### Data Conversion

```python
# Convert JSON to YAML
result = mcp.execute_tool('data_conversion', {
    'input_format': 'json',
    'output_format': 'yaml',
    'input_data': '{"name": "John", "age": 30}'
})
```

## Architecture

The MCP toolset follows a modular architecture:

1. **Tool Configuration**: Defined in `mcp_toolset.json`, describes each tool's metadata and parameters
2. **Tool Implementation**: Implemented in `mcp_toolset_implementation.py`, contains the actual tool logic
3. **Execution Engine**: Coordinates tool execution and handles input/output processing
4. **Error Handling**: Provides consistent error messages and logging

## Extending the Toolset

To add a new tool to the toolset:

1. Add a new tool configuration to `mcp_toolset.json`
2. Implement the tool handler function in `mcp_toolset_implementation.py`
3. Register the handler in the `tools` dictionary of the `MCPToolset` class

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- Inspired by various MCP implementations
- Built with Python best practices in mind
- Designed for easy integration with MCP-compatible systems