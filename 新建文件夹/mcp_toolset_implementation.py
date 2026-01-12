import os
import json
import math
import re
import requests
import shutil
from typing import Any, Dict, List, Optional

class MCPToolset:
    """A comprehensive MCP toolset implementation"""
    
    def __init__(self):
        self.tools = {
            'file_operations': self.file_operations_handler,
            'archive_operations': self.archive_operations_handler,
            'data_conversion': self.data_conversion_handler,
            'text_processing': self.text_processing_handler,
            'system_information': self.system_information_handler,
            'http_request': self.http_request_handler,
            'json_operations': self.json_operations_handler,
            'math_operations': self.math_operations_handler
        }
    
    def execute_tool(self, tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a specific tool with given parameters"""
        if tool_name not in self.tools:
            return {
                'success': False,
                'error': f"Tool '{tool_name}' not found"
            }
        
        try:
            result = self.tools[tool_name](params)
            return {
                'success': True,
                'result': result
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def file_operations_handler(self, params: Dict[str, Any]) -> Any:
        """Handle file operations"""
        operation = params['operation']
        source_path = params['source_path']
        
        if operation == 'read':
            with open(source_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        elif operation == 'write':
            destination_path = params['destination_path']
            content = params['content']
            with open(destination_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"File written successfully to {destination_path}"
        
        elif operation == 'copy':
            destination_path = params['destination_path']
            if os.path.isdir(source_path):
                shutil.copytree(source_path, destination_path)
            else:
                shutil.copy2(source_path, destination_path)
            return f"Copied {source_path} to {destination_path}"
        
        elif operation == 'move':
            destination_path = params['destination_path']
            shutil.move(source_path, destination_path)
            return f"Moved {source_path} to {destination_path}"
        
        elif operation == 'delete':
            if os.path.isdir(source_path):
                shutil.rmtree(source_path)
            else:
                os.remove(source_path)
            return f"Deleted {source_path}"
        
        elif operation == 'list':
            if not os.path.isdir(source_path):
                raise ValueError(f"{source_path} is not a directory")
            
            items = os.listdir(source_path)
            result = []
            for item in items:
                item_path = os.path.join(source_path, item)
                is_dir = os.path.isdir(item_path)
                result.append({
                    'name': item,
                    'is_directory': is_dir,
                    'size': os.path.getsize(item_path) if not is_dir else None,
                    'modified_time': os.path.getmtime(item_path)
                })
            return result
        
        else:
            raise ValueError(f"Unknown operation: {operation}")
    
    def archive_operations_handler(self, params: Dict[str, Any]) -> Any:
        """Handle archive operations"""
        operation = params['operation']
        source_path = params['source_path']
        destination_path = params['destination_path']
        format = params['format']
        
        if operation == 'compress':
            if format == 'zip':
                shutil.make_archive(destination_path, 'zip', source_path)
                return f"Compressed {source_path} to {destination_path}.zip"
            elif format == 'tar':
                shutil.make_archive(destination_path, 'tar', source_path)
                return f"Compressed {source_path} to {destination_path}.tar"
            elif format == 'gz':
                shutil.make_archive(destination_path, 'gztar', source_path)
                return f"Compressed {source_path} to {destination_path}.tar.gz"
            elif format == '7z':
                try:
                    import py7zr
                    with py7zr.SevenZipFile(f"{destination_path}.7z", 'w') as z:
                        if os.path.isdir(source_path):
                            z.writeall(source_path)
                        else:
                            z.write(source_path)
                    return f"Compressed {source_path} to {destination_path}.7z"
                except ImportError:
                    raise ImportError("py7zr library is required for 7z compression")
            else:
                raise ValueError(f"Unsupported format: {format}")
        
        elif operation == 'decompress':
            if source_path.endswith('.zip') or format == 'zip':
                shutil.unpack_archive(source_path, destination_path, 'zip')
                return f"Decompressed {source_path} to {destination_path}"
            elif source_path.endswith('.tar') or format == 'tar':
                shutil.unpack_archive(source_path, destination_path, 'tar')
                return f"Decompressed {source_path} to {destination_path}"
            elif source_path.endswith('.gz') or source_path.endswith('.tar.gz') or format == 'gz':
                shutil.unpack_archive(source_path, destination_path, 'gztar')
                return f"Decompressed {source_path} to {destination_path}"
            elif source_path.endswith('.7z') or format == '7z':
                try:
                    import py7zr
                    with py7zr.SevenZipFile(source_path, 'r') as z:
                        z.extractall(destination_path)
                    return f"Decompressed {source_path} to {destination_path}"
                except ImportError:
                    raise ImportError("py7zr library is required for 7z decompression")
            else:
                raise ValueError(f"Unsupported format: {format}")
        
        else:
            raise ValueError(f"Unknown operation: {operation}")
    
    def data_conversion_handler(self, params: Dict[str, Any]) -> Any:
        """Handle data conversion operations"""
        input_format = params['input_format']
        output_format = params['output_format']
        input_data = params['input_data']
        
        # If input and output formats are the same, return as is
        if input_format == output_format:
            return input_data
        
        # Convert from input format to intermediate format (usually Python object)
        intermediate_data = input_data
        
        if input_format == 'json':
            intermediate_data = json.loads(input_data)
        elif input_format == 'yaml':
            try:
                import yaml
                intermediate_data = yaml.safe_load(input_data)
            except ImportError:
                raise ImportError("PyYAML library is required for YAML conversion")
        elif input_format == 'csv':
            import csv
            from io import StringIO
            reader = csv.DictReader(StringIO(input_data))
            intermediate_data = list(reader)
        # For txt, keep as string
        
        # Convert from intermediate format to output format
        if output_format == 'json':
            return json.dumps(intermediate_data, indent=2, ensure_ascii=False)
        elif output_format == 'yaml':
            try:
                import yaml
                return yaml.dump(intermediate_data, default_flow_style=False, allow_unicode=True)
            except ImportError:
                raise ImportError("PyYAML library is required for YAML conversion")
        elif output_format == 'csv':
            import csv
            from io import StringIO
            if not intermediate_data:
                return ""
            
            # Check if intermediate data is a list of dicts
            if isinstance(intermediate_data, list) and all(isinstance(item, dict) for item in intermediate_data):
                fieldnames = list(intermediate_data[0].keys())
                output = StringIO()
                writer = csv.DictWriter(output, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(intermediate_data)
                return output.getvalue()
            else:
                raise ValueError("CSV output requires list of dictionaries as intermediate data")
        elif output_format == 'txt':
            if isinstance(intermediate_data, (dict, list)):
                return json.dumps(intermediate_data, indent=2, ensure_ascii=False)
            else:
                return str(intermediate_data)
        else:
            raise ValueError(f"Unsupported output format: {output_format}")
    
    def text_processing_handler(self, params: Dict[str, Any]) -> Any:
        """Handle text processing operations"""
        operation = params['operation']
        text = params['text']
        
        if operation == 'split':
            delimiter = params.get('delimiter', ' ')
            return text.split(delimiter)
        
        elif operation == 'join':
            delimiter = params.get('delimiter', ' ')
            if isinstance(text, list):
                return delimiter.join(text)
            else:
                raise ValueError("Join operation requires a list as text input")
        
        elif operation == 'replace':
            search_pattern = params.get('search_pattern', '')
            replacement = params.get('replacement', '')
            return text.replace(search_pattern, replacement)
        
        elif operation == 'search':
            search_pattern = params.get('search_pattern', '')
            matches = re.findall(search_pattern, text)
            return {
                'matches': matches,
                'count': len(matches)
            }
        
        elif operation == 'extract':
            search_pattern = params.get('search_pattern', '')
            match = re.search(search_pattern, text)
            if match:
                return match.group(0)
            return None
        
        elif operation == 'uppercase':
            return text.upper()
        
        elif operation == 'lowercase':
            return text.lower()
        
        elif operation == 'trim':
            return text.strip()
        
        else:
            raise ValueError(f"Unknown operation: {operation}")
    
    def system_information_handler(self, params: Dict[str, Any]) -> Any:
        """Handle system information retrieval"""
        information_type = params['information_type']
        
        if information_type == 'os':
            import platform
            return {
                'system': platform.system(),
                'node': platform.node(),
                'release': platform.release(),
                'version': platform.version(),
                'machine': platform.machine(),
                'processor': platform.processor()
            }
        
        elif information_type == 'cpu':
            try:
                import psutil
                return {
                    'physical_cores': psutil.cpu_count(logical=False),
                    'total_cores': psutil.cpu_count(logical=True),
                    'cpu_usage_percent': psutil.cpu_percent(interval=1, percpu=True),
                    'cpu_frequency': psutil.cpu_freq()._asdict()
                }
            except ImportError:
                raise ImportError("psutil library is required for CPU information")
        
        elif information_type == 'memory':
            try:
                import psutil
                memory = psutil.virtual_memory()
                return {
                    'total': memory.total,
                    'available': memory.available,
                    'used': memory.used,
                    'free': memory.free,
                    'percent': memory.percent
                }
            except ImportError:
                raise ImportError("psutil library is required for memory information")
        
        elif information_type == 'disk':
            try:
                import psutil
                disks = []
                for partition in psutil.disk_partitions():
                    try:
                        usage = psutil.disk_usage(partition.mountpoint)
                        disks.append({
                            'device': partition.device,
                            'mountpoint': partition.mountpoint,
                            'fstype': partition.fstype,
                            'opts': partition.opts,
                            'total': usage.total,
                            'used': usage.used,
                            'free': usage.free,
                            'percent': usage.percent
                        })
                    except (PermissionError, OSError):
                        # Skip partitions we don't have access to
                        continue
                return disks
            except ImportError:
                raise ImportError("psutil library is required for disk information")
        
        elif information_type == 'network':
            try:
                import psutil
                networks = []
                for interface, addresses in psutil.net_if_addrs().items():
                    interface_info = {
                        'interface': interface,
                        'addresses': []
                    }
                    for addr in addresses:
                        interface_info['addresses'].append({
                            'family': addr.family.name if hasattr(addr.family, 'name') else str(addr.family),
                            'address': addr.address,
                            'netmask': addr.netmask,
                            'broadcast': addr.broadcast
                        })
                    networks.append(interface_info)
                return networks
            except ImportError:
                raise ImportError("psutil library is required for network information")
        
        elif information_type == 'processes':
            try:
                import psutil
                processes = []
                for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent']):
                    try:
                        processes.append(proc.info)
                    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                        continue
                return processes
            except ImportError:
                raise ImportError("psutil library is required for process information")
        
        else:
            raise ValueError(f"Unknown information type: {information_type}")
    
    def http_request_handler(self, params: Dict[str, Any]) -> Any:
        """Handle HTTP requests"""
        method = params['method']
        url = params['url']
        headers = params.get('headers', {})
        body = params.get('body', None)
        
        response = requests.request(
            method=method,
            url=url,
            headers=headers,
            data=body,
            timeout=30
        )
        
        return {
            'status_code': response.status_code,
            'headers': dict(response.headers),
            'content': response.text,
            'encoding': response.encoding
        }
    
    def json_operations_handler(self, params: Dict[str, Any]) -> Any:
        """Handle JSON operations"""
        operation = params['operation']
        json_data = params['json_data']
        
        if operation == 'parse':
            return json.loads(json_data)
        
        elif operation == 'stringify':
            parsed_data = json.loads(json_data)
            return json.dumps(parsed_data, indent=2, ensure_ascii=False)
        
        elif operation in ['get', 'set', 'delete']:
            parsed_data = json.loads(json_data)
            path = params.get('path', '')
            
            # Parse JSON path (simple dot notation for now)
            keys = path.split('.') if path else []
            current = parsed_data
            parent = None
            last_key = None
            
            # Navigate to the target location
            for key in keys:
                if isinstance(current, dict):
                    if key not in current:
                        if operation == 'set':
                            current[key] = {}
                        else:
                            return None
                    parent = current
                    last_key = key
                    current = current[key]
                elif isinstance(current, list):
                    try:
                        index = int(key)
                        if index < 0 or index >= len(current):
                            if operation == 'set':
                                # Extend list if needed
                                while len(current) <= index:
                                    current.append({})
                            else:
                                return None
                        parent = current
                        last_key = index
                        current = current[index]
                    except ValueError:
                        raise ValueError(f"Invalid index '{key}' for list")
                else:
                    if operation == 'set':
                        parent[last_key] = {}
                        parent = parent[last_key]
                        last_key = key
                        current = parent[key] = {}
                    else:
                        return None
            
            if operation == 'get':
                return current
            
            elif operation == 'set':
                value = params.get('value')
                if parent is None:
                    # Setting the root
                    parsed_data = value
                else:
                    parent[last_key] = value
                return json.dumps(parsed_data, indent=2, ensure_ascii=False)
            
            elif operation == 'delete':
                if parent is not None:
                    del parent[last_key]
                return json.dumps(parsed_data, indent=2, ensure_ascii=False)
        
        elif operation == 'merge':
            parsed_data = json.loads(json_data)
            value = params.get('value', {})
            
            def merge_dict(d1, d2):
                """Recursively merge two dictionaries"""
                for k, v in d2.items():
                    if k in d1 and isinstance(d1[k], dict) and isinstance(v, dict):
                        merge_dict(d1[k], v)
                    else:
                        d1[k] = v
                return d1
            
            merged = merge_dict(parsed_data, value)
            return json.dumps(merged, indent=2, ensure_ascii=False)
        
        else:
            raise ValueError(f"Unknown operation: {operation}")
    
    def math_operations_handler(self, params: Dict[str, Any]) -> Any:
        """Handle mathematical operations"""
        operation = params['operation']
        numbers = params['numbers']
        precision = params.get('precision', None)
        
        if operation == 'add':
            result = sum(numbers)
        elif operation == 'subtract':
            if len(numbers) < 2:
                raise ValueError("Subtract operation requires at least 2 numbers")
            result = numbers[0]
            for num in numbers[1:]:
                result -= num
        elif operation == 'multiply':
            result = 1
            for num in numbers:
                result *= num
        elif operation == 'divide':
            if len(numbers) < 2:
                raise ValueError("Divide operation requires at least 2 numbers")
            result = numbers[0]
            for num in numbers[1:]:
                if num == 0:
                    raise ValueError("Division by zero")
                result /= num
        elif operation == 'power':
            if len(numbers) != 2:
                raise ValueError("Power operation requires exactly 2 numbers")
            result = numbers[0] ** numbers[1]
        elif operation == 'sqrt':
            if len(numbers) != 1:
                raise ValueError("Square root operation requires exactly 1 number")
            if numbers[0] < 0:
                raise ValueError("Cannot compute square root of negative number")
            result = math.sqrt(numbers[0])
        elif operation == 'abs':
            if len(numbers) != 1:
                raise ValueError("Absolute value operation requires exactly 1 number")
            result = abs(numbers[0])
        elif operation == 'round':
            if len(numbers) != 1:
                raise ValueError("Round operation requires exactly 1 number")
            result = round(numbers[0], precision)
        elif operation == 'floor':
            if len(numbers) != 1:
                raise ValueError("Floor operation requires exactly 1 number")
            result = math.floor(numbers[0])
        elif operation == 'ceil':
            if len(numbers) != 1:
                raise ValueError("Ceiling operation requires exactly 1 number")
            result = math.ceil(numbers[0])
        else:
            raise ValueError(f"Unknown operation: {operation}")
        
        return result

# Example usage
if __name__ == "__main__":
    mcp_toolset = MCPToolset()
    
    # Example: List files in current directory
    result = mcp_toolset.execute_tool('file_operations', {
        'operation': 'list',
        'source_path': '.'
    })
    
    print("MCP Toolset Example Usage:")
    print(f"List Files Result: {json.dumps(result, indent=2)}")
    
    print("\nAvailable Tools:")
    for tool_name in mcp_toolset.tools:
        print(f"- {tool_name}")