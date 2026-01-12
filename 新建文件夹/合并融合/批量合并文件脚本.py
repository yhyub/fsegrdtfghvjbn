#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Merge all files in the directory structure into a single comprehensive file.
Preserves original file names and directory hierarchy as comments.
"""

import os
from pathlib import Path


def merge_files(directory, output_file):
    """
    Merge all files in the directory into a single output file.
    
    :param directory: Directory to start merging from
    :param output_file: Output file path
    """
    directory = Path(directory)
    
    with open(output_file, 'w', encoding='utf-8') as out_f:
        # Write header
        out_f.write("# COMPREHENSIVE FILE MERGE\n")
        out_f.write(f"# Merged on: {os.popen('date /t').read().strip()}\n")
        out_f.write(f"# Source directory: {directory.absolute()}\n")
        out_f.write("#\n")
        out_f.write("# This file contains all files merged from the directory structure.\n")
        out_f.write("# Each file is preceded by a comment header showing its original path.\n")
        out_f.write("#\n\n")
        
        # Walk through directory structure
        for root, dirs, files in os.walk(directory):
            # Skip __pycache__ directories
            if '__pycache__' in dirs:
                dirs.remove('__pycache__')
            
            # Sort files for consistent output
            files.sort()
            
            for file in files:
                file_path = Path(root) / file
                
                # Skip the output file itself to avoid recursion
                if file_path == Path(output_file):
                    continue
                
                # Skip batch_merge.py and other temporary files
                if file in ['batch_merge.py', 'directory_structure.txt', 'find_duplicates.ps1', 'duplicate_files.txt', 'file_types.txt']:
                    continue
                
                try:
                    # Write file header with original path
                    out_f.write(f"\n{'='*80}\n")
                    out_f.write(f"# FILE: {file_path.relative_to(directory)}\n")
                    out_f.write(f"{'='*80}\n\n")
                    
                    # Read and write file content
                    with open(file_path, 'r', encoding='utf-8') as in_f:
                        content = in_f.read()
                        out_f.write(content)
                        
                    # Add newline if file doesn't end with one
                    if content and not content.endswith('\n'):
                        out_f.write('\n')
                        
                except UnicodeDecodeError:
                    # Skip binary files
                    out_f.write(f"\n{'='*80}\n")
                    out_f.write(f"# FILE: {file_path.relative_to(directory)} (BINARY FILE - SKIPPED)\n")
                    out_f.write(f"{'='*80}\n\n")
                except Exception as e:
                    out_f.write(f"\n{'='*80}\n")
                    out_f.write(f"# FILE: {file_path.relative_to(directory)} (ERROR: {e})\n")
                    out_f.write(f"{'='*80}\n\n")
    
    print(f"Successfully merged all files into: {output_file}")


def main():
    """
    Main function
    """
    current_dir = os.getcwd()
    output_file = Path(current_dir) / "merged_all_files.txt"
    
    print(f"Merging all files from: {current_dir}")
    print(f"Output file: {output_file}")
    
    merge_files(current_dir, output_file)


if __name__ == "__main__":
    main()