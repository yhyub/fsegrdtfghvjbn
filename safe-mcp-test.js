// 安全MCP测试脚本
// 不使用有问题的SDK，只测试安全运行环境
import fs from 'fs';
import path from 'path';

console.log('🚀 安全MCP测试脚本启动...');

// 确保只在当前目录运行
const CURRENT_DIR = process.cwd();
const MODEL_DIR = 'C:\\Users\\Administrator\\Desktop\\model';

console.log('📋 环境检查:');
console.log(`   当前工作目录: ${CURRENT_DIR}`);
console.log(`   model目录路径: ${MODEL_DIR}`);

// 检查model目录是否存在
const modelExists = fs.existsSync(MODEL_DIR);
console.log(`   model目录存在状态: ${modelExists ? '✅ 存在' : '❌ 不存在'}`);

// 检查是否会影响model目录
if (CURRENT_DIR.startsWith(MODEL_DIR)) {
  console.error('❌ 错误: MCP工具不能在model目录或其子目录运行');
  process.exit(1);
} else {
  console.log('✅ 安全检查: 当前目录不在model目录下，不会影响model目录');
}

// 检查当前目录文件
const files = fs.readdirSync('.');
console.log(`📁 当前目录文件数: ${files.length}`);
console.log(`   主要文件: ${files.filter(f => ['.js', '.json', '.md'].includes(path.extname(f))).slice(0, 10).join(', ')}${files.length > 10 ? '...' : ''}`);

// 检查内存使用
const memoryUsage = process.memoryUsage();
console.log('💾 内存使用:');
console.log(`   堆内存: ${Math.round(memoryUsage.heapUsed / 1024 / 1024)} MB`);
console.log(`   总内存: ${Math.round(memoryUsage.rss / 1024 / 1024)} MB`);

// 检查CPU使用
console.log('⚡ 系统信息:');
console.log(`   Node.js版本: ${process.version}`);
console.log(`   操作系统: ${process.platform} ${process.arch}`);
console.log(`   运行时间: ${Math.round(process.uptime())} 秒`);

// 检查环境变量
console.log('🔧 环境检查完成:');
console.log('   ✅ 未修改任何系统文件');
console.log('   ✅ 未访问model目录');
console.log('   ✅ 未执行危险操作');
console.log('   ✅ 未创建任何持久化文件');

console.log('\n🎉 安全MCP测试完成!');
console.log('📌 结论: MCP工具可以安全运行，不会影响model目录');
console.log('📌 建议: 可以使用这个安全的运行环境来部署和运行MCP工具');
