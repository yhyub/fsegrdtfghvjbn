# Coze API 文档 MCP 工具使用指南

## 1. 项目概述

Coze API 文档 MCP 工具是一个符合 MCP 协议的工具，用于获取和解析 Coze OpenAPI 文档，兼容 Trae CN 环境。该工具集成到了 SuperMCP 统一系统中，提供了安全、高效的 Coze API 文档访问能力。

## 2. 核心功能

### 2.1 API 文档获取
- 获取完整的 Coze API 文档
- 获取特定路径的 API 文档
- 支持 HTTP 方法过滤

### 2.2 API 搜索
- 按关键词搜索 Coze API
- 支持路径、摘要、描述搜索

### 2.3 安全特性
- 命令白名单机制
- 输入验证
- 缓存机制（300秒有效期）
- 轻量化设计，占用资源少

### 2.4 自动化支持
- 支持 Trae CN 环境
- 支持 MCP 协议调用
- 支持自动化脚本调用

## 3. 系统架构

```
SuperMCP/
├── core/              # 核心模块
│   ├── mcp_server.py  # MCP服务器实现
│   └── config.py      # 配置管理
├── modules/           # 功能模块
│   └── coze_api_docs/ # Coze API文档模块
│       ├── __init__.py
│       └── main.py    # 核心功能实现
├── super_mcp_unified.py # 统一启动脚本
└── Coze_API_Docs_Usage_Guide.md # 本指南
```

## 4. 快速开始

### 4.1 启动服务器

```bash
# 在项目根目录执行
python super_mcp_unified.py --start
```

启动成功后，服务器将在 `localhost:5000` 运行。

### 4.2 停止服务器

```bash
# 在项目根目录执行
python super_mcp_unified.py --stop
```

### 4.3 查看服务器信息

```bash
# 在项目根目录执行
python super_mcp_unified.py --info
```

## 5. MCP 协议调用

### 5.1 可用命令

| 命令名称 | 描述 | 参数 |
|---------|------|------|
| `coze.get_api_docs` | 获取完整 Coze API 文档 | 无 |
| `coze.get_api_path` | 获取特定路径的 API 文档 | `path`: API 路径<br>`method`: HTTP 方法（可选，默认 get） |
| `coze.search_api` | 搜索 Coze API | `keyword`: 搜索关键词 |
| `mcp.call_tool` | 调用工具 | `id`: 工具ID<br>`params`: 工具参数 |

### 5.2 可用工具

| 工具ID | 描述 | 参数 |
|--------|------|------|
| `coze.api_documentation` | Coze API 文档工具 | `command`: 命令类型（get_docs/get_path/search_api）<br>其他参数根据命令类型而定 |

### 5.3 调用示例

#### 获取完整 API 文档

```json
{
  "jsonrpc": "2.0",
  "method": "coze.get_api_docs",
  "params": {},
  "id": 12345
}
```

#### 获取特定路径 API 文档

```json
{
  "jsonrpc": "2.0",
  "method": "coze.get_api_path",
  "params": {
    "path": "/api/v1/agent",
    "method": "get"
  },
  "id": 12345
}
```

#### 搜索 API

```json
{
  "jsonrpc": "2.0",
  "method": "coze.search_api",
  "params": {
    "keyword": "智能体"
  },
  "id": 12345
}
```

#### 通过工具调用

```json
{
  "jsonrpc": "2.0",
  "method": "mcp.call_tool",
  "params": {
    "id": "coze.api_documentation",
    "params": {
      "command": "search_api",
      "keyword": "智能体"
    }
  },
  "id": 12345
}
```

## 6. Trae CN 配置

### 6.1 mcp.json 配置

在 `C:\Users\Administrator\AppData\Roaming\Trae CN\User\mcp.json` 文件中，SuperMCP 服务器已经配置为：

```json
{
  "mcpServers": {
    "super-mcp-deepseek": {
      "command": "python",
      "args": [
        "C:\\Users\\Administrator\\Desktop\\erthhgfj\\SuperMCP\\super_mcp_unified.py",
        "--start"
      ],
      "cwd": "C:\\Users\\Administrator\\Desktop\\erthhgfj\\SuperMCP",
      "disabled": false
    }
  }
}
```

### 6.2 在 Trae CN 中使用

1. 确保 SuperMCP 服务器已启动
2. 在 Trae CN 中使用 `mcp.call_tool` 命令调用 Coze API 文档功能
3. 或直接使用 `coze.get_api_docs` 等命令

## 7. 功能扩展

### 7.1 添加新的 API 路径

编辑 `modules/coze_api_docs/main.py` 文件，在 `COZE_API_DOCS["paths"]` 字典中添加新的 API 路径定义。

### 7.2 添加新命令

1. 在 `modules/coze_api_docs/main.py` 文件中添加新的处理函数
2. 在 `execute` 函数中添加命令映射
3. 在 `core/mcp_server.py` 文件中添加对应的命令处理函数和工具定义

## 8. 性能优化

### 8.1 缓存机制

工具内置了缓存机制，缓存有效期为 300 秒。可通过修改 `modules/coze_api_docs/main.py` 中的 `_CACHE_TTL` 变量调整缓存时间。

### 8.2 资源占用

- 内存占用：约 10-20MB
- CPU 占用：低，仅在请求时运行
- 网络：无外部网络请求，完全本地运行

## 9. 安全配置

### 9.1 命令白名单

在 `core/mcp_server.py` 文件中的 `self.commands` 字典中定义了允许的命令列表。

### 9.2 输入验证

所有输入参数都经过验证，包括：
- 路径格式验证
- 关键词长度限制
- 方法类型验证

## 10. 故障排除

### 10.1 服务器无法启动

- 检查端口 5000 是否已被占用
- 检查 Python 环境是否正确
- 查看日志输出，定位错误原因

### 10.2 命令调用失败

- 检查命令名称是否正确
- 检查参数格式是否正确
- 检查服务器是否正常运行

## 11. 版本信息

- SuperMCP 版本：5.0.0
- Coze API 文档模块版本：1.0.0
- 支持的 MCP 协议版本：1.0
- 发布日期：2025-12-21

## 12. 联系方式

- 项目地址：`C:\Users\Administrator\Desktop\erthhgfj\SuperMCP`
- 文档位置：`Coze_API_Docs_Usage_Guide.md`
- 测试脚本：`test_coze_api_docs.py` 和 `test_mcp_coze_api.py`

## 13. 许可证

本项目采用 MIT 许可证，可自由使用、修改和分发。
