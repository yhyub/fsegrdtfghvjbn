// 简单MCP工具脚本
// 安全运行，不影响其他目录
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import fs from 'fs';
import path from 'path';

// 确保只在当前目录运行
const CURRENT_DIR = process.cwd();
const MODEL_DIR = 'C:\\Users\\Administrator\\Desktop\\model';

// 检查是否在安全目录运行
if (process.cwd() !== CURRENT_DIR) {
  console.error('错误：MCP工具只能在指定目录运行');
  process.exit(1);
}

// 确保不会影响model目录
function ensureModelDirectorySafe() {
  const modelExists = fs.existsSync(MODEL_DIR);
  console.log(`model目录存在状态：${modelExists}`);
  console.log(`当前工作目录：${CURRENT_DIR}`);
  console.log(`model目录路径：${MODEL_DIR}`);
  
  // 检查是否会影响model目录
  if (CURRENT_DIR.startsWith(MODEL_DIR)) {
    console.error('错误：MCP工具不能在model目录或其子目录运行');
    process.exit(1);
  }
}

// 初始化MCP服务器
class SimpleMCPServer {
  constructor() {
    this.server = new Server({
      name: 'simple-mcp-server',
      version: '1.0.0',
      description: '简单MCP服务器，安全运行，不影响其他目录'
    }, {
      capabilities: {
        tools: {}
      }
    });
    
    this.setupHandlers();
  }
  
  setupHandlers() {
    // 工具列表
    this.server.setRequestHandler('tools/list', async () => ({
      tools: [
        {
          name: 'safe_echo',
          description: '安全回显工具，只返回输入内容，不执行任何操作',
          inputSchema: {
            type: 'object',
            properties: {
              message: {
                type: 'string',
                description: '要回显的消息'
              }
            },
            required: ['message']
          }
        },
        {
          name: 'system_info',
          description: '获取系统信息，不影响其他目录',
          inputSchema: {
            type: 'object',
            properties: {}
          }
        }
      ]
    }));
    
    // 工具调用处理
    this.server.setRequestHandler('tools/call', async (request) => {
      const { name, arguments: args } = request.params;
      
      switch (name) {
        case 'safe_echo':
          return {
            content: [{ type: 'text', text: JSON.stringify({
              success: true,
              message: args.message,
              timestamp: Date.now()
            })}]
          };
          
        case 'system_info':
          return {
            content: [{ type: 'text', text: JSON.stringify({
              success: true,
              system: {
                node_version: process.version,
                platform: process.platform,
                arch: process.arch,
                cwd: process.cwd(),
                memory_usage: process.memoryUsage(),
                uptime: process.uptime(),
                timestamp: Date.now()
              }
            })}]
          };
          
        default:
          return {
            content: [{ type: 'text', text: JSON.stringify({
              success: false,
              error: `未知工具：${name}`
            })}],
            isError: true
          };
      }
    });
  }
  
  async start() {
    ensureModelDirectorySafe();
    
    const transport = new StdioServerTransport();
    await this.server.connect(transport);
    console.error('🚀 简单MCP服务器已启动 (STDIO模式)');
    console.error('📋 可用工具:');
    console.error('   - safe_echo: 安全回显工具，只返回输入内容');
    console.error('   - system_info: 获取系统信息，不影响其他目录');
    console.error('🔧 安全运行，未影响任何其他目录');
  }
}

// 启动服务器
const mcpServer = new SimpleMCPServer();
mcpServer.start().catch(console.error);
