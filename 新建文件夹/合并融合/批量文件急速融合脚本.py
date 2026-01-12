#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量文件融合脚本
支持各种类型文件的批量急速完整融合
"""

import os
import hashlib
import shutil
import json
import yaml
from pathlib import Path


def get_file_hash(file_path, algorithm='md5'):
    """
    计算文件哈希值
    :param file_path: 文件路径
    :param algorithm: 哈希算法，默认为md5
    :return: 文件哈希值
    """
    hash_obj = hashlib.new(algorithm)
    with open(file_path, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            hash_obj.update(chunk)
    return hash_obj.hexdigest()


def find_duplicate_files(directory):
    """
    查找目录中所有重复文件
    :param directory: 要搜索的目录
    :return: 重复文件字典，键为哈希值，值为文件路径列表
    """
    file_hashes = {}
    directory = Path(directory)
    
    for file_path in directory.rglob('*'):
        if file_path.is_file():
            try:
                file_hash = get_file_hash(file_path)
                if file_hash in file_hashes:
                    file_hashes[file_hash].append(file_path)
                else:
                    file_hashes[file_hash] = [file_path]
            except Exception as e:
                print(f"处理文件 {file_path} 时出错: {e}")
    
    # 只返回有重复的文件组
    duplicate_files = {hash_val: files for hash_val, files in file_hashes.items() if len(files) > 1}
    return duplicate_files


def merge_duplicate_files(duplicate_files):
    """
    融合重复文件，只保留一个副本
    :param duplicate_files: 重复文件字典
    """
    merged_count = 0
    for hash_val, files in duplicate_files.items():
        # 保留第一个文件，删除其他重复文件
        keep_file = files[0]
        delete_files = files[1:]
        
        print(f"\n融合文件组 (哈希: {hash_val}):")
        print(f"  保留文件: {keep_file}")
        
        for delete_file in delete_files:
            try:
                delete_file.unlink()
                print(f"  删除重复: {delete_file}")
                merged_count += 1
            except Exception as e:
                print(f"  删除失败: {delete_file} - {e}")
    
    return merged_count


def merge_text_files(files, output_file):
    """
    融合文本文件内容
    :param files: 文本文件列表
    :param output_file: 输出文件路径
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as out_f:
            for file_path in files:
                out_f.write(f"\n=== 文件分割线: {file_path} ===\n")
                with open(file_path, 'r', encoding='utf-8') as in_f:
                    out_f.write(in_f.read())
        return True
    except Exception as e:
        print(f"融合文本文件失败: {e}")
        return False


def merge_json_files(files, output_file):
    """
    融合JSON文件
    :param files: JSON文件列表
    :param output_file: 输出文件路径
    """
    merged_data = {}
    
    try:
        for file_path in files:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # 合并JSON数据，简单处理：如果键重复则保留最后一个
                merged_data.update(data)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(merged_data, f, ensure_ascii=False, indent=2)
        
        return True
    except Exception as e:
        print(f"融合JSON文件失败: {e}")
        return False


def merge_yaml_files(files, output_file):
    """
    融合YAML文件
    :param files: YAML文件列表
    :param output_file: 输出文件路径
    """
    merged_data = {}
    
    try:
        for file_path in files:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                if data:
                    # 合并YAML数据，简单处理：如果键重复则保留最后一个
                    merged_data.update(data)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            yaml.dump(merged_data, f, default_flow_style=False, allow_unicode=True)
        
        return True
    except Exception as e:
        print(f"融合YAML文件失败: {e}")
        return False


def merge_files_by_type(directory):
    """
    按文件类型批量融合文件
    :param directory: 要处理的目录
    """
    directory = Path(directory)
    
    # 按文件类型分组
    files_by_type = {}
    for file_path in directory.rglob('*'):
        if file_path.is_file():
            ext = file_path.suffix.lower()
            if ext not in files_by_type:
                files_by_type[ext] = []
            files_by_type[ext].append(file_path)
    
    # 针对不同类型的文件执行不同的融合策略
    for ext, files in files_by_type.items():
        print(f"\n处理文件类型: {ext} ({len(files)} 个文件)")
        
        # 根据文件类型选择融合策略
        if ext in ['.txt', '.md', '.markdown', '.py', '.js', '.ts', '.html', '.css', '.json', '.yaml', '.yml']:
            # 对于文本类文件，我们可以将同一目录下的同名文件进行融合
            # 这里实现一个简单的同名文件融合策略
            files_by_name = {}
            for file in files:
                file_name = file.name
                if file_name not in files_by_name:
                    files_by_name[file_name] = []
                files_by_name[file_name].append(file)
            
            # 融合同名文件
            for file_name, same_name_files in files_by_name.items():
                if len(same_name_files) > 1:
                    print(f"  融合同名文件: {file_name} ({len(same_name_files)} 个副本)")
                    # 对于JSON文件使用专门的融合函数
                    if ext == '.json':
                        output_file = same_name_files[0]
                        if merge_json_files(same_name_files, output_file):
                            # 删除其他副本
                            for f in same_name_files[1:]:
                                f.unlink()
                    # 对于YAML文件使用专门的融合函数
                    elif ext in ['.yaml', '.yml']:
                        output_file = same_name_files[0]
                        if merge_yaml_files(same_name_files, output_file):
                            # 删除其他副本
                            for f in same_name_files[1:]:
                                f.unlink()
                    # 对于其他文本文件，简单合并内容
                    else:
                        output_file = same_name_files[0]
                        if merge_text_files(same_name_files, output_file):
                            # 删除其他副本
                            for f in same_name_files[1:]:
                                f.unlink()


def main():
    """
    主函数
    """
    current_dir = os.getcwd()
    print(f"当前工作目录: {current_dir}")
    
    # 1. 首先融合完全相同的文件（基于哈希值）
    print("\n=== 阶段1: 融合完全相同的文件 ===")
    duplicate_files = find_duplicate_files(current_dir)
    if duplicate_files:
        print(f"找到 {len(duplicate_files)} 组重复文件")
        merged_count = merge_duplicate_files(duplicate_files)
        print(f"成功融合 {merged_count} 个重复文件")
    else:
        print("没有找到重复文件")
    
    # 2. 按文件类型融合相似文件
    print("\n=== 阶段2: 按文件类型融合相似文件 ===")
    merge_files_by_type(current_dir)
    
    print("\n批量文件融合完成！")


if __name__ == "__main__":
    main()