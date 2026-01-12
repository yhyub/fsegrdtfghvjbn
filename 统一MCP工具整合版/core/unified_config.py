#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一配置管理模块
"""

import os
import json
from typing import Dict, Any, Optional

class UnifiedConfig:
    """统一配置管理类"""
    
    def __init__(self, config_file: Optional[str] = None):
        """初始化配置"""
        self.config = self._load_default_config()
        
        # 如果提供了配置文件，加载配置文件
        if config_file and os.path.exists(config_file):
            self._load_config_file(config_file)
        
        # 加载环境变量配置
        self._load_env_config()
    
    def _load_default_config(self) -> Dict[str, Any]:
        """加载默认配置"""
        return {
            'core': {
                'name': 'unified-mcp-tool',
                'version': '1.0.0',
                'description': '统一MCP工具整合版',
                'log_level': 'INFO'
            },
            'api': {
                'coze': {
                    'base_url': 'https://api.coze.com',
                    'web_base_url': 'https://www.coze.cn',
                    'token': '',
                    'space_id': ''
                },
                'doubao': {
                    'base_url': 'https://api.doubao.com',
                    'web_base_url': 'https://www.doubao.com',
                    'api_key': '',
                    'secret_key': ''
                },
                'deepseek': {
                    'base_url': 'https://api.deepseek.com',
                    'api_key': ''
                }
            },
            'web': {
                'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'timeout': 15,
                'max_retries': 2
            },
            'security': {
                'enable_rate_limit': True,
                'max_requests_per_minute': 60,
                'enable_input_validation': True,
                'enable_output_sanitization': True
            },
            'paths': {
                'output': './output',
                'logs': './output/logs',
                'generated': './output/generated',
                'called_data': './output/called-data'
            }
        }
    
    def _load_config_file(self, config_file: str) -> None:
        """从配置文件加载配置"""
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                file_config = json.load(f)
                self.config.update(file_config)
        except Exception as e:
            print(f"加载配置文件失败: {e}")
    
    def _load_env_config(self) -> None:
        """从环境变量加载配置"""
        # Coze配置
        coze_token = os.environ.get('COZE_TOKEN')
        if coze_token:
            self.config['api']['coze']['token'] = coze_token
        
        coze_space_id = os.environ.get('COZE_SPACE_ID')
        if coze_space_id:
            self.config['api']['coze']['space_id'] = coze_space_id
        
        # 豆包配置
        doubao_api_key = os.environ.get('DOUBAO_API_KEY')
        if doubao_api_key:
            self.config['api']['doubao']['api_key'] = doubao_api_key
        
        # DeepSeek配置
        deepseek_api_key = os.environ.get('DEEPSEEK_API_KEY')
        if deepseek_api_key:
            self.config['api']['deepseek']['api_key'] = deepseek_api_key
    
    def get(self, key_path: str, default: Any = None) -> Any:
        """获取配置值，支持路径访问"""
        keys = key_path.split('.')
        value = self.config
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        
        return value
    
    def set(self, key_path: str, value: Any) -> None:
        """设置配置值，支持路径访问"""
        keys = key_path.split('.')
        config = self.config
        
        for i, key in enumerate(keys[:-1]):
            if key not in config:
                config[key] = {}
            config = config[key]
        
        config[keys[-1]] = value
    
    def to_dict(self) -> Dict[str, Any]:
        """将配置转换为字典"""
        return self.config.copy()

# 全局配置实例
global_config = UnifiedConfig()
