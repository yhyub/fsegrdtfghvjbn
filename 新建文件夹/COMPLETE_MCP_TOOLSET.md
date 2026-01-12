# 完整统一MCP工具集

## 概述

这是一个完整整合的MCP（Model Context Protocol）工具集，包含了从`需要完美合并融合的俺是其他位置移动的.7z`文件中提取的所有功能，并添加了额外的优化和集成。

## 工具集内容

### 1. 配置文件
- **`unified_mcp_tool.json`** - 完整的MCP工具配置，包含所有功能模块定义
- **`perfect_mcp_config.json`** - 从7z文件中提取的MCP配置模板

### 2. 实现文件
- **`unified_mcp_tool.py`** - 统一MCP工具实现，整合了所有功能模块
- **`perfect_mcp_tool.py`** - 从7z文件中提取的核心MCP工具实现
- **`mcp_converter.py`** - MCP工具转换器，用于转换不同格式的MCP配置

### 3. 功能模块

#### 3.1 Coze集成模块
- **`coze_integration`** - Coze API集成和工作流管理
- **`coze_tools`** - Coze工具集，包含插件、工作流、对话流等资源管理
- **`Coze_API_Docs_MCP`** - Coze API文档集成

#### 3.2 豆包集成模块
- **`doubao_integration`** - 豆包API集成
- **`coze_doubao_integrated.py`** - Coze和豆包的集成实现

#### 3.3 DeepSeek集成模块
- **`deepseek_integration`** - DeepSeek API集成
- **`DeepSeek_MCP_Tool`** - DeepSeek MCP工具集
- **`deepseek_complete.py`** - DeepSeek完整实现

#### 3.4 文件操作模块
- **`file_operations`** - 完整的文件操作功能
- **`file_organizer`** - 文件组织和管理工具
- **`find_duplicates`** - 重复文件查找功能
- **`batch_merge`** - 批量文件合并功能

#### 3.5 系统优化模块
- **`memory_optimization`** - 内存优化工具
- **`storage_optimization`** - 存储优化工具
- **`memory_info`** - 内存信息分析

#### 3.6 批量处理模块
- **`batch_processing`** - 批量处理工具
- **`call_then_convert`** - 调用转换工具

#### 3.7 配置管理模块
- **`config_management`** - 配置管理工具
- **`config`** - 配置文件目录

#### 3.8 统一MCP工厂
- **`OmniMCP_HyperFactory_Ultimate`** - 全能MCP超工厂终极版
- **`super_mcp_unified.py`** - 超级MCP统一实现

## 功能特点

1. **完整整合** - 整合了所有从7z文件中提取的功能模块
2. **高度安全** - 包含输入验证、输出清理、速率限制等安全措施
3. **自动化操作** - 支持自动分析问题、选择资源、执行解决方案和优化结果
4. **兼容性强** - 兼容不同版本的依赖库（如psutil）
5. **模块化设计** - 采用模块化架构，易于扩展和维护
6. **异步支持** - 使用异步编程，提高性能
7. **详细日志** - 提供详细的日志记录，便于调试和监控
8. **统一接口** - 所有工具都通过统一的`execute_tool`接口调用

## 使用方法

### 基本使用

```python
from unified_mcp_tool import UnifiedMCPTool

# 初始化工具集
async with UnifiedMCPTool() as mcp_tool:
    # 调用文件操作工具
    result = await mcp_tool.execute_tool('file_operations', {
        'operation': 'list',
        'path': '.'
    })
    
    # 调用内存优化工具
    result = await mcp_tool.execute_tool('memory_optimization', {
        'operation': 'analyze'
    })
    
    # 调用存储优化工具
    result = await mcp_tool.execute_tool('storage_optimization', {
        'operation': 'analyze',
        'directory': '需要完美合并融合的俺是其他位置移动的'
    })
```

### Coze API调用

```python
# 调用Coze API
result = await mcp_tool.execute_tool('coze_integration', {
    'operation': 'call_api',
    'endpoint': '/v1/workflows',
    'data': {
        'name': '测试工作流',
        'description': '测试Coze工作流'
    }
})
```

### 文件批量处理

```python
# 批量合并文件
result = await mcp_tool.execute_tool('batch_processing', {
    'operation': 'merge',
    'files': ['file1.txt', 'file2.txt', 'file3.txt'],
    'output_path': 'merged_file.txt'
})
```

## 部署和运行

### 直接运行

```bash
python unified_mcp_tool.py
```

### 作为模块使用

```python
from unified_mcp_tool import UnifiedMCPTool

async def main():
    async with UnifiedMCPTool() as mcp_tool:
        # 使用工具集
        pass

if __name__ == "__main__":
    asyncio.run(main())
```

### 配置集成

将`unified_mcp_tool.json`配置文件集成到你的MCP兼容系统中，即可使用所有功能模块。

## 安全特性

1. **输入验证** - 验证所有输入参数
2. **输出清理** - 清理输出数据，移除敏感信息
3. **速率限制** - 限制每分钟请求次数
4. **安全HTTP头** - 使用安全的HTTP配置
5. **自动问题分析** - 自动分析和解决问题

## 性能优化

1. **异步编程** - 使用异步IO提高性能
2. **资源管理** - 智能管理HTTP会话和资源
3. **零存储优化** - 减少不必要的文件IO
4. **内存优化** - 优化内存使用
5. **批量处理** - 支持批量操作

## 扩展和定制

### 添加新工具

1. 在`unified_mcp_tool.json`中添加工具定义
2. 在`unified_mcp_tool.py`中实现工具逻辑
3. 在`_execute_tool_internal`方法中添加工具路由

### 定制配置

修改`_config`属性来自定义工具集配置，包括API地址、安全设置、自动化选项等。

## 技术栈

- **Python 3.7+** - 主要开发语言
- **asyncio** - 异步编程支持
- **aiohttp** - 异步HTTP客户端
- **psutil** - 系统资源监控
- **shutil** - 文件操作
- **json** - 数据序列化
- **logging** - 日志记录

## 测试和验证

工具集包含完整的测试功能，运行主文件即可进行基本测试：

```bash
python unified_mcp_tool.py
```

测试将验证：
- 文件操作功能
- 内存优化功能
- 存储分析功能
- 工具初始化和配置加载

## 从7z文件提取的资源

所有从`需要完美合并融合的俺是其他位置移动的.7z`文件中提取的资源都已集成到这个统一工具集中，包括：

- Coze API文档
- DeepSeek MCP工具
- 全能MCP超工厂
- 完美MCP工具实现
- 各种配置文件和测试脚本

## 许可证

该工具集基于从7z文件中提取的内容，遵循原有许可证协议。

## 贡献

欢迎贡献代码和建议，扩展工具集功能。

## 联系方式

如有问题或建议，请通过相关渠道联系开发者。
