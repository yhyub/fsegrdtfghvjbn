#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 Coze 规划师模块
"""

import json
from modules.coze_planner import main

def test_parse_requirement():
    """
    测试解析需求
    """
    print("\n=== 测试解析需求 ===")
    requirement = "创建一个能查询天气并推送到钉钉的工作流"
    params = {"requirement": requirement}
    result = main.parse_requirement(params)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    assert result["status"] == "success"
    assert result["data"]["type"] == "workflow"
    print("✅ 测试解析需求通过")

def test_generate_construction_plan():
    """
    测试生成施工蓝图
    """
    print("\n=== 测试生成施工蓝图 ===")
    requirement = "创建一个能查询天气并推送到钉钉的工作流"
    params = {"requirement": requirement}
    result = main.generate_construction_plan(params)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    assert result["status"] == "success"
    assert "nodes" in result["data"]
    assert "connections" in result["data"]
    assert "mermaid_diagram" in result["data"]
    print("✅ 测试生成施工蓝图通过")

def test_generate_workflow_json():
    """
    测试生成工作流 JSON
    """
    print("\n=== 测试生成工作流 JSON ===")
    requirement = "创建一个能查询天气并推送到钉钉的工作流"
    params = {"requirement": requirement}
    result = main.generate_workflow_json(params)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    assert result["status"] == "success"
    assert "nodes" in result["data"]
    assert "connections" in result["data"]
    print("✅ 测试生成工作流 JSON 通过")

def test_generate_plugin_json():
    """
    测试生成插件 JSON
    """
    print("\n=== 测试生成插件 JSON ===")
    requirement = "创建一个能查询天气信息的插件"
    params = {"requirement": requirement}
    result = main.generate_plugin_json(params)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    assert result["status"] == "success"
    assert "tools" in result["data"]
    print("✅ 测试生成插件 JSON 通过")

def test_execute_command():
    """
    测试执行命令
    """
    print("\n=== 测试执行命令 ===")
    requirement = "创建一个能查询天气并推送到钉钉的工作流"
    params = {
        "command": "generate_plan",
        "requirement": requirement
    }
    result = main.execute(params)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    assert result["status"] == "success"
    print("✅ 测试执行命令通过")

def test_plugin_requirement():
    """
    测试插件类型需求
    """
    print("\n=== 测试插件类型需求 ===")
    requirement = "创建一个插件，能够查询天气并返回结果"
    params = {"requirement": requirement}
    result = main.generate_construction_plan(params)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    assert result["status"] == "success"
    assert result["data"]["type"] == "plugin"
    assert "plugin_config" in result["data"]
    print("✅ 测试插件类型需求通过")

if __name__ == "__main__":
    print("开始测试 Coze 规划师模块...")
    
    try:
        test_parse_requirement()
        test_generate_construction_plan()
        test_generate_workflow_json()
        test_generate_plugin_json()
        test_execute_command()
        test_plugin_requirement()
        
        print("\n🎉 所有测试通过！")
    except Exception as e:
        print(f"\n❌ 测试失败：{e}")
        import traceback
        traceback.print_exc()
