#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DeepSeek完整MCP模块
包含所有DeepSeek相关文件的完整MCP模块
"""

import json
import os
import time
import hashlib
import logging
from typing import Dict, Any, Optional
from pathlib import Path

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - DeepSeek Complete - %(levelname)s - %(message)s')
logger = logging.getLogger('deepseek_complete_module')

# 允许的命令列表
ALLOWED_COMMANDS = [
    'get_all_files',
    'get_file_content',
    'get_file_info',
    'search_content',
    'extract_zip',
    'export_content',
    'validate_content',
    'analyze_conversations',
    'generate_report'
]

class DeepSeekCompleteHandler:
    """DeepSeek完整MCP模块处理器"""

def __init__(self, config: Dict[str, Any]):
        """
        初始化DeepSeek完整MCP模块

Args:
            config: 模块配置
        """
        self.config = config

# 安全配置
        self.security_enabled = config.get('security.enabled', True)
        self.max_requests_per_minute = config.get('security.max_requests_per_minute', 60)

# 缓存机制
        self.cache = {}
        self.cache_ttl = config.get('cache.ttl', 300)  # 缓存过期时间（秒）

# 请求计数器
        self.request_count = 0
        self.last_request_time = time.time()

# MCP工具路径
        self.mcp_tool_path = Path(config.get('mcp_tool_path', './deepseek_complete_mcp_tool.json'))

# 加载MCP工具内容
        self.mcp_tool = self._load_mcp_tool()

logger.info("DeepSeek完整MCP模块初始化完成")
        logger.info(f"MCP工具路径: {self.mcp_tool_path}")
        logger.info(f"包含文件数: {len(self.mcp_tool.get('content', {}).get('files', {}))}")

def _load_mcp_tool(self) -> Dict[str, Any]:
        """
        加载MCP工具内容

Returns:
            Dict[str, Any]: MCP工具内容
        """
        try:
            if not self.mcp_tool_path.exists():
                logger.error(f"MCP工具文件不存在: {self.mcp_tool_path}")
                return {}

with open(self.mcp_tool_path, 'r', encoding='utf-8') as f:
                mcp_tool = json.load(f)

logger.info("MCP工具加载成功")
            return mcp_tool
        except Exception as e:
            logger.error(f"加载MCP工具失败: {e}")
            return {}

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

def get_all_files(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取所有DeepSeek文件列表

Args:
            params: 请求参数

Returns:
            Dict[str, Any]: 所有文件列表
        """
        try:
            files = self.mcp_tool.get('content', {}).get('files', {})
            file_list = []

for file_name, file_info in files.items():
                file_list.append({
                    'name': file_name,
                    'description': file_info.get('description'),
                    'size': file_info.get('size'),
                    'last_modified': file_info.get('last_modified'),
                    'error': file_info.get('error', False)
                })

return {
                "status": "success",
                "data": {
                    "files": file_list,
                    "total": len(file_list),
                    "success_count": sum(1 for f in file_list if not f['error']),
                    "error_count": sum(1 for f in file_list if f['error'])
                },
                "message": "获取所有文件列表成功"
            }
        except Exception as e:
            logger.error(f"获取所有文件列表失败: {e}")
            return {
                "status": "error",
                "message": f"获取所有文件列表失败: {e}"
            }

def get_file_content(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取指定文件的内容

Args:
            params: 请求参数，包含file_name

Returns:
            Dict[str, Any]: 文件内容
        """
        try:
            file_name = params.get('file_name')
            if not file_name:
                return {
                    "status": "error",
                    "message": "缺少file_name参数"
                }

files = self.mcp_tool.get('content', {}).get('files', {})
            if file_name not in files:
                return {
                    "status": "error",
                    "message": f"文件不存在: {file_name}"
                }

file_info = files[file_name]

return {
                "status": "success",
                "data": {
                    "name": file_name,
                    "content": file_info.get('content'),
                    "description": file_info.get('description'),
                    "size": file_info.get('size'),
                    "last_modified": file_info.get('last_modified')
                },
                "message": f"获取文件 {file_name} 内容成功"
            }
        except Exception as e:
            logger.error(f"获取文件内容失败: {e}")
            return {
                "status": "error",
                "message": f"获取文件内容失败: {e}"
            }

def get_file_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取指定文件的元信息

Returns:
            Dict[str, Any]: 文件元信息
        """
        try:
            file_name = params.get('file_name')
            if not file_name:
                return {
                    "status": "error",
                    "message": "缺少file_name参数"
                }

return {
                "status": "success",
                "data": {
                    "name": file_name,
                    "description": file_info.get('description'),
                    "size": file_info.get('size'),
                    "last_modified": file_info.get('last_modified'),
                    "path": file_info.get('path'),
                    "error": file_info.get('error', False)
                },
                "message": f"获取文件 {file_name} 元信息成功"
            }
        except Exception as e:
            logger.error(f"获取文件元信息失败: {e}")
            return {
                "status": "error",
                "message": f"获取文件元信息失败: {e}"
            }

def search_content(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        搜索所有文件内容

Args:
            params: 请求参数，包含keyword, max_results

Returns:
            Dict[str, Any]: 搜索结果
        """
        try:
            keyword = params.get('keyword')
            if not keyword:
                return {
                    "status": "error",
                    "message": "缺少keyword参数"
                }

max_results = params.get('max_results', 100)
            files = self.mcp_tool.get('content', {}).get('files', {})

search_results = []
            keyword_lower = keyword.lower()

for file_name, file_info in files.items():
                if file_info.get('error', False):
                    continue

content = file_info.get('content', '')
                content_lower = content.lower()

if keyword_lower in content_lower:
                    # 统计匹配次数
                    match_count = content_lower.count(keyword_lower)
                    # 提取上下文
                    contexts = []
                    lines = content.split('\n')
                    for i, line in enumerate(lines):
                        if keyword_lower in line.lower():
                            start = max(0, i - 2)
                            end = min(len(lines), i + 3)
                            context = '\n'.join(lines[start:end])
                            contexts.append({
                                'line': i + 1,
                                'context': context
                            })
                            if len(contexts) >= 5:  # 每个文件最多显示5个上下文
                                break

search_results.append({
                        'file_name': file_name,
                        'description': file_info.get('description'),
                        'match_count': match_count,
                        'contexts': contexts
                    })

if len(search_results) >= max_results:
                        break

return {
                "status": "success",
                "data": {
                    "keyword": keyword,
                    "results": search_results,
                    "total": len(search_results)
                },
                "message": f"搜索 '{keyword}' 成功，找到 {len(search_results)} 个匹配文件"
            }
        except Exception as e:
            logger.error(f"搜索内容失败: {e}")
            return {
                "status": "error",
                "message": f"搜索内容失败: {e}"
            }

def extract_zip(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        提取ZIP文件内容

Args:
            params: 请求参数，包含output_path

Returns:
            Dict[str, Any]: 提取结果
        """
        try:
            files = self.mcp_tool.get('content', {}).get('files', {})
            zip_file_info = files.get('zip_file')

if not zip_file_info or zip_file_info.get('error', False):
                return {
                    "status": "error",
                    "message": "ZIP文件不存在或无法访问"
                }

# 这里应该实现实际的ZIP提取逻辑
            # 由于我们已经在MCP工具中存储了ZIP的元信息，这里可以返回这些信息

return {
                "status": "success",
                "data": {
                    "zip_info": json.loads(zip_file_info.get('content', '{}')),
                    "message": "ZIP文件信息获取成功"
                },
                "message": "ZIP文件信息获取成功"
            }
        except Exception as e:
            logger.error(f"提取ZIP文件失败: {e}")
            return {
                "status": "error",
                "message": f"提取ZIP文件失败: {e}"
            }

def export_content(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        导出文件内容到本地

Args:
            params: 请求参数，包含file_name, output_path

Returns:
            Dict[str, Any]: 导出结果
        """
        try:
            file_name = params.get('file_name')
            output_path = params.get('output_path')

if not file_name:
                return {
                    "status": "error",
                    "message": "缺少file_name参数"
                }

if not output_path:
                return {
                    "status": "error",
                    "message": "缺少output_path参数"
                }

file_info = files[file_name]
            content = file_info.get('content', '')

# 确保输出目录存在
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir, exist_ok=True)

with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)

return {
                "status": "success",
                "data": {
                    "file_name": file_name,
                    "output_path": output_path,
                    "size": len(content)
                },
                "message": f"文件 {file_name} 导出成功"
            }
        except Exception as e:
            logger.error(f"导出文件失败: {e}")
            return {
                "status": "error",
                "message": f"导出文件失败: {e}"
            }

def validate_content(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        验证文件内容完整性

Returns:
            Dict[str, Any]: 验证结果
        """
        try:
            files = self.mcp_tool.get('content', {}).get('files', {})
            validation_results = []

for file_name, file_info in files.items():
                if file_info.get('error', False):
                    validation_results.append({
                        'file_name': file_name,
                        'status': 'error',
                        'message': '文件读取失败'
                    })
                    continue

content = file_info.get('content', '')

# 简单验证：检查内容长度和格式
                if len(content) == 0:
                    validation_results.append({
                        'file_name': file_name,
                        'status': 'warning',
                        'message': '文件内容为空'
                    })
                elif len(content) < 100:
                    validation_results.append({
                        'file_name': file_name,
                        'status': 'warning',
                        'message': '文件内容过短'
                    })
                else:
                    validation_results.append({
                        'file_name': file_name,
                        'status': 'success',
                        'message': '文件内容正常'
                    })

return {
                "status": "success",
                "data": {
                    "validation_results": validation_results,
                    "total": len(validation_results),
                    "success_count": sum(1 for r in validation_results if r['status'] == 'success'),
                    "warning_count": sum(1 for r in validation_results if r['status'] == 'warning'),
                    "error_count": sum(1 for r in validation_results if r['status'] == 'error')
                },
                "message": "文件内容验证完成"
            }
        except Exception as e:
            logger.error(f"验证文件内容失败: {e}")
            return {
                "status": "error",
                "message": f"验证文件内容失败: {e}"
            }

def analyze_conversations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        分析对话内容

Returns:
            Dict[str, Any]: 分析结果
        """
        try:
            files = self.mcp_tool.get('content', {}).get('files', {})

# 分析对话文件
            sample_content = files.get('sample_conversations', {}).get('content', '')
            full_content = files.get('full_conversations', {}).get('content', '')

# 简单分析：统计行数和对话数
            sample_lines = len(sample_content.split('\n')) if sample_content else 0
            full_lines = len(full_content.split('\n')) if full_content else 0

# 统计对话数（基于样本文件中的分隔符）
            sample_conversation_count = sample_content.count('============================================================') // 2 if sample_content else 0

return {
                "status": "success",
                "data": {
                    "sample_conversations": {
                        "lines": sample_lines,
                        "conversation_count": sample_conversation_count,
                        "size": len(sample_content) if sample_content else 0
                    },
                    "full_conversations": {
                        "lines": full_lines,
                        "size": len(full_content) if full_content else 0
                    },
                    "total_size": len(sample_content) + len(full_content)
                },
                "message": "对话内容分析完成"
            }
        except Exception as e:
            logger.error(f"分析对话内容失败: {e}")
            return {
                "status": "error",
                "message": f"分析对话内容失败: {e}"
            }

def generate_report(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        生成DeepSeek数据报告

Returns:
            Dict[str, Any]: 报告结果
        """
        try:
            files = self.mcp_tool.get('content', {}).get('files', {})

# 生成报告
            report = {
                "generated_at": time.time(),
                "mcp_tool_info": self.mcp_tool.get('metadata', {}),
                "file_stats": {
                    "total_files": len(files),
                    "success_count": sum(1 for f in files.values() if not f.get('error', False)),
                    "error_count": sum(1 for f in files.values() if f.get('error', False)),
                    "total_size": sum(f.get('size', 0) for f in files.values())
                },
                "file_details": [],
                "summary": ""
            }

# 添加文件详情
            for file_name, file_info in files.items():
                report["file_details"].append({
                    "name": file_name,
                    "description": file_info.get('description'),
                    "size": file_info.get('size'),
                    "last_modified": file_info.get('last_modified'),
                    "error": file_info.get('error', False)
                })

# 生成摘要
            summary = f"DeepSeek MCP工具包含 {len(files)} 个文件，其中 {report['file_stats']['success_count']} 个文件读取成功，"
            summary += f"{report['file_stats']['error_count']} 个文件读取失败。"
            summary += f"总大小为 {report['file_stats']['total_size'] / (1024*1024):.2f} MB。"
            report["summary"] = summary

return {
                "status": "success",
                "data": {
                    "report": report
                },
                "message": "生成DeepSeek数据报告成功"
            }
        except Exception as e:
            logger.error(f"生成报告失败: {e}")
            return {
                "status": "error",
                "message": f"生成报告失败: {e}"
            }

# 全局处理器实例
handler = None

def init(config: Dict[str, Any]):
    """
    初始化DeepSeek完整MCP模块

Args:
        config: 模块配置
    """
    global handler
    handler = DeepSeekCompleteHandler(config)
    logger.info("DeepSeek完整MCP模块初始化完成")

def execute(params: Dict[str, Any], config: Dict[str, Any]) -> Dict[str, Any]:
    """
    执行DeepSeek完整MCP模块命令

Args:
        params: 请求参数
        config: 系统配置

Returns:
        Dict[str, Any]: 执行结果
    """
    try:
        global handler
        if handler is None:
            handler = DeepSeekCompleteHandler(config.get('modules', {}).get('deepseek_complete', {}))

# 安全检查：验证命令是否允许
        command = params.get('command', 'get_all_files')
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
        logger.error(f"执行命令失败: {e}")
        return {
            "status": "error",
            "message": f"执行命令失败: {e}"
        }

def cleanup():
    """
    清理DeepSeek完整MCP模块资源
    """
    global handler
    if handler:
        handler = None
    logger.info("DeepSeek完整MCP模块清理完成")