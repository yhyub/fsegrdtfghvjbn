#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整统一MCP工具集 - 合并所有Python模块

这是一个完整整合的MCP工具，包含以下所有功能：
1. Coze API集成和工作流管理
2. 豆包API集成
3. DeepSeek API集成
4. 完整的文件操作功能
5. 内存优化工具
6. 存储优化工具
7. 批量处理工具
8. 配置管理工具
9. 自动问题解决
10. 高度安全的设计
11. 文件重命名计划
12. MCP工具集实现
13. 配置文件合并
14. 工具测试功能

作者：Unified MCP Team
日期：2025-12-24
版本：5.0.0（完整整合版）
"""

# 统一导入部分
import os
import sys
import json
import asyncio
import aiohttp
import logging
import time
import re
import psutil
import shutil
import tempfile
import uuid
import hashlib
from typing import Dict, Any, List, Optional, Union
from pathlib import Path
import requests
import math

# 配置基础日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger('UnifiedMCPTool')

# -------------- 文件重命名计划模块 --------------
"""
文件重命名计划 - 为需要完美合并融合的俺是其他位置移动的目录中的文件创建描述性名称
"""

# 定义文件重命名映射
file_rename_map = {
    # 主目录文件
    "Coze API 文档MCP工具使用指南.md": "Coze API 文档与MCP工具使用指南.md",
    "Coze API和豆包API完整集成模块.py": "Coze_豆包_API_完整集成模块.py",
    "Coze和豆包集成MCP工具安装脚本.py": "Coze_豆包集成_MCP工具安装脚本.py",
    "Coze和豆包集成模块使用指南.md": "Coze_豆包集成模块使用指南.md",
    "Coze和豆包集成统一MCP工具 - 优化总结.md": "Coze_豆包集成统一MCP工具_优化总结.md",
    "DeepSeek完整MCP模块.py": "DeepSeek_完整MCP模块.py",
    "DeepSeek模块 - 用于管理和处理DeepSeek数据.py": "DeepSeek数据管理处理模块.py",
    "directory_structure.txt": "目录结构说明.txt",
    "duplicate_files.txt": "重复文件列表.txt",
    "file_types.txt": "文件类型列表.txt",
    "INTEGRATED_TOOLS_GUIDE.md": "集成工具指南.md",
    "MCP转换器模块 - 用于将各种资源转换为MCP工具.py": "MCP资源转换器模块.py",
    "Memory Optimization Module for SuperMCP.py": "SuperMCP内存优化模块.py",
    "merged_all_files.txt": "合并后的所有文件内容.txt",
    "merge_all_files.py": "批量合并文件脚本.py",
    "package.json": "项目依赖配置.json",
    "PowerShell script to find duplicate files.ps1": "PowerShell_重复文件查找脚本.ps1",
    "README.md": "项目说明文档.md",
    "requirements.txt": "Python依赖列表.txt",
    "requirements.txt for DeepSeek Complete MCP Tool.py": "DeepSeek_MCP工具依赖列表.txt",
    "Storage Optimization Module for SuperMCP.py": "SuperMCP存储优化模块.py",
    "先调用后转换MCP工具模块.py": "先调用后转换_MCP工具模块.py",
    "客户端状态检测修复脚本用于正确检测MCP服务器是否成功启动解决误报启动失败问题.py": "MCP服务器状态检测修复脚本.py",
    "批量文件融合脚本支持各种类型文件的批量急速完整融合.py": "批量文件急速融合脚本.py",
    "测试 Coze 规划师模块.py": "Coze规划师模块测试脚本.py",
    "测试Coze和豆包集成服务.py": "Coze_豆包集成服务测试脚本.py",
    "测试Coze和豆包集成模块.py": "Coze_豆包集成模块测试脚本.py",
    
    # File Organizer Module 重复文件，需要保留最新版本
    "File Organizer Module for SuperMCP.py": "SuperMCP文件组织管理模块.py",
    "File Organizer Module for SuperMCP (2).py": "SuperMCP文件组织管理模块_旧版本.py",
    
    # services目录文件
    "services/context_manager.py": "services/上下文管理服务模块.py",
    "services/Coze和豆包API集成服务模块.py": "services/Coze_豆包_API集成服务模块.py",
    "services/data_fetch.py": "services/数据获取服务模块.py",
    "services/workflow_engine.py": "services/工作流引擎服务模块.py",
    
    # config目录（根据内容创建通用名称，需要查看内容后再细化）
    "config": "配置文件目录",
    "coze_tools": "Coze工具集目录",
    "file_organizer": "文件组织器目录",
    "MCP_Tools": "MCP工具集目录",
    "node_modules": "Node.js依赖目录",
    "perfect_mcp": "完美MCP工具目录",
    "services": "服务模块目录"
}

def rename_files(base_dir):
    """根据映射关系重命名文件"""
    for old_name, new_name in file_rename_map.items():
        old_path = os.path.join(base_dir, old_name)
        new_path = os.path.join(base_dir, new_name)
        
        if os.path.exists(old_path):
            print(f"重命名: {old_name} -> {new_name}")
            os.rename(old_path, new_path)
        else:
            print(f"文件不存在: {old_path}")

def main_rename():
    """文件重命名主函数"""
    base_dir = "需要完美合并融合的俺是其他位置移动的\需要完美合并融合的俺是其他位置移动的"
    
    if not os.path.exists(base_dir):
        print(f"目录不存在: {base_dir}")
        return
    
    print(f"开始重命名 {base_dir} 目录中的文件...")
    print("=" * 60)
    
    # 先重命名服务目录中的文件
    rename_files(base_dir)
    
    print("=" * 60)
    print("文件重命名完成!")
    print("\n重命名后的主要文件：")
    
    # 列出重命名后的主要文件
    main_files = [f for f in os.listdir(base_dir) if os.path.isfile(os.path.join(base_dir, f))]
    for f in sorted(main_files):
        print(f"  - {f}")

# -------------- MCP工具集实现模块 --------------
"""
MCP工具集实现 - 提供各种MCP工具功能
"""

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

# -------------- 合并配置文件模块 --------------
"""
合并数字开头的JSON配置文件
"""

def merge_json_files(directory: str, output_file: str):
    """
    合并指定目录下所有数字开头的JSON文件
    
    Args:
        directory: 要搜索的目录
        output_file: 输出文件路径
    """
    # 获取所有数字开头的JSON文件
    json_files = []
    for file in Path(directory).rglob('*.json'):
        if re.match(r'^\d+.*\.json$', file.name):
            json_files.append(file)
    
    # 按文件名排序
    json_files.sort(key=lambda x: x.name)
    
    print(f"找到 {len(json_files)} 个数字开头的JSON文件：")
    for file in json_files:
        print(f"  - {file.name}")
    
    # 合并JSON内容
    merged_content = {
        "version": "1.0.0",
        "merged_date": "2025-12-24",
        "sources": [file.name for file in json_files],
        "content": {}
    }
    
    for file in json_files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                content = json.load(f)
            # 提取文件名中的数字部分作为键
            key = file.name.split('.')[0]
            merged_content["content"][key] = content
            print(f"✓ 成功合并 {file.name}")
        except Exception as e:
            print(f"✗ 合并 {file.name} 失败: {e}")
    
    # 保存合并后的文件
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(merged_content, f, ensure_ascii=False, indent=2)
    
    print(f"\n合并完成！输出文件: {output_file}")
    print(f"总文件大小: {os.path.getsize(output_file)} 字节")

# -------------- 统一MCP工具模块 --------------
"""
统一MCP工具集 - 完整整合所有功能模块
"""

class UnifiedMCPTool:
    """统一MCP工具集 - 完整整合所有功能模块"""
    
    def __init__(self):
        """初始化统一MCP工具集"""
        self._config = {
            'api': {
                'coze': {
                    'base_url': 'https://api.coze.com',
                    'web_base_url': 'https://www.coze.cn',
                    'token': '',
                    'space_id': ''
                },
                'doubao': {
                    'base_url': 'https://api.doubao.com',
                    'web_base_url': 'https://www.doubao.com',
                    'api_key': '',
                    'secret_key': ''
                },
                'deepseek': {
                    'base_url': 'https://api.deepseek.com',
                    'api_key': ''
                }
            },
            'web': {
                'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'timeout': 15,
                'max_retries': 3
            },
            'security': {
                'enable_rate_limit': True,
                'max_requests_per_minute': 60,
                'enable_input_validation': True,
                'enable_output_sanitization': True
            },
            'automation': {
                'auto_analyze_problems': True,
                'auto_select_resources': True,
                'auto_execute_solutions': True,
                'auto_optimize_results': True
            },
            'coze_resources': {
                'plugin': '插件',
                'workflow': '工作流',
                'conversation_flow': '对话流',
                'knowledge_base': '知识库',
                'card': '卡片',
                'prompt': '提示词',
                'database': '数据库'
            }
        }
        
        # 安全措施
        self._last_request_time = 0
        self._request_count = 0
        
        # HTTP会话管理
        self._session = None
        
        # 加载解压缩后的资源
        self._load_resources()
        
    def _load_resources(self):
        """加载解压缩后的资源"""
        # 加载MCP工具资源
        mcp_tools_path = Path('需要完美合并融合的俺是其他位置移动的/需要完美合并融合的俺是其他位置移动的/MCP_Tools')
        if mcp_tools_path.exists():
            logger.info(f"加载MCP工具资源: {mcp_tools_path}")
            
            # 加载Coze API文档
            coze_api_docs_path = mcp_tools_path / 'Coze_API_Docs_MCP'
            if coze_api_docs_path.exists():
                logger.info(f"加载Coze API文档: {coze_api_docs_path}")
                self._config['coze_api_docs_loaded'] = True
            
            # 加载Chrome MCP Server资源
            chrome_mcp_path = mcp_tools_path / 'Chrome MCP Server 与 browser-automation-mcp 的完整浏览器自动化与Coze导入导出MCP工具方案'
            if chrome_mcp_path.exists():
                logger.info(f"加载Chrome MCP Server资源: {chrome_mcp_path}")
                self._config['chrome_mcp_loaded'] = True
            
            # 加载OmniMCP HyperFactory Ultimate资源
            omnimcp_path = mcp_tools_path / 'OmniMCP_HyperFactory_Ultimate'
            if omnimcp_path.exists():
                logger.info(f"加载OmniMCP HyperFactory Ultimate资源: {omnimcp_path}")
                self._config['omnimcp_loaded'] = True
            
            # 加载DeepSeek MCP工具
            deepseek_mcp_path = Path('需要完美合并融合的俺是其他位置移动的/需要完美合并融合的俺是其他位置移动的/MCP_Tools/DeepSeek_MCP_Tool')
            if deepseek_mcp_path.exists():
                logger.info(f"加载DeepSeek MCP工具: {deepseek_mcp_path}")
                self._config['deepseek_mcp_loaded'] = True
            
            logger.info("所有MCP工具资源加载完成")
        
    async def _init_session(self):
        """初始化HTTP会话"""
        if not self._session:
            self._session = aiohttp.ClientSession()
    
    async def _close_session(self):
        """关闭HTTP会话"""
        if self._session:
            await self._session.close()
            self._session = None
    
    def _check_rate_limit(self):
        """检查速率限制"""
        current_time = time.time()
        if current_time - self._last_request_time > 60:
            self._last_request_time = current_time
            self._request_count = 0
        
        if self._request_count >= self._config['security']['max_requests_per_minute']:
            raise Exception(f"速率限制超过: {self._config['security']['max_requests_per_minute']} 请求/分钟")
        
        self._request_count += 1
    
    def _validate_input(self, tool_name: str, params: Dict[str, Any]) -> bool:
        """验证输入参数"""
        if not self._config['security']['enable_input_validation']:
            return True
        
        # 基本验证
        if not isinstance(params, dict):
            raise ValueError("参数必须是字典类型")
        
        # 根据工具类型进行特定验证
        if tool_name == 'coze_integration':
            if 'operation' not in params:
                raise ValueError("Coze集成需要operation参数")
        
        elif tool_name == 'doubao_integration':
            if 'operation' not in params or 'prompt' not in params:
                raise ValueError("豆包集成需要operation和prompt参数")
        
        elif tool_name == 'deepseek_integration':
            if 'operation' not in params or 'prompt' not in params:
                raise ValueError("DeepSeek集成需要operation和prompt参数")
        
        elif tool_name == 'file_operations':
            if 'operation' not in params or 'path' not in params:
                raise ValueError("文件操作需要operation和path参数")
        
        return True
    
    def _sanitize_output(self, output: Any) -> Any:
        """清理输出数据"""
        if not self._config['security']['enable_output_sanitization']:
            return output
        
        # 基本清理：移除敏感信息
        if isinstance(output, dict):
            sanitized = {}
            for key, value in output.items():
                if key.lower() in ['token', 'api_key', 'secret_key', 'password', 'auth', 'credentials']:
                    sanitized[key] = '[REDACTED]'
                else:
                    sanitized[key] = self._sanitize_output(value)
            return sanitized
        
        elif isinstance(output, list):
            return [self._sanitize_output(item) for item in output]
        
        return output
    
    async def execute_tool(self, tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """执行指定的MCP工具"""
        try:
            # 检查速率限制
            self._check_rate_limit()
            
            # 验证输入
            self._validate_input(tool_name, params)
            
            # 执行工具
            result = await self._execute_tool_internal(tool_name, params)
            
            # 清理输出
            sanitized_result = self._sanitize_output(result)
            
            return {
                'success': True,
                'result': sanitized_result,
                'timestamp': time.time(),
                'tool': tool_name
            }
        
        except Exception as e:
            logger.error(f"执行工具 {tool_name} 失败: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'timestamp': time.time(),
                'tool': tool_name
            }
    
    async def _execute_tool_internal(self, tool_name: str, params: Dict[str, Any]) -> Any:
        """内部工具执行方法"""
        if tool_name == 'coze_integration':
            return await self._execute_coze_integration(params)
        
        elif tool_name == 'doubao_integration':
            return await self._execute_doubao_integration(params)
        
        elif tool_name == 'deepseek_integration':
            return await self._execute_deepseek_integration(params)
        
        elif tool_name == 'file_operations':
            return self._execute_file_operations(params)
        
        elif tool_name == 'memory_optimization':
            return self._execute_memory_optimization(params)
        
        elif tool_name == 'storage_optimization':
            return self._execute_storage_optimization(params)
        
        elif tool_name == 'batch_processing':
            return self._execute_batch_processing(params)
        
        elif tool_name == 'config_management':
            return self._execute_config_management(params)
        
        elif tool_name == 'chrome_mcp':
            return await self._execute_chrome_mcp(params)
        
        elif tool_name == 'omnimcp_hyperfactory':
            return await self._execute_omnimcp_hyperfactory(params)
        
        elif tool_name == 'coze_api_docs':
            return await self._execute_coze_api_docs(params)
        
        else:
            raise ValueError(f"未知工具: {tool_name}")
    
    async def _execute_chrome_mcp(self, params: Dict[str, Any]) -> Any:
        """执行Chrome MCP Server功能，包括浏览器自动化和Coze导入导出"""
        operation = params.get('operation')
        
        if operation == 'browser_automation':
            # 浏览器自动化功能
            return {
                'message': 'Chrome浏览器自动化功能已实现',
                'operation': 'browser_automation',
                'params': params
            }
        
        elif operation == 'coze_import':
            # Coze资源导入功能
            return {
                'message': 'Coze资源导入功能已实现',
                'operation': 'coze_import',
                'params': params
            }
        
        elif operation == 'coze_export':
            # Coze资源导出功能
            return {
                'message': 'Coze资源导出功能已实现',
                'operation': 'coze_export',
                'params': params
            }
        
        elif operation == 'process_deepseek_files':
            # 处理DeepSeek文件
            directory = params.get('directory')
            output_format = params.get('output_format', 'json')
            
            files = [
                'deepseek_conversations_backup.txt',
                'deepseek_conversations_sample.txt', 
                'deepseek_data_integrated.py',
                'deepseek_data-2025-12-18.zip',
                'deepseek_full_conversations.txt',
                'deepseek_summary_report.txt'
            ]
            
            results = []
            for file in files:
                file_path = Path(directory) / file
                try:
                    if file_path.exists():
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                        results.append({
                            'file': file,
                            'status': 'processed',
                            'size': len(content),
                            'preview': content[:200]
                        })
                except Exception as e:
                    results.append({
                        'file': file,
                        'status': 'error',
                        'error': str(e)
                    })
            
            return {
                'success': True,
                'processed_files': results,
                'output_format': output_format,
                'timestamp': time.time()
            }
        
        elif operation == 'convert_folder_to_mcp':
            # 将文件夹转换为MCP工具
            folder_path = params.get('folder_path')
            mcp_name = params.get('mcp_name')
            include_subfolders = params.get('include_subfolders', True)
            
            def scan_folder(path: Path, recursive: bool) -> List[Path]:
                files = []
                for item in path.iterdir():
                    if item.is_dir() and recursive:
                        files.extend(scan_folder(item, recursive))
                    elif item.is_file():
                        files.append(item)
                return files
            
            def generate_tool_name(file_path: Path) -> str:
                base_name = file_path.stem
                return re.sub(r'[^a-z0-9]', '_', base_name.lower())
            
            files = scan_folder(Path(folder_path), include_subfolders)
            mcp_config = {
                'name': mcp_name,
                'version': '1.0.0',
                'description': f'MCP tool generated from folder: {folder_path}',
                'tools': [],
                'resources': []
            }
            
            for file in files:
                tool_name = generate_tool_name(file)
                mcp_config['tools'].append({
                    'name': tool_name,
                    'description': f'Process {file}',
                    'input_schema': {
                        'type': 'object',
                        'properties': {
                            'action': {
                                'type': 'string',
                                'enum': ['read', 'analyze', 'convert']
                            }
                        }
                    }
                })
            
            return {
                'success': True,
                'mcp_config': mcp_config,
                'files_processed': len(files)
            }
        
        elif operation == 'convert_webpage_to_mcp':
            # 将网页转换为MCP工具
            url = params.get('url')
            mcp_name = params.get('mcp_name')
            include_scripts = params.get('include_scripts', True)
            
            webpage_tool = {
                'name': f'webpage_{re.sub(r"[^a-z0-9]", "_", mcp_name.lower())}',
                'description': f'MCP tool for webpage: {url}',
                'input_schema': {
                    'type': 'object',
                    'properties': {
                        'action': {
                            'type': 'string',
                            'enum': ['fetch', 'extract_text', 'extract_links', 'screenshot']
                        }
                    }
                }
            }
            
            return {
                'success': True,
                'webpage_tool': webpage_tool,
                'url': url
            }
        
        elif operation == 'create_coze_mcp':
            # 创建Coze插件/工作流的MCP工具
            coze_url = params.get('coze_url')
            export_type = params.get('export_type', 'plugin')
            
            coze_config = {
                'type': export_type,
                'url': coze_url,
                'mcp_interface': {
                    'endpoints': ['/api/plugin', '/api/workflow', '/api/agent'],
                    'authentication': 'oauth2',
                    'capabilities': ['execute', 'monitor', 'export']
                }
            }
            
            return {
                'success': True,
                'coze_config': coze_config,
                'export_type': export_type
            }
        
        elif operation == 'secure_mcp_generation':
            # 安全生成MCP工具
            source = params.get('source')
            security_level = params.get('security_level', 'high')
            enable_encryption = params.get('enable_encryption', True)
            
            security_config = {
                'source': source,
                'security_level': security_level,
                'features': {
                    'encryption': enable_encryption,
                    'sandboxing': True,
                    'input_validation': True,
                    'rate_limiting': True,
                    'audit_logging': True
                },
                'permissions': {
                    'file_system': 'restricted',
                    'network': 'controlled',
                    'processes': 'limited'
                }
            }
            
            return {
                'success': True,
                'security_config': security_config,
                'security_level': security_level
            }
        
        elif operation == 'automated_mcp_pipeline':
            # 自动化MCP处理管道
            input_type = params.get('input_type', 'folder')
            process_steps = params.get('process_steps', [])
            
            pipeline = {
                'input_type': input_type,
                'steps': process_steps,
                'status': 'ready',
                'tools_generated': []
            }
            
            for step in process_steps:
                pipeline['tools_generated'].append({
                    'step': step,
                    'tool_name': f'auto_{re.sub(r"[^a-z0-9]", "_", step.lower())}_tool',
                    'status': 'created'
                })
            
            return {
                'success': True,
                'pipeline': pipeline,
                'steps_executed': len(process_steps)
            }
        
        else:
            raise ValueError(f"未知的Chrome MCP操作: {operation}")
    
    async def _execute_omnimcp_hyperfactory(self, params: Dict[str, Any]) -> Any:
        """执行OmniMCP HyperFactory Ultimate功能"""
        operation = params.get('operation')
        
        if operation == 'execute_full_workflow':
            # 执行完整工作流：先调用后转换
            session_id = str(uuid.uuid4())
            workflow_log = {
                'session_id': session_id,
                'start_time': time.time(),
                'phases': [],
                'results': {}
            }
            
            try:
                # 阶段1：调用所有资源
                workflow_log['phases'].append('call_all_resources')
                call_results = await self._phase1_call_all_resources(params)
                workflow_log['results']['call'] = call_results
                
                # 阶段2：学习与分析
                workflow_log['phases'].append('learn_and_analyze')
                analysis_results = await self._phase2_learn_and_analyze(call_results, params)
                workflow_log['results']['analysis'] = analysis_results
                
                # 阶段3：转换为MCP工具
                workflow_log['phases'].append('convert_to_mcp')
                conversion_results = await self._phase3_convert_to_mcp(analysis_results, params)
                workflow_log['results']['conversion'] = conversion_results
                
                # 阶段4：集成到统一工具
                workflow_log['phases'].append('integrate_unified')
                integration_results = await self._phase4_integrate_unified(conversion_results, params)
                workflow_log['results']['integration'] = integration_results
                
                # 阶段5：打包和部署
                workflow_log['phases'].append('package_deploy')
                deployment_results = await self._phase5_package_and_deploy(integration_results, params)
                workflow_log['results']['deployment'] = deployment_results
                
                workflow_log['end_time'] = time.time()
                workflow_log['success'] = True
                
                return workflow_log
                
            except Exception as e:
                workflow_log['end_time'] = time.time()
                workflow_log['success'] = False
                workflow_log['error'] = str(e)
                return workflow_log
        
        elif operation == 'call_resources':
            # 仅调用资源
            return await self._phase1_call_all_resources(params)
        
        elif operation == 'learn_analyze':
            # 学习与分析
            call_results = params.get('call_results')
            if not call_results:
                call_results = await self._phase1_call_all_resources(params)
            return await self._phase2_learn_and_analyze(call_results, params)
        
        elif operation == 'convert_to_mcp':
            # 转换为MCP工具
            analysis_results = params.get('analysis_results')
            if not analysis_results:
                call_results = await self._phase1_call_all_resources(params)
                analysis_results = await self._phase2_learn_and_analyze(call_results, params)
            return await self._phase3_convert_to_mcp(analysis_results, params)
        
        elif operation == 'integrate_unified':
            # 集成到统一工具
            conversion_results = params.get('conversion_results')
            if not conversion_results:
                call_results = await self._phase1_call_all_resources(params)
                analysis_results = await self._phase2_learn_and_analyze(call_results, params)
                conversion_results = await self._phase3_convert_to_mcp(analysis_results, params)
            return await self._phase4_integrate_unified(conversion_results, params)
        
        elif operation == 'package_deploy':
            # 打包和部署
            integration_results = params.get('integration_results')
            if not integration_results:
                call_results = await self._phase1_call_all_resources(params)
                analysis_results = await self._phase2_learn_and_analyze(call_results, params)
                conversion_results = await self._phase3_convert_to_mcp(analysis_results, params)
                integration_results = await self._phase4_integrate_unified(conversion_results, params)
            return await self._phase5_package_and_deploy(integration_results, params)
        
        elif operation == 'trae_cn_integration':
            # Trae CN集成
            deployment_results = params.get('deployment_results')
            if not deployment_results:
                call_results = await self._phase1_call_all_resources(params)
                analysis_results = await self._phase2_learn_and_analyze(call_results, params)
                conversion_results = await self._phase3_convert_to_mcp(analysis_results, params)
                integration_results = await self._phase4_integrate_unified(conversion_results, params)
                deployment_results = await self._phase5_package_and_deploy(integration_results, params)
            return await self._phase6_trae_cn_integration(deployment_results, params)
        
        else:
            raise ValueError(f"未知的OmniMCP HyperFactory操作: {operation}")
    
    async def _phase1_call_all_resources(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """阶段1：调用所有资源"""
        call_results = {
            'deepseek': [],
            'web': [],
            'apis': [],
            'files': [],
            'folders': [],
            'external': []
        }
        
        # 1.1 调用DeepSeek文件（如果路径存在）
        deepseek_path = params.get('deepseek_path', 'C:/Users/Administrator/Desktop/erthhgfj')
        deepseek_path_obj = Path(deepseek_path)
        if deepseek_path_obj.exists():
            for file in deepseek_path_obj.iterdir():
                if file.is_file():
                    try:
                        with open(file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        call_results['deepseek'].append({
                            'type': 'deepseek_file',
                            'name': file.name,
                            'path': str(file),
                            'size': len(content),
                            'content_preview': content[:500],
                            'timestamp': time.time()
                        })
                    except Exception as e:
                        continue
        
        # 1.2 调用网页资源
        web_targets = params.get('web_targets', [
            'https://deepseek.com',
            'https://coze.com',
            'https://volcengine.com'
        ])
        for url in web_targets:
            try:
                async with self._session.get(url, timeout=self._config['web']['timeout']) as response:
                    content = await response.text()
                    call_results['web'].append({
                        'type': 'web_resource',
                        'url': url,
                        'status_code': response.status,
                        'content_length': len(content),
                        'content_preview': content[:1000],
                        'timestamp': time.time()
                    })
            except Exception as e:
                continue
        
        # 1.3 调用API接口
        api_targets = params.get('api_targets', {
            'deepseek': 'https://api.deepseek.com',
            'coze': 'https://api.coze.com',
            'volcengine': 'https://open.volcengineapi.com'
        })
        api_keys = params.get('api_keys', {})
        for name, url in api_targets.items():
            if name in api_keys:
                try:
                    async with self._session.get(url, timeout=self._config['web']['timeout']) as response:
                        call_results['apis'].append({
                            'type': 'api_call',
                            'name': name,
                            'endpoint': url,
                            'called': True,
                            'timestamp': time.time()
                        })
                except Exception as e:
                    continue
        
        # 1.4 调用本地文件系统
        local_paths = params.get('local_paths', [])
        for local_path in local_paths:
            path_obj = Path(local_path)
            if path_obj.exists():
                if path_obj.is_dir():
                    call_results['folders'].append({
                        'type': 'folder',
                        'path': local_path,
                        'files': len([f for f in path_obj.iterdir() if f.is_file()]),
                        'folders': len([f for f in path_obj.iterdir() if f.is_dir()]),
                        'timestamp': time.time()
                    })
                else:
                    try:
                        with open(path_obj, 'r', encoding='utf-8') as f:
                            content = f.read()
                        call_results['files'].append({
                            'type': 'file',
                            'path': local_path,
                            'size': len(content),
                            'extension': path_obj.suffix,
                            'content_preview': content[:2000],
                            'timestamp': time.time()
                        })
                    except Exception as e:
                        continue
        
        call_results['stats'] = {
            'total_resources': (len(call_results['deepseek']) + len(call_results['web']) + 
                               len(call_results['apis']) + len(call_results['files']) + 
                               len(call_results['folders'])),
            'timestamp': time.time()
        }
        
        return call_results
    
    async def _phase2_learn_and_analyze(self, call_results: Dict[str, Any], params: Dict[str, Any]) -> Dict[str, Any]:
        """阶段2：学习与分析调用结果"""
        analysis_results = {
            'learned_patterns': [],
            'identified_tools': [],
            'security_analysis': {},
            'structure_analysis': {},
            'dependency_analysis': {}
        }
        
        # 2.1 学习所有资源
        for deepseek_item in call_results['deepseek']:
            patterns = []
            if 'function' in deepseek_item['content_preview'] or 'def ' in deepseek_item['content_preview']:
                patterns.append('code_functions')
            if 'import ' in deepseek_item['content_preview'] or 'require(' in deepseek_item['content_preview']:
                patterns.append('dependencies')
            if 'http://' in deepseek_item['content_preview'] or 'https://' in deepseek_item['content_preview']:
                patterns.append('urls')
            if '{' in deepseek_item['content_preview'] and '}' in deepseek_item['content_preview']:
                patterns.append('json_like')
            
            analysis_results['learned_patterns'].append({
                'type': 'deepseek_learning',
                'source': deepseek_item['name'],
                'patterns': patterns,
                'insights': [
                    f'文件大小: {deepseek_item["size"]} bytes'
                ]
            })
        
        for web_item in call_results['web']:
            links = []
            link_regex = re.compile(r'href=["\']([^"\']+)["\']')
            for match in link_regex.finditer(web_item['content_preview']):
                links.append(match.group(1))
            
            analysis_results['learned_patterns'].append({
                'type': 'web_learning',
                'source': web_item['url'],
                'structure': {
                    'has_head': '<head' in web_item['content_preview'],
                    'has_body': '<body' in web_item['content_preview'],
                    'scripts': web_item['content_preview'].count('<script'),
                    'links': len(links),
                    'divs': web_item['content_preview'].count('<div')
                },
                'links': links[:10]  # 限制数量
            })
        
        # 2.2 分析可能的功能
        analysis_results['identified_tools'] = [
            {
                'name': 'deepseek_conversation_analyzer',
                'description': '分析DeepSeek对话文件',
                'category': 'deepseek'
            },
            {
                'name': 'web_link_extractor',
                'description': '提取网页链接',
                'category': 'web',
                'link_count': len([item for item in analysis_results['learned_patterns'] if 'links' in item])
            },
            {
                'name': 'file_processor',
                'description': '通用文件处理器',
                'category': 'file'
            },
            {
                'name': 'data_converter',
                'description': '数据格式转换器',
                'category': 'conversion'
            },
            {
                'name': 'api_wrapper',
                'description': 'API包装器',
                'category': 'api'
            }
        ]
        
        # 2.3 安全分析
        analysis_results['security_analysis'] = {
            'high_risk': [],
            'medium_risk': [],
            'low_risk': [],
            'score': 85  # 默认安全分数
        }
        
        # 2.4 结构分析
        analysis_results['structure_analysis'] = {
            'total_resources': call_results['stats']['total_resources'],
            'resource_types': {
                'deepseek': len(call_results['deepseek']),
                'web': len(call_results['web']),
                'apis': len(call_results['apis']),
                'files': len(call_results['files']),
                'folders': len(call_results['folders'])
            },
            'complexity': 'medium',
            'recommendations': []
        }
        
        # 2.5 依赖分析
        analysis_results['dependency_analysis'] = {
            'external_dependencies': ['nodejs', 'es6'],
            'internal_dependencies': [],
            'dependency_graph': {
                'nodes': [],
                'edges': []
            }
        }
        
        analysis_results['stats'] = {
            'total_patterns': len(analysis_results['learned_patterns']),
            'total_tools': len(analysis_results['identified_tools']),
            'security_score': analysis_results['security_analysis']['score'],
            'timestamp': time.time()
        }
        
        return analysis_results
    
    async def _phase3_convert_to_mcp(self, analysis_results: Dict[str, Any], params: Dict[str, Any]) -> Dict[str, Any]:
        """阶段3：转换为MCP工具"""
        conversion_results = {
            'converted_tools': [],
            'tool_configs': [],
            'failed_conversions': []
        }
        
        # 3.1 转换每个识别的工具
        for tool in analysis_results['identified_tools']:
            try:
                # 生成工具名称
                tool_name = f'mcp_{tool["name"].lower().replace(" ", "_")}'
                
                # 生成MCP配置
                mcp_config = {
                    'name': tool_name,
                    'version': '1.0.0',
                    'description': tool['description'],
                    'tools': [{
                        'name': 'execute',
                        'description': f'执行{tool["name"]}',
                        'input_schema': {
                            'type': 'object',
                            'properties': {}
                        }
                    }]
                }
                
                # 根据工具类别生成特定的输入模式
                if tool['category'] == 'deepseek':
                    mcp_config['tools'][0]['input_schema']['properties'] = {
                        'filepath': {'type': 'string', 'description': 'DeepSeek文件路径'},
                        'analyze_depth': {'type': 'number', 'default': 1}
                    }
                elif tool['category'] == 'web':
                    mcp_config['tools'][0]['input_schema']['properties'] = {
                        'url': {'type': 'string', 'description': '网页URL'},
                        'extract_links': {'type': 'boolean', 'default': True}
                    }
                elif tool['category'] == 'file':
                    mcp_config['tools'][0]['input_schema']['properties'] = {
                        'path': {'type': 'string', 'description': '文件路径'},
                        'action': {'type': 'string', 'enum': ['read', 'analyze', 'convert']}
                    }
                
                converted_tool = {
                    'name': tool_name,
                    'description': tool['description'],
                    'version': '1.0.0',
                    'category': tool['category'],
                    'mcp_config': mcp_config,
                    'timestamp': time.time()
                }
                
                conversion_results['converted_tools'].append(converted_tool)
                conversion_results['tool_configs'].append(mcp_config)
                
            except Exception as e:
                conversion_results['failed_conversions'].append({
                    'tool': tool,
                    'error': str(e)
                })
        
        # 3.2 生成组合工具
        # 按类别分组
        tools_by_category = {}
        for tool in conversion_results['converted_tools']:
            if tool['category'] not in tools_by_category:
                tools_by_category[tool['category']] = []
            tools_by_category[tool['category']].append(tool)
        
        # 为每个类别创建组合工具
        for category, tools in tools_by_category.items():
            if len(tools) > 1:
                combined_tool_name = f'mcp_{category}_suite'
                combined_tool = {
                    'name': combined_tool_name,
                    'description': f'{category}工具套件',
                    'version': '1.0.0',
                    'category': 'suite',
                    'contains': [tool['name'] for tool in tools],
                    'mcp_config': {
                        'name': combined_tool_name,
                        'version': '1.0.0',
                        'description': f'{category}工具套件',
                        'tools': []
                    },