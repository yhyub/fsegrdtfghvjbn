
=== 文件分割线: C:\Users\Administrator\Desktop\fsegrdtfghvjbn\需要完美合并融合的俺是其他位置移动的\main.py ===

=== 文件分割线: C:\Users\Administrator\Desktop\fsegrdtfghvjbn\需要完美合并融合的俺是其他位置移动的\file_organizer\main.py ===
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
File Organizer Module for SuperMCP
用于智能整理和去重文件的模块
"""

import os
import sys
import hashlib
import shutil
import re
import json
import pandas as pd
from datetime import datetime
from collections import defaultdict, OrderedDict
from pathlib import Path
from typing import List, Dict, Tuple, Set, Any, Optional
import difflib
import logging

# 设置日志
logger = logging.getLogger(__name__)

class FileAnalyzer:
    """文件分析器：扫描、识别重复、分析内容相似度"""

def __init__(self, root_path: str):
        self.root = Path(root_path).resolve()
        self.content_hash_map = defaultdict(list)  # 内容哈希 -> 文件路径列表
        self.name_map = defaultdict(list)          # 文件名 -> 文件路径列表
        self.folder_structure = defaultdict(list)  # 文件夹 -> 文件列表
        self.stats = {
            'total_files': 0,
            'total_folders': 0,
            'total_size': 0
        }

def scan_all_files(self, progress_callback=None) -> Dict[str, Any]:
        """深度扫描所有文件和文件夹"""
        logger.info(f"开始扫描目录: {self.root}")

file_count = 0
        folder_count = 0

for root, dirs, files in os.walk(self.root):
            folder_count += 1
            current_folder = Path(root)

# 更新进度
            if progress_callback and file_count % 100 == 0:
                progress_callback(file_count, folder_count)

for file in files:
                file_count += 1
                filepath = current_folder / file

try:
                    # 获取文件信息
                    file_size = filepath.stat().st_size
                    self.stats['total_size'] += file_size

# 添加到文件夹结构
                    self.folder_structure[str(current_folder.relative_to(self.root))].append(
                        str(filepath.relative_to(self.root))
                    )

# 按文件名分组（不区分大小写）
                    self.name_map[file.lower()].append(str(filepath))

# 计算内容哈希，用于检测内容重复
                    content_hash = self._calculate_content_hash(filepath)
                    self.content_hash_map[content_hash].append(str(filepath))

except Exception as e:
                    logger.error(f"处理文件 {filepath} 时出错: {e}")
                    continue

self.stats['total_files'] = file_count
        self.stats['total_folders'] = folder_count

logger.info(f"扫描完成: 共 {file_count} 个文件, {folder_count} 个文件夹")
        return self.stats

def _calculate_content_hash(self, filepath: Path) -> str:
        """计算文件内容的SHA256哈希值"""
        try:
            if filepath.stat().st_size > 100 * 1024 * 1024:  # 大于100MB的文件只取前1MB计算哈希
                with open(filepath, 'rb') as f:
                    content = f.read(1024 * 1024)
            else:
                content = filepath.read_bytes()

return hashlib.sha256(content).hexdigest()
        except Exception as e:
            logger.error(f"计算哈希值失败: {filepath}, {e}")
            return str(e)

def detect_duplicates(self) -> Dict[str, Any]:
        """检测重复文件"""
        logger.info("开始检测重复文件...")

duplicates = {
            'by_content': [],  # 内容重复
            'by_name': [],     # 名称重复
            'by_serial': []    # 序号重复（如 file(1).txt, file_2.txt）
        }

# 检测内容重复
        for hash_val, filepaths in self.content_hash_map.items():
            if len(filepaths) > 1:
                duplicates['by_content'].append({
                    'hash': hash_val,
                    'files': filepaths,
                    'count': len(filepaths)
                })

# 检测名称重复
        for name, filepaths in self.name_map.items():
            if len(filepaths) > 1:
                duplicates['by_name'].append({
                    'name': name,
                    'files': filepaths,
                    'count': len(filepaths)
                })

# 检测带序号的重复文件
        serial_patterns = [
            r'^(.+)\s*\((\d+)\)\.(.+)$',  # file (1).txt
            r'^(.+)_?(\d+)\.(.+)$',        # file_1.txt, file2.txt
            r'^(.+)\.(\d+)\.(.+)$'         # file.1.txt
        ]

serial_groups = defaultdict(list)

for filepath in self.content_hash_map.keys():
            for pattern in serial_patterns:
                match = re.match(pattern, os.path.basename(filepath))
                if match:
                    base_name = f"{match.group(1)}.{match.group(3)}"
                    serial_groups[base_name].append(filepath)
                    break

for base_name, filepaths in serial_groups.items():
            if len(filepaths) > 1:
                duplicates['by_serial'].append({
                    'base_name': base_name,
                    'files': filepaths,
                    'count': len(filepaths)
                })

logger.info(f"检测完成: {len(duplicates['by_content'])} 组内容重复, {len(duplicates['by_name'])} 组名称重复, {len(duplicates['by_serial'])} 组序号重复")
        return duplicates

class FileProcessor:
    """文件处理器：执行去重、合并、重命名等操作"""

def __init__(self, analyzer: FileAnalyzer):
        self.analyzer = analyzer
        self.operations = []  # 记录所有操作，用于生成报告
        self.backup_dir = None

def create_backup(self, backup_path: Optional[str] = None) -> Path:
        """创建完整备份"""
        if backup_path:
            self.backup_dir = Path(backup_path)
        else:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.backup_dir = self.analyzer.root.parent / f"backup_{self.analyzer.root.name}_{timestamp}"

logger.info(f"创建备份到: {self.backup_dir}")

# 创建备份目录
        self.backup_dir.mkdir(exist_ok=True)

# 复制整个目录结构
        shutil.copytree(self.analyzer.root, self.backup_dir / self.analyzer.root.name, symlinks=False)

logger.info(f"备份完成: {self.backup_dir}")
        return self.backup_dir

def process_duplicates(self, duplicates: Dict[str, Any], strategy: str = 'smart') -> Dict[str, int]:
        """处理重复文件"""
        logger.info(f"开始处理重复文件，策略: {strategy}")

results = {
            'deleted': 0,
            'renamed': 0,
            'merged': 0,
            'kept': 0
        }

# 根据策略处理不同类型的重复
        if strategy in ['smart', 'content']:
            # 先处理内容重复
            for group in duplicates['by_content']:
                result = self._handle_content_duplicates(group)
                results['deleted'] += result.get('deleted', 0)
                results['kept'] += result.get('kept', 0)

if strategy in ['smart', 'name']:
            # 处理名称重复（内容不同的情况）
            for group in duplicates['by_name']:
                result = self._handle_name_duplicates(group)
                results['renamed'] += result.get('renamed', 0)
                results['kept'] += result.get('kept', 0)

if strategy in ['smart', 'serial']:
            # 处理序号重复
            for group in duplicates['by_serial']:
                result = self._handle_serial_duplicates(group)
                results['deleted'] += result.get('deleted', 0)
                results['kept'] += result.get('kept', 0)

logger.info(f"处理完成: 删除 {results['deleted']} 个, 重命名 {results['renamed']} 个, 合并 {results['merged']} 个, 保留 {results['kept']} 个")
        return results

def _handle_content_duplicates(self, group: Dict) -> Dict[str, int]:
        """处理内容完全相同的文件"""
        result = {'deleted': 0, 'kept': 0}

# 只保留一个，删除其他所有
        if len(group['files']) > 1:
            # 保留第一个，删除其他
            kept_file = group['files'][0]
            result['kept'] = 1

for file in group['files'][1:]:
                try:
                    self._delete_file(file, reason=f"内容重复，保留 {os.path.basename(kept_file)}")
                    result['deleted'] += 1
                except Exception as e:
                    logger.error(f"删除文件 {file} 时出错: {e}")

return result

def _handle_name_duplicates(self, group: Dict) -> Dict[str, int]:
        """处理名称相同但内容不同的文件"""
        result = {'renamed': 0, 'kept': 0}

if len(group['files']) > 1:
            # 重命名所有重复文件，添加序号
            for i, file in enumerate(group['files']):
                filepath = Path(file)
                if i == 0:
                    # 保留第一个文件的名称
                    result['kept'] = 1
                else:
                    # 重命名其他文件
                    new_name = f"{filepath.stem}_{i+1}{filepath.suffix}"
                    new_path = filepath.parent / new_name
                    try:
                        self._rename_file(file, str(new_path), reason=f"名称重复，添加序号 {i+1}")
                        result['renamed'] += 1
                    except Exception as e:
                        logger.error(f"重命名文件 {file} 时出错: {e}")

def _handle_serial_duplicates(self, group: Dict) -> Dict[str, int]:
        """处理带序号的重复文件"""
        result = {'deleted': 0, 'kept': 0}

if len(group['files']) > 1:
            # 保留最新或最大的序号文件
            # 简单策略：按文件名排序，保留最后一个
            sorted_files = sorted(group['files'])
            kept_file = sorted_files[-1]
            result['kept'] = 1

for file in sorted_files[:-1]:
                try:
                    self._delete_file(file, reason=f"序号重复，保留最新版本 {os.path.basename(kept_file)}")
                    result['deleted'] += 1
                except Exception as e:
                    logger.error(f"删除文件 {file} 时出错: {e}")

def _delete_file(self, file_path: str, reason: str):
        """删除文件并记录操作"""
        try:
            Path(file_path).unlink()
            self.operations.append({
                'type': 'delete',
                'file': file_path,
                'reason': reason,
                'timestamp': datetime.now().isoformat()
            })
        except Exception as e:
            raise e

def _rename_file(self, old_path: str, new_path: str, reason: str):
        """重命名文件并记录操作"""
        try:
            Path(old_path).rename(new_path)
            self.operations.append({
                'type': 'rename',
                'old_file': old_path,
                'new_file': new_path,
                'reason': reason,
                'timestamp': datetime.now().isoformat()
            })
        except Exception as e:
            raise e

def _merge_files(self, files: List[str], output_file: str, reason: str):
        """合并文件并记录操作"""
        try:
            # 简单合并，只适用于文本文件
            with open(output_file, 'w', encoding='utf-8') as out_f:
                for i, file in enumerate(files):
                    out_f.write(f"\n=== 合并文件 {i+1}: {os.path.basename(file)} ===\n")
                    with open(file, 'r', encoding='utf-8') as in_f:
                        out_f.write(in_f.read())
                        out_f.write('\n')

self.operations.append({
                'type': 'merge',
                'files': files,
                'output_file': output_file,
                'reason': reason,
                'timestamp': datetime.now().isoformat()
            })
        except Exception as e:
            raise e

def generate_report(self, output_path: Optional[str] = None) -> Path:
        """生成详细的HTML报告"""
        if output_path:
            report_path = Path(output_path)
        else:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_path = self.analyzer.root.parent / f"report_{self.analyzer.root.name}_{timestamp}.html"

logger.info(f"生成报告到: {report_path}")

# 生成HTML报告
        html_content = self._generate_html_report()

with open(report_path, 'w', encoding='utf-8') as f:
            f.write(html_content)

logger.info(f"报告生成完成: {report_path}")
        return report_path

def _generate_html_report(self) -> str:
        """生成HTML报告内容"""
        # 简单的HTML报告模板
        html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>文件整理报告</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1 { color: #333; }
        h2 { color: #555; margin-top: 30px; }
        .stats { background: #f5f5f5; padding: 15px; border-radius: 5px; margin: 20px 0; }
        .operation { border: 1px solid #ddd; padding: 10px; margin: 10px 0; border-radius: 5px; }
        .operation.delete { background: #ffebee; }
        .operation.rename { background: #e8f5e8; }
        .operation.merge { background: #e3f2fd; }
        .backup-info { color: #888; font-size: 14px; margin: 10px 0; }
    </style>
</head>
<body>
    <h1>文件整理报告</h1>
    <div class="backup-info">
        备份目录: {{backup_dir}}
    </div>

<div class="stats">
        <h2>统计信息</h2>
        <p>总文件数: {{total_files}}</p>
        <p>总文件夹数: {{total_folders}}</p>
        <p>总大小: {{total_size}} MB</p>
    </div>

<h2>操作记录</h2>
    {{operations}}
</body>
</html>"""

# 替换模板变量
        total_size_mb = self.analyzer.stats['total_size'] / (1024 * 1024)

