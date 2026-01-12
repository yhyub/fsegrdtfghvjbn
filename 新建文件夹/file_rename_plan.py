#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件重命名计划 - 为需要完美合并融合的俺是其他位置移动的目录中的文件创建描述性名称
"""

import os
import json
from pathlib import Path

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

def main():
    """主函数"""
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

if __name__ == "__main__":
    main()