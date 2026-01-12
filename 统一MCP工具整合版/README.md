# 统一MCP工具整合版 (Unified MCP Tool Integrated Edition)

## 项目概述

统一MCP工具整合版是一个完整的MCP工具集合，整合了所有MCP工具项目的功能，包括：

1. **核心MCP服务器** - 支持多种MCP工具的统一服务
2. **Coze集成** - Coze API文档、插件和工作流管理
3. **DeepSeek支持** - DeepSeek文件处理和API集成
4. **浏览器自动化** - 基于Chrome的浏览器自动化
5. **转换工具** - 文件夹转MCP、网页转MCP、API转MCP
6. **先调用后转换工作流** - 完整的工作流管理

## 项目结构

```
统一MCP工具整合版/
├── core/                 # 核心功能模块
│   ├── mcp_server.py     # Python MCP服务器
│   ├── mcp_server.js     # JavaScript MCP服务器
│   └── unified_config.py # 统一配置管理
├── tools/                # 各种MCP工具
│   ├── coze_integration/ # Coze集成工具
│   ├── deepseek/         # DeepSeek工具
│   ├── browser/          # 浏览器自动化工具
│   ├── converter/        # 转换工具
│   └── workflow/         # 工作流工具
├── config/               # 配置文件
│   ├── default_config.json
│   └── env.example
├── docs/                 # 文档
│   ├── installation.md
│   └── usage.md
├── scripts/              # 脚本文件
│   ├── start_all.sh
│   └── setup_env.sh
├── tests/                # 测试文件
│   ├── test_core.py
│   └── test_tools.py
├── output/               # 输出目录
├── README.md             # 项目说明
├── requirements.txt      # Python依赖
├── package.json          # JavaScript依赖
└── setup.py              # Python安装文件
```

## 技术栈

### Python
- Python 3.8+
- requests
- flask/fastapi
- asyncio
- beautifulsoup4
- playwright-python
- coze-sdk-python

### JavaScript
- Node.js 18+
- @modelcontextprotocol/sdk
- puppeteer
- cheerio
- dotenv

## 安装指南

### Python部分

```bash
pip install -r requirements.txt
```

### JavaScript部分

```bash
npm install
```

### 完整安装

```bash
# 安装所有依赖
./scripts/setup_env.sh
```

## 启动方式

### 启动核心MCP服务器

```bash
# 启动Python MCP服务器
python core/mcp_server.py

# 启动JavaScript MCP服务器
node core/mcp_server.js
```

### 启动特定工具

```bash
# 启动Coze集成工具
python tools/coze_integration/main.py

# 启动DeepSeek工具
python tools/deepseek/main.py

# 启动浏览器自动化工具
node tools/browser/main.js
```

### 启动所有服务

```bash
# 启动所有MCP服务
./scripts/start_all.sh
```

## 功能说明

### 1. 核心MCP服务器

提供统一的MCP服务，支持多种工具调用和管理。

### 2. Coze集成工具

- Coze API文档生成
- Coze插件管理
- Coze工作流导出
- Coze智能体管理

### 3. DeepSeek工具

- DeepSeek文件处理
- DeepSeek API调用
- DeepSeek模型管理

### 4. 浏览器自动化工具

- 自动登录Coze
- 自动导出Coze插件
- 自动导出Coze工作流
- 网页内容抓取

### 5. 转换工具

- 文件夹转MCP工具
- 网页转MCP工具
- API转MCP工具

### 6. 先调用后转换工作流

- 完整的工作流管理
- 自动调用资源
- 自动转换为MCP工具

## 配置管理

所有配置文件位于`config/`目录下：

- `default_config.json` - 默认配置
- `env.example` - 环境变量示例

可以通过环境变量或命令行参数覆盖默认配置。

## 输出目录

所有生成的文件和日志将保存在`output/`目录下：

- `output/logs/` - 日志文件
- `output/generated/` - 生成的MCP工具
- `output/called-data/` - 调用数据

## 测试

运行测试套件：

```bash
# 运行Python测试
pytest tests/

# 运行JavaScript测试
npm test
```

## 许可证

MIT License

## 贡献

欢迎贡献代码和建议！