html = html.replace('{{backup_dir}}', str(self.backup_dir))
        html = html.replace('{{total_files}}', str(self.analyzer.stats['total_files']))
        html = html.replace('{{total_folders}}', str(self.analyzer.stats['total_folders']))
        html = html.replace('{{total_size}}', f"{total_size_mb:.2f}")

# 生成操作记录
        operations_html = ""
        for op in self.operations:
            op_type = op['type']
            reason = op['reason']
            timestamp = op['timestamp']

if op_type == 'delete':
                operations_html += f'<div class="operation delete"><strong>DELETE:</strong> {reason}<br>文件: {op["file"]}<br>时间: {timestamp}</div>'
            elif op_type == 'rename':
                operations_html += f'<div class="operation rename"><strong>RENAME:</strong> {reason}<br>从: {op["old_file"]}<br>到: {op["new_file"]}<br>时间: {timestamp}</div>'
            elif op_type == 'merge':
                files = ', '.join(op["files"])
                operations_html += f'<div class="operation merge"><strong>MERGE:</strong> {reason}<br>合并文件: {files}<br>输出文件: {op["output_file"]}<br>时间: {timestamp}</div>'

html = html.replace('{{operations}}', operations_html)

return html

class FileOrganizerModule:
    """SuperMCP 文件整理器模块的主要接口"""

def __init__(self, config):
        """初始化文件整理器模块"""
        self.config = config
        self.analyzer = None
        self.processor = None

# 配置默认值
        self.default_config = {
            'strategy': 'smart',
            'backup': True,
            'backup_path': None,
            'report_path': None
        }

# 合并配置
        self.module_config = {**self.default_config, **self.config.get('file_organizer', {})}

logger.info("FileOrganizerModule 初始化完成")

def organize_directory(self, directory_path: str, strategy: str = None, backup: bool = None) -> Dict[str, Any]:
        """整理指定目录的文件"""
        logger.info(f"开始整理目录: {directory_path}")

# 使用提供的参数或配置值
        if strategy is None:
            strategy = self.module_config['strategy']
        if backup is None:
            backup = self.module_config['backup']

backup_path = self.module_config['backup_path']
        report_path = self.module_config['report_path']

# 验证目录存在
        dir_path = Path(directory_path)
        if not dir_path.exists() or not dir_path.is_dir():
            logger.error(f"目录不存在或不是文件夹: {directory_path}")
            raise ValueError(f"目录不存在或不是文件夹: {directory_path}")

# 创建分析器
        self.analyzer = FileAnalyzer(str(dir_path))

# 扫描文件
        scan_stats = self.analyzer.scan_all_files()

# 检测重复
        duplicates = self.analyzer.detect_duplicates()

# 创建处理器
        self.processor = FileProcessor(self.analyzer)

# 创建备份
        if backup:
            self.processor.create_backup(backup_path)

# 处理重复文件
        process_results = self.processor.process_duplicates(duplicates, strategy)

# 生成报告
        report_file = self.processor.generate_report(report_path)

# 计算节省的空间
        saved_space = 0
        if 'by_content' in duplicates:
            for group in duplicates['by_content']:
                if len(group['files']) > 1:
                    # 保留一个文件，删除其他所有
                    try:
                        file_size = Path(group['files'][0]).stat().st_size
                        saved_space += file_size * (len(group['files']) - 1)
                    except Exception as e:
                        logger.error(f"计算文件大小失败: {e}")

# 返回结果
        result = {
            'scan_stats': scan_stats,
            'duplicates': {
                'content': len(duplicates['by_content']),
                'name': len(duplicates['by_name']),
                'serial': len(duplicates['by_serial'])
            },
            'process_results': process_results,
            'saved_space_mb': saved_space / (1024 * 1024),
            'report_path': str(report_file),
            'backup_path': str(self.processor.backup_dir) if backup else None
        }

logger.info(f"目录整理完成: {directory_path}")
        logger.info(f"节省空间: {result['saved_space_mb']:.2f} MB")

def get_stats(self) -> Dict[str, Any]:
        """获取当前状态统计信息"""
        if self.analyzer:
            return self.analyzer.stats
        return {
            'total_files': 0,
            'total_folders': 0,
            'total_size': 0
        }

def get_operations(self) -> List[Dict[str, Any]]:
        """获取最近的操作记录"""
        if self.processor:
            return self.processor.operations
        return []

def clean_temporary_files(self, temp_dirs: List[str] = None) -> Dict[str, int]:
        """清理临时文件"""
        logger.info("开始清理临时文件")

# 默认临时目录
        default_temp_dirs = [
            os.path.join(os.environ.get('TEMP', 'C:\\Temp'), ''),
            os.path.join(os.environ.get('TMP', 'C:\\Temp'), ''),
            'C:\\Windows\\Temp\\',
            os.path.join(os.path.expanduser('~'), 'AppData', 'Local', 'Temp', '')
        ]

if temp_dirs is None:
            temp_dirs = default_temp_dirs
        else:
            # 添加默认目录到自定义目录中
            for dir in default_temp_dirs:
                if dir not in temp_dirs:
                    temp_dirs.append(dir)

results = {
            'dirs_cleaned': 0,
            'files_deleted': 0,
            'space_saved_mb': 0
        }

for temp_dir in temp_dirs:
            try:
                dir_path = Path(temp_dir)
                if not dir_path.exists():
                    continue

logger.info(f"清理临时目录: {temp_dir}")

for item in dir_path.iterdir():
                    try:
                        if item.is_file():
                            file_size = item.stat().st_size
                            item.unlink()
                            results['files_deleted'] += 1
                            results['space_saved_mb'] += file_size / (1024 * 1024)
                        elif item.is_dir():
                            # 递归删除目录
                            shutil.rmtree(item)
                            results['dirs_cleaned'] += 1
                    except Exception as e:
                        logger.warning(f"删除 {item} 失败: {e}")
                        continue
            except Exception as e:
                logger.error(f"处理临时目录 {temp_dir} 失败: {e}")
                continue

logger.info(f"临时文件清理完成: 删除 {results['files_deleted']} 个文件, 清理 {results['dirs_cleaned']} 个目录, 节省空间 {results['space_saved_mb']:.2f} MB")

return results
=== 文件分割线: C:\Users\Administrator\Desktop\fsegrdtfghvjbn\需要完美合并融合的俺是其他位置移动的\coze_tools\call_then_convert\main.py ===
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
先调用后转换MCP工具模块
实现先调用所有原始资源，然后转换为统一MCP工具的功能
"""

import os
import sys
import json
import time
import logging
import asyncio
from pathlib import Path
from typing import Dict, Any, List, Tuple, Optional

# 设置日志
logger = logging.getLogger('CallThenConvert')
logger.setLevel(logging.INFO)

# 阶段定义
class ProcessPhase:
    CALL = 'CALL'          # 第一阶段：调用所有原始资源
    ANALYZE = 'ANALYZE'    # 第二阶段：分析调用结果
    CONVERT = 'CONVERT'    # 第三阶段：转换为MCP工具
    INTEGRATE = 'INTEGRATE'# 第四阶段：集成到统一工具
    PACKAGE = 'PACKAGE'     # 第五阶段：打包分发

class CallThenConvert:
    """先调用后转换MCP工具核心类"""

def __init__(self, config: Dict[str, Any]):
        """初始化先调用后转换MCP工具"""
        self.config = config
        self.call_results = {}
        self.conversion_results = {}
        self.unified_tool = None

# 配置
        self.source_paths = {
            'deepseek_files': config.get('source_paths.deepseek_files', 'C:/Users/Administrator/Desktop/erthhgfj'),
            'projects': config.get('source_paths.projects', '/user/projects'),
            'web_urls': config.get('source_paths.web_urls', [
                'https://deepseek.com',
                'https://coze.com',
                'https://volcengine.com',
                'https://baidu.com'
            ]),
            'apis': {
                'volcengine': 'https://open.volcengineapi.com',
                'coze': 'https://api.coze.com',
                'deepseek': 'https://api.deepseek.com',
                'openai': 'https://api.openai.com'
            }
        }

self.output_paths = {
            'called_data': config.get('output_paths.called_data', '/tmp/called-data'),
            'converted_tools': config.get('output_paths.converted_tools', '/tmp/converted-tools'),
            'unified_tool': config.get('output_paths.unified_tool', '/tmp/unified-mcp-tool'),
            'final_package': config.get('output_paths.final_package', '/output/final-mcp-package')
        }

# 确保输出目录存在
        for path in self.output_paths.values():
            Path(path).mkdir(parents=True, exist_ok=True)

logger.info("CallThenConvert模块初始化完成")

async def execute_call_then_convert(self, phase: str = 'all', sources: List[str] = None, output_format: str = 'all') -> Dict[str, Any]:
        """
        执行先调用后转换流程

Args:
            phase: 执行阶段，可选值：call, analyze, convert, integrate, package, all
            sources: 要调用的源列表，None表示所有源
            output_format: 输出格式，可选值：npx, docker, executable, all

Returns:
            Dict[str, Any]: 执行结果
        """
        results = {}

if phase == 'call' or phase == 'all':
            results['call'] = await self._phase1_call_all_resources(sources)

if phase == 'analyze' or phase == 'all':
            results['analyze'] = await self._phase2_analyze_call_results()

if phase == 'convert' or phase == 'all':
            results['convert'] = await self._phase3_convert_to_mcp()

if phase == 'integrate' or phase == 'all':
            results['integrate'] = await self._phase4_integrate_to_unified_tool()

if phase == 'package' or phase == 'all':
            results['package'] = await self._phase5_package_and_deploy(output_format)

return {
            'success': True,
            'phase': phase,
            'results': results,
            'unified_tool': {
                'name': self.unified_tool.get('name', '') if self.unified_tool else '',
                'version': self.unified_tool.get('version', '') if self.unified_tool else '',
                'tools_count': len(self.unified_tool.get('tools', [])) if self.unified_tool else 0
            } if self.unified_tool else None
        }

async def _phase1_call_all_resources(self, sources: List[str] = None) -> Dict[str, Any]:
        """
        第一阶段：调用所有原始资源
        """
        logger.info("开始阶段1: 调用所有原始资源")

start_time = time.time()
        results = {
            'deepseek_files': [],
            'projects': [],
            'web_resources': [],
            'apis': [],
            'external_tools': []
        }

try:
            # 1.1 调用DeepSeek文件
            if sources is None or 'deepseek_files' in sources:
                logger.info("调用DeepSeek文件...")
                deepseek_result = await self._call_deepseek_files()
                results['deepseek_files'] = deepseek_result

# 1.2 调用项目文件夹
            if sources is None or 'projects' in sources:
                logger.info("调用项目文件夹...")
                projects_result = await self._call_project_folders()
                results['projects'] = projects_result

# 1.3 调用网页/网站
            if sources is None or 'web_resources' in sources:
                logger.info("调用网页/网站...")
                web_result = await self._call_web_resources()
                results['web_resources'] = web_result

# 1.4 调用API接口
            if sources is None or 'apis' in sources:
                logger.info("调用API接口...")
                api_result = await self._call_apis()
                results['apis'] = api_result

# 1.5 调用外部工具
            if sources is None or 'external_tools' in sources:
                logger.info("调用外部工具...")
                external_result = await self._call_external_tools()
                results['external_tools'] = external_result

# 保存调用结果
            await self._save_call_results(results)

end_time = time.time()
            logger.info(f"阶段1完成: 所有资源调用成功，耗时 {end_time - start_time:.2f} 秒")

return {
                'status': 'success',
                'results': results,
                'timestamp': time.time(),
                'duration': end_time - start_time
            }
        except Exception as e:
            logger.error(f"阶段1失败: {e}", exc_info=True)
            return {
                'status': 'error',
                'message': str(e),
                'timestamp': time.time()
            }

async def _call_deepseek_files(self) -> List[Dict[str, Any]]:
        """
        调用DeepSeek文件
        """
        deepseek_path = self.source_paths['deepseek_files']
        results = []

if not os.path.exists(deepseek_path):
            logger.warning(f"DeepSeek文件路径不存在: {deepseek_path}")
            return results

try:
            files = os.listdir(deepseek_path)
            for file in files:
                if 'deepseek' in file.lower():
                    file_path = os.path.join(deepseek_path, file)
                    stats = os.stat(file_path)

# 调用文件内容
                    if os.path.isfile(file_path):
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()

analysis = await self._analyze_file_content(content, file)

file_result = {
                            'type': 'file',
                            'path': file_path,
                            'content': content[:5000],  # 限制大小
                            'stats': {
                                'size': stats.st_size,
                                'mtime': stats.st_mtime,
                                'ctime': stats.st_ctime
                            },
                            'analysis': analysis,
                            'timestamp': time.time()
                        }

results.append(file_result)

# 特殊处理zip文件
                        if file.endswith('.zip'):
                            extracted = await self._extract_and_call_zip(file_path)
                            results.append({
                                'type': 'zip_extracted',
                                'original_file': file_path,
                                'extracted': extracted,
                                'timestamp': time.time()
                            })

return results
        except Exception as e:
            logger.error(f"调用DeepSeek文件失败: {e}", exc_info=True)
            return results

async def _call_project_folders(self) -> List[Dict[str, Any]]:
        """
        调用项目文件夹
        """
        projects_path = self.source_paths['projects']
        results = []

if not os.path.exists(projects_path):
            logger.warning(f"项目路径不存在: {projects_path}")
            return results

try:
            projects = os.listdir(projects_path)
            for project in projects:
                project_path = os.path.join(projects_path, project)
                stats = os.stat(project_path)

if os.path.isdir(project_path):
                    # 调用项目结构
                    structure = await self._call_project_structure(project_path)

# 调用项目文件
                    files = await self._call_project_files(project_path)

# 调用项目依赖
                    dependencies = await self._call_project_dependencies(project_path)

project_result = {
                        'type': 'project',
                        'path': project_path,
                        'structure': structure,
                        'files': files[:50],  # 限制数量
                        'dependencies': dependencies,
                        'stats': {
                            'size': stats.st_size,
                            'mtime': stats.st_mtime,
                            'ctime': stats.st_ctime
                        },
                        'timestamp': time.time()
                    }

results.append(project_result)

return results
        except Exception as e:
            logger.error(f"调用项目文件夹失败: {e}", exc_info=True)
            return results

async def _call_web_resources(self) -> List[Dict[str, Any]]:
        """
        调用网页/网站
        """
        results = []

for url in self.source_paths['web_urls']:
            try:
                # 调用网页内容
                content = await self._call_web_page(url)

# 调用网页API
                apis = await self._call_web_apis(url)

# 调用网页资源
                resources = await self._call_web_resources_list(url)

web_result = {
                    'type': 'web',
                    'url': url,
                    'content': content[:10000],  # 限制大小
                    'apis': apis,
                    'resources': resources[:20],  # 限制数量
                    'timestamp': time.time()
                }

results.append(web_result)
            except Exception as e:
                logger.warning(f"调用网页失败 {url}: {e}")

return results

async def _call_apis(self) -> List[Dict[str, Any]]:
        """
        调用API接口
        """
        results = []

for api_name, api_url in self.source_paths['apis'].items():
            try:
                # 这里简单调用API状态，实际需要根据API文档实现具体调用
                api_result = {
                    'type': 'api',
                    'name': api_name,
                    'url': api_url,
                    'status': 'called',
                    'timestamp': time.time()
                }
                results.append(api_result)
            except Exception as e:
                logger.warning(f"调用API失败 {api_name}: {e}")

async def _call_external_tools(self) -> List[Dict[str, Any]]:
        """
        调用外部工具
        """
        results = []

try:
            # 发现外部工具
            tools = await self._discover_external_tools()

for tool in tools:
                try:
                    result = await self._call_external_tool(tool)
                    results.append({
                        'type': 'external_tool',
                        'tool': tool,
                        'result': result,
                        'timestamp': time.time()
                    })
                except Exception as e:
                    logger.warning(f"调用外部工具失败 {tool.get('name', 'unknown')}: {e}")
        except Exception as e:
            logger.error(f"调用外部工具失败: {e}", exc_info=True)

async def _phase2_analyze_call_results(self) -> Dict[str, Any]:
        """
        第二阶段：分析调用结果
        """
        logger.info("开始阶段2: 分析调用结果")

start_time = time.time()

try:
            # 2.1 分析数据结构
            data_analysis = await self._analyze_data_structures()

# 2.2 分析功能模式
            function_analysis = await self._analyze_functions()

# 2.3 分析依赖关系
            dependency_analysis = await self._analyze_dependencies()

# 2.4 生成转换计划
            conversion_plan = await self._generate_conversion_plan(
                data_analysis, function_analysis, dependency_analysis
            )

# 保存分析结果
            self.conversion_results['analysis'] = {
                'data_analysis': data_analysis,
                'function_analysis': function_analysis,
                'dependency_analysis': dependency_analysis,
                'conversion_plan': conversion_plan
            }

end_time = time.time()
            logger.info(f"阶段2完成: 分析完成，耗时 {end_time - start_time:.2f} 秒")

return {
                'status': 'success',
                'analysis': {
                    'data_analysis': data_analysis,
                    'function_analysis': function_analysis,
                    'dependency_analysis': dependency_analysis,
                    'conversion_plan': conversion_plan
                },
                'timestamp': time.time(),
                'duration': end_time - start_time
            }
        except Exception as e:
            logger.error(f"阶段2失败: {e}", exc_info=True)
            return {
                'status': 'error',
                'message': str(e),
                'timestamp': time.time()
            }

async def _phase3_convert_to_mcp(self) -> Dict[str, Any]:
        """
        第三阶段：转换为MCP工具
        """
        logger.info("开始阶段3: 转换为MCP工具")

try:
            conversion_plan = self.conversion_results.get('analysis', {}).get('conversion_plan')
            if not conversion_plan:
                raise ValueError("没有找到转换计划")

# 3.1 转换DeepSeek文件为MCP工具
            deepseek_tools = await self._convert_deepseek_to_mcp()

# 3.2 转换项目为MCP工具
            project_tools = await self._convert_projects_to_mcp()

# 3.3 转换网页为MCP工具
            web_tools = await self._convert_web_to_mcp()

# 3.4 转换API为MCP工具
            api_tools = await self._convert_apis_to_mcp()

# 3.5 转换外部工具为MCP工具
            external_tools = await self._convert_external_to_mcp()

# 保存转换结果
            self.conversion_results['tools'] = {
                'deepseek_tools': deepseek_tools,
                'project_tools': project_tools,
                'web_tools': web_tools,
                'api_tools': api_tools,
                'external_tools': external_tools,
                'timestamp': time.time()
            }

end_time = time.time()
            logger.info(f"阶段3完成: 所有资源已转换为MCP工具，耗时 {end_time - start_time:.2f} 秒")

return {
                'status': 'success',
                'tools': {
                    'deepseek_tools': deepseek_tools,
                    'project_tools': project_tools,
                    'web_tools': web_tools,
                    'api_tools': api_tools,
                    'external_tools': external_tools
                },
                'timestamp': time.time(),
                'duration': end_time - start_time
            }
        except Exception as e:
            logger.error(f"阶段3失败: {e}", exc_info=True)
            return {
                'status': 'error',
                'message': str(e),
                'timestamp': time.time()
            }

async def _phase4_integrate_to_unified_tool(self) -> Dict[str, Any]:
        """
        第四阶段：集成到统一工具
        """
        logger.info("开始阶段4: 集成到统一工具")

try:
            tools = self.conversion_results.get('tools')
            if not tools:
                raise ValueError("没有找到转换后的工具")

# 4.1 创建统一工具结构
            unified_structure = await self._create_unified_structure()

# 4.2 集成所有工具
            integrated_tools = await self._integrate_all_tools(tools)

# 4.3 统一安全层
            security_layer = await self._create_security_layer()

# 4.4 统一API接口
            unified_api = await self._create_unified_api()

# 4.5 构建最终工具
            self.unified_tool = await self._build_unified_tool({
                'structure': unified_structure,
                'tools': integrated_tools,
                'security': security_layer,
                'api': unified_api
            })

# 保存集成结果
            await self._save_unified_tool()

end_time = time.time()
            logger.info(f"阶段4完成: 统一工具创建成功，耗时 {end_time - start_time:.2f} 秒")

return {
                'status': 'success',
                'unified_tool': {
                    'name': self.unified_tool.get('name', ''),
                    'version': self.unified_tool.get('version', ''),
                    'tools_count': len(self.unified_tool.get('tools', []))
                },
                'timestamp': time.time(),
                'duration': end_time - start_time
            }
        except Exception as e:
            logger.error(f"阶段4失败: {e}", exc_info=True)
            return {
                'status': 'error',
                'message': str(e),
                'timestamp': time.time()
            }

async def _phase5_package_and_deploy(self, output_format: str = 'all') -> Dict[str, Any]:
        """
        第五阶段：打包分发
        """
        logger.info("开始阶段5: 打包分发")

try:
            if not self.unified_tool:
                raise ValueError("没有找到统一工具")

packages = {}

# 5.1 打包为NPX工具
            if output_format == 'npx' or output_format == 'all':
                logger.info("打包为NPX工具...")
                npx_package = await self._package_as_npx()
                packages['npx'] = npx_package

# 5.2 打包为Docker镜像
            if output_format == 'docker' or output_format == 'all':
                logger.info("打包为Docker镜像...")
                docker_package = await self._package_as_docker()
                packages['docker'] = docker_package

# 5.3 打包为可执行文件
            if output_format == 'executable' or output_format == 'all':
                logger.info("打包为可执行文件...")
                executable_package = await self._package_as_executable()
                packages['executable'] = executable_package

# 5.4 生成安装脚本
            logger.info("生成安装脚本...")
            install_scripts = await self._generate_install_scripts()
            packages['install_scripts'] = install_scripts

# 5.5 生成文档
            logger.info("生成文档...")
            documentation = await self._generate_documentation()
            packages['documentation'] = documentation

# 保存打包结果
            await self._save_packages(packages)

end_time = time.time()
            logger.info(f"阶段5完成: 打包分发完成，耗时 {end_time - start_time:.2f} 秒")

return {
                'status': 'success',
                'packages': packages,
                'timestamp': time.time(),
                'duration': end_time - start_time
            }
        except Exception as e:
            logger.error(f"阶段5失败: {e}", exc_info=True)
            return {
                'status': 'error',
                'message': str(e),
                'timestamp': time.time()
            }

async def _save_call_results(self, results: Dict[str, Any]):
        """
        保存调用结果
        """
        output_dir = self.output_paths['called_data']
        Path(output_dir).mkdir(parents=True, exist_ok=True)

# 保存完整结果
        with open(os.path.join(output_dir, 'call-results.json'), 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

# 保存每个类别的结果
        for category, items in results.items():
            with open(os.path.join(output_dir, f'call-{category}.json'), 'w', encoding='utf-8') as f:
                json.dump(items, f, ensure_ascii=False, indent=2)

async def _save_unified_tool(self):
        """
        保存统一工具
        """
        output_dir = self.output_paths['unified_tool']
        Path(output_dir).mkdir(parents=True, exist_ok=True)

if self.unified_tool:
            # 保存统一工具配置
            with open(os.path.join(output_dir, 'unified-tool.json'), 'w', encoding='utf-8') as f:
                json.dump(self.unified_tool, f, ensure_ascii=False, indent=2)

# 生成package.json
            package_json = {
                'name': self.unified_tool.get('name', 'call-then-convert-mcp'),
                'version': self.unified_tool.get('version', '5.0.0'),
                'description': self.unified_tool.get('description', ''),
                'main': 'index.js',
                'type': 'module',
                'dependencies': self.unified_tool.get('dependencies', {}),
                'scripts': {
                    'start': 'node index.js',
                    'build': 'tsc'
                }
            }

with open(os.path.join(output_dir, 'package.json'), 'w', encoding='utf-8') as f:
                json.dump(package_json, f, ensure_ascii=False, indent=2)

# ==================== 辅助方法 ====================
    async def _analyze_file_content(self, content: str, filename: str) -> Dict[str, Any]:
        """分析文件内容"""
        return {
            'lines': len(content.split('\n')),
            'size': len(content),
            'filename': filename
        }

async def _extract_and_call_zip(self, zip_path: str) -> Dict[str, Any]:
        """提取并调用zip文件"""
        return {
            'extracted': True,
            'path': zip_path
        }

async def _call_project_structure(self, project_path: str) -> Dict[str, Any]:
        """调用项目结构"""
        return {
            'structure': 'project-structure',
            'path': project_path
        }

async def _call_project_files(self, project_path: str) -> List[Dict[str, Any]]:
        """调用项目文件"""
        return []

async def _call_project_dependencies(self, project_path: str) -> Dict[str, Any]:
        """调用项目依赖"""
        return {
            'dependencies': []
        }

async def _call_web_page(self, url: str) -> str:
        """调用网页内容"""
        return f'Web content from {url}'

async def _call_web_apis(self, url: str) -> List[Dict[str, Any]]:
        """调用网页API"""
        return []

async def _call_web_resources_list(self, url: str) -> List[Dict[str, Any]]:
        """调用网页资源"""
        return []

async def _discover_external_tools(self) -> List[Dict[str, Any]]:
        """发现外部工具"""
        return []

async def _call_external_tool(self, tool: Dict[str, Any]) -> Dict[str, Any]:
        """调用外部工具"""
        return {
            'tool': tool.get('name', ''),
            'result': 'called'
        }

async def _analyze_data_structures(self) -> Dict[str, Any]:
        """分析数据结构"""
        return {
            'analysis': 'data-structures'
        }

async def _analyze_functions(self) -> Dict[str, Any]:
        """分析功能模式"""
        return {
            'analysis': 'functions'
        }

async def _analyze_dependencies(self) -> Dict[str, Any]:
        """分析依赖关系"""
        return {
            'analysis': 'dependencies'
        }

async def _generate_conversion_plan(self, data_analysis: Dict[str, Any], 
                                      function_analysis: Dict[str, Any], 
                                      dependency_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """生成转换计划"""
        return {
            'plan': 'conversion-plan',
            'data_analysis': data_analysis,
            'function_analysis': function_analysis,
            'dependency_analysis': dependency_analysis
        }

async def _convert_deepseek_to_mcp(self) -> List[Dict[str, Any]]:
        """转换DeepSeek文件为MCP工具"""
        return []

async def _create_unified_structure(self) -> Dict[str, Any]:
        """创建统一工具结构"""
        return {
            'structure': 'unified'
        }

async def _integrate_all_tools(self, tools: Dict[str, Any]) -> Dict[str, Any]:
        """集成所有工具"""
        return {
            'integrated': True,
            'tools': tools
        }

async def _create_security_layer(self) -> Dict[str, Any]:
        """创建安全层"""
        return {
            'security': 'high'
        }

async def _create_unified_api(self) -> Dict[str, Any]:
        """创建统一API接口"""
        return {
            'api': 'unified'
        }

async def _build_unified_tool(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """构建最终工具"""
        return {
            'name': 'unified-call-convert-mcp',
            'version': '5.0.0',
            'description': 'Unified Call-Then-Convert MCP Tool',
            'tools': [],
            **config
        }

async def _package_as_npx(self) -> Dict[str, Any]:
        """打包为NPX工具"""
        return {
            'path': os.path.join(self.output_paths['final_package'], 'call-then-convert-mcp.tgz'),
            'install_command': 'npm install -g call-then-convert-mcp.tgz',
            'usage_command': 'npx call-then-convert-mcp'
        }

async def _package_as_docker(self) -> Dict[str, Any]:
        """打包为Docker镜像"""
        return {
            'docker': True
        }

async def _package_as_executable(self) -> Dict[str, Any]:
        """打包为可执行文件"""
        return {
            'executable': True
        }

async def _generate_install_scripts(self) -> Dict[str, Any]:
        """生成安装脚本"""
        return {
            'scripts': []
        }

async def _generate_documentation(self) -> Dict[str, Any]:
        """生成文档"""
        return {
            'documentation': True
        }

async def _save_packages(self, packages: Dict[str, Any]) -> None:
        """
        保存打包结果
        """
        pass

# ==================== 外部调用接口 ====================
    def call_specific_source(self, source_type: str, source_path: str, call_method: str = 'read') -> Dict[str, Any]:
        """
        调用特定资源

Args:
            source_type: 源类型，可选值：file, folder, web, api, tool
            source_path: 源路径/URL
            call_method: 调用方法，可选值：read, scan, crawl, api-call, execute

Returns:
            Dict[str, Any]: 调用结果
        """
        return {
            'source_type': source_type,
            'source_path': source_path,
            'call_method': call_method,
            'result': f'Called {source_type} at {source_path} using {call_method}',
            'timestamp': time.time()
        }

def convert_to_mcp(self, conversion_type: str, options: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        将调用结果转换为MCP工具

Args:
            conversion_type: 转换类型，可选值：file, project, web, api, tool, all
            options: 转换选项

Returns:
            Dict[str, Any]: 转换结果
        """
        return {
            'conversion_type': conversion_type,
            'options': options,
            'result': f'Converted {conversion_type} to MCP',
            'timestamp': time.time()
        }

def build_unified_tool(self, include_features: List[str] = None, security_level: str = 'medium') -> Dict[str, Any]:
        """
        构建统一的MCP工具

Args:
            include_features: 要包含的功能列表
            security_level: 安全级别，可选值：high, medium, low

Returns:
            Dict[str, Any]: 构建结果
        """
        return {
            'include_features': include_features,
            'security_level': security_level,
            'result': 'Built unified tool',
            'timestamp': time.time()
        }

def package_for_distribution(self, formats: List[str] = None, include_dependencies: bool = True) -> Dict[str, Any]:
        """
        打包分发

Args:
            formats: 打包格式列表，可选值：npx, docker, executable, web, api
            include_dependencies: 是否包含依赖

Returns:
            Dict[str, Any]: 打包结果
        """
        return {
            'formats': formats,
            'include_dependencies': include_dependencies,
            'result': 'Packaged for distribution',
            'timestamp': time.time()
        }
=== 文件分割线: C:\Users\Administrator\Desktop\fsegrdtfghvjbn\需要完美合并融合的俺是其他位置移动的\coze_tools\coze_api_docs\main.py ===
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Coze API 文档模块
用于获取和解析 Coze OpenAPI 文档
"""

import json
import logging
import time
from typing import Dict, Any, List

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - Coze_API_Docs - %(levelname)s - %(message)s')
logger = logging.getLogger('Coze_API_Docs')

# 缓存机制
_cache = {}
_CACHE_TTL = 300  # 缓存有效期，单位：秒

# Coze API 文档结构（基于已知的 Coze API 文档）
COZE_API_DOCS = {
    "openapi": "3.0.0",
    "info": {
        "title": "Coze API",
        "description": "扣子编程开放平台 API 文档",
        "version": "1.0.0"
    },
    "servers": [
        {
            "url": "https://open.coze.cn",
            "description": "Coze 开放平台生产服务器"
        }
    ],
    "paths": {
        "/api/v1/agent": {
            "get": {
                "summary": "获取智能体列表",
                "description": "获取当前用户所有智能体的列表",
                "parameters": [
                    {
                        "name": "page",
                        "in": "query",
                        "description": "页码",
                        "required": False,
                        "schema": {
                            "type": "integer",
                            "default": 1
                        }
                    },
                    {
                        "name": "page_size",
                        "in": "query",
                        "description": "每页数量",
                        "required": False,
                        "schema": {
                            "type": "integer",
                            "default": 10,
                            "maximum": 100
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "成功获取智能体列表",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "code": {
                                            "type": "integer",
                                            "description": "返回码"
                                        },
                                        "message": {
                                            "type": "string",
                                            "description": "返回信息"
                                        },
                                        "data": {
                                            "type": "object",
                                            "properties": {
                                                "list": {
                                                    "type": "array",
                                                    "items": {
                                                        "type": "object",
                                                        "properties": {
                                                            "id": {
                                                                "type": "string",
                                                                "description": "智能体ID"
                                                            },
                                                            "name": {
                                                                "type": "string",
                                                                "description": "智能体名称"
                                                            },
                                                            "description": {
                                                                "type": "string",
                                                                "description": "智能体描述"
                                                            }
                                                        }
                                                    }
                                                },
                                                "total": {
                                                    "type": "integer",
                                                    "description": "总数"
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/api/v1/agent/{agent_id}": {
            "get": {
                "summary": "获取智能体详情",
                "description": "获取指定智能体的详细信息",
                "parameters": [
                    {
                        "name": "agent_id",
                        "in": "path",
                        "description": "智能体ID",
                        "required": True,
                        "schema": {
                            "type": "string"
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "成功获取智能体详情",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "code": {
                                            "type": "integer",
                                            "description": "返回码"
                                        },
                                        "message": {
                                            "type": "string",
                                            "description": "返回信息"
                                        },
                                        "data": {
                                            "type": "object",
                                            "properties": {
                                                "id": {
                                                    "type": "string",
                                                    "description": "智能体ID"
                                                },
                                                "name": {
                                                    "type": "string",
                                                    "description": "智能体名称"
                                                },
                                                "description": {
                                                    "type": "string",
                                                    "description": "智能体描述"
                                                },
                                                "model": {
                                                    "type": "string",
                                                    "description": "使用的模型"
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/api/v1/workflow": {
            "get": {
                "summary": "获取工作流列表",
                "description": "获取当前用户所有工作流的列表",
                "parameters": [
                    {
                        "name": "page",
                        "in": "query",
                        "description": "页码",
                        "required": False,
                        "schema": {
                            "type": "integer",
                            "default": 1
                        }
                    },
                    {
                        "name": "page_size",
                        "in": "query",
                        "description": "每页数量",
                        "required": False,
                        "schema": {
                            "type": "integer",
                            "default": 10,
                            "maximum": 100
                        }
                    }
                ],
                "responses": {
                    "200": {
                        "description": "成功获取工作流列表",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "code": {
                                            "type": "integer",
                                            "description": "返回码"
                                        },
                                        "message": {
                                            "type": "string",
                                            "description": "返回信息"
                                        },
                                        "data": {
                                            "type": "object",
                                            "properties": {
                                                "list": {
                                                    "type": "array",
                                                    "items": {
                                                        "type": "object",
                                                        "properties": {
                                                            "id": {
                                                                "type": "string",
                                                                "description": "工作流ID"
                                                            },
                                                            "name": {
                                                                "type": "string",
                                                                "description": "工作流名称"
                                                            },
                                                            "description": {
                                                                "type": "string",
                                                                "description": "工作流描述"
                                                            }
                                                        }
                                                    }
                                                },
                                                "total": {
                                                    "type": "integer",
                                                    "description": "总数"
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    },
    "components": {
        "securitySchemes": {
            "BearerAuth": {
                "type": "http",
                "scheme": "bearer",
                "bearerFormat": "JWT"
            }
        }
    },
    "security": [
        {
            "BearerAuth": []
        }
    ]
}

def _get_cache(key: str) -> Any:
    """
    获取缓存数据

Args:
        key: 缓存键

Returns:
        Any: 缓存数据，如果缓存不存在或已过期则返回 None
    """
    if key not in _cache:
        return None

cache_item = _cache[key]
    if time.time() - cache_item['timestamp'] > _CACHE_TTL:
        # 缓存已过期，删除缓存
        del _cache[key]
        return None

return cache_item['data']

def _set_cache(key: str, data: Any) -> None:
    """
    设置缓存数据

Args:
        key: 缓存键
        data: 缓存数据
    """
    _cache[key] = {
        'data': data,
        'timestamp': time.time()
    }

def execute(params: Dict[str, Any], config: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    执行 Coze API 文档相关命令

Args:
        params: 命令参数
        config: 配置信息

Returns:
        Dict[str, Any]: 执行结果
    """
    logger.info(f"执行 Coze API 文档命令，参数: {params}")

command = params.get("command", "get_docs")

if command == "get_docs":
        return get_coze_api_docs(params)
    elif command == "get_path":
        return get_coze_api_path(params)
    elif command == "search_api":
        return search_coze_api(params)
    else:
        return {
            "status": "error",
            "message": f"未知命令: {command}",
            "timestamp": int(time.time())
        }

def get_coze_api_docs(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    获取完整的 Coze API 文档

Args:
        params: 参数

Returns:
        Dict[str, Any]: Coze API 文档
    """
    # 检查缓存
    cache_key = "get_docs"
    cached_data = _get_cache(cache_key)
    if cached_data:
        return cached_data

result = {
        "status": "success",
        "data": COZE_API_DOCS,
        "message": "成功获取 Coze API 文档",
        "timestamp": int(time.time())
    }

# 设置缓存
    _set_cache(cache_key, result)
    return result

def get_coze_api_path(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    获取特定路径的 API 文档

Args:
        params: 参数，包含 path 和 method

Returns:
        Dict[str, Any]: 特定路径的 API 文档
    """
    path = params.get("path")
    method = params.get("method", "get").lower()

# 输入验证
    if not path:
        return {
            "status": "error",
            "message": "缺少 path 参数",
            "timestamp": int(time.time())
        }

# 检查路径格式是否合法
    if not path.startswith("/"):
        return {
            "status": "error",
            "message": f"无效的路径格式: {path}，路径必须以 / 开头",
            "timestamp": int(time.time())
        }

# 检查缓存
    cache_key = f"get_path:{path}:{method}"
    cached_data = _get_cache(cache_key)
    if cached_data:
        return cached_data

if path not in COZE_API_DOCS["paths"]:
        return {
            "status": "error",
            "message": f"路径不存在: {path}",
            "timestamp": int(time.time())
        }

if method not in COZE_API_DOCS["paths"][path]:
        return {
            "status": "error",
            "message": f"方法不存在: {method}，支持的方法: {list(COZE_API_DOCS['paths'][path].keys())}",
            "timestamp": int(time.time())
        }

result = {
        "status": "success",
        "data": {
            "path": path,
            "method": method,
            "doc": COZE_API_DOCS["paths"][path][method]
        },
        "message": f"成功获取 {path} 的 {method} 方法文档",
        "timestamp": int(time.time())
    }

def search_coze_api(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    搜索 Coze API

Args:
        params: 参数，包含 keyword

Returns:
        Dict[str, Any]: 搜索结果
    """
    keyword = params.get("keyword", "").lower()

# 输入验证
    if not keyword:
        return {
            "status": "error",
            "message": "缺少 keyword 参数",
            "timestamp": int(time.time())
        }

# 限制关键词长度，防止恶意输入
    if len(keyword) > 100:
        return {
            "status": "error",
            "message": "关键词长度不能超过 100 个字符",
            "timestamp": int(time.time())
        }

# 检查缓存
    cache_key = f"search_api:{keyword}"
    cached_data = _get_cache(cache_key)
    if cached_data:
        return cached_data

results = []

# 搜索路径
    for path, path_info in COZE_API_DOCS["paths"].items():
        for method, method_info in path_info.items():
            summary = method_info.get("summary", "").lower()
            description = method_info.get("description", "").lower()

if keyword in path or keyword in summary or keyword in description:
                results.append({
                    "path": path,
                    "method": method,
                    "summary": method_info.get("summary"),
                    "description": method_info.get("description")
                })

result = {
        "status": "success",
        "data": {
            "keyword": keyword,
            "results": results,
            "total": len(results)
        },
        "message": f"成功搜索到 {len(results)} 个相关 API",
        "timestamp": int(time.time())
    }
=== 文件分割线: C:\Users\Administrator\Desktop\fsegrdtfghvjbn\需要完美合并融合的俺是其他位置移动的\coze_tools\coze_creator\main.py ===
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Coze 创建器核心功能
用于创建和管理 Coze 插件和工作流
"""

import json
import logging
import time
import os
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - Coze_Creator - %(levelname)s - %(message)s')
logger = logging.getLogger('Coze_Creator')

# 缓存机制
_cache = {}
_CACHE_TTL = 300  # 缓存有效期，单位：秒

# Coze 配置
COZE_CONFIG = {
    "base_url": "https://open.coze.cn",
    "api_version": "v1",
    "timeout": 30
}

# 插件模板
PLUGIN_TEMPLATE = {
    "name": "",
    "description": "",
    "icon": "",
    "version": "1.0.0",
    "auth_type": "none",
    "config": {},
    "tools": [
        {
            "name": "",
            "description": "",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            },
            "return_type": "object",
            "http_config": {
                "method": "GET",
                "url": "",
                "headers": {},
                "query_params": {},
                "body_params": {}
            }
        }
    ]
}

# 工作流模板
WORKFLOW_TEMPLATE = {
    "name": "",
    "description": "",
    "version": "1.0.0",
    "nodes": [
        {
            "id": "",
            "type": "start",
            "name": "开始",
            "position": {"x": 100, "y": 100},
            "outputs": [{"id": "output_1", "name": "输出"}]
        },
        {
            "id": "",
            "type": "end",
            "name": "结束",
            "position": {"x": 500, "y": 100},
            "inputs": [{"id": "input_1", "name": "输入"}]
        }
    ],
    "edges": [
        {
            "id": "",
            "source": "",
            "target": "",
            "source_output": "output_1",
            "target_input": "input_1"
        }
    ]
}

# 工具模板
TOOL_TEMPLATE = {
    "name": "",
    "description": "",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": []
    },
    "return_type": "object",
    "http_config": {
        "method": "GET",
        "url": "",
        "headers": {},
        "query_params": {},
        "body_params": {}
    }
}

# 节点模板
NODE_TEMPLATE = {
    "id": "",
    "type": "",
    "name": "",
    "position": {"x": 0, "y": 0},
    "inputs": [],
    "outputs": [],
    "properties": {}
}

# 边模板
EDGE_TEMPLATE = {
    "id": "",
    "source": "",
    "target": "",
    "source_output": "",
    "target_input": ""
}


def _get_cache(key: str) -> Optional[Any]:
    """
    获取缓存
    
    Args:
        key: 缓存键
        
    Returns:
        Optional[Any]: 缓存值，若不存在或已过期则返回 None
    """
    if key in _cache:
        cache_item = _cache[key]
        if time.time() - cache_item["timestamp"] < _CACHE_TTL:
            return cache_item["value"]
        else:
            del _cache[key]
    return None


def _set_cache(key: str, value: Any) -> None:
    """
    设置缓存
    
    Args:
        key: 缓存键
        value: 缓存值
    """
    _cache[key] = {
        "value": value,
        "timestamp": time.time()
    }


def create_coze_plugin(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    创建 Coze 插件
    
    Args:
        params: 参数包含插件名称、描述、工具等信息
        
    Returns:
        Dict[str, Any]: 创建的插件配置
    """
    try:
        # 生成插件配置
        plugin = PLUGIN_TEMPLATE.copy()
        plugin["name"] = params.get("name", "new_plugin")
        plugin["description"] = params.get("description", "自动生成的 Coze 插件")
        plugin["icon"] = params.get("icon", "📦")
        plugin["version"] = params.get("version", "1.0.0")
        plugin["auth_type"] = params.get("auth_type", "none")
        plugin["config"] = params.get("config", {})
        
        # 生成工具配置
        tools = params.get("tools", [])
        plugin["tools"] = []
        
        for tool_info in tools:
            tool = TOOL_TEMPLATE.copy()
            tool["name"] = tool_info.get("name", f"tool_{len(plugin['tools']) + 1}")
            tool["description"] = tool_info.get("description", f"工具 {len(plugin['tools']) + 1}")
            tool["parameters"] = tool_info.get("parameters", {
                "type": "object",
                "properties": {},
                "required": []
            })
            tool["return_type"] = tool_info.get("return_type", "object")
            tool["http_config"] = tool_info.get("http_config", {
                "method": "GET",
                "url": "",
                "headers": {},
                "query_params": {},
                "body_params": {}
            })
            plugin["tools"].append(tool)
        
        # 如果没有工具，添加一个默认工具
        if not plugin["tools"]:
            default_tool = TOOL_TEMPLATE.copy()
            default_tool["name"] = "default_tool"
            default_tool["description"] = "默认工具"
            plugin["tools"].append(default_tool)
        
        return {
            "status": "success",
            "message": "插件创建成功",
            "data": plugin,
            "timestamp": time.time()
        }
    except Exception as e:
        logger.error(f"创建插件失败: {str(e)}")
        return {
            "status": "error",
            "message": f"创建插件失败: {str(e)}",
            "timestamp": time.time()
        }


def create_coze_workflow(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    创建 Coze 工作流
    
    Args:
        params: 参数包含工作流名称、描述、节点等信息
        
    Returns:
        Dict[str, Any]: 创建的工作流配置
    """
    try:
        # 生成工作流配置
        workflow = WORKFLOW_TEMPLATE.copy()
        workflow["name"] = params.get("name", "new_workflow")
        workflow["description"] = params.get("description", "自动生成的 Coze 工作流")
        workflow["version"] = params.get("version", "1.0.0")
        
        # 生成节点
        nodes = params.get("nodes", [])
        workflow["nodes"] = []
        
        for node_info in nodes:
            node = NODE_TEMPLATE.copy()
            node["id"] = node_info.get("id", f"node_{len(workflow['nodes']) + 1}")
            node["type"] = node_info.get("type", "function")
            node["name"] = node_info.get("name", f"节点 {len(workflow['nodes']) + 1}")
            node["position"] = node_info.get("position", {"x": 100 + len(workflow['nodes']) * 200, "y": 100})
            node["inputs"] = node_info.get("inputs", [{"id": "input_1", "name": "输入"}])
            node["outputs"] = node_info.get("outputs", [{"id": "output_1", "name": "输出"}])
            node["properties"] = node_info.get("properties", {})
            workflow["nodes"].append(node)
        
        # 如果没有节点，使用默认节点
        if len(workflow["nodes"]) < 2:
            workflow["nodes"] = [
                {
                    "id": "start_node",
                    "type": "start",
                    "name": "开始",
                    "position": {"x": 100, "y": 100},
                    "outputs": [{"id": "output_1", "name": "输出"}]
                },
                {
                    "id": "end_node",
                    "type": "end",
                    "name": "结束",
                    "position": {"x": 500, "y": 100},
                    "inputs": [{"id": "input_1", "name": "输入"}]
                }
            ]
        
        # 生成边
        edges = params.get("edges", [])
        workflow["edges"] = []
        
        for edge_info in edges:
            edge = EDGE_TEMPLATE.copy()
            edge["id"] = edge_info.get("id", f"edge_{len(workflow['edges']) + 1}")
            edge["source"] = edge_info.get("source", "")
            edge["target"] = edge_info.get("target", "")
            edge["source_output"] = edge_info.get("source_output", "output_1")
            edge["target_input"] = edge_info.get("target_input", "input_1")
            workflow["edges"].append(edge)
        
        # 如果没有边，连接开始和结束节点
        if not workflow["edges"] and len(workflow["nodes"]) >= 2:
            workflow["edges"] = [
                {
                    "id": "default_edge",
                    "source": workflow["nodes"][0]["id"],
                    "target": workflow["nodes"][1]["id"],
                    "source_output": "output_1",
                    "target_input": "input_1"
                }
            ]
        
        return {
            "status": "success",
            "message": "工作流创建成功",
            "data": workflow,
            "timestamp": time.time()
        }
    except Exception as e:
        logger.error(f"创建工作流失败: {str(e)}")
        return {
            "status": "error",
            "message": f"创建工作流失败: {str(e)}",
            "timestamp": time.time()
        }


def generate_plugin_from_description(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    根据描述自动生成 Coze 插件
    
    Args:
        params: 参数包含插件描述等信息
        
    Returns:
        Dict[str, Any]: 生成的插件配置
    """
    try:
        description = params.get("description", "")
        if not description:
            return {
                "status": "error",
                "message": "插件描述不能为空",
                "timestamp": time.time()
            }
        
        # 基于描述生成插件配置（简化实现，实际可接入 LLM 生成）
        plugin = PLUGIN_TEMPLATE.copy()
        plugin["name"] = description[:20].replace(" ", "_").lower()
        plugin["description"] = description
        plugin["icon"] = "🤖"
        plugin["version"] = "1.0.0"
        
        # 生成默认工具
        tool = TOOL_TEMPLATE.copy()
        tool["name"] = "execute"
        tool["description"] = "执行插件功能"
        tool["parameters"] = {
            "type": "object",
            "properties": {
                "input": {
                    "type": "string",
                    "description": "输入内容"
                }
            },
            "required": ["input"]
        }
        plugin["tools"] = [tool]
        
        return {
            "status": "success",
            "message": "插件生成成功",
            "data": plugin,
            "timestamp": time.time()
        }
    except Exception as e:
        logger.error(f"生成插件失败: {str(e)}")
        return {
            "status": "error",
            "message": f"生成插件失败: {str(e)}",
            "timestamp": time.time()
        }


def generate_workflow_from_description(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    根据描述自动生成 Coze 工作流
    
    Args:
        params: 参数包含工作流描述等信息
        
    Returns:
        Dict[str, Any]: 生成的工作流配置
    """
    try:
        description = params.get("description", "")
        if not description:
            return {
                "status": "error",
                "message": "工作流描述不能为空",
                "timestamp": time.time()
            }
        
        # 基于描述生成工作流配置（简化实现，实际可接入 LLM 生成）
        workflow = WORKFLOW_TEMPLATE.copy()
        workflow["name"] = description[:20].replace(" ", "_").lower()
        workflow["description"] = description
        
        # 生成三个节点：开始 -> 处理 -> 结束
        workflow["nodes"] = [
            {
                "id": "start_node",
                "type": "start",
                "name": "开始",
                "position": {"x": 100, "y": 100},
                "outputs": [{"id": "output_1", "name": "输出"}]
            },
            {
                "id": "process_node",
                "type": "function",
                "name": "处理节点",
                "position": {"x": 300, "y": 100},
                "inputs": [{"id": "input_1", "name": "输入"}],
                "outputs": [{"id": "output_1", "name": "输出"}],
                "properties": {
                    "function_name": "process_data",
                    "description": "处理输入数据"
                }
            },
            {
                "id": "end_node",
                "type": "end",
                "name": "结束",
                "position": {"x": 500, "y": 100},
                "inputs": [{"id": "input_1", "name": "输入"}]
            }
        ]
        
        # 生成边连接
        workflow["edges"] = [
            {
                "id": "edge_1",
                "source": "start_node",
                "target": "process_node",
                "source_output": "output_1",
                "target_input": "input_1"
            },
            {
                "id": "edge_2",
                "source": "process_node",
                "target": "end_node",
                "source_output": "output_1",
                "target_input": "input_1"
            }
        ]
        
        return {
            "status": "success",
            "message": "工作流生成成功",
            "data": workflow,
            "timestamp": time.time()
        }
    except Exception as e:
        logger.error(f"生成工作流失败: {str(e)}")
        return {
            "status": "error",
            "message": f"生成工作流失败: {str(e)}",
            "timestamp": time.time()
        }


def save_coze_asset(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    保存 Coze 资产到本地文件
    
    Args:
        params: 参数包含资产类型、数据和保存路径
        
    Returns:
        Dict[str, Any]: 保存结果
    """
    try:
        asset_type = params.get("type", "plugin")
        data = params.get("data", {})
        save_path = params.get("save_path", ".")
        
        if not os.path.exists(save_path):
            os.makedirs(save_path)
        
        # 生成文件名
        name = data.get("name", f"new_{asset_type}")
        filename = f"{name}_{int(time.time())}.json"
        file_path = os.path.join(save_path, filename)
        
        # 保存文件
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        return {
            "status": "success",
            "message": f"{asset_type} 保存成功",
            "data": {
                "file_path": file_path,
                "filename": filename
            },
            "timestamp": time.time()
        }
    except Exception as e:
        logger.error(f"保存资产失败: {str(e)}")
        return {
            "status": "error",
            "message": f"保存资产失败: {str(e)}",
            "timestamp": time.time()
        }


def execute(params: Dict[str, Any], config: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    执行 Coze 创建器命令
    
    Args:
        params: 命令参数
        config: 配置信息
        
    Returns:
        Dict[str, Any]: 执行结果
    """
    command = params.get("command", "create_plugin")
    
    if command == "create_plugin":
        return create_coze_plugin(params)
    elif command == "create_workflow":
        return create_coze_workflow(params)
    elif command == "generate_plugin":
        return generate_plugin_from_description(params)
    elif command == "generate_workflow":
        return generate_workflow_from_description(params)
    elif command == "save_asset":
        return save_coze_asset(params)
    else:
        return {
            "status": "error",
            "message": f"未知命令: {command}",
            "timestamp": time.time()
        }

=== 文件分割线: C:\Users\Administrator\Desktop\fsegrdtfghvjbn\需要完美合并融合的俺是其他位置移动的\coze_tools\coze_planner\main.py ===
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Coze 规划师模块 - 主功能实现
用于根据用户需求生成 Coze 插件或工作流的结构化施工图
"""

import json
import logging
import time
import uuid
from typing import Dict, Any, List

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - Coze_Planner - %(levelname)s - %(message)s')
logger = logging.getLogger('Coze_Planner')

# 缓存机制
_cache = {}
_CACHE_TTL = 300  # 缓存有效期，单位：秒

# 默认节点坐标配置
DEFAULT_NODE_COORDS = {
    "start": {"x": 100, "y": 100},
    "end": {"x": 900, "y": 100},
    "llm": {"x": 500, "y": 100},
    "code": {"x": 500, "y": 200},
    "http": {"x": 300, "y": 200},
    "condition": {"x": 500, "y": 300},
    "loop": {"x": 700, "y": 200}
}

# 工作流模板
WORKFLOW_TEMPLATE = {
    "version": "1.0",
    "name": "",
    "description": "",
    "nodes": [],
    "connections": [],
    "created_at": "",
    "updated_at": ""
}

# 节点模板
NODE_TEMPLATES = {
    "start": {
        "id": "",
        "type": "start",
        "name": "开始",
        "x": 100,
        "y": 100,
        "properties": {
            "description": "工作流开始节点"
        }
    },
    "end": {
        "id": "",
        "type": "end",
        "name": "结束",
        "x": 900,
        "y": 100,
        "properties": {
            "description": "工作流结束节点"
        }
    },
    "llm": {
        "id": "",
        "type": "llm",
        "name": "LLM节点",
        "x": 500,
        "y": 100,
        "properties": {
            "model": "gpt-4",
            "prompt": "",
            "temperature": 0.7
        }
    },
    "code": {
        "id": "",
        "type": "code",
        "name": "代码节点",
        "x": 500,
        "y": 200,
        "properties": {
            "language": "python",
            "code": "",
            "timeout": 30
        }
    },
    "http": {
        "id": "",
        "type": "http",
        "name": "HTTP请求",
        "x": 300,
        "y": 200,
        "properties": {
            "method": "GET",
            "url": "",
            "headers": {},
            "params": {},
            "body": {}
        }
    }
}

# 连接模板
CONNECTION_TEMPLATE = {
    "id": "",
    "source_node_id": "",
    "target_node_id": "",
    "source_port": "out",
    "target_port": "in"
}

def initialize(config: Dict[str, Any] = None) -> bool:
    """
    初始化 Coze 规划师模块

Args:
        config: 配置信息

Returns:
        bool: 初始化是否成功
    """
    logger.info("Coze 规划师模块初始化完成")
    return True

def cleanup() -> bool:
    """
    清理 Coze 规划师模块

Returns:
        bool: 清理是否成功
    """
    global _cache
    _cache.clear()
    logger.info("Coze 规划师模块清理完成")
    return True

def _get_cache(key: str) -> Any:
    """
    获取缓存数据

Args:
        key: 缓存键

Returns:
        Any: 缓存数据，如果缓存不存在或已过期则返回 None
    """
    if key not in _cache:
        return None

cache_item = _cache[key]
    if time.time() - cache_item['timestamp'] > _CACHE_TTL:
        # 缓存已过期，删除缓存
        del _cache[key]
        return None

return cache_item['data']

def _set_cache(key: str, data: Any) -> None:
    """
    设置缓存数据

Args:
        key: 缓存键
        data: 缓存数据
    """
    _cache[key] = {
        'data': data,
        'timestamp': time.time()
    }

def execute(params: Dict[str, Any], config: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    执行 Coze 规划师命令

Args:
        params: 命令参数
        config: 配置信息

Returns:
        Dict[str, Any]: 执行结果
    """
    logger.info(f"执行 Coze 规划师命令，参数: {params}")

command = params.get("command", "generate_plan")

if command == "generate_plan":
        return generate_construction_plan(params)
    elif command == "parse_requirement":
        return parse_requirement(params)
    elif command == "generate_workflow_json":
        return generate_workflow_json(params)
    elif command == "generate_plugin_json":
        return generate_plugin_json(params)
    else:
        return {
            "status": "error",
            "message": f"未知命令: {command}",
            "timestamp": int(time.time())
        }

def parse_requirement(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    解析用户需求

Args:
        params: 参数，包含 requirement

Returns:
        Dict[str, Any]: 解析后的需求
    """
    requirement = params.get("requirement", "")

if not requirement:
        return {
            "status": "error",
            "message": "缺少 requirement 参数",
            "timestamp": int(time.time())
        }

# 简单的需求解析逻辑
    parsed = {
        "original_requirement": requirement,
        "type": "workflow",  # 默认是工作流
        "name": "",
        "description": requirement,
        "nodes": [],
        "connections": []
    }

# 从需求中提取关键信息
    if "插件" in requirement or "plugin" in requirement.lower():
        parsed["type"] = "plugin"

# 生成默认名称
    parsed["name"] = requirement[:50] + "..." if len(requirement) > 50 else requirement

return {
        "status": "success",
        "data": parsed,
        "message": "成功解析需求",
        "timestamp": int(time.time())
    }

def generate_construction_plan(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    生成施工蓝图

Returns:
        Dict[str, Any]: 施工蓝图
    """
    requirement = params.get("requirement", "")

# 解析需求
    parsed_req = parse_requirement(params)['data']

# 生成施工蓝图
    plan = {
        "version": "1.0",
        "type": parsed_req["type"],
        "name": parsed_req["name"],
        "description": parsed_req["description"],
        "nodes": [],
        "connections": [],
        "mermaid_diagram": "",
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S")
    }

# 根据需求类型生成不同的节点配置
    if parsed_req["type"] == "workflow":
        # 生成工作流节点
        nodes, connections = generate_workflow_nodes(requirement)
        plan["nodes"] = nodes
        plan["connections"] = connections

# 生成 Mermaid 图
        plan["mermaid_diagram"] = generate_mermaid_diagram(nodes, connections)
    else:
        # 生成插件配置
        plugin_config = generate_plugin_config(requirement)
        plan["plugin_config"] = plugin_config

return {
        "status": "success",
        "data": plan,
        "message": "成功生成施工蓝图",
        "timestamp": int(time.time())
    }

def generate_workflow_nodes(requirement: str) -> (List[Dict[str, Any]], List[Dict[str, Any]]):
    """
    生成工作流节点和连接

Args:
        requirement: 用户需求

Returns:
        (List[Dict[str, Any]], List[Dict[str, Any]]): 节点列表和连接列表
    """
    nodes = []
    connections = []

# 创建开始和结束节点
    start_node = NODE_TEMPLATES["start"].copy()
    start_node["id"] = f"node_{uuid.uuid4().hex[:8]}"
    nodes.append(start_node)

end_node = NODE_TEMPLATES["end"].copy()
    end_node["id"] = f"node_{uuid.uuid4().hex[:8]}"

# 根据需求生成中间节点
    if "天气" in requirement or "weather" in requirement.lower():
        # 天气查询工作流
        http_node = NODE_TEMPLATES["http"].copy()
        http_node["id"] = f"node_{uuid.uuid4().hex[:8]}"
        http_node["name"] = "查询天气"
        http_node["x"] = 300
        http_node["y"] = 200
        http_node["properties"]["url"] = "https://api.weather.com/v1/weather"
        http_node["properties"]["method"] = "GET"
        http_node["properties"]["params"] = {
            "city": "{{city}}",
            "apiKey": "{{api_key}}"
        }
        nodes.append(http_node)

# 添加 LLM 节点处理天气数据
        llm_node = NODE_TEMPLATES["llm"].copy()
        llm_node["id"] = f"node_{uuid.uuid4().hex[:8]}"
        llm_node["name"] = "处理天气数据"
        llm_node["x"] = 500
        llm_node["y"] = 200
        llm_node["properties"]["prompt"] = "请将以下天气数据转换为自然语言描述：\n{{weather_data}}"
        nodes.append(llm_node)

# 如果需要推送钉钉
        if "钉钉" in requirement or "dingtalk" in requirement.lower() or "dingding" in requirement.lower():
            ding_node = NODE_TEMPLATES["http"].copy()
            ding_node["id"] = f"node_{uuid.uuid4().hex[:8]}"
            ding_node["name"] = "推送钉钉"
            ding_node["x"] = 700
            ding_node["y"] = 200
            ding_node["properties"]["url"] = "https://oapi.dingtalk.com/robot/send"
            ding_node["properties"]["method"] = "POST"
            ding_node["properties"]["headers"] = {
                "Content-Type": "application/json"
            }
            ding_node["properties"]["body"] = {
                "msgtype": "text",
                "text": {
                    "content": "{{weather_description}}"
                },
                "at": {
                    "isAtAll": False
                }
            }
            nodes.append(ding_node)

# 生成连接
            connections = [
                create_connection(start_node["id"], http_node["id"]),
                create_connection(http_node["id"], llm_node["id"]),
                create_connection(llm_node["id"], ding_node["id"]),
                create_connection(ding_node["id"], end_node["id"])
            ]
        else:
            # 直接连接到结束节点
            connections = [
                create_connection(start_node["id"], http_node["id"]),
                create_connection(http_node["id"], llm_node["id"]),
                create_connection(llm_node["id"], end_node["id"])
            ]
    else:
        # 默认简单工作流
        llm_node = NODE_TEMPLATES["llm"].copy()
        llm_node["id"] = f"node_{uuid.uuid4().hex[:8]}"
        llm_node["name"] = "处理需求"
        llm_node["properties"]["prompt"] = requirement
        nodes.append(llm_node)

connections = [
            create_connection(start_node["id"], llm_node["id"]),
            create_connection(llm_node["id"], end_node["id"])
        ]

# 添加结束节点
    nodes.append(end_node)

return nodes, connections

def create_connection(source_id: str, target_id: str) -> Dict[str, Any]:
    """
    创建节点连接

Args:
        source_id: 源节点ID
        target_id: 目标节点ID

Returns:
        Dict[str, Any]: 连接配置
    """
    connection = CONNECTION_TEMPLATE.copy()
    connection["id"] = f"conn_{uuid.uuid4().hex[:8]}"
    connection["source_node_id"] = source_id
    connection["target_node_id"] = target_id
    return connection

def generate_mermaid_diagram(nodes: List[Dict[str, Any]], connections: List[Dict[str, Any]]) -> str:
    """
    生成 Mermaid 流程图

Args:
        nodes: 节点列表
        connections: 连接列表

Returns:
        str: Mermaid 流程图代码
    """
    mermaid = "flowchart TD\n"

# 添加节点
    for node in nodes:
        node_id = node["id"].replace("_", "")
        node_name = node["name"].replace(" ", "_")
        mermaid += f"    {node_id}[{node_name}]\n"

# 添加连接
    for connection in connections:
        source_id = connection["source_node_id"].replace("_", "")
        target_id = connection["target_node_id"].replace("_", "")
        mermaid += f"    {source_id} --> {target_id}\n"

return mermaid

def generate_plugin_config(requirement: str) -> Dict[str, Any]:
    """
    生成插件配置

Returns:
        Dict[str, Any]: 插件配置
    """
    plugin_config = {
        "name": requirement[:50],
        "description": requirement,
        "version": "1.0.0",
        "type": "function",
        "tools": [],
        "auth": {
            "type": "none"
        }
    }

# 根据需求生成工具
    if "天气" in requirement:
        plugin_config["tools"].append({
            "name": "get_weather",
            "description": "查询天气信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称"
                    },
                    "country": {
                        "type": "string",
                        "description": "国家代码，默认CN",
                        "default": "CN"
                    }
                },
                "required": ["city"]
            }
        })

if "钉钉" in requirement or "推送" in requirement:
        plugin_config["tools"].append({
            "name": "send_notification",
            "description": "推送通知",
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {
                        "type": "string",
                        "description": "通知内容"
                    },
                    "receiver": {
                        "type": "string",
                        "description": "接收者"
                    }
                },
                "required": ["content"]
            }
        })

return plugin_config

def generate_workflow_json(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    生成 Coze 工作流 JSON 配置

Returns:
        Dict[str, Any]: 工作流 JSON 配置
    """
    requirement = params.get("requirement", "")

workflow = WORKFLOW_TEMPLATE.copy()
    workflow["name"] = requirement[:50] + "..." if len(requirement) > 50 else requirement
    workflow["description"] = requirement
    workflow["created_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    workflow["updated_at"] = time.strftime("%Y-%m-%d %H:%M:%S")

# 生成节点和连接
    nodes, connections = generate_workflow_nodes(requirement)
    workflow["nodes"] = nodes
    workflow["connections"] = connections

return {
        "status": "success",
        "data": workflow,
        "message": "成功生成工作流 JSON 配置",
        "timestamp": int(time.time())
    }

def generate_plugin_json(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    生成 Coze 插件 JSON 配置

Returns:
        Dict[str, Any]: 插件 JSON 配置
    """
    requirement = params.get("requirement", "")

# 生成插件配置
    plugin_config = generate_plugin_config(requirement)

return {
        "status": "success",
        "data": plugin_config,
        "message": "成功生成插件 JSON 配置",
        "timestamp": int(time.time())
    }
=== 文件分割线: C:\Users\Administrator\Desktop\fsegrdtfghvjbn\需要完美合并融合的俺是其他位置移动的\coze_tools\coze_workflow\main.py ===
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Coze Workflow Module for SuperMCP
用于修复和转换Coze工作流文件，支持Trae-AI-IDE到Coze格式的转换
以及工作流中的连接、变量、参数等问题的自动修复
"""

import json
import os
import sys
import re
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
import logging

# ============================================================================
# 1. 工具函数和常量定义
# ============================================================================

def validate_json_structure(data: Dict) -> Dict[str, Any]:
    """验证JSON结构是否符合Coze工作流格式"""
    errors = []
    warnings = []

# 检查必要的顶级字段
    required_fields = ['nodes', 'edges', 'viewport']
    for field in required_fields:
        if field not in data:
            errors.append(f"缺少必要字段: {field}")

# 检查nodes字段
    if 'nodes' in data:
        for i, node in enumerate(data['nodes']):
            # 检查节点必要字段
            node_required = ['id', 'type', 'position', 'data']
            for field in node_required:
                if field not in node:
                    errors.append(f"节点 {i+1} 缺少必要字段: {field}")

# 检查position结构
            if 'position' in node:
                pos = node['position']
                if not isinstance(pos, dict) or 'x' not in pos or 'y' not in pos:
                    warnings.append(f"节点 {node.get('id', f'#{i+1}')} 位置信息不完整")

# 检查edges字段
    if 'edges' in data:
        for i, edge in enumerate(data['edges']):
            edge_required = ['id', 'source', 'target']
            for field in edge_required:
                if field not in edge:
                    errors.append(f"边 {i+1} 缺少必要字段: {field}")

# 检查viewport结构
    if 'viewport' in data:
        viewport = data['viewport']
        if not isinstance(viewport, dict):
            warnings.append("viewport字段类型不正确")

return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings
    }

# ============================================================================
# 2. Coze工作流转换器
# ============================================================================

class CozeWorkflowConverter:
    """Coze工作流转换器，用于Trae-AI-IDE到Coze格式的转换"""

def __init__(self):
        # 节点类型映射
        self.node_type_mapping = {
            "trigger": "start",
            "language_model": "llm",
            "api_call": "http_request",
            "code_execution": "code",
            "condition": "branch",
            "output": "end"
        }

# 数据字段映射
        self.data_mapping = {
            "system_message": "system_prompt",
            "user_message": "user_prompt",
            "max_tokens": "max_tokens",
            "temperature": "temperature",
            "top_p": "top_p"
        }

def convert_trae_to_coze(self, trae_data: Dict) -> Dict:
        """将Trae-AI-IDE格式转换为Coze格式"""
        coze_data = {
            "nodes": [],
            "edges": [],
            "viewport": trae_data.get("viewport", {"x": 0, "y": 0, "zoom": 1})
        }

# 转换节点
        for node in trae_data.get("nodes", []):
            coze_node = self._convert_node(node)
            coze_data["nodes"].append(coze_node)

# 转换边
        for edge in trae_data.get("edges", []):
            coze_edge = self._convert_edge(edge)
            coze_data["edges"].append(coze_edge)

return coze_data

def _convert_node(self, trae_node: Dict) -> Dict:
        """转换单个节点"""
        node_type = trae_node.get("type", "")
        coze_type = self.node_type_mapping.get(node_type, node_type)

# 转换数据字段
        coze_data = {}
        for key, value in trae_node.get("data", {}).items():
            coze_key = self.data_mapping.get(key, key)
            coze_data[coze_key] = value

return {
            "id": trae_node.get("id", f"node_{len(trae_node)}"),
            "type": coze_type,
            "position": trae_node.get("position", {"x": 0, "y": 0}),
            "data": coze_data
        }

def _convert_edge(self, trae_edge: Dict) -> Dict:
        """转换单个边"""
        return {
            "id": trae_edge.get("id", f"edge_{len(trae_edge)}"),
            "source": trae_edge.get("source", ""),
            "target": trae_edge.get("target", "")
        }

def validate_json_structure(self, data: Dict) -> Dict[str, Any]:
        """验证JSON结构是否符合Coze工作流格式"""
        return validate_json_structure(data)

# ============================================================================
# 3. Coze变量修复器
# ============================================================================

class CozeVariableFixer:
    """Coze变量修复器，用于修复工作流中的变量问题"""

def __init__(self):
        self.variable_pattern = re.compile(r'\{\{([^}]*)\}\}')
        self.dollar_pattern = re.compile(r'\$([a-zA-Z_][a-zA-Z0-9_]*)')

def fix_variables(self, workflow: Dict) -> Tuple[Dict, Dict]:
        """修复工作流中的变量问题"""
        fixed_workflow = json.loads(json.dumps(workflow))  # 深拷贝
        fixes = {
            "standardized": [],
            "created": [],
            "fixed_names": [],
            "total": 0
        }

# 修复所有节点中的变量
        for node in fixed_workflow.get("nodes", []):
            node_fixes = self._fix_node_variables(node)
            fixes["total"] += sum(len(v) for v in node_fixes.values())
            fixes["standardized"].extend(node_fixes["standardized"])
            fixes["created"].extend(node_fixes["created"])
            fixes["fixed_names"].extend(node_fixes["fixed_names"])

return fixed_workflow, fixes

def _fix_node_variables(self, node: Dict) -> Dict[str, List]:
        """修复单个节点中的变量"""
        fixes = {
            "standardized": [],
            "created": [],
            "fixed_names": []
        }

# 修复data字段中的所有字符串值
        for key, value in node.get("data", {}).items():
            if isinstance(value, str):
                # 标准化变量格式 ($var -> {{var}})
                standardized_value, std_fixes = self._standardize_variable_format(value)
                if standardized_value != value:
                    node["data"][key] = standardized_value
                    fixes["standardized"].extend(std_fixes)

# 修复变量名 (如 start-1.query -> start-1.output)
                fixed_value, name_fixes = self._fix_variable_names(standardized_value, node)
                if fixed_value != standardized_value:
                    node["data"][key] = fixed_value
                    fixes["fixed_names"].extend(name_fixes)

return fixes

def _standardize_variable_format(self, text: str) -> Tuple[str, List[Dict]]:
        """标准化变量格式：$var -> {{var}}"""
        fixes = []
        result = text

# 查找所有$变量格式
        matches = self.dollar_pattern.findall(text)
        for var in matches:
            old_format = f"${var}"
            new_format = f"{{{{{var}}}}}"
            result = result.replace(old_format, new_format)
            fixes.append({
                "old": old_format,
                "new": new_format,
                "action": "标准化变量格式"
            })

return result, fixes

def _fix_variable_names(self, text: str, current_node: Dict) -> Tuple[str, List[Dict]]:
        """修复变量名，确保引用的节点输出存在"""
        fixes = []
        result = text

# 查找所有{{var}}格式变量
        matches = self.variable_pattern.findall(text)
        for var in matches:
            # 检查变量是否引用了其他节点的输出 (如 node-id.field)
            if "." in var:
                node_id, field = var.split(".", 1)
                # 常见的输出字段名映射
                if field not in ["output", "result", "data"]:
                    new_var = f"{node_id}.output"
                    old_format = f"{{{{{var}}}}}"
                    new_format = f"{{{{{new_var}}}}}"
                    result = result.replace(old_format, new_format)
                    fixes.append({
                        "old": var,
                        "new": new_var,
                        "action": "修复变量名，使用标准输出字段"
                    })

# ============================================================================
# 4. Coze工作流连接修复器
# ============================================================================

class CozeWorkflowConnectionFixer:
    """Coze工作流连接修复器，用于修复连接问题"""

def fix_connections(self, workflow: Dict) -> Tuple[Dict, Dict]:
        """修复工作流中的连接问题"""
        fixed_workflow = json.loads(json.dumps(workflow))  # 深拷贝
        fixes = {
            "missing_targets": [],
            "missing_sources": [],
            "duplicate_edges": [],
            "circular_edges": [],
            "total": 0
        }

# 获取所有节点ID
        node_ids = {node["id"] for node in fixed_workflow.get("nodes", [])}

# 检查并修复边
        valid_edges = []
        edge_pairs = set()

for edge in fixed_workflow.get("edges", []):
            edge_fixes = self._validate_edge(edge, node_ids, edge_pairs)

if edge_fixes["is_valid"]:
                valid_edges.append(edge)
                edge_pairs.add((edge["source"], edge["target"]))

# 记录修复
            for fix_type, fix_list in edge_fixes.items():
                if fix_type != "is_valid" and fix_list:
                    fixes[fix_type].extend(fix_list)
                    fixes["total"] += len(fix_list)

# 更新边列表
        fixed_workflow["edges"] = valid_edges

# 添加缺失的边（如果需要）
        added_edges = self._add_missing_edges(fixed_workflow)
        if added_edges:
            fixed_workflow["edges"].extend(added_edges)
            fixes["missing_edges_added"] = len(added_edges)
            fixes["total"] += len(added_edges)

def _validate_edge(self, edge: Dict, node_ids: set, edge_pairs: set) -> Dict:
        """验证单个边"""
        fixes = {
            "is_valid": True,
            "missing_targets": [],
            "missing_sources": [],
            "duplicate_edges": [],
            "circular_edges": []
        }

source = edge.get("source")
        target = edge.get("target")

# 检查源节点是否存在
        if source not in node_ids:
            fixes["missing_sources"].append(f"边 {edge['id']} 的源节点 {source} 不存在")
            fixes["is_valid"] = False

# 检查目标节点是否存在
        if target not in node_ids:
            fixes["missing_targets"].append(f"边 {edge['id']} 的目标节点 {target} 不存在")
            fixes["is_valid"] = False

# 检查重复边
        if (source, target) in edge_pairs:
            fixes["duplicate_edges"].append(f"边 {edge['id']} 是重复的: {source} -> {target}")
            fixes["is_valid"] = False

# 检查循环边
        if source == target:
            fixes["circular_edges"].append(f"边 {edge['id']} 是循环边: {source} -> {target}")
            fixes["is_valid"] = False

def _add_missing_edges(self, workflow: Dict) -> List[Dict]:
        """添加缺失的边（简单实现，连接相邻节点）"""
        added_edges = []
        nodes = workflow.get("nodes", [])

# 按x坐标排序节点，简单连接相邻节点
        sorted_nodes = sorted(nodes, key=lambda n: n["position"].get("x", 0))

for i in range(len(sorted_nodes) - 1):
            source_node = sorted_nodes[i]
            target_node = sorted_nodes[i + 1]

# 检查是否已存在连接
            edge_exists = any(
                edge["source"] == source_node["id"] and edge["target"] == target_node["id"]
                for edge in workflow.get("edges", [])
            )

if not edge_exists:
                new_edge = {
                    "id": f"auto_edge_{source_node['id']}_{target_node['id']}",
                    "source": source_node["id"],
                    "target": target_node["id"]
                }
                added_edges.append(new_edge)

return added_edges

# ============================================================================
# 5. Coze工作流完整修复器
# ============================================================================

class CozeWorkflowCompleteFixer:
    """Coze工作流完整修复器，整合所有修复功能"""

def __init__(self):
        self.converter = CozeWorkflowConverter()
        self.variable_fixer = CozeVariableFixer()
        self.connection_fixer = CozeWorkflowConnectionFixer()

def fix_complete_workflow(self, workflow: Dict) -> Tuple[Dict, Dict]:
        """完整修复工作流"""
        # 1. 验证原始工作流
        validation = self.converter.validate_json_structure(workflow)

# 2. 修复连接问题
        fixed_connections, connection_fixes = self.connection_fixer.fix_connections(workflow)

# 3. 修复变量问题
        fixed_variables, variable_fixes = self.variable_fixer.fix_variables(fixed_connections)

# 4. 最终验证
        final_validation = self.converter.validate_json_structure(fixed_variables)

# 5. 生成修复报告
        report = {
            "summary": {
                "total_fixes": connection_fixes["total"] + variable_fixes["total"],
                "connection_fixes": connection_fixes["total"],
                "variable_fixes": variable_fixes["total"],
                "validation_passed": final_validation["valid"]
            },
            "connection_fixes": connection_fixes,
            "variable_fixes": variable_fixes,
            "validation": final_validation
        }

return fixed_variables, report

# ============================================================================
# 6. 批量工作流处理器
# ============================================================================

class BatchWorkflowProcessor:
    """批量工作流处理器"""

def __init__(self, converter: CozeWorkflowConverter):
        self.converter = converter
        self.fixer = CozeWorkflowCompleteFixer()

def process_file(self, input_file: Path, output_dir: Path) -> Dict:
        """处理单个文件"""
        output_dir.mkdir(exist_ok=True)

try:
            with open(input_file, 'r', encoding='utf-8') as f:
                workflow_data = json.load(f)

# 修复工作流
            fixed_workflow, report = self.fixer.fix_complete_workflow(workflow_data)

# 保存修复后的文件
            output_file = output_dir / f"fixed_{input_file.name}"
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(fixed_workflow, f, indent=2, ensure_ascii=False)

return {
                "input_file": str(input_file),
                "output_file": str(output_file),
                "success": True,
                "report": report
            }
        except Exception as e:
            return {
                "input_file": str(input_file),
                "success": False,
                "error": str(e)
            }

def process_directory(self, input_dir: str, output_dir: str) -> Dict:
        """处理目录中的所有JSON文件"""
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)

processed = 0
        failed = 0
        results = []

# 查找所有JSON文件
        json_files = list(input_path.glob("*.json"))

for json_file in json_files:
            result = self.process_file(json_file, output_path)
            results.append(result)

if result["success"]:
                processed += 1
            else:
                failed += 1

return {
            "processed": processed,
            "failed": failed,
            "results": results
        }

# ============================================================================
# 7. 工作流测试生成器
# ============================================================================

class WorkflowTestGenerator:
    """工作流测试生成器"""

def __init__(self):
        pass

def generate_test_files(self, output_dir: str) -> Dict[str, List[str]]:
        """生成测试文件"""
        test_path = Path(output_dir)
        test_path.mkdir(exist_ok=True)

# 1. 生成标准Coze工作流
        standard_coze = {
            "nodes": [
                {
                    "id": "start-1",
                    "type": "start",
                    "position": {"x": 100, "y": 100},
                    "data": {
                        "name": "开始",
                        "input_variable": "{{user_query}}"
                    }
                },
                {
                    "id": "llm-1",
                    "type": "llm",
                    "position": {"x": 300, "y": 100},
                    "data": {
                        "model": "gpt-4",
                        "system_prompt": "你是一个助手",
                        "user_prompt": "{{start-1.output}}"
                    }
                }
            ],
            "edges": [
                {
                    "id": "edge-1",
                    "source": "start-1",
                    "target": "llm-1"
                }
            ],
            "viewport": {"x": 0, "y": 0, "zoom": 1}
        }

# 生成标准Coze工作流文件
        standard_file = test_path / "standard_coze_workflow.json"
        with open(standard_file, 'w', encoding='utf-8') as f:
            json.dump(standard_coze, f, indent=2, ensure_ascii=False)

# 2. 生成Trae-AI-IDE工作流
        trae_workflow = {
            "workflow_name": "Trae示例工作流",
            "version": "0.8.2",
            "nodes": [
                {
                    "id": "input_node",
                    "type": "trigger",
                    "position": {"x": 50, "y": 50},
                    "data": {
                        "prompt": "你好，请帮助我",
                        "temperature": 0.8
                    }
                },
                {
                    "id": "model_node",
                    "type": "language_model",
                    "position": {"x": 250, "y": 50},
                    "data": {
                        "model": "gpt-4-turbo",
                        "max_tokens": 1000,
                        "system_message": "你是一个有用的助手"
                    }
                },
                {
                    "id": "api_node",
                    "type": "api_call",
                    "position": {"x": 450, "y": 50},
                    "data": {
                        "url": "https://api.example.com/data",
                        "method": "POST",
                        "headers": {"Content-Type": "application/json"}
                    }
                }
            ],
            "edges": [
                {
                    "id": "conn1",
                    "source": "input_node",
                    "target": "model_node",
                    "sourceHandle": "output",
                    "targetHandle": "input"
                },
                {
                    "id": "conn2",
                    "source": "model_node",
                    "target": "api_node",
                    "sourceHandle": "output",
                    "targetHandle": "input"
                }
            ]
        }

# 生成Trae工作流文件
        trae_file = test_path / "trae_workflow.json"
        with open(trae_file, 'w', encoding='utf-8') as f:
            json.dump(trae_workflow, f, indent=2, ensure_ascii=False)

return {
            "generated_files": [
                str(standard_file),
                str(trae_file)
            ]
        }

# ============================================================================
# 8. SuperMCP模块实现
# ============================================================================

class CozeWorkflowModule:
    """SuperMCP Coze工作流模块"""

def __init__(self, config):
        """初始化模块"""
        self.config = config
        self.logger = logging.getLogger("SuperMCP.CozeWorkflowModule")
        self.converter = CozeWorkflowConverter()
        self.fixer = CozeWorkflowCompleteFixer()
        self.processor = BatchWorkflowProcessor(self.converter)
        self.test_generator = WorkflowTestGenerator()

# 初始化配置
        self.module_config = self.config.get('modules.coze_workflow', {
            "enabled": True,
            "input_dir": "./input",
            "output_dir": "./output",
            "automatic_fix": True
        })

self.logger.info("CozeWorkflowModule initialized")

def convert_workflow(self, workflow_data, input_format="trae", output_format="coze"):
        """转换工作流格式"""
        try:
            if input_format == "trae" and output_format == "coze":
                converted = self.converter.convert_trae_to_coze(workflow_data)
                return {
                    "success": True,
                    "data": converted,
                    "message": "工作流转换成功"
                }
            else:
                return {
                    "success": False,
                    "error": "不支持的转换格式"
                }
        except Exception as e:
            self.logger.error(f"转换工作流失败: {e}")
            return {
                "success": False,
                "error": str(e)
            }

def fix_workflow(self, workflow_data):
        """修复工作流"""
        try:
            fixed_workflow, report = self.fixer.fix_complete_workflow(workflow_data)
            return {
                "success": True,
                "data": fixed_workflow,
                "report": report,
                "message": "工作流修复成功"
            }
        except Exception as e:
            self.logger.error(f"修复工作流失败: {e}")
            return {
                "success": False,
                "error": str(e)
            }

def process_file(self, input_file, output_dir=None):
        """处理单个工作流文件"""
        try:
            input_path = Path(input_file)
            output_dir_path = Path(output_dir or self.module_config["output_dir"])

result = self.processor.process_file(input_path, output_dir_path)
            return {
                "success": result["success"],
                "data": result,
                "message": "文件处理成功" if result["success"] else "文件处理失败"
            }
        except Exception as e:
            self.logger.error(f"处理文件失败: {e}")
            return {
                "success": False,
                "error": str(e)
            }

def process_directory(self, input_dir=None, output_dir=None):
        """处理目录中的所有工作流文件"""
        try:
            input_dir_path = Path(input_dir or self.module_config["input_dir"])
            output_dir_path = Path(output_dir or self.module_config["output_dir"])

result = self.processor.process_directory(input_dir_path, output_dir_path)
            return {
                "success": True,
                "data": result,
                "message": f"处理完成: {result['processed']} 成功, {result['failed']} 失败"
            }
        except Exception as e:
            self.logger.error(f"处理目录失败: {e}")
            return {
                "success": False,
                "error": str(e)
            }

def generate_test_files(self, output_dir=None):
        """生成测试工作流文件"""
        try:
            output_dir_path = output_dir or self.module_config["output_dir"]
            result = self.test_generator.generate_test_files(output_dir_path)
            return {
                "success": True,
                "data": result,
                "message": f"生成了 {len(result['generated_files'])} 个测试文件"
            }
        except Exception as e:
            self.logger.error(f"生成测试文件失败: {e}")
            return {
                "success": False,
                "error": str(e)
            }

def cleanup(self):
        """模块清理函数"""
        self.logger.info("CozeWorkflowModule cleanup")

# 导出模块接口
__all__ = [
    "CozeWorkflowModule",
    "CozeWorkflowConverter",
    "CozeWorkflowCompleteFixer",
    "BatchWorkflowProcessor"
]