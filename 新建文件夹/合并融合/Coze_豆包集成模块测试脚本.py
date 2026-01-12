#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试Coze和豆包集成模块
"""

import sys
import os
import json
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

from modules.coze_doubao_integrated import initialize, execute

def test_module_initialization():
    """测试模块初始化"""
    print("\n=== 测试模块初始化 ===")

# 创建测试配置
    config = {
        'apis': {
            'coze': {
                'base_url': 'https://api.coze.com',
                'token': 'test_token',
                'space_id': 'test_space_id'
            },
            'doubao': {
                'base_url': 'https://api.doubao.com',
                'api_key': 'test_api_key',
                'secret_key': 'test_secret_key'
            }
        },
        'output_paths': {
            'called_data': './test_output/called-data',
            'converted_tools': './test_output/converted-tools',
            'final_package': './test_output/final-package'
        }
    }

try:
        initialize(config)
        print("✅ 模块初始化成功")
        return True
    except Exception as e:
        print(f"❌ 模块初始化失败: {e}")
        return False

def test_execute_integration():
    """测试执行集成流程"""
    print("\n=== 测试执行集成流程 ===")

# 测试调用命令
    params = {
        'command': 'execute_integration',
        'phase': 'call',
        'sources': ['coze_resources'],
        'output_format': 'all'
    }

try:
        result = execute(params, config)
        print(f"✅ 执行集成流程成功")
        print(f"   状态: {result.get('status')}")
        print(f"   消息: {result.get('message')}")
        return True
    except Exception as e:
        print(f"❌ 执行集成流程失败: {e}")
        return False

def test_call_specific_resource():
    """测试调用特定资源"""
    print("\n=== 测试调用特定资源 ===")

# 测试调用特定资源命令
    params = {
        'command': 'call_specific_resource',
        'source_type': 'coze_plugin',
        'resource_id': 'test_plugin_id'
    }

try:
        result = execute(params, config)
        print(f"✅ 调用特定资源成功")
        print(f"   状态: {result.get('status')}")
        print(f"   消息: {result.get('message')}")
        return True
    except Exception as e:
        print(f"❌ 调用特定资源失败: {e}")
        return False

def test_build_integrated_tool():
    """测试构建集成工具"""
    print("\n=== 测试构建集成工具 ===")

# 测试构建集成工具命令
    params = {
        'command': 'build_integrated_tool',
        'include_features': ['coze_resources', 'doubao_agents'],
        'security_level': 'high'
    }

try:
        result = execute(params, config)
        print(f"✅ 构建集成工具成功")
        print(f"   状态: {result.get('status')}")
        print(f"   消息: {result.get('message')}")
        return True
    except Exception as e:
        print(f"❌ 构建集成工具失败: {e}")
        return False

def main():
    """主测试函数"""
    print("Coze和豆包集成模块测试")
    print("=" * 40)

# 创建测试输出目录
    os.makedirs('./test_output', exist_ok=True)

# 运行所有测试
    tests = [
        test_module_initialization,
        test_execute_integration,
        test_call_specific_resource,
        test_build_integrated_tool
    ]

passed = 0
    total = len(tests)

for test in tests:
        if test():
            passed += 1

print("\n" + "=" * 40)
    print(f"测试结果: {passed}/{total} 测试通过")

if passed == total:
        print("🎉 所有测试通过！")
        return 0
    else:
        print("⚠️  部分测试失败！")
        return 1

if __name__ == '__main__':
    sys.exit(main())