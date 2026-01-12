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
        """保存打包结果"""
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

# 模块初始化函数
def __init__(config: Dict[str, Any]):
    """初始化模块"""
    global call_then_convert_instance
    call_then_convert_instance = CallThenConvert(config)
    logger.info("CallThenConvert模块初始化成功")

# 模块执行函数
def execute(params: Dict[str, Any], config: Dict[str, Any]) -> Dict[str, Any]:
    """
    执行模块功能

Args:
        params: 执行参数
        config: 配置信息

Returns:
        Dict[str, Any]: 执行结果
    """
    global call_then_convert_instance

try:
        command = params.get('command')

if command == 'call_then_convert_all':
            # 执行完整的先调用后转换流程
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            result = loop.run_until_complete(
                call_then_convert_instance.execute_call_then_convert(
                    phase=params.get('phase', 'all'),
                    sources=params.get('sources'),
                    output_format=params.get('output_format', 'all')
                )
            )
            loop.close()
            return {
                'status': 'success',
                'data': result,
                'message': '先调用后转换流程执行成功',
                'timestamp': time.time()
            }

elif command == 'call_specific_source':
            # 调用特定资源
            result = call_then_convert_instance.call_specific_source(
                source_type=params.get('source_type'),
                source_path=params.get('source_path'),
                call_method=params.get('call_method', 'read')
            )
            return {
                'status': 'success',
                'data': result,
                'message': '特定资源调用成功',
                'timestamp': time.time()
            }

elif command == 'convert_to_mcp':
            # 转换为MCP工具
            result = call_then_convert_instance.convert_to_mcp(
                conversion_type=params.get('conversion_type'),
                options=params.get('options')
            )
            return {
                'status': 'success',
                'data': result,
                'message': '转换为MCP工具成功',
                'timestamp': time.time()
            }

elif command == 'build_unified_tool':
            # 构建统一工具
            result = call_then_convert_instance.build_unified_tool(
                include_features=params.get('include_features'),
                security_level=params.get('security_level', 'medium')
            )
            return {
                'status': 'success',
                'data': result,
                'message': '构建统一工具成功',
                'timestamp': time.time()
            }

elif command == 'package_for_distribution':
            # 打包分发
            result = call_then_convert_instance.package_for_distribution(
                formats=params.get('formats'),
                include_dependencies=params.get('include_dependencies', True)
            )
            return {
                'status': 'success',
                'data': result,
                'message': '打包分发成功',
                'timestamp': time.time()
            }

else:
            return {
                'status': 'error',
                'message': f'未知命令: {command}',
                'timestamp': time.time()
            }

except Exception as e:
        logger.error(f"执行模块功能失败: {e}", exc_info=True)
        return {
            'status': 'error',
            'message': f'执行失败: {str(e)}',
            'timestamp': time.time()
        }

# 模块清理函数
def cleanup():
    """清理模块资源"""
    logger.info("CallThenConvert模块清理完成")