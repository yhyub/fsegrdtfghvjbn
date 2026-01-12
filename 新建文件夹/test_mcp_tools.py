#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试统一MCP工具集的MCP_Tools功能
"""

import asyncio
import json
from unified_mcp_tool import UnifiedMCPTool

async def test_chrome_mcp_features():
    """测试Chrome MCP功能"""
    print("\n=== 测试Chrome MCP功能 ===")
    
    async with UnifiedMCPTool() as mcp_tool:
        # 测试浏览器自动化功能
        result = await mcp_tool.execute_tool('chrome_mcp', {
            'operation': 'browser_automation',
            'url': 'https://www.coze.cn',
            'actions': ['open', 'screenshot', 'close']
        })
        print("浏览器自动化测试:", json.dumps(result, ensure_ascii=False, indent=2))
        
        # 测试Coze导入功能
        result = await mcp_tool.execute_tool('chrome_mcp', {
            'operation': 'coze_import',
            'resource_type': 'workflow',
            'file_path': './test_workflow.json'
        })
        print("Coze导入测试:", json.dumps(result, ensure_ascii=False, indent=2))
        
        # 测试DeepSeek文件处理功能
        result = await mcp_tool.execute_tool('chrome_mcp', {
            'operation': 'process_deepseek_files',
            'directory': '.',
            'output_format': 'json'
        })
        print("DeepSeek文件处理测试:", json.dumps(result, ensure_ascii=False, indent=2))
        
        # 测试文件夹转换为MCP工具功能
        result = await mcp_tool.execute_tool('chrome_mcp', {
            'operation': 'convert_folder_to_mcp',
            'folder_path': '.',
            'mcp_name': 'test_mcp_tool',
            'include_subfolders': False
        })
        print("文件夹转换为MCP工具测试:", json.dumps(result, ensure_ascii=False, indent=2))

async def test_omnimcp_hyperfactory_features():
    """测试OmniMCP HyperFactory功能"""
    print("\n=== 测试OmniMCP HyperFactory功能 ===")
    
    async with UnifiedMCPTool() as mcp_tool:
        # 测试调用资源功能
        result = await mcp_tool.execute_tool('omnimcp_hyperfactory', {
            'operation': 'call_resources',
            'web_targets': ['https://deepseek.com', 'https://coze.com']
        })
        print("调用资源测试:", json.dumps(result, ensure_ascii=False, indent=2))
        
        # 测试学习与分析功能
        result = await mcp_tool.execute_tool('omnimcp_hyperfactory', {
            'operation': 'learn_analyze',
            'deepseek_path': '.',
            'web_targets': ['https://deepseek.com']
        })
        print("学习与分析测试:", json.dumps(result, ensure_ascii=False, indent=2))
        
        # 测试转换为MCP工具功能
        result = await mcp_tool.execute_tool('omnimcp_hyperfactory', {
            'operation': 'convert_to_mcp',
            'deepseek_path': '.',
            'web_targets': ['https://deepseek.com']
        })
        print("转换为MCP工具测试:", json.dumps(result, ensure_ascii=False, indent=2))

async def test_coze_api_docs_features():
    """测试Coze API文档功能"""
    print("\n=== 测试Coze API文档功能 ===")
    
    async with UnifiedMCPTool() as mcp_tool:
        # 测试获取API文档功能
        result = await mcp_tool.execute_tool('coze_api_docs', {
            'operation': 'get_api_docs',
            'endpoint': '/v1/workflow/create'
        })
        print("获取API文档测试:", json.dumps(result, ensure_ascii=False, indent=2))
        
        # 测试搜索API文档功能
        result = await mcp_tool.execute_tool('coze_api_docs', {
            'operation': 'search_api_docs',
            'keyword': 'workflow'
        })
        print("搜索API文档测试:", json.dumps(result, ensure_ascii=False, indent=2))

async def main():
    """主测试函数"""
    print("开始测试统一MCP工具集的MCP_Tools功能")
    
    try:
        await test_chrome_mcp_features()
        await test_omnimcp_hyperfactory_features()
        await test_coze_api_docs_features()
        print("\n✅ 所有测试完成!")
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")

if __name__ == "__main__":
    asyncio.run(main())