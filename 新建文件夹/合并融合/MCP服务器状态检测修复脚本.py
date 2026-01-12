#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
客户端状态检测修复脚本
用于正确检测MCP服务器是否成功启动，解决误报启动失败问题
"""

import socket
import time
import json
import logging

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - ClientDetector - %(levelname)s - %(message)s'
)
logger = logging.getLogger('ClientDetector')

class MCPStatusChecker:
    """MCP服务器状态检查器"""
    
    def __init__(self, host='localhost', port=5000, timeout=5, max_retries=5, retry_interval=2):
        """
        初始化MCP状态检查器
        
        Args:
            host: 服务器主机名
            port: 服务器端口
            timeout: 连接超时时间（秒）
            max_retries: 最大重试次数
            retry_interval: 重试间隔（秒）
        """
        self.host = host
        self.port = port
        self.timeout = timeout
        self.max_retries = max_retries
        self.retry_interval = retry_interval
    
    def check_server_status(self):
        """
        检查MCP服务器状态
        
        Returns:
            bool: 服务器是否成功启动并运行
        """
        logger.info(f"开始检查MCP服务器状态: {self.host}:{self.port}")
        
        for retry in range(self.max_retries):
            try:
                logger.info(f"第 {retry + 1}/{self.max_retries} 次尝试连接服务器...")
                
                # 创建socket连接
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(self.timeout)
                    s.connect((self.host, self.port))
                    
                    # 发送状态检测请求
                    status_request = {
                        "jsonrpc": "2.0",
                        "method": "trae.get_status",
                        "params": {},
                        "id": 1
                    }
                    
                    request_data = json.dumps(status_request).encode('utf-8')
                    s.sendall(request_data)
                    
                    # 接收响应
                    response_data = s.recv(4096).decode('utf-8')
                    response = json.loads(response_data)
                    
                    # 检查响应
                    if response.get("result") and response["result"].get("status") == "running":
                        logger.info(f"✅ 服务器状态检查成功: {response}")
                        return True
                    
                    logger.warning(f"⚠️  服务器返回非预期状态: {response}")
                    
            except ConnectionRefusedError:
                logger.warning(f"⚠️  连接被拒绝，服务器可能尚未完全启动")
            except socket.timeout:
                logger.warning(f"⚠️  连接超时")
            except json.JSONDecodeError as e:
                logger.error(f"❌ JSON解析错误: {e}")
                logger.error(f"原始响应: {response_data}")
            except Exception as e:
                logger.error(f"❌ 检查服务器状态时出错: {e}")
            
            # 如果不是最后一次重试，等待后继续
            if retry < self.max_retries - 1:
                logger.info(f"等待 {self.retry_interval} 秒后重试...")
                time.sleep(self.retry_interval)
        
        logger.error("❌ 服务器状态检查失败，达到最大重试次数")
        return False
    
    def enhanced_check(self):
        """
        增强型检查，结合多种检测方式
        
        Returns:
            bool: 服务器是否成功启动并运行
        """
        logger.info("执行增强型服务器状态检查...")
        
        # 首先尝试基本socket连接
        for retry in range(self.max_retries):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(self.timeout)
                    s.connect((self.host, self.port))
                    logger.info("✅ 基本socket连接成功")
                    break
            except Exception as e:
                logger.warning(f"⚠️  基本socket连接失败: {e}")
                if retry < self.max_retries - 1:
                    time.sleep(self.retry_interval)
                else:
                    logger.error("❌ 所有基本连接尝试均失败")
                    return False
        
        # 然后尝试多种状态检测方法
        test_methods = [
            ("trae.get_status", {}),
            ("trae.ping", {}),
            ("mcp.get_info", {})
        ]
        
        for method, params in test_methods:
            try:
                logger.info(f"尝试调用 {method} 方法...")
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(self.timeout)
                    s.connect((self.host, self.port))
                    
                    request = {
                        "jsonrpc": "2.0",
                        "method": method,
                        "params": params,
                        "id": 1
                    }
                    
                    s.sendall(json.dumps(request).encode('utf-8'))
                    response_data = s.recv(4096).decode('utf-8')
                    response = json.loads(response_data)
                    
                    if "result" in response:
                        logger.info(f"✅ {method} 调用成功: {response['result']}")
                        # 如果任何一个方法调用成功，就认为服务器运行正常
                        return True
                    else:
                        logger.warning(f"⚠️  {method} 返回错误: {response.get('error')}")
                        
            except Exception as e:
                logger.warning(f"⚠️  调用 {method} 时出错: {e}")
                continue
        
        logger.error("❌ 所有状态检测方法均失败")
        return False

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='MCP服务器状态检测修复工具')
    parser.add_argument('--host', '-H', type=str, default='localhost', help='服务器主机名')
    parser.add_argument('--port', '-P', type=int, default=5000, help='服务器端口')
    parser.add_argument('--timeout', '-t', type=int, default=5, help='连接超时时间（秒）')
    parser.add_argument('--retries', '-r', type=int, default=5, help='最大重试次数')
    parser.add_argument('--interval', '-i', type=int, default=2, help='重试间隔（秒）')
    parser.add_argument('--enhanced', '-e', action='store_true', help='使用增强型检查')
    
    args = parser.parse_args()
    
    checker = MCPStatusChecker(
        host=args.host,
        port=args.port,
        timeout=args.timeout,
        max_retries=args.retries,
        retry_interval=args.interval
    )
    
    if args.enhanced:
        success = checker.enhanced_check()
    else:
        success = checker.check_server_status()
    
    logger.info(f"\n=== 最终检查结果 ===")
    if success:
        logger.info("✅ 服务器成功启动并运行正常")
        return 0
    else:
        logger.error("❌ 服务器启动失败或无法正常访问")
        return 1

if __name__ == '__main__':
    exit(main())
