#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合并数字开头的JSON配置文件
"""

import os
import json
from pathlib import Path

def merge_json_files(directory: str, output_file: str):
    """
    合并指定目录下所有数字开头的JSON文件
    
    Args:
        directory: 要搜索的目录
        output_file: 输出文件路径
    """
    # 获取所有数字开头的JSON文件
    json_files = []
    import re
    for file in Path(directory).rglob('*.json'):
        if re.match(r'^\d+.*\.json$', file.name):
            json_files.append(file)
    
    # 按文件名排序
    json_files.sort(key=lambda x: x.name)
    
    print(f"找到 {len(json_files)} 个数字开头的JSON文件：")
    for file in json_files:
        print(f"  - {file.name}")
    
    # 合并JSON内容
    merged_content = {
        "version": "1.0.0",
        "merged_date": "2025-12-24",
        "sources": [file.name for file in json_files],
        "content": {}
    }
    
    for file in json_files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                content = json.load(f)
            # 提取文件名中的数字部分作为键
            key = file.name.split('.')[0]
            merged_content["content"][key] = content
            print(f"✓ 成功合并 {file.name}")
        except Exception as e:
            print(f"✗ 合并 {file.name} 失败: {e}")
    
    # 保存合并后的文件
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(merged_content, f, ensure_ascii=False, indent=2)
    
    print(f"\n合并完成！输出文件: {output_file}")
    print(f"总文件大小: {os.path.getsize(output_file)} 字节")

if __name__ == "__main__":
    config_dir = r"C:\Users\Administrator\Desktop\fsegrdtfghvjbn\新建文件夹\需要完美合并融合的俺是其他位置移动的\需要完美合并融合的俺是其他位置移动的\配置文件目录"
    output_file = r"C:\Users\Administrator\Desktop\fsegrdtfghvjbn\新建文件夹\merged_config.json"
    merge_json_files(config_dir, output_file)