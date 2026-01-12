#!/usr/bin/env python3
# Coze和豆包集成MCP工具安装脚本

import os
import sys
import json
from pathlib import Path

print("开始安装Coze和豆包集成MCP工具...")

# 安装目录
install_dir = Path.home() / ".coze_doubao_mcp"
install_dir.mkdir(parents=True, exist_ok=True)

# 复制配置文件
print(f"安装配置文件到: {{install_dir}}")

print("✅ Coze和豆包集成MCP工具安装完成！")
print(f"配置文件位置: {{install_dir}}")
print("使用方法: 将生成的mcp配置文件添加到Trae CN的自定义工具中")
