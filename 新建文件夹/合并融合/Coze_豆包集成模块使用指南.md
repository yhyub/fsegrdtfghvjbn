# Coze和豆包集成模块使用指南

## 1. 模块概述

Coze和豆包集成模块是一个完整的先调用后转换工具，用于同时访问Coze和豆包的所有资源。该模块实现了以下功能：

- 同时访问Coze和豆包的所有官方资源
- 支持调用Coze资源库中的插件、工作流、对话流、知识库、卡片、提示词和数据库
- 支持调用Coze创建的插件和智能体
- 支持调用豆包的回答记录和智能体
- 提供完整的API接口和统一的MCP工具配置
- 支持在Trae CN软件中添加自定义工具
- 支持添加Coze官方资源库中的完整内容

## 2. 安装与配置

### 2.1 环境要求

- Python 3.8+
- requests库

### 2.2 安装依赖

```bash
pip install requests
```

### 2.3 配置文件

在使用模块之前，需要配置API密钥和相关参数。可以通过以下方式配置：

```python
config = {
    'apis': {
        'coze': {
            'base_url': 'https://api.coze.com',
            'token': 'your_coze_token',
            'space_id': 'your_space_id'
        },
        'doubao': {
            'base_url': 'https://api.doubao.com',
            'api_key': 'your_doubao_api_key',
            'secret_key': 'your_doubao_secret_key'
        }
    },
    'output_paths': {
        'called_data': './output/called-data',
        'converted_tools': './output/converted-tools',
        'final_package': './output/final-package'
    }
}
```

## 3. 模块使用

### 3.1 初始化模块

```python
from modules.coze_doubao_integrated import initialize

initialize(config)
```

### 3.2 执行集成流程

```python
from modules.coze_doubao_integrated import execute

# 执行完整的集成流程
params = {
    'command': 'execute_integration',
    'phase': 'all',  # 可选值：call, analyze, convert, package, all
    'sources': ['coze_resources', 'coze_plugins', 'doubao_agents'],  # 可选，None表示所有源
    'output_format': 'all'  # 输出格式
}

result = execute(params, config)
```

### 3.3 调用特定资源

```python
# 调用Coze资源库中的插件
params = {
    'command': 'call_specific_resource',
    'source_type': 'coze_resource',
    'resource_type': 'plugin'  # 可选值：plugin, workflow, conversation_flow, knowledge_base, card, prompt, database
}

result = execute(params, config)

# 调用特定Coze插件
params = {
    'command': 'call_specific_resource',
    'source_type': 'coze_plugin',
    'resource_id': 'plugin_id'
}

# 调用特定豆包智能体
params = {
    'command': 'call_specific_resource',
    'source_type': 'doubao_agent',
    'resource_id': 'agent_id'
}

### 3.4 构建集成工具

```python
params = {
    'command': 'build_integrated_tool',
    'include_features': ['coze_resources', 'doubao_agents'],  # 要包含的功能列表
    'security_level': 'medium'  # 安全级别：high, medium, low
}

## 4. 输出结果

### 4.1 调用结果

集成模块会将调用结果保存到指定的输出目录中：

- `called_data/`: 保存所有调用的数据
  - `call-results.json`: 完整的调用结果
  - `call-coze_resources.json`: Coze资源调用结果
  - `call-coze_plugins.json`: Coze插件调用结果
  - `call-coze_workflows.json`: Coze工作流调用结果
  - `call-coze_agents.json`: Coze智能体调用结果
  - `call-doubao_agents.json`: 豆包智能体调用结果
  - `call-doubao_records.json`: 豆包回答记录调用结果

### 4.2 转换结果

- `converted_tools/`: 保存转换后的MCP工具

### 4.3 最终包

- `final_package/`: 保存最终的打包结果
  - `coze_doubao_integrated_mcp.json`: 集成MCP配置文件
  - `api_docs.json`: 统一API文档
  - `install.py`: 安装脚本
  - `packages.json`: 打包信息

## 5. 在Trae CN中使用

### 5.1 添加自定义工具

1. 在Trae CN软件中，点击"添加自定义工具"
2. 选择"从文件导入"
3. 选择生成的`coze_doubao_integrated_mcp.json`文件
4. 点击"确认"完成添加

### 5.2 调用工具

在Trae CN的聊天界面中，输入以下命令调用工具：

```
/coze_doubao_integrated execute_integration phase=all sources=["coze_resources", "doubao_agents"]
```

## 6. Coze资源库访问

### 6.1 访问Coze资源库

集成模块支持访问Coze资源库中的所有资源，包括：

- 插件
- 工作流
- 对话流
- 知识库
- 卡片
- 提示词
- 数据库

### 6.2 资源库URL

可以通过以下URL访问Coze资源库：

```
https://www.coze.cn/
```

在首页选择【工作空间】→【资源库】，右上角点击新建【资源】→【工作流】，然后输入工作流名称和描述。

## 7. API参考

### 7.1 统一API端点

集成模块提供了统一的API接口，用于访问Coze和豆包的所有资源：

- `GET /api/resources/all`: 获取所有Coze和豆包资源
- `GET /api/coze/{resource_type}`: 获取特定类型的Coze资源
- `GET /api/doubao/agents`: 获取豆包智能体列表
- `GET /api/doubao/records`: 获取豆包回答记录

### 7.2 API示例

```python
import requests

# 获取所有资源
response = requests.get('http://localhost:5000/api/resources/all')

# 获取Coze插件列表
response = requests.get('http://localhost:5000/api/coze/plugin')

# 获取豆包智能体列表
response = requests.get('http://localhost:5000/api/doubao/agents')
```

## 8. 安全注意事项

1. 保护API密钥：不要将API密钥泄露给他人
2. 限制API调用频率：避免过度频繁调用API，以免被封禁
3. 遵守服务条款：使用Coze和豆包API时，遵守其服务条款和使用政策
4. 数据保护：妥善处理获取的数据，尤其是敏感信息

## 9. 故障排除

### 9.1 API调用失败

- 检查API密钥是否正确
- 检查API端点是否正确
- 检查网络连接是否正常
- 检查是否超出API调用限制

### 9.2 模块初始化失败

- 检查Python版本是否符合要求
- 检查依赖库是否安装正确
- 检查配置文件是否格式正确

### 9.3 Trae CN导入失败

- 检查MCP配置文件是否格式正确
- 检查Trae CN版本是否支持该工具
- 检查是否有足够的权限

## 10. 版本更新

### 10.1 版本历史

- v1.0.0: 初始版本，支持Coze和豆包API的完整集成

### 10.2 更新方法

1. 下载最新版本的模块文件
2. 替换旧版本的模块文件
3. 重启Trae CN软件

## 11. 联系方式

如有任何问题或建议，请联系：

- 邮箱：support@example.com
- 文档：https://example.com/docs/coze-doubao-integrated
- GitHub：https://github.com/example/coze-doubao-integrated

## 12. 许可证

本模块采用MIT许可证，详见LICENSE文件。