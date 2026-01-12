import py7zr
import os

def extract_7z_file():
    """Extract the 7z file to the specified directory"""
    source_file = "需要完美合并融合的俺是其他位置移动的.7z"
    target_dir = "需要完美合并融合的俺是其他位置移动的"
    
    print(f"正在解压缩文件: {source_file}")
    print(f"目标文件夹: {target_dir}")
    
    # Create target directory if it doesn't exist
    os.makedirs(target_dir, exist_ok=True)
    
    try:
        # Extract the 7z file
        with py7zr.SevenZipFile(source_file, mode='r') as z:
            z.extractall(path=target_dir)
        
        print("解压缩完成！")
        
        # List the contents of the target directory
        print(f"\n解压缩内容:")
        contents = os.listdir(target_dir)
        for item in contents:
            item_path = os.path.join(target_dir, item)
            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path) if not is_dir else "(目录)"
            print(f"- {item} {size}")
            
    except Exception as e:
        print(f"解压缩失败: {str(e)}")

if __name__ == "__main__":
    extract_7z_file()