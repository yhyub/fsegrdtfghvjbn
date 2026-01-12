#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DeepSeek模块 - 用于管理和处理DeepSeek数据
安全、高效、自动化的DeepSeek数据访问接口
符合Trae CN安全标准，支持自动化调用
"""

import json
import os
import logging
import time
import hashlib
import zipfile
import shutil
from typing import Dict, Any, Optional, List
from pathlib import Path
from datetime import datetime

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - DeepSeek Module - %(levelname)s - %(message)s')
logger = logging.getLogger('deepseek_module')

# DeepSeek相关文件路径配置
DEEPSEEK_BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
DEEPSEEK_DATA_DIR = os.path.join(DEEPSEEK_BASE_DIR, 'deepseek_data')
DEEPSEEK_BACKUP_FILE = os.path.join(DEEPSEEK_BASE_DIR, 'deepseek_conversations_backup.txt')
DEEPSEEK_SAMPLE_FILE = os.path.join(DEEPSEEK_BASE_DIR, 'deepseek_conversations_sample.txt')
DEEPSEEK_FULL_FILE = os.path.join(DEEPSEEK_BASE_DIR, 'deepseek_full_conversations.txt')
DEEPSEEK_SUMMARY_FILE = os.path.join(DEEPSEEK_BASE_DIR, 'deepseek_summary_report.txt')
DEEPSEEK_INTEGRATED_FILE = os.path.join(DEEPSEEK_BASE_DIR, 'deepseek_data_integrated.py')
DEEPSEEK_ZIP_FILE = os.path.join(DEEPSEEK_BASE_DIR, 'deepseek_data-2025-12-18.zip')

# 安全配置常量
MAX_RESULTS_PER_REQUEST = 100
MAX_REQUESTS_PER_MINUTE = 60
CACHE_TTL = 300  # 缓存过期时间（秒）

# 允许的命令列表
ALLOWED_COMMANDS = [
    'get_user_info',
    'get_conversation_count',
    'get_conversations',
    'get_conversation_by_id',
    'get_conversation_stats',
    'get_backup_conversations',
    'get_sample_conversations',
    'get_full_conversations',
    'get_summary_report',
    'get_integrated_file_info',
    'get_zip_file_info',
    'extract_zip_file',
    'get_file_info',
    'search_conversations',
    'validate_data',
    'export_data',
    # UniMCP - MCP聚合工具命令
    'unimcp_list_tools',
    'unimcp_merge_tools',
    'unimcp_find_tool',
    'unimcp_fix_errors',
    'unimcp_get_tool_info'
]

class DeepSeekHandler:
    """DeepSeek数据处理器 - 安全管理DeepSeek数据访问"""

def __init__(self, config: Dict[str, Any]):
        """
        初始化DeepSeek处理器

Args:
            config: 模块配置
        """
        self.config = config

# 数据文件配置
        self.data_dir = Path(DEEPSEEK_DATA_DIR)
        self.user_file = self.data_dir / "user.json"
        self.conversations_file = self.data_dir / "conversations.json"

# 安全配置
        self.security_enabled = config.get('security.enabled', True)
        self.max_results = config.get('max_results', MAX_RESULTS_PER_REQUEST)
        self.max_requests_per_minute = config.get('security.max_requests_per_minute', MAX_REQUESTS_PER_MINUTE)

# 缓存机制
        self.cache = {}
        self.cache_ttl = config.get('cache.ttl', CACHE_TTL)

# 请求计数器（用于速率限制）
        self.request_count = 0
        self.last_request_time = time.time()

logger.info(f"DeepSeek模块初始化完成，数据目录: {self.data_dir}")
        logger.info(f"已配置的DeepSeek文件: ")
        logger.info(f"  - 备份文件: {DEEPSEEK_BACKUP_FILE}")
        logger.info(f"  - 样本文件: {DEEPSEEK_SAMPLE_FILE}")
        logger.info(f"  - 完整对话: {DEEPSEEK_FULL_FILE}")
        logger.info(f"  - 摘要报告: {DEEPSEEK_SUMMARY_FILE}")
        logger.info(f"  - 整合文件: {DEEPSEEK_INTEGRATED_FILE}")
        logger.info(f"  - ZIP文件: {DEEPSEEK_ZIP_FILE}")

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

def _load_json_file(self, file_path: Path) -> Any:
        """
        安全加载JSON文件

Args:
            file_path: JSON文件路径

Returns:
            Any: JSON数据
        """
        try:
            if not file_path.exists():
                logger.warning(f"文件不存在: {file_path}")
                return {}

with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

# 安全检查：确保返回的是预期数据类型
            if isinstance(data, dict) or isinstance(data, list):
                return data
            else:
                logger.error(f"文件 {file_path} 数据类型无效")
                return {}

except json.JSONDecodeError as e:
            logger.error(f"JSON解析错误 {file_path}: {e}")
            return {}
        except Exception as e:
            logger.error(f"加载文件 {file_path} 失败: {e}")
            return {}

def _load_text_file(self, file_path: str, max_lines: int = 100) -> List[str]:
        """
        安全加载文本文件

Args:
            file_path: 文本文件路径
            max_lines: 最大读取行数

Returns:
            List[str]: 文件内容行列表
        """
        try:
            if not os.path.exists(file_path):
                logger.warning(f"文件不存在: {file_path}")
                return []

with open(file_path, 'r', encoding='utf-8') as f:
                lines = []
                for i, line in enumerate(f):
                    if i >= max_lines:
                        lines.append(f"... 内容过长，已截断（仅显示前 {max_lines} 行）")
                        break
                    lines.append(line.rstrip('\n'))

return lines
        except Exception as e:
            logger.error(f"加载文件 {file_path} 失败: {e}")
            return []

def _get_cache_key(self, command: str, params: Dict[str, Any]) -> str:
        """
        生成缓存键

Args:
            command: 命令名称
            params: 请求参数

Returns:
            str: 缓存键
        """
        # 创建参数的排序字符串，确保相同参数生成相同的键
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
                # 缓存过期，删除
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

def get_user_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取用户信息

Args:
            params: 请求参数

Returns:
            Dict[str, Any]: 用户信息
        """
        try:
            user_info = self._load_json_file(self.user_file)
            return {
                "status": "success",
                "data": user_info,
                "message": "用户信息获取成功"
            }
        except Exception as e:
            logger.error(f"获取用户信息失败: {e}")
            return {
                "status": "error",
                "message": f"获取用户信息失败: {e}"
            }

def get_conversation_count(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取对话计数

Returns:
            Dict[str, Any]: 对话计数
        """
        try:
            conversations = self._load_json_file(self.conversations_file)
            count = len(conversations) if isinstance(conversations, list) else 0
            return {
                "status": "success",
                "data": {"count": count},
                "message": "对话计数获取成功"
            }
        except Exception as e:
            logger.error(f"获取对话计数失败: {e}")
            return {
                "status": "error",
                "message": f"获取对话计数失败: {e}"
            }

def get_conversations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取对话列表

Args:
            params: 请求参数，包含start, end, keyword等

Returns:
            Dict[str, Any]: 对话列表
        """
        try:
            conversations = self._load_json_file(self.conversations_file)
            if not isinstance(conversations, list):
                conversations = []

# 处理分页
            start = max(0, int(params.get('start', 0)))
            end = int(params.get('end', start + 10))
            end = min(end, start + self.max_results)  # 限制单次请求数量

# 处理关键词搜索
            keyword = params.get('keyword')
            if keyword:
                keyword_lower = keyword.lower()
                filtered = []
                for conv in conversations:
                    # 搜索标题
                    title = conv.get('title', '').lower()
                    if keyword_lower in title:
                        filtered.append(conv)
                        continue

# 搜索消息内容
                    mapping = conv.get('mapping', {})
                    for node_id, node in mapping.items():
                        if node_id == 'root':
                            continue
                        message = node.get('message', {})
                        fragments = message.get('fragments', [])
                        for fragment in fragments:
                            content = fragment.get('content', '').lower()
                            if keyword_lower in content:
                                filtered.append(conv)
                                break
                        else:
                            continue
                        break
                conversations = filtered

# 分页返回
            paginated = conversations[start:end]
            return {
                "status": "success",
                "data": {
                    "conversations": paginated,
                    "total": len(conversations),
                    "start": start,
                    "end": end
                },
                "message": "对话获取成功"
            }
        except Exception as e:
            logger.error(f"获取对话列表失败: {e}")
            return {
                "status": "error",
                "message": f"获取对话列表失败: {e}"
            }

def get_conversation_by_id(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        通过ID获取对话

Args:
            params: 请求参数，包含conversation_id

Returns:
            Dict[str, Any]: 对话详情
        """
        try:
            conversation_id = params.get('conversation_id')
            if not conversation_id:
                return {
                    "status": "error",
                    "message": "缺少对话ID参数"
                }

conversations = self._load_json_file(self.conversations_file)
            if not isinstance(conversations, list):
                conversations = []

for conv in conversations:
                if conv.get('id') == conversation_id:
                    return {
                        "status": "success",
                        "data": conv,
                        "message": "对话获取成功"
                    }

return {
                "status": "error",
                "message": f"对话ID {conversation_id} 未找到"
            }
        except Exception as e:
            logger.error(f"获取对话详情失败: {e}")
            return {
                "status": "error",
                "message": f"获取对话详情失败: {e}"
            }

def get_conversation_stats(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取对话统计信息

Returns:
            Dict[str, Any]: 统计信息
        """
        try:
            conversations = self._load_json_file(self.conversations_file)
            if not isinstance(conversations, list):
                conversations = []

stats = {
                "total_conversations": len(conversations),
                "total_messages": 0,
                "model_usage": {},
                "avg_messages_per_conversation": 0
            }

# 统计消息数和模型使用
            total_messages = 0
            for conv in conversations:
                mapping = conv.get('mapping', {})
                conv_message_count = 0

for node_id, node in mapping.items():
                    if node_id != 'root':
                        conv_message_count += 1
                        message = node.get('message', {})
                        model = message.get('model', 'unknown')
                        stats['model_usage'][model] = stats['model_usage'].get(model, 0) + 1

total_messages += conv_message_count

stats['total_messages'] = total_messages
            if stats['total_conversations'] > 0:
                stats['avg_messages_per_conversation'] = round(total_messages / stats['total_conversations'], 2)

return {
                "status": "success",
                "data": stats,
                "message": "统计信息获取成功"
            }
        except Exception as e:
            logger.error(f"获取统计信息失败: {e}")
            return {
                "status": "error",
                "message": f"获取统计信息失败: {e}"
            }

def get_backup_conversations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取备份对话

Returns:
            Dict[str, Any]: 备份对话
        """
        try:
            backup_lines = self._load_text_file(DEEPSEEK_BACKUP_FILE, max_lines=100)
            return {
                "status": "success",
                "data": {
                    "backup_conversations": backup_lines,
                    "total_lines": len(backup_lines),
                    "file_path": DEEPSEEK_BACKUP_FILE
                },
                "message": "备份对话获取成功"
            }
        except Exception as e:
            logger.error(f"获取备份对话失败: {e}")
            return {
                "status": "error",
                "message": f"获取备份对话失败: {e}"
            }

def get_sample_conversations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取样本对话

Returns:
            Dict[str, Any]: 样本对话
        """
        try:
            sample_lines = self._load_text_file(DEEPSEEK_SAMPLE_FILE, max_lines=100)
            return {
                "status": "success",
                "data": {
                    "sample_conversations": sample_lines,
                    "total_lines": len(sample_lines),
                    "file_path": DEEPSEEK_SAMPLE_FILE
                },
                "message": "样本对话获取成功"
            }
        except Exception as e:
            logger.error(f"获取样本对话失败: {e}")
            return {
                "status": "error",
                "message": f"获取样本对话失败: {e}"
            }

def get_full_conversations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取完整对话

Returns:
            Dict[str, Any]: 完整对话
        """
        try:
            full_lines = self._load_text_file(DEEPSEEK_FULL_FILE, max_lines=100)
            return {
                "status": "success",
                "data": {
                    "full_conversations": full_lines,
                    "total_lines": len(full_lines),
                    "file_path": DEEPSEEK_FULL_FILE
                },
                "message": "完整对话获取成功"
            }
        except Exception as e:
            logger.error(f"获取完整对话失败: {e}")
            return {
                "status": "error",
                "message": f"获取完整对话失败: {e}"
            }

def get_summary_report(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取摘要报告

Returns:
            Dict[str, Any]: 摘要报告
        """
        try:
            summary_lines = self._load_text_file(DEEPSEEK_SUMMARY_FILE)
            return {
                "status": "success",
                "data": {
                    "summary_report": summary_lines,
                    "total_lines": len(summary_lines),
                    "file_path": DEEPSEEK_SUMMARY_FILE
                },
                "message": "摘要报告获取成功"
            }
        except Exception as e:
            logger.error(f"获取摘要报告失败: {e}")
            return {
                "status": "error",
                "message": f"获取摘要报告失败: {e}"
            }

def get_integrated_file_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取整合文件信息

Returns:
            Dict[str, Any]: 整合文件信息
        """
        try:
            if not os.path.exists(DEEPSEEK_INTEGRATED_FILE):
                return {
                    "status": "error",
                    "message": "整合文件不存在"
                }

integrated_info = {
                "file_name": os.path.basename(DEEPSEEK_INTEGRATED_FILE),
                "size": os.path.getsize(DEEPSEEK_INTEGRATED_FILE),
                "modified_time": os.path.getmtime(DEEPSEEK_INTEGRATED_FILE),
                "file_path": DEEPSEEK_INTEGRATED_FILE
            }

return {
                "status": "success",
                "data": integrated_info,
                "message": "整合文件信息获取成功"
            }
        except Exception as e:
            logger.error(f"获取整合文件信息失败: {e}")
            return {
                "status": "error",
                "message": f"获取整合文件信息失败: {e}"
            }

def get_zip_file_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取ZIP文件信息

Returns:
            Dict[str, Any]: ZIP文件信息
        """
        try:
            if not os.path.exists(DEEPSEEK_ZIP_FILE):
                return {
                    "status": "error",
                    "message": "ZIP文件不存在"
                }

with zipfile.ZipFile(DEEPSEEK_ZIP_FILE, 'r') as zf:
                zip_info = {
                    "file_name": os.path.basename(DEEPSEEK_ZIP_FILE),
                    "size": os.path.getsize(DEEPSEEK_ZIP_FILE),
                    "file_count": len(zf.infolist()),
                    "files": [],
                    "file_path": DEEPSEEK_ZIP_FILE
                }

for info in zf.infolist():
                    zip_info["files"].append({
                        "name": info.filename,
                        "size": info.file_size,
                        "compressed_size": info.compress_size,
                        "modified_time": info.date_time
                    })

return {
                "status": "success",
                "data": zip_info,
                "message": "ZIP文件信息获取成功"
            }
        except Exception as e:
            logger.error(f"获取ZIP文件信息失败: {e}")
            return {
                "status": "error",
                "message": f"获取ZIP文件信息失败: {e}"
            }

def extract_zip_file(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        提取ZIP文件内容

Args:
            params: 请求参数，包含output_path

Returns:
            Dict[str, Any]: 提取结果
        """
        try:
            # 安全检查：只有授权的调用才能提取文件
            if self.security_enabled:
                return {
                    "status": "error",
                    "message": "提取功能需要特殊授权"
                }

if not os.path.exists(DEEPSEEK_ZIP_FILE):
                return {
                    "status": "error",
                    "message": "ZIP文件不存在"
                }

output_path = params.get('output_path', './deepseek_data_extracted')
            output_path = Path(output_path)
            output_path.mkdir(parents=True, exist_ok=True)

with zipfile.ZipFile(DEEPSEEK_ZIP_FILE, 'r') as zf:
                zf.extractall(output_path)

return {
                "status": "success",
                "data": {
                    "output_path": str(output_path),
                    "file_count": len(os.listdir(output_path)),
                    "zip_file": DEEPSEEK_ZIP_FILE
                },
                "message": "ZIP文件提取成功"
            }
        except Exception as e:
            logger.error(f"提取ZIP文件失败: {e}")
            return {
                "status": "error",
                "message": f"提取ZIP文件失败: {e}"
            }

def get_file_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取所有DeepSeek文件信息

Returns:
            Dict[str, Any]: 文件信息
        """
        try:
            file_info = {
                "deepseek_data": {
                    "exists": os.path.exists(DEEPSEEK_DATA_DIR),
                    "files": []
                },
                "backup_file": {
                    "exists": os.path.exists(DEEPSEEK_BACKUP_FILE),
                    "size": os.path.getsize(DEEPSEEK_BACKUP_FILE) if os.path.exists(DEEPSEEK_BACKUP_FILE) else 0,
                    "file_path": DEEPSEEK_BACKUP_FILE
                },
                "sample_file": {
                    "exists": os.path.exists(DEEPSEEK_SAMPLE_FILE),
                    "size": os.path.getsize(DEEPSEEK_SAMPLE_FILE) if os.path.exists(DEEPSEEK_SAMPLE_FILE) else 0,
                    "file_path": DEEPSEEK_SAMPLE_FILE
                },
                "full_file": {
                    "exists": os.path.exists(DEEPSEEK_FULL_FILE),
                    "size": os.path.getsize(DEEPSEEK_FULL_FILE) if os.path.exists(DEEPSEEK_FULL_FILE) else 0,
                    "file_path": DEEPSEEK_FULL_FILE
                },
                "summary_file": {
                    "exists": os.path.exists(DEEPSEEK_SUMMARY_FILE),
                    "size": os.path.getsize(DEEPSEEK_SUMMARY_FILE) if os.path.exists(DEEPSEEK_SUMMARY_FILE) else 0,
                    "file_path": DEEPSEEK_SUMMARY_FILE
                },
                "integrated_file": {
                    "exists": os.path.exists(DEEPSEEK_INTEGRATED_FILE),
                    "size": os.path.getsize(DEEPSEEK_INTEGRATED_FILE) if os.path.exists(DEEPSEEK_INTEGRATED_FILE) else 0,
                    "file_path": DEEPSEEK_INTEGRATED_FILE
                },
                "zip_file": {
                    "exists": os.path.exists(DEEPSEEK_ZIP_FILE),
                    "size": os.path.getsize(DEEPSEEK_ZIP_FILE) if os.path.exists(DEEPSEEK_ZIP_FILE) else 0,
                    "file_path": DEEPSEEK_ZIP_FILE
                }
            }

# 获取data目录下的文件信息
            if os.path.exists(DEEPSEEK_DATA_DIR):
                for file_name in os.listdir(DEEPSEEK_DATA_DIR):
                    file_path = os.path.join(DEEPSEEK_DATA_DIR, file_name)
                    if os.path.isfile(file_path):
                        file_info["deepseek_data"]["files"].append({
                            "name": file_name,
                            "size": os.path.getsize(file_path),
                            "modified_time": os.path.getmtime(file_path),
                            "file_path": file_path
                        })

return {
                "status": "success",
                "data": file_info,
                "message": "文件信息获取成功"
            }
        except Exception as e:
            logger.error(f"获取文件信息失败: {e}")
            return {
                "status": "error",
                "message": f"获取文件信息失败: {e}"
            }

def search_conversations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        搜索对话

Args:
            params: 请求参数，包含keyword

Returns:
            Dict[str, Any]: 搜索结果
        """
        try:
            keyword = params.get('keyword')
            if not keyword:
                return {
                    "status": "error",
                    "message": "缺少搜索关键词"
                }

all_conversations = self._load_json_file(self.conversations_file)
            if not isinstance(all_conversations, list):
                all_conversations = []

keyword_lower = keyword.lower()
            filtered = []
            for conv in all_conversations:
                # 搜索标题
                title = conv.get('title', '').lower()
                if keyword_lower in title:
                    filtered.append(conv)
                    continue

# 搜索消息内容
                mapping = conv.get('mapping', {})
                for node_id, node in mapping.items():
                    if node_id == 'root':
                        continue
                    message = node.get('message', {})
                    fragments = message.get('fragments', [])
                    for fragment in fragments:
                        content = fragment.get('content', '').lower()
                        if keyword_lower in content:
                            filtered.append(conv)
                            break
                    else:
                        continue
                    break

return {
                "status": "success",
                "data": {
                    "conversations": filtered[:self.max_results],
                    "total": len(filtered),
                    "keyword": keyword
                },
                "message": "搜索对话成功"
            }
        except Exception as e:
            logger.error(f"搜索对话失败: {e}")
            return {
                "status": "error",
                "message": f"搜索对话失败: {e}"
            }

def validate_data(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        验证数据完整性

Returns:
            Dict[str, Any]: 验证结果
        """
        try:
            results = {
                "user_info_valid": os.path.exists(self.user_file),
                "conversations_exist": os.path.exists(self.conversations_file),
                "conversation_count": 0,
                "errors": [],
                "file_checks": {
                    "backup_file": os.path.exists(DEEPSEEK_BACKUP_FILE),
                    "sample_file": os.path.exists(DEEPSEEK_SAMPLE_FILE),
                    "full_file": os.path.exists(DEEPSEEK_FULL_FILE),
                    "summary_file": os.path.exists(DEEPSEEK_SUMMARY_FILE),
                    "integrated_file": os.path.exists(DEEPSEEK_INTEGRATED_FILE),
                    "zip_file": os.path.exists(DEEPSEEK_ZIP_FILE)
                }
            }

if results["conversations_exist"]:
                conversations = self._load_json_file(self.conversations_file)
                if isinstance(conversations, list):
                    results["conversation_count"] = len(conversations)
                else:
                    results["errors"].append("对话数据格式无效")

# 检查所有文件
            for file_name, exists in results["file_checks"].items():
                if not exists:
                    results["errors"].append(f"文件不存在: {file_name}")

return {
                "status": "success",
                "data": results,
                "message": "数据验证成功"
            }
        except Exception as e:
            logger.error(f"验证数据失败: {e}")
            return {
                "status": "error",
                "message": f"验证数据失败: {e}"
            }

def export_data(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        导出DeepSeek数据

Returns:
            Dict[str, Any]: 导出结果
        """
        try:
            # 安全检查：只有授权的调用才能导出数据
            if self.security_enabled:
                return {
                    "status": "error",
                    "message": "导出功能需要特殊授权"
                }

user_info = self._load_json_file(self.user_file)
            conversations = self._load_json_file(self.conversations_file)

# 创建完整数据结构，包含所有deepseek相关文件信息
            complete_data = {
                "metadata": {
                    "version": "1.0.0",
                    "created_at": datetime.now().isoformat(),
                    "source": "DeepSeek Data Export",
                    "compatibility": {
                        "trae_ai_ide": True,
                        "trae_cn": True
                    },
                    "stats": {
                        "conversation_count": len(conversations) if isinstance(conversations, list) else 0,
                        "user_count": 1 if user_info else 0
                    }
                },
                "user_info": user_info,
                "conversations": conversations,
                "files": {
                    "backup_file": {
                        "exists": os.path.exists(DEEPSEEK_BACKUP_FILE),
                        "path": DEEPSEEK_BACKUP_FILE
                    },
                    "sample_file": {
                        "exists": os.path.exists(DEEPSEEK_SAMPLE_FILE),
                        "path": DEEPSEEK_SAMPLE_FILE
                    },
                    "full_file": {
                        "exists": os.path.exists(DEEPSEEK_FULL_FILE),
                        "path": DEEPSEEK_FULL_FILE
                    },
                    "summary_file": {
                        "exists": os.path.exists(DEEPSEEK_SUMMARY_FILE),
                        "path": DEEPSEEK_SUMMARY_FILE
                    },
                    "integrated_file": {
                        "exists": os.path.exists(DEEPSEEK_INTEGRATED_FILE),
                        "path": DEEPSEEK_INTEGRATED_FILE
                    },
                    "zip_file": {
                        "exists": os.path.exists(DEEPSEEK_ZIP_FILE),
                        "path": DEEPSEEK_ZIP_FILE
                    }
                }
            }

return {
                "status": "success",
                "data": complete_data,
                "message": "数据导出成功"
            }
        except Exception as e:
            logger.error(f"导出数据失败: {e}")
            return {
                "status": "error",
                "message": f"导出数据失败: {e}"
            }

def unimcp_list_tools(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        UniMCP - 列出所有可用的MCP工具

Returns:
            Dict[str, Any]: MCP工具列表
        """
        try:
            # 获取DeepSeek目录下的MCP工具
            deepseek_mcp_tools = []
            mcp_tools_dir = os.path.join(DEEPSEEK_BASE_DIR, 'mcp_tools')

if os.path.exists(mcp_tools_dir):
                for file_name in os.listdir(mcp_tools_dir):
                    if file_name.endswith('.json'):
                        file_path = os.path.join(mcp_tools_dir, file_name)
                        try:
                            with open(file_path, 'r', encoding='utf-8') as f:
                                tool = json.load(f)
                            deepseek_mcp_tools.append({
                                "name": tool.get("metadata", {}).get("name", file_name),
                                "version": tool.get("metadata", {}).get("version", "1.0.0"),
                                "description": tool.get("metadata", {}).get("description", ""),
                                "source_type": tool.get("metadata", {}).get("source_type", "unknown"),
                                "file_path": file_path,
                                "file_name": file_name
                            })
                        except Exception as e:
                            logger.warning(f"无法读取MCP工具 {file_name}: {e}")

# 检查其他目录下的MCP工具
            other_mcp_tools = []

# 搜索当前目录下的MCP工具
            for file_name in os.listdir(DEEPSEEK_BASE_DIR):
                if file_name.endswith('.json') and 'mcp' in file_name.lower():
                    file_path = os.path.join(DEEPSEEK_BASE_DIR, file_name)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            tool = json.load(f)
                        other_mcp_tools.append({
                            "name": tool.get("metadata", {}).get("name", file_name),
                            "version": tool.get("metadata", {}).get("version", "1.0.0"),
                            "description": tool.get("metadata", {}).get("description", ""),
                            "source_type": "root_dir",
                            "file_path": file_path,
                            "file_name": file_name
                        })
                    except Exception as e:
                        logger.warning(f"无法读取MCP工具 {file_name}: {e}")

# 合并所有MCP工具
            all_mcp_tools = deepseek_mcp_tools + other_mcp_tools

return {
                "status": "success",
                "data": {
                    "mcp_tools": all_mcp_tools,
                    "total": len(all_mcp_tools),
                    "deepseek_mcp_tools_count": len(deepseek_mcp_tools),
                    "other_mcp_tools_count": len(other_mcp_tools),
                    "deepseek_mcp_tools_dir": mcp_tools_dir,
                    "deepseek_base_dir": DEEPSEEK_BASE_DIR
                },
                "message": "MCP工具列表获取成功"
            }
        except Exception as e:
            logger.error(f"获取MCP工具列表失败: {e}")
            return {
                "status": "error",
                "message": f"获取MCP工具列表失败: {e}"
            }

def unimcp_merge_tools(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        UniMCP - 合并多个MCP工具为单一的MCP工具

Args:
            params: 请求参数，包含mcp_names（需要合并的MCP工具名称列表）, output_name（输出MCP工具名称）

Returns:
            Dict[str, Any]: 合并结果
        """
        try:
            mcp_names = params.get('mcp_names', [])
            output_name = params.get('output_name', 'merged_mcp_tool')

if not mcp_names:
                return {
                    "status": "error",
                    "message": "缺少需要合并的MCP工具名称列表"
                }

# 查找所有需要合并的MCP工具
            all_mcp_tools = []
            mcp_tools_dir = os.path.join(DEEPSEEK_BASE_DIR, 'mcp_tools')

# 搜索所有可能的MCP工具文件
            search_dirs = [
                mcp_tools_dir,
                DEEPSEEK_BASE_DIR
            ]

found_tools = []
            for search_dir in search_dirs:
                if os.path.exists(search_dir):
                    for file_name in os.listdir(search_dir):
                        if file_name.endswith('.json'):
                            file_path = os.path.join(search_dir, file_name)
                            try:
                                with open(file_path, 'r', encoding='utf-8') as f:
                                    tool = json.load(f)

# 检查工具名称是否匹配
                                tool_name = tool.get("metadata", {}).get("name", file_name.replace('.json', ''))
                                if tool_name in mcp_names or file_name.replace('.json', '') in mcp_names:
                                    found_tools.append({
                                        "tool": tool,
                                        "file_path": file_path,
                                        "file_name": file_name
                                    })
                            except Exception as e:
                                logger.warning(f"无法读取MCP工具 {file_name}: {e}")

if not found_tools:
                return {
                    "status": "error",
                    "message": f"未找到需要合并的MCP工具: {', '.join(mcp_names)}"
                }

# 创建合并后的MCP工具结构
            merged_mcp = {
                "metadata": {
                    "name": output_name,
                    "version": "1.0.0",
                    "description": f"合并的MCP工具，包含 {len(found_tools)} 个原始工具",
                    "created_at": datetime.now().isoformat(),
                    "source_type": "merged",
                    "merged_from": [tool['file_name'] for tool in found_tools],
                    "compatibility": {
                        "trae_ai_ide": True,
                        "trae_cn": True
                    },
                    "stats": {
                        "merged_tools_count": len(found_tools)
                    }
                },
                "config": {
                    "security_level": "high",
                    "allowed_commands": [],
                    "max_concurrent_calls": 10,
                    "merge_strategy": "unified_api",
                    "security": {
                        "enabled": True,
                        "rate_limit": 60,
                        "command_whitelist": [],
                        "cache_ttl": 300
                    }
                },
                "content": {
                    "tools": [],
                    "integrated_apis": [],
                    "merged_configs": [],
                    "merged_commands": []
                }
            }

# 合并所有工具的配置和内容
            for found_tool in found_tools:
                tool = found_tool['tool']

# 添加原始工具信息
                merged_mcp['content']['tools'].append({
                    "name": tool.get("metadata", {}).get("name", found_tool['file_name'].replace('.json', '')),
                    "original_file": found_tool['file_path'],
                    "original_metadata": tool.get("metadata", {}),
                    "original_config": tool.get("config", {}),
                    "original_content": tool.get("content", {})
                })

# 合并命令
                if "config" in tool:
                    allowed_commands = tool["config"].get("allowed_commands", [])
                    for cmd in allowed_commands:
                        if cmd not in merged_mcp["config"]["allowed_commands"]:
                            merged_mcp["config"]["allowed_commands"].append(cmd)

# 合并API
                if "content" in tool:
                    if "website_info" in tool["content"]:
                        merged_mcp["content"]["integrated_apis"].append(tool["content"]["website_info"])

# 添加统一的命令路由
            merged_mcp["content"]["merged_commands"] = merged_mcp["config"]["allowed_commands"]

# 保存合并后的MCP工具
            output_file = os.path.join(mcp_tools_dir, f"{output_name}.json")

# 确保输出目录存在
            os.makedirs(os.path.dirname(output_file), exist_ok=True)

with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(merged_mcp, f, ensure_ascii=False, indent=2)

return {
                "status": "success",
                "data": {
                    "merged_mcp": merged_mcp,
                    "output_file": output_file,
                    "merged_tools_count": len(found_tools),
                    "merged_commands_count": len(merged_mcp["config"]["allowed_commands"]),
                    "integrated_apis_count": len(merged_mcp["content"]["integrated_apis"]),
                    "found_tools": [{
                        "name": tool["tool"].get("metadata", {}).get("name", tool["file_name"].replace('.json', '')),
                        "file_path": tool["file_path"]
                    } for tool in found_tools]
                },
                "message": f"成功合并 {len(found_tools)} 个MCP工具为 {output_name}"
            }
        except Exception as e:
            logger.error(f"合并MCP工具失败: {e}")
            return {
                "status": "error",
                "message": f"合并MCP工具失败: {e}"
            }

def unimcp_find_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        UniMCP - 查找指定名称的MCP工具

Args:
            params: 请求参数，包含tool_name（需要查找的MCP工具名称）

Returns:
            Dict[str, Any]: 查找结果
        """
        try:
            tool_name = params.get('tool_name', '')

if not tool_name:
                return {
                    "status": "error",
                    "message": "缺少需要查找的MCP工具名称"
                }

# 搜索所有可能的MCP工具文件
            search_dirs = [
                os.path.join(DEEPSEEK_BASE_DIR, 'mcp_tools'),
                DEEPSEEK_BASE_DIR
            ]

# 检查工具名称是否匹配
                                tool_metadata_name = tool.get("metadata", {}).get("name", file_name.replace('.json', ''))
                                if tool_name.lower() in tool_metadata_name.lower() or tool_name.lower() in file_name.lower():
                                    found_tools.append({
                                        "name": tool_metadata_name,
                                        "file_name": file_name,
                                        "file_path": file_path,
                                        "metadata": tool.get("metadata", {}),
                                        "config": tool.get("config", {}),
                                        "content": tool.get("content", {})
                                    })
                            except Exception as e:
                                logger.warning(f"无法读取MCP工具 {file_name}: {e}")

if not found_tools:
                return {
                    "status": "error",
                    "message": f"未找到名称包含 '{tool_name}' 的MCP工具"
                }

return {
                "status": "success",
                "data": {
                    "found_tools": found_tools,
                    "total": len(found_tools),
                    "search_term": tool_name,
                    "search_dirs": search_dirs
                },
                "message": f"找到 {len(found_tools)} 个名称包含 '{tool_name}' 的MCP工具"
            }
        except Exception as e:
            logger.error(f"查找MCP工具失败: {e}")
            return {
                "status": "error",
                "message": f"查找MCP工具失败: {e}"
            }

def unimcp_fix_errors(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        UniMCP - 修复MCP工具的错误

Args:
            params: 请求参数，包含tool_name（需要修复的MCP工具名称）

Returns:
            Dict[str, Any]: 修复结果
        """
        try:
            tool_name = params.get('tool_name', '')

if not tool_name:
                return {
                    "status": "error",
                    "message": "缺少需要修复的MCP工具名称"
                }

# 先查找需要修复的MCP工具
            find_result = self.unimcp_find_tool({"tool_name": tool_name})
            if find_result['status'] != "success":
                return find_result

found_tools = find_result['data']['found_tools']

if not found_tools:
                return {
                    "status": "error",
                    "message": f"未找到需要修复的MCP工具: {tool_name}"
                }

repair_results = []

for found_tool in found_tools:
                tool_path = found_tool['file_path']
                tool = {
                    "metadata": found_tool['metadata'],
                    "config": found_tool['config'],
                    "content": found_tool['content']
                }

# 修复过程
                repair_log = []
                is_repaired = False

# 检查并修复基本结构
                if "metadata" not in tool:
                    tool["metadata"] = {
                        "name": found_tool['name'],
                        "version": "1.0.0",
                        "description": "Repaired MCP Tool",
                        "created_at": datetime.now().isoformat(),
                        "source_type": "repaired"
                    }
                    repair_log.append("添加了缺失的metadata字段")
                    is_repaired = True

if "config" not in tool:
                    tool["config"] = {
                        "security_level": "high",
                        "allowed_commands": [],
                        "max_concurrent_calls": 5,
                        "security": {
                            "enabled": True,
                            "rate_limit": 60
                        }
                    }
                    repair_log.append("添加了缺失的config字段")
                    is_repaired = True

if "content" not in tool:
                    tool["content"] = {
                        "tools": [],
                        "integrated_apis": [],
                        "merged_commands": []
                    }
                    repair_log.append("添加了缺失的content字段")
                    is_repaired = True

# 修复metadata字段
                metadata = tool["metadata"]
                if "name" not in metadata:
                    metadata["name"] = found_tool['name']
                    repair_log.append("添加了缺失的metadata.name字段")
                    is_repaired = True

if "version" not in metadata:
                    metadata["version"] = "1.0.0"
                    repair_log.append("添加了缺失的metadata.version字段")
                    is_repaired = True

if "description" not in metadata:
                    metadata["description"] = f"Repaired MCP Tool: {metadata['name']}"
                    repair_log.append("添加了缺失的metadata.description字段")
                    is_repaired = True

if "created_at" not in metadata:
                    metadata["created_at"] = datetime.now().isoformat()
                    repair_log.append("添加了缺失的metadata.created_at字段")
                    is_repaired = True

# 修复config字段
                config = tool["config"]
                if "allowed_commands" not in config:
                    config["allowed_commands"] = []
                    repair_log.append("添加了缺失的config.allowed_commands字段")
                    is_repaired = True

if "security" not in config:
                    config["security"] = {
                        "enabled": True,
                        "rate_limit": 60,
                        "command_whitelist": [],
                        "cache_ttl": 300
                    }
                    repair_log.append("添加了缺失的config.security字段")
                    is_repaired = True

# 保存修复后的MCP工具
                if is_repaired:
                    # 创建备份
                    backup_path = f"{tool_path}.backup"
                    shutil.copy2(tool_path, backup_path)
                    repair_log.append(f"创建了备份文件: {backup_path}")

# 保存修复后的文件
                    with open(tool_path, 'w', encoding='utf-8') as f:
                        json.dump(tool, f, ensure_ascii=False, indent=2)
                    repair_log.append(f"保存了修复后的文件: {tool_path}")
                else:
                    repair_log.append("MCP工具无错误，无需修复")

repair_results.append({
                    "tool_name": found_tool['name'],
                    "file_path": tool_path,
                    "backup_path": backup_path if is_repaired else None,
                    "is_repaired": is_repaired,
                    "repair_log": repair_log,
                    "repaired_tool": tool if is_repaired else None
                })

return {
                "status": "success",
                "data": {
                    "repair_results": repair_results,
                    "total_tools": len(repair_results),
                    "repaired_tools_count": sum(1 for r in repair_results if r["is_repaired"]),
                    "search_term": tool_name
                },
                "message": f"MCP工具修复完成，共检查 {len(repair_results)} 个工具，修复了 {sum(1 for r in repair_results if r['is_repaired'])} 个工具"
            }
        except Exception as e:
            logger.error(f"修复MCP工具失败: {e}")
            return {
                "status": "error",
                "message": f"修复MCP工具失败: {e}"
            }

def unimcp_get_tool_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        UniMCP - 获取MCP工具的详细信息

Args:
            params: 请求参数，包含tool_name（需要获取信息的MCP工具名称）

Returns:
            Dict[str, Any]: MCP工具的详细信息
        """
        try:
            tool_name = params.get('tool_name', '')

if not tool_name:
                return {
                    "status": "error",
                    "message": "缺少需要获取信息的MCP工具名称"
                }

# 查找MCP工具
            find_result = self.unimcp_find_tool({"tool_name": tool_name})
            if find_result['status'] != "success":
                return find_result

if not found_tools:
                return {
                    "status": "error",
                    "message": f"未找到MCP工具: {tool_name}"
                }

# 详细分析每个工具
            detailed_tools = []

# 分析工具
                analysis = {
                    "basic_info": {
                        "name": found_tool['name'],
                        "file_path": tool_path,
                        "file_size": os.path.getsize(tool_path),
                        "modified_time": os.path.getmtime(tool_path),
                        "file_name": found_tool['file_name']
                    },
                    "metadata_analysis": {
                        "has_name": "name" in tool["metadata"],
                        "has_version": "version" in tool["metadata"],
                        "has_description": "description" in tool["metadata"],
                        "has_created_at": "created_at" in tool["metadata"],
                        "source_type": tool["metadata"].get("source_type", "unknown"),
                        "compatibility": tool["metadata"].get("compatibility", {})
                    },
                    "config_analysis": {
                        "has_security_level": "security_level" in tool["config"],
                        "has_allowed_commands": "allowed_commands" in tool["config"],
                        "allowed_commands_count": len(tool["config"].get("allowed_commands", [])),
                        "has_security": "security" in tool["config"],
                        "security_enabled": tool["config"].get("security", {}).get("enabled", False),
                        "max_concurrent_calls": tool["config"].get("max_concurrent_calls", 5)
                    },
                    "content_analysis": {
                        "has_tools": "tools" in tool["content"],
                        "tools_count": len(tool["content"].get("tools", [])),
                        "has_integrated_apis": "integrated_apis" in tool["content"],
                        "integrated_apis_count": len(tool["content"].get("integrated_apis", [])),
                        "has_merged_commands": "merged_commands" in tool["content"],
                        "merged_commands_count": len(tool["content"].get("merged_commands", []))
                    },
                    "health_check": {
                        "has_basic_structure": all(key in tool for key in ["metadata", "config", "content"]),
                        "has_required_metadata": all(key in tool["metadata"] for key in ["name", "version", "description"]),
                        "has_required_config": all(key in tool["config"] for key in ["allowed_commands", "security"]),
                        "is_valid": all(key in tool for key in ["metadata", "config", "content"]) and "name" in tool["metadata"]
                    }
                }

detailed_tools.append({
                    "tool": tool,
                    "analysis": analysis
                })

return {
                "status": "success",
                "data": {
                    "detailed_tools": detailed_tools,
                    "total_tools": len(detailed_tools),
                    "search_term": tool_name,
                    "valid_tools_count": sum(1 for t in detailed_tools if t["analysis"]["health_check"]["is_valid"]),
                    "invalid_tools_count": sum(1 for t in detailed_tools if not t["analysis"]["health_check"]["is_valid"])
                },
                "message": f"获取MCP工具详细信息完成，共找到 {len(detailed_tools)} 个工具"
            }
        except Exception as e:
            logger.error(f"获取MCP工具详细信息失败: {e}")
            return {
                "status": "error",
                "message": f"获取MCP工具详细信息失败: {e}"
            }

# 全局处理器实例
handler = None

def init(config: Dict[str, Any]):
    """
    初始化DeepSeek模块

Args:
        config: 模块配置
    """
    global handler
    handler = DeepSeekHandler(config)
    logger.info("DeepSeek模块初始化完成")

def execute(params: Dict[str, Any], config: Dict[str, Any]) -> Dict[str, Any]:
    """
    执行DeepSeek模块命令

Args:
        params: 请求参数
        config: 系统配置

Returns:
        Dict[str, Any]: 执行结果
    """
    try:
        global handler
        if handler is None:
            handler = DeepSeekHandler(config.get('modules', {}).get('deepseek', {}))

# 安全检查：验证命令是否允许
        command = params.get('command', 'get_user_info')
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
    清理DeepSeek模块资源
    """
    global handler
    if handler:
        handler = None
    logger.info("DeepSeek模块清理完成")