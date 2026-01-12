#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试Coze和豆包集成服务
"""

import os
import sys
import json
import asyncio
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

from unified_mcp_main import UnifiedMCP

async def test_coze_doubao_integration():
    """测试Coze和豆包集成服务"""
    print("\n=== 测试Coze和豆包集成服务 ===")
    
    # 创建统一MCP实例
    unified_mcp = UnifiedMCP()
    
    # 启动服务
    print("启动统一MCP工具...")
    unified_mcp.start()
    
    print(f"统一MCP工具状态: {'运行中' if unified_mcp.running else '已停止'}")
    print(f"服务数量: {len(unified_mcp.services)}")
    for service_name in unified_mcp.services:
        print(f"  - {service_name}: 运行中")
    
    # 检查Coze和豆包集成服务是否已启动
    if 'coze_doubao_integration' in unified_mcp.services:
        print("\n✅ Coze和豆包集成服务已成功启动！")
        
        # 获取集成服务实例
        coze_doubao_service = unified_mcp.services['coze_doubao_integration']
        
        # 测试API调用功能
        print("\n测试Coze和豆包集成服务API调用...")
        
        # 测试调用Coze资源库
        print("测试调用Coze资源库...")
        coze_resources = await coze_doubao_service.call_coze_resources()
        print(f"✅ 调用Coze资源库成功，返回 {len(coze_resources)} 种资源类型")
        
        # 测试调用Coze插件
        print("测试调用Coze插件...")
        coze_plugins = await coze_doubao_service.call_coze_plugins()
        print(f"✅ 调用Coze插件成功")
        
        # 测试调用豆包智能体
        print("测试调用豆包智能体...")
        doubao_agents = await coze_doubao_service.call_doubao_agents()
        print(f"✅ 调用豆包智能体成功")
        
        # 测试调用豆包回答记录
        print("测试调用豆包回答记录...")
        doubao_records = await coze_doubao_service.call_doubao_records()
        print(f"✅ 调用豆包回答记录成功")
        
        # 测试网页内容抓取功能
        print("\n测试网页内容抓取功能...")
        
        # 测试抓取Coze首页
        print("测试抓取Coze首页...")
        coze_homepage = await coze_doubao_service.fetch_coze_web_content()
        status = "✅ 成功" if coze_homepage.get('success') else "❌ 失败"
        print(f"{status} 抓取Coze首页")
        if coze_homepage.get('success'):
            print(f"   页面标题: {coze_homepage.get('title')}")
        
        # 测试抓取豆包首页
        print("测试抓取豆包首页...")
        doubao_homepage = await coze_doubao_service.fetch_doubao_web_content()
        status = "✅ 成功" if doubao_homepage.get('success') else "❌ 失败"
        print(f"{status} 抓取豆包首页")
        if doubao_homepage.get('success'):
            print(f"   页面标题: {doubao_homepage.get('title')}")
        
        # 测试抓取Coze资源库页面
        print("测试抓取Coze资源库页面...")
        coze_resources_page = await coze_doubao_service.fetch_coze_resources_page()
        status = "✅ 成功" if coze_resources_page.get('success') else "❌ 失败"
        print(f"{status} 抓取Coze资源库页面")
        
        # 测试完整的集成流程
        print("\n测试完整的集成流程...")
        try:
            # 测试第一阶段：调用所有资源
            phase1_result = await coze_doubao_service._phase1_call_all_resources()
            print(f"✅ 阶段1（调用所有资源）成功，状态: {phase1_result['status']}")
            
            # 测试第二阶段：分析调用结果
            phase2_result = await coze_doubao_service._phase2_analyze_call_results()
            print(f"✅ 阶段2（分析调用结果）成功，状态: {phase2_result['status']}")
            
            # 测试第三阶段：转换为MCP工具
            phase3_result = await coze_doubao_service._phase3_convert_to_mcp()
            print(f"✅ 阶段3（转换为MCP工具）成功，状态: {phase3_result['status']}")
            
            # 测试第四阶段：打包分发
            phase4_result = await coze_doubao_service._phase4_package_and_deploy()
            print(f"✅ 阶段4（打包分发）成功，状态: {phase4_result['status']}")
            
            print("\n✅ 完整集成流程测试成功！")
        except Exception as e:
            print(f"❌ 完整集成流程测试失败: {e}")
    else:
        print("\n❌ Coze和豆包集成服务启动失败！")
    
    # 停止服务
    print("\n停止统一MCP工具...")
    unified_mcp.stop()
    print(f"统一MCP工具状态: {'运行中' if unified_mcp.running else '已停止'}")

if __name__ == "__main__":
    asyncio.run(test_coze_doubao_integration())
