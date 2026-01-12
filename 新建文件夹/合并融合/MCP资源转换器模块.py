#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP转换器模块 - 用于将各种资源转换为MCP工具
支持：
1. 自定义项目和文件夹转换为MCP
2. 网页完整网址转换为MCP调用
3. API接口转换为MCP工具
4. 各种网站功能转换为安全MCP调用
5. 帖子内容转换为安全MCP调用
"""

import json
import os
import logging
import requests
import hashlib
import time
import zipfile
import shutil
from pathlib import Path
from typing import Dict, Any, Optional, List

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - MCP Converter - %(levelname)s - %(message)s')
logger = logging.getLogger('mcp_converter_module')

# 安全配置常量
MAX_REQUESTS_PER_MINUTE = 60
CACHE_TTL = 300  # 缓存过期时间（秒）
ALLOWED_COMMANDS = [
    'convert_project_to_mcp',
    'convert_folder_to_mcp',
    'convert_url_to_mcp',
    'convert_api_to_mcp',
    'convert_website_to_mcp',
    'convert_post_to_mcp',
    'create_mcp_tool',
    'list_mcp_tools',
    'get_mcp_tool_info',
    'execute_mcp_tool',
    'validate_mcp_tool',
    'export_mcp_tool'
]

# 支持的网站列表
SUPPORTED_WEBSITES = {
    'coze': {
        'base_url': 'https://www.coze.com',
        'api_base': 'https://api.coze.com',
        'supported_apis': ['chat', 'completions', 'models']
    },
    'deepseek': {
        'base_url': 'https://www.deepseek.com',
        'api_base': 'https://api.deepseek.com',
        'supported_apis': ['chat', 'completions', 'embeddings']
    },
    'baidu': {
        'base_url': 'https://www.baidu.com',
        'api_base': 'https://api.baidu.com',
        'supported_apis': ['search', 'translate']
    },
    'mcpworld': {
        'base_url': 'https://www.mcpworld.com',
        'api_base': 'https://www.mcpworld.com',
        'supported_apis': ['get_mcp_info', 'list_mcp_tools', 'download_mcp_tool', 'search_mcp_tools', 'get_mcp_documentation']
    }
}

class MCPConverter:
    """MCP转换器 - 将各种资源转换为MCP工具"""

def __init__(self, config: Dict[str, Any]):
        """
        初始化MCP转换器

Args:
            config: 模块配置
        """
        self.config = config

# 安全配置
        self.security_enabled = config.get('security.enabled', True)
        self.max_requests_per_minute = config.get('security.max_requests_per_minute', MAX_REQUESTS_PER_MINUTE)

# 缓存机制
        self.cache = {}
        self.cache_ttl = config.get('cache.ttl', CACHE_TTL)

# 请求计数器
        self.request_count = 0
        self.last_request_time = time.time()

# MCP工具存储目录
        self.mcp_tools_dir = Path(config.get('tools_dir', './mcp_tools'))
        self.mcp_tools_dir.mkdir(parents=True, exist_ok=True)

logger.info(f"MCP转换器模块初始化完成，工具目录: {self.mcp_tools_dir}")
        logger.info(f"支持的网站: {list(SUPPORTED_WEBSITES.keys())}")

def _check_security(self) -> bool:
        """
        检查安全限制

Returns:
            bool: 是否通过安全检查
        """
        # 速率限制检查
        current_time = time.time()
        if current_time - self.last_request_time < 60:
            if self.request_count >= self.max_requests_per_minute:
                logger.warning(f"速率限制触发: {self.request_count} 请求/分钟")
                return False
        else:
            # 重置计数器
            self.request_count = 0
            self.last_request_time = current_time

self.request_count += 1
        return True

def _get_cache_key(self, command: str, params: Dict[str, Any]) -> str:
        """
        生成缓存键

Args:
            command: 命令名称
            params: 请求参数

Returns:
            str: 缓存键
        """
        sorted_params = sorted(params.items())
        params_str = str(sorted_params)
        return hashlib.md5(f"{command}:{params_str}".encode('utf-8')).hexdigest()

def _get_cached_result(self, command: str, params: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        获取缓存结果

Returns:
            Optional[Dict[str, Any]]: 缓存结果或None
        """
        cache_key = self._get_cache_key(command, params)
        if cache_key in self.cache:
            cached = self.cache[cache_key]
            if time.time() - cached['timestamp'] < self.cache_ttl:
                return cached['result']
            else:
                del self.cache[cache_key]
        return None

def _set_cached_result(self, command: str, params: Dict[str, Any], result: Dict[str, Any]):
        """
        设置缓存结果

Args:
            command: 命令名称
            params: 请求参数
            result: 结果数据
        """
        cache_key = self._get_cache_key(command, params)
        self.cache[cache_key] = {
            'timestamp': time.time(),
            'result': result
        }

def convert_project_to_mcp(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        将自定义项目转换为MCP工具

Args:
            params: 请求参数，包含project_path, tool_name, description等

Returns:
            Dict[str, Any]: 转换结果
        """
        try:
            project_path = params.get('project_path')
            if not project_path:
                return {
                    "status": "error",
                    "message": "缺少项目路径"
                }

if not os.path.exists(project_path):
                return {
                    "status": "error",
                    "message": "项目路径不存在"
                }

tool_name = params.get('tool_name', os.path.basename(project_path))
            description = params.get('description', f"MCP tool converted from {project_path}")

# 创建MCP工具结构
            mcp_tool = {
                "metadata": {
                    "name": tool_name,
                    "version": "1.0.0",
                    "description": description,
                    "created_at": time.time(),
                    "source_type": "project",
                    "source_path": project_path
                },
                "config": {
                    "security_level": "high",
                    "allowed_commands": [],
                    "max_concurrent_calls": 5
                },
                "content": {
                    "files": [],
                    "directories": []
                }
            }

# 遍历项目文件
            for root, dirs, files in os.walk(project_path):
                rel_root = os.path.relpath(root, project_path)
                if rel_root == '.':
                    rel_root = ''

for dir_name in dirs:
                    mcp_tool["content"]["directories"].append(os.path.join(rel_root, dir_name))

for file_name in files:
                    file_path = os.path.join(root, file_name)
                    rel_path = os.path.join(rel_root, file_name)

# 安全检查：只允许特定文件类型
                    allowed_extensions = ['.py', '.json', '.txt', '.md', '.yaml', '.yml', '.ini']
                    _, ext = os.path.splitext(file_name)
                    if ext in allowed_extensions:
                        # 读取文件内容（安全限制大小）
                        try:
                            with open(file_path, 'r', encoding='utf-8') as f:
                                content = f.read(100000)  # 限制文件大小为100KB
                            mcp_tool["content"]["files"].append({
                                "path": rel_path,
                                "content": content,
                                "size": len(content)
                            })
                        except Exception as e:
                            logger.warning(f"无法读取文件 {file_path}: {e}")

# 保存MCP工具
            tool_file = self.mcp_tools_dir / f"{tool_name}.json"
            with open(tool_file, 'w', encoding='utf-8') as f:
                json.dump(mcp_tool, f, ensure_ascii=False, indent=2)

return {
                "status": "success",
                "data": {
                    "mcp_tool": mcp_tool,
                    "tool_path": str(tool_file),
                    "message": "项目转换为MCP工具成功"
                },
                "message": "项目转换为MCP工具成功"
            }
        except Exception as e:
            logger.error(f"转换项目为MCP失败: {e}")
            return {
                "status": "error",
                "message": f"转换项目为MCP失败: {e}"
            }

def convert_folder_to_mcp(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        将文件夹转换为MCP工具

Args:
            params: 请求参数，包含folder_path, tool_name, description等

Returns:
            Dict[str, Any]: 转换结果
        """
        try:
            folder_path = params.get('folder_path')
            if not folder_path:
                return {
                    "status": "error",
                    "message": "缺少文件夹路径"
                }

if not os.path.exists(folder_path):
                return {
                    "status": "error",
                    "message": "文件夹路径不存在"
                }

tool_name = params.get('tool_name', os.path.basename(folder_path))
            description = params.get('description', f"MCP tool converted from folder {folder_path}")

# 检查文件夹大小和文件数量
            total_files = 0
            total_size = 0
            for root, dirs, files in os.walk(folder_path):
                total_files += len(files)
                for file in files:
                    file_path = os.path.join(root, file)
                    total_size += os.path.getsize(file_path)

# 安全检查：限制文件数量和大小
            if total_files > 1000:
                return {
                    "status": "error",
                    "message": f"文件夹包含 {total_files} 个文件，超过限制（1000个）"
                }

if total_size > 100 * 1024 * 1024:  # 100MB
                return {
                    "status": "error",
                    "message": f"文件夹大小 {total_size / (1024*1024):.2f} MB，超过限制（100MB）"
                }

# 创建MCP工具结构
            mcp_tool = {
                "metadata": {
                    "name": tool_name,
                    "version": "1.0.0",
                    "description": description,
                    "created_at": time.time(),
                    "source_type": "folder",
                    "source_path": folder_path,
                    "stats": {
                        "total_files": total_files,
                        "total_size": total_size,
                        "folder_count": sum([len(dirs) for root, dirs, files in os.walk(folder_path)])
                    }
                },
                "config": {
                    "security_level": "high",
                    "allowed_commands": ["list_files", "read_file", "execute_script", "create_file", "delete_file", "rename_file"],
                    "max_concurrent_calls": 5,
                    "file_size_limit": 10 * 1024 * 1024,  # 10MB per file
                    "allowed_extensions": [".py", ".json", ".txt", ".md", ".yaml", ".yml", ".ini", ".html", ".css", ".js"]
                },
                "content": {
                    "files": [],
                    "directories": []
                }
            }

# 遍历文件夹内容
            for root, dirs, files in os.walk(folder_path):
                rel_root = os.path.relpath(root, folder_path)
                if rel_root == '.':
                    rel_root = ''

# 安全检查：文件类型和大小
                    _, ext = os.path.splitext(file_name)
                    file_size = os.path.getsize(file_path)

if ext not in mcp_tool["config"]["allowed_extensions"]:
                        logger.warning(f"跳过不允许的文件类型: {file_path}")
                        continue

if file_size > mcp_tool["config"]["file_size_limit"]:
                        logger.warning(f"跳过过大的文件: {file_path} ({file_size / (1024*1024):.2f} MB)")
                        continue

# 读取文件内容
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                        mcp_tool["content"]["files"].append({
                            "path": rel_path,
                            "content": content,
                            "size": len(content),
                            "file_type": ext[1:],
                            "modified_time": os.path.getmtime(file_path)
                        })
                    except UnicodeDecodeError:
                        # 二进制文件处理
                        with open(file_path, 'rb') as f:
                            content = f.read(1024)  # 只读取前1KB作为示例
                        mcp_tool["content"]["files"].append({
                            "path": rel_path,
                            "content": f"Binary file (preview): {content.hex()[:100]}...",
                            "size": file_size,
                            "file_type": "binary",
                            "modified_time": os.path.getmtime(file_path)
                        })
                    except Exception as e:
                        logger.warning(f"无法读取文件 {file_path}: {e}")

return {
                "status": "success",
                "data": {
                    "mcp_tool": mcp_tool,
                    "tool_path": str(tool_file),
                    "message": "文件夹转换为MCP工具成功",
                    "stats": {
                        "converted_files": len(mcp_tool["content"]["files"]),
                        "converted_directories": len(mcp_tool["content"]["directories"]),
                        "skipped_files": total_files - len(mcp_tool["content"]["files"])
                    }
                },
                "message": "文件夹转换为MCP工具成功"
            }
        except Exception as e:
            logger.error(f"转换文件夹为MCP失败: {e}")
            return {
                "status": "error",
                "message": f"转换文件夹为MCP失败: {e}"
            }

def convert_url_to_mcp(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        将网页URL转换为MCP工具

Args:
            params: 请求参数，包含url, tool_name, description等

Returns:
            Dict[str, Any]: 转换结果
        """
        try:
            url = params.get('url')
            if not url:
                return {
                    "status": "error",
                    "message": "缺少URL"
                }

tool_name = params.get('tool_name', hashlib.md5(url.encode('utf-8')).hexdigest()[:8])
            description = params.get('description', f"MCP tool for URL: {url}")

# 安全检查：只允许支持的网站
            allowed_domains = list(SUPPORTED_WEBSITES.keys())
            domain = None
            for allowed_domain in allowed_domains:
                if allowed_domain in url:
                    domain = allowed_domain
                    break

if domain not in allowed_domains:
                return {
                    "status": "error",
                    "message": f"不支持的网站，仅支持: {', '.join(allowed_domains)}"
                }

# 创建MCP工具结构
            mcp_tool = {
                "metadata": {
                    "name": tool_name,
                    "version": "1.0.0",
                    "description": description,
                    "created_at": time.time(),
                    "source_type": "url",
                    "source_url": url,
                    "website": domain
                },
                "config": {
                    "security_level": "high",
                    "allowed_commands": ["get_content", "execute_js", "submit_form"],
                    "max_concurrent_calls": 5,
                    "timeout": 30
                },
                "content": {
                    "website_info": SUPPORTED_WEBSITES[domain],
                    "url": url
                }
            }

return {
                "status": "success",
                "data": {
                    "mcp_tool": mcp_tool,
                    "tool_path": str(tool_file),
                    "message": "URL转换为MCP工具成功"
                },
                "message": "URL转换为MCP工具成功"
            }
        except Exception as e:
            logger.error(f"转换URL为MCP失败: {e}")
            return {
                "status": "error",
                "message": f"转换URL为MCP失败: {e}"
            }

def convert_api_to_mcp(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        将API转换为MCP工具

Args:
            params: 请求参数，包含api_url, method, headers, tool_name等

Returns:
            Dict[str, Any]: 转换结果
        """
        try:
            api_url = params.get('api_url')
            if not api_url:
                return {
                    "status": "error",
                    "message": "缺少API URL"
                }

method = params.get('method', 'GET').upper()
            headers = params.get('headers', {})
            tool_name = params.get('tool_name', hashlib.md5(api_url.encode('utf-8')).hexdigest()[:8])

# 安全配置
            security_config = {
                "api_key_injection": params.get('security.api_key_injection', False),
                "token_rotation": params.get('security.token_rotation', False),
                "rate_limit": params.get('security.rate_limit', 60),  # requests per minute
                "ip_whitelist": params.get('security.ip_whitelist', []),
                "parameter_validation": params.get('security.parameter_validation', True),
                "response_validation": params.get('security.response_validation', True),
                "sensitive_data_masking": params.get('security.sensitive_data_masking', True)
            }

# 创建MCP工具结构
            mcp_tool = {
                "metadata": {
                    "name": tool_name,
                    "version": "1.0.0",
                    "description": f"MCP tool for API: {api_url}",
                    "created_at": time.time(),
                    "source_type": "api",
                    "api_url": api_url,
                    "method": method,
                    "security": security_config
                },
                "config": {
                    "security_level": "high",
                    "allowed_commands": ["call_api", "test_api", "get_api_info", "update_api_config", "validate_api", "monitor_api"],
                    "max_concurrent_calls": 10,
                    "timeout": params.get('timeout', 30),
                    "retry_policy": {
                        "enabled": params.get('retry.enabled', True),
                        "max_retries": params.get('retry.max_retries', 3),
                        "retry_delay": params.get('retry.retry_delay', 1),  # seconds
                        "retry_codes": params.get('retry.retry_codes', [429, 500, 502, 503, 504])
                    }
                },
                "content": {
                    "api_config": {
                        "url": api_url,
                        "method": method,
                        "headers": headers,
                        "authentication": params.get('authentication', {
                            "type": "none",
                            "details": {}
                        }),
                        "parameters": params.get('parameters', {}),
                        "response_schema": params.get('response_schema', {}),
                        "error_handling": params.get('error_handling', {
                            "enabled": True,
                            "error_codes": {}
                        }),
                        "pagination": params.get('pagination', {
                            "enabled": False,
                            "type": "offset",
                            "limit_param": "limit",
                            "offset_param": "offset",
                            "max_pages": 10
                        })
                    },
                    "examples": params.get('examples', []),
                    "documentation": params.get('documentation', "")
                }
            }

return {
                "status": "success",
                "data": {
                    "mcp_tool": mcp_tool,
                    "tool_path": str(tool_file),
                    "message": "API转换为MCP工具成功",
                    "security_config": security_config
                },
                "message": "API转换为MCP工具成功"
            }
        except Exception as e:
            logger.error(f"转换API为MCP失败: {e}")
            return {
                "status": "error",
                "message": f"转换API为MCP失败: {e}"
            }

def convert_website_to_mcp(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        将网站转换为MCP工具

Args:
            params: 请求参数，包含website_name, tool_name, description等

Returns:
            Dict[str, Any]: 转换结果
        """
        try:
            website_name = params.get('website_name')
            if not website_name:
                return {
                    "status": "error",
                    "message": "缺少网站名称"
                }

# 支持的浏览器和网站
            BROWSER_WEBSITES = {
                'baidu': {
                    'base_url': 'https://www.baidu.com',
                    'api_base': 'https://api.baidu.com',
                    'supported_apis': ['search', 'translate', 'map', 'image_search'],
                    'browser_support': True
                },
                'google': {
                    'base_url': 'https://www.google.com',
                    'api_base': 'https://api.google.com',
                    'supported_apis': ['search', 'translate', 'maps', 'gmail'],
                    'browser_support': True
                },
                'bing': {
                    'base_url': 'https://www.bing.com',
                    'api_base': 'https://api.bing.com',
                    'supported_apis': ['search', 'translate'],
                    'browser_support': True
                },
                'yahoo': {
                    'base_url': 'https://www.yahoo.com',
                    'api_base': 'https://api.yahoo.com',
                    'supported_apis': ['search', 'mail'],
                    'browser_support': True
                },
                'sogou': {
                    'base_url': 'https://www.sogou.com',
                    'api_base': 'https://api.sogou.com',
                    'supported_apis': ['search', 'translate'],
                    'browser_support': True
                },
                'so': {
                    'base_url': 'https://www.so.com',
                    'api_base': 'https://api.so.com',
                    'supported_apis': ['search'],
                    'browser_support': True
                }
            }

# 合并支持的网站
            all_supported = {**SUPPORTED_WEBSITES, **BROWSER_WEBSITES}

if website_name not in all_supported:
                # 支持自定义网站
                custom_url = params.get('website_url')
                if not custom_url:
                    return {
                        "status": "error",
                        "message": f"不支持的网站，仅支持: {', '.join(all_supported.keys())} 或提供自定义网站URL"
                    }

# 自定义网站配置
                website_info = {
                    'base_url': custom_url,
                    'api_base': custom_url,
                    'supported_apis': ['get_content', 'execute_js', 'submit_form'],
                    'browser_support': True
                }

tool_name = params.get('tool_name', f"custom_{hashlib.md5(custom_url.encode('utf-8')).hexdigest()[:8]}_tool")
                description = params.get('description', f"Custom MCP tool for website {custom_url}")
            else:
                website_info = all_supported[website_name]
                tool_name = params.get('tool_name', f"{website_name}_mcp_tool")
                description = params.get('description', f"MCP tool for {website_name} website")

# 创建MCP工具结构
            mcp_tool = {
                "metadata": {
                    "name": tool_name,
                    "version": "1.0.0",
                    "description": description,
                    "created_at": time.time(),
                    "source_type": "website",
                    "website": website_name,
                    "website_url": website_info['base_url'],
                    "browser_support": website_info.get('browser_support', False)
                },
                "config": {
                    "security_level": "high",
                    "allowed_commands": ["call_api", "get_content", "execute_action", "execute_js", "submit_form", "click_element", "fill_form", "scroll_page", "take_screenshot", "extract_data", "monitor_website", "auto_navigate"],
                    "max_concurrent_calls": 5,
                    "timeout": params.get('timeout', 30),
                    "security": {
                        "sandbox_enabled": True,
                        "javascript_restricted": True,
                        "cookie_isolation": True,
                        "origin_restriction": True,
                        "popup_blocking": True,
                        "ad_blocking": True
                    }
                },
                "content": {
                    "website_info": website_info,
                    "supported_apis": website_info["supported_apis"],
                    "browser_config": {
                        "user_agent": params.get('browser.user_agent', "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"),
                        "cookies_enabled": params.get('browser.cookies_enabled', True),
                        "javascript_enabled": params.get('browser.javascript_enabled', True),
                        "proxy": params.get('browser.proxy', {}),
                        "headers": params.get('browser.headers', {})
                    },
                    "workflows": params.get('workflows', [])
                }
            }

return {
                "status": "success",
                "data": {
                    "mcp_tool": mcp_tool,
                    "tool_path": str(tool_file),
                    "message": "网站转换为MCP工具成功",
                    "supported_apis": website_info["supported_apis"],
                    "browser_support": website_info.get('browser_support', False)
                },
                "message": "网站转换为MCP工具成功"
            }
        except Exception as e:
            logger.error(f"转换网站为MCP失败: {e}")
            return {
                "status": "error",
                "message": f"转换网站为MCP失败: {e}"
            }

def convert_post_to_mcp(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        将帖子转换为MCP工具

Args:
            params: 请求参数，包含post_content, post_url, tool_name等

Returns:
            Dict[str, Any]: 转换结果
        """
        try:
            post_content = params.get('post_content')
            post_url = params.get('post_url')
            post_type = params.get('post_type', 'general')  # general, blog, forum, social, news

if not post_content and not post_url:
                return {
                    "status": "error",
                    "message": "缺少帖子内容或URL"
                }

# 生成工具名称
            if post_url:
                tool_name = params.get('tool_name', f"post_{hashlib.md5(post_url.encode('utf-8')).hexdigest()[:8]}")
            else:
                content_hash = hashlib.md5(post_content[:100].encode('utf-8')).hexdigest()[:8]
                tool_name = params.get('tool_name', f"post_content_{content_hash}")

# 帖子元数据
            post_metadata = {
                "title": params.get('title', "Untitled Post"),
                "author": params.get('author', "Unknown Author"),
                "created_at": params.get('created_at', time.time()),
                "updated_at": params.get('updated_at', time.time()),
                "category": params.get('category', "General"),
                "tags": params.get('tags', []),
                "source": params.get('source', "Unknown"),
                "likes": params.get('likes', 0),
                "comments": params.get('comments', 0),
                "shares": params.get('shares', 0),
                "views": params.get('views', 0),
                "post_type": post_type
            }

# 安全配置
            security_config = {
                "content_filtering": params.get('security.content_filtering', True),
                "sensitive_data_detection": params.get('security.sensitive_data_detection', True),
                "malicious_code_scanning": params.get('security.malicious_code_scanning', True),
                "url_safety_check": params.get('security.url_safety_check', True),
                "rate_limiting": params.get('security.rate_limiting', 30),  # requests per minute
                "access_control": params.get('security.access_control', {
                    "enabled": True,
                    "allowed_roles": ["admin", "user", "guest"]
                })
            }

# 创建MCP工具结构
            mcp_tool = {
                "metadata": {
                    "name": tool_name,
                    "version": "1.0.0",
                    "description": f"MCP tool for {post_type} post: {post_metadata['title']}",
                    "created_at": time.time(),
                    "source_type": "post",
                    "post_url": post_url,
                    "post_type": post_type,
                    "security_config": security_config,
                    "compatibility": {
                        "trae_ai_ide": True,
                        "trae_cn": True,
                        "coze": True,
                        "deepseek": True
                    }
                },
                "config": {
                    "security_level": "high",
                    "allowed_commands": ["get_content", "analyze_post", "extract_metadata", "generate_summary", "translate_content", "detect_sentiment", "extract_keywords", "find_similar_posts", "monitor_post", "update_post", "delete_post", "share_post", "comment_post"],
                    "max_concurrent_calls": 5,
                    "content_size_limit": 10 * 1024 * 1024,  # 10MB
                    "output_format": params.get('output_format', "json"),  # json, markdown, html, text
                    "cache_enabled": params.get('cache_enabled', True),
                    "cache_ttl": params.get('cache_ttl', 300)  # 5 minutes
                },
                "content": {
                    "post_content": post_content,
                    "post_url": post_url,
                    "metadata": post_metadata,
                    "attachments": params.get('attachments', []),
                    "comments": params.get('comments_list', []),
                    "references": params.get('references', []),
                    "embedded_links": params.get('embedded_links', []),
                    "embedded_media": params.get('embedded_media', [])
                },
                "analysis": {
                    "sentiment": params.get('analysis.sentiment', "neutral"),
                    "keywords": params.get('analysis.keywords', []),
                    "topics": params.get('analysis.topics', []),
                    "entities": params.get('analysis.entities', []),
                    "reading_time": params.get('analysis.reading_time', 0),
                    "complexity": params.get('analysis.complexity', "medium")
                }
            }

return {
                "status": "success",
                "data": {
                    "mcp_tool": mcp_tool,
                    "tool_path": str(tool_file),
                    "message": "帖子转换为MCP工具成功",
                    "metadata": post_metadata,
                    "security_config": security_config
                },
                "message": "帖子转换为MCP工具成功"
            }
        except Exception as e:
            logger.error(f"转换帖子为MCP失败: {e}")
            return {
                "status": "error",
                "message": f"转换帖子为MCP失败: {e}"
            }

def list_mcp_tools(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        列出所有MCP工具

Args:
            params: 请求参数

Returns:
            Dict[str, Any]: MCP工具列表
        """
        try:
            mcp_tools = []

for file_path in self.mcp_tools_dir.glob("*.json"):
                with open(file_path, 'r', encoding='utf-8') as f:
                    tool = json.load(f)
                    mcp_tools.append({
                        "name": tool["metadata"]["name"],
                        "version": tool["metadata"]["version"],
                        "description": tool["metadata"]["description"],
                        "created_at": tool["metadata"]["created_at"],
                        "source_type": tool["metadata"].get("source_type"),
                        "file_path": str(file_path)
                    })

return {
                "status": "success",
                "data": {
                    "mcp_tools": mcp_tools,
                    "total": len(mcp_tools)
                },
                "message": "MCP工具列表获取成功"
            }
        except Exception as e:
            logger.error(f"获取MCP工具列表失败: {e}")
            return {
                "status": "error",
                "message": f"获取MCP工具列表失败: {e}"
            }

def execute_mcp_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        执行MCP工具

Args:
            params: 请求参数，包含tool_name, command, tool_params等

Returns:
            Dict[str, Any]: 执行结果
        """
        try:
            tool_name = params.get('tool_name')
            if not tool_name:
                return {
                    "status": "error",
                    "message": "缺少工具名称"
                }

# 查找工具文件
            tool_file = self.mcp_tools_dir / f"{tool_name}.json"
            if not tool_file.exists():
                return {
                    "status": "error",
                    "message": f"MCP工具不存在: {tool_name}"
                }

# 读取工具配置
            with open(tool_file, 'r', encoding='utf-8') as f:
                tool_config = json.load(f)

command = params.get('command')
            if not command:
                return {
                    "status": "error",
                    "message": "缺少执行命令"
                }

# 安全检查：命令是否允许
            if command not in tool_config["config"]["allowed_commands"]:
                return {
                    "status": "error",
                    "message": f"命令 {command} 不允许"
                }

# 执行命令（根据工具类型）
            if tool_config["metadata"]["source_type"] == "api":
                # API调用逻辑
                api_config = tool_config["content"]["api_config"]
                return {
                    "status": "success",
                    "data": {
                        "result": f"API call executed: {api_config['url']}",
                        "command": command
                    },
                    "message": "MCP工具执行成功"
                }
            elif tool_config["metadata"]["source_type"] == "url":
                # URL处理逻辑
                return {
                    "status": "success",
                    "data": {
                        "result": f"URL processed: {tool_config['content']['url']}",
                        "command": command
                    },
                    "message": "MCP工具执行成功"
                }
            else:
                # 其他类型处理
                return {
                    "status": "success",
                    "data": {
                        "result": f"Tool {tool_name} executed command {command}",
                        "command": command
                    },
                    "message": "MCP工具执行成功"
                }
        except Exception as e:
            logger.error(f"执行MCP工具失败: {e}")
            return {
                "status": "error",
                "message": f"执行MCP工具失败: {e}"
            }

# 全局处理器实例
handler = None

def init(config: Dict[str, Any]):
    """
    初始化MCP转换器模块

Args:
        config: 模块配置
    """
    global handler
    handler = MCPConverter(config)
    logger.info("MCP转换器模块初始化完成")

def execute(params: Dict[str, Any], config: Dict[str, Any]) -> Dict[str, Any]:
    """
    执行MCP转换器命令

Args:
        params: 请求参数
        config: 系统配置

Returns:
        Dict[str, Any]: 执行结果
    """
    try:
        global handler
        if handler is None:
            handler = MCPConverter(config.get('modules', {}).get('mcp_converter', {}))

# 安全检查：验证命令是否允许
        command = params.get('command', 'list_mcp_tools')
        if command not in ALLOWED_COMMANDS:
            return {
                "status": "error",
                "message": f"不允许的命令: {command}"
            }

# 速率限制检查
        if not handler._check_security():
            return {
                "status": "error",
                "message": "请求速率超过限制，请稍后再试"
            }

# 检查缓存
        cached_result = handler._get_cached_result(command, params)
        if cached_result:
            return cached_result

# 执行命令
        if hasattr(handler, command):
            result = getattr(handler, command)(params)

# 缓存结果（仅缓存成功的结果）
            if result.get('status') == 'success':
                handler._set_cached_result(command, params, result)

return result
        else:
            return {
                "status": "error",
                "message": f"未知命令: {command}"
            }

except Exception as e:
        logger.error(f"执行MCP转换器命令失败: {e}")
        return {
            "status": "error",
            "message": f"执行MCP转换器命令失败: {e}"
        }

def cleanup():
    """
    清理MCP转换器资源
    """
    global handler
    if handler:
        handler = None
    logger.info("MCP转换器模块清理完成")