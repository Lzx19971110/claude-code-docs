# MCP 完全指南 - 简单易学版 🚀

> 5 分钟掌握 MCP，让 Claude Code 功能提升 10 倍

---

## 📖 目录

1. [MCP 是什么](#mcp-是什么)
2. [为什么需要 MCP](#为什么需要-mcp)
3. [安装配置](#安装配置)
4. [实战案例](#实战案例)
5. [常用 MCP 推荐](#常用-mcp-推荐)
6. [常见问题](#常见问题)

---

## MCP 是什么

### 通俗解释

**MCP** = **Model Context Protocol**（模型上下文协议）

**用生活类比**：
```
Claude Code = 你的手机（功能强大但基础）
MCP 服务器 = 手机 App（扩展各种功能）
你 = 用户（安装需要的 App）
```

**具体例子**：
```
没有 MCP:
你: "帮我看看 GitHub 上有哪些 PR"
Claude: "我访问不了 GitHub，抱歉 😞"

有 GitHub MCP:
你: "帮我看看 GitHub 上有哪些 PR"
Claude: "好的，我通过 GitHub MCP 查询..."
     "找到了 3 个未审查的 PR：
     - #123: 修复登录问题
     - #124: 添加新功能
     - #125: 性能优化"
```

---

## 为什么需要 MCP

### 核心价值

| 没有 MCP | 有 MCP |
|---------|--------|
| Claude 只能本地文件操作 | Claude 能访问外部服务 |
| 手动复制粘贴数据 | 自动获取数据 |
| 切换工具完成工作 | 一个对话搞定一切 |
| 功能固定 | 功能无限扩展 |

### 实际场景

**场景 1: 代码审查**
```bash
# 没有 MCP
1. 打开浏览器 → GitHub
2. 复制 PR 内容
3. 粘贴到 Claude
4. 等待分析
5. 重复步骤 2-4

# 有 GitHub MCP
"帮我审查 PR #123"
→ Claude 自动获取 PR 内容
→ 自动分析代码
→ 给出改进建议
```

**场景 2: 数据分析**
```bash
# 没有 MCP
1. 手动导出数据库
2. 保存为 CSV
3. 上传到 Claude
4. 分析

# 有 PostgreSQL MCP
"查询用户表中最近注册的 10 个用户"
→ Claude 自动连接数据库
→ 执行查询
→ 返回结果
```

---

## 安装配置

### 步骤 1: 检查当前状态

```bash
# 查看是否已配置 MCP
/mcp

# 如果显示 "No MCP servers configured"
# 说明还没有配置，继续下一步
```

### 步骤 2: 选择 MCP 服务器

**新手推荐（3 个必装）**:

| 服务器 | 功能 | 难度 |
|--------|------|------|
| **GitHub MCP** | GitHub 操作 | ⭐ 简单 |
| **Filesystem MCP** | 文件系统访问 | ⭐ 简单 |
| **Google Drive MCP** | 云文件访问 | ⭐⭐ 中等 |

### 步骤 3: 安装 MCP 服务器

#### 方式 A: 使用 CLI（推荐）

```bash
# 1. 安装 GitHub MCP
claude mcp install github

# 2. 配置 GitHub Token
# 先去 GitHub 生成 Token: https://github.com/settings/tokens
# 权限选择: repo (完整仓库访问权限)
claude mcp config github set-token YOUR_GITHUB_TOKEN

# 3. 验证安装
/mcp
# 应该看到 GitHub MCP 已启用
```

#### 方式 B: 手动配置

**1. 创建配置文件**
```bash
# Windows 用户目录
mkdir %USERPROFILE%\.claude
notepad %USERPROFILE%\.claude\mcp.json
```

**2. 编辑配置文件**
```json
{
  "github": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-github"],
    "env": {
      "GITHUB_TOKEN": "你的 GitHub Token"
    }
  }
}
```

**3. 重启 Claude Code**

### 步骤 4: 验证安装

```bash
# 查看 MCP 状态
/mcp

# 应该看到类似输出：
# ✅ GitHub MCP (已连接)
```

---

## 实战案例

### 案例 1: GitHub PR 管理

**场景**: 你想快速了解项目的 PR 状态

**对话**:
```
你: 帮我查看 claude-code-docs 仓库的所有 PR

Claude: 好的，我来查询...

✓ 找到 1 个 PR:
  #1: 初始提交
  状态: Open
  作者: Lzx19971110
  创建时间: 2 小时前

需要我审查这个 PR 吗？
```

**后台发生的**:
```javascript
Claude 调用: /mcp__github__list_prs
→ GitHub MCP 连接到 GitHub API
→ 获取 PR 列表
→ 返回给 Claude
→ Claude 整理成人类语言
```

### 案例 2: Notion 文档查询

**场景**: 你想在 Notion 中查找项目文档

**安装 Notion MCP**:
```bash
# 1. 安装
claude mcp install notion

# 2. 配置 API Key
# 去 https://www.notion.so/my-integrations 创建集成
claude mcp config notion set-token YOUR_NOTION_TOKEN

# 3. 配置数据库 ID
claude mcp config notion set-database-id YOUR_DATABASE_ID
```

**使用**:
```
你: 在 Notion 中查找所有包含 "API" 的页面

Claude: 好的，我来搜索...

✓ 找到 3 个页面:
  1. API 设计文档
  2. RESTful API 规范
  3. API 测试指南

需要我打开哪个页面？
```

### 案例 3: 数据库查询

**场景**: 直接查询 PostgreSQL 数据库

**安装 PostgreSQL MCP**:
```bash
# 1. 安装
claude mcp install postgres

# 2. 配置连接信息
claude mcp config postgres set-url "postgresql://user:pass@localhost:5432/dbname"
```

**使用**:
```
你: 查询用户表中最近注册的 5 个用户

Claude: 执行查询...

✓ 结果:
  1. 张三 - 2026-01-13
  2. 李四 - 2026-01-12
  3. 王五 - 2026-01-11
  4. 赵六 - 2026-01-10
  5. 孙七 - 2026-01-09
```

---

## 常用 MCP 推荐

### 🎯 开发必备

#### 1. GitHub MCP ⭐⭐⭐⭐⭐

**功能**:
- 查看/创建/关闭 PR
- 管理 Issues
- 查看代码提交
- 发布 Release

**安装**:
```bash
claude mcp install github
claude mcp config github set-token YOUR_TOKEN
```

**使用场景**:
```
"帮我审查 PR #123"
"创建一个新 Issue：修复登录 Bug"
"查看 main 分支的最新提交"
```

**GitHub Token 生成**:
1. 访问: https://github.com/settings/tokens
2. 点击 "Generate new token" → "Generate new token (classic)"
3. 勾选权限: `repo` (完整仓库访问)
4. 点击 "Generate token"
5. 复制 token（只显示一次！）

#### 2. Filesystem MCP ⭐⭐⭐⭐⭐

**功能**:
- 访问任意目录文件
- 跨项目操作
- 批量文件处理

**安装**:
```bash
# 已内置，无需安装
```

**配置**:
```json
{
  "filesystem": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-filesystem", "D:\\projects"]
  }
}
```

**使用场景**:
```
"读取 D:/projects/other-project/README.md"
"备份当前目录到 D:/backup/"
```

#### 3. Git MCP ⭐⭐⭐⭐

**功能**:
- 查看 Git 历史
- 管理分支
- 查看差异

**安装**:
```bash
claude mcp install git
```

**使用场景**:
```
"查看最近 10 次提交"
"比较 feature 分支和 main 分支的差异"
```

---

### 📊 数据处理

#### 4. PostgreSQL MCP ⭐⭐⭐⭐

**功能**:
- 执行 SQL 查询
- 查看表结构
- 数据分析

**安装**:
```bash
claude mcp install postgres
claude mcp config postgres set-url "postgresql://user:pass@host:5432/db"
```

#### 5. SQLite MCP ⭐⭐⭐

**功能**:
- 轻量级数据库查询
- 本地数据文件操作

**安装**:
```bash
claude mcp install sqlite
claude mcp config sqlite set-path "path/to/database.db"
```

---

### 🌐 云服务

#### 6. Google Drive MCP ⭐⭐⭐⭐

**功能**:
- 访问 Google Drive 文件
- 下载/上传文件
- 搜索文档

**安装**:
```bash
# 1. 安装
claude mcp install gdrive

# 2. 配置 OAuth（首次使用会弹出浏览器）
claude mcp config gdrive auth
```

#### 7. Slack MCP ⭐⭐⭐

**功能**:
- 读取频道消息
- 发送消息
- 搜索历史记录

**安装**:
```bash
claude mcp install slack
claude mcp config slack set-token YOUR_SLACK_TOKEN
```

---

### 🛠️ 实用工具

#### 8. Weather MCP ⭐⭐⭐

**功能**:
- 查询天气
- 天气预报

**安装**:
```bash
claude mcp install weather
claude mcp config weather set-api-key YOUR_WEATHER_API_KEY
```

**使用**:
```
"北京今天天气怎么样？"
"明天会下雨吗？"
```

#### 9. Email MCP ⭐⭐⭐

**功能**:
- 发送邮件
- 读取邮件（部分支持）

**安装**:
```bash
claude mcp install email
claude mcp config email set-smtp "smtp://user:pass@smtp.gmail.com:587"
```

---

## 常见问题

### Q1: MCP 安装失败怎么办？

**问题**: `Error: Cannot find module '@modelcontextprotocol/server-xxx'`

**解决**:
```bash
# 1. 检查网络连接
ping github.com

# 2. 手动安装 npm 包
npm install -g @modelcontextprotocol/server-github

# 3. 使用 npx 强制重新下载
claude mcp install github --force
```

---

### Q2: Token 配置后还是提示未授权？

**问题**: `Error: Unauthorized (401)`

**解决**:
```bash
# 1. 验证 Token 是否正确
# GitHub Token 通常以 ghp_ 开头

# 2. 检查 Token 权限
# GitHub Token 必须包含 repo 权限

# 3. 重新生成 Token
# 去 GitHub 设置页面删除旧 Token
# 重新生成并配置

# 4. 测试 Token
curl -H "Authorization: token YOUR_TOKEN" https://api.github.com/user
# 应该返回你的用户信息
```

---

### Q3: MCP 连接超时？

**问题**: `Error: Request timeout`

**解决**:
```bash
# 1. 检查网络代理
# 如果使用代理，需要配置
claude mcp config set-proxy http://127.0.0.1:7890

# 2. 增加 MCP 超时时间
claude mcp config set-timeout 30000

# 3. 检查防火墙设置
# 确保允许 Node.js 访问网络
```

---

### Q4: 如何查看已安装的 MCP？

```bash
# 方法 1: 使用命令
/mcp

# 方法 2: 查看配置文件
# Windows
notepad %USERPROFILE%\.claude\mcp.json

# Mac/Linux
cat ~/.claude/mcp.json
```

---

### Q5: 如何卸载 MCP？

```bash
# 卸载特定 MCP
claude mcp uninstall github

# 清除所有 MCP 配置
claude mcp clear-all
```

---

### Q6: MCP 会消耗我的 API 额度吗？

**回答**:
- ✅ MCP 调用本身**不消耗** Claude API 额度
- ✅ MCP 服务器运行在**本地**（你的电脑）
- ⚠️ 部分 MCP 调用外部 API 可能产生费用
  - 例如：OpenAI API、Anthropic API
  - 免费的 MCP: GitHub、Git、Filesystem、PostgreSQL

---

### Q7: MCP 安全吗？

**回答**:
- ✅ 官方 MCP 服务器经过审核
- ✅ 开源代码可审查
- ✅ Token 存储在本地，不会上传
- ⚠️ 不要安装来源不明的 MCP
- ⚠️ 定期更新 MCP 服务器

**安全建议**:
```bash
# 1. 只安装官方或知名 MCP
# 2. 查看 MCP 源代码
# 3. 使用最小权限原则
# 4. 定期轮换 Token
# 5. 不要在公共仓库提交 Token
```

---

### Q8: 可以创建自己的 MCP 吗？

**回答**: ✅ 可以！

**简单示例**:
```javascript
// my-mcp-server.js
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';

const server = new Server({
  name: "my-mcp-server",
  version: "1.0.0"
});

// 添加工具
server.setRequestHandler("tools/list", async () => ({
  tools: [{
    name: "hello",
    description: "打招呼",
    inputSchema: {
      type: "object",
      properties: {
        name: { type: "string" }
      }
    }
  }]
}));

// 启动服务器
const transport = new StdioServerTransport();
await server.connect(transport);
```

**配置**:
```json
{
  "my-mcp": {
    "command": "node",
    "args": ["my-mcp-server.js"]
  }
}
```

---

## 进阶技巧

### 技巧 1: MCP 组合使用

**场景**: 从 GitHub 下载代码 → 保存到本地 → 分析

```
你: 从 GitHub 下载 claude-code-docs 仓库
    保存到 D:/projects/
    然后分析代码结构

Claude:
1. ✅ 使用 GitHub MCP 克隆仓库
2. ✅ 使用 Filesystem MCP 保存到本地
3. ✅ 分析代码结构
4. ✅ 生成报告

✓ 完成！仓库已保存到 D:/projects/claude-code-docs
  代码结构分析：
  - 主要文件: 1 个
  - 文档完整性: 100%
```

---

### 技巧 2: 自动化工作流

**场景**: 每天早上自动汇报

```
你: 创建一个斜杠命令 /daily-report
    查看今天的：
    1. GitHub PR 状态
    2. 日程安排（从 Google Calendar）
    3. 待办事项（从 Notion）

Claude: 好的，我创建这个命令...

# .claude/commands/daily-report.md
---
description: 每日汇报
---

生成今日汇报：
1. GitHub PR: !`mcp__github__list_prs`
2. 今日日程: !`mcp__gcalendar__today`
3. 待办事项: !`mcp__notion__todos`

整理成 Markdown 格式。
```

**使用**:
```bash
/daily-report
```

---

### 技巧 3: MCP 性能优化

**问题**: MCP 响应慢

**优化**:
```bash
# 1. 使用本地 MCP 而非远程
# ✅ 本地: Filesystem, Git, SQLite
# ⚠️ 远程: GitHub API, Slack API

# 2. 启用缓存
claude mcp config set-cache true

# 3. 限制并发请求数
claude mcp config set-concurrency 5

# 4. 使用更快的 MCP
# 例如：用 SQLite 代替 PostgreSQL（本地场景）
```

---

## 资源汇总

### 官方资源

- **MCP 官方文档**: https://modelcontextprotocol.io
- **MCP SDK GitHub**: https://github.com/modelcontextprotocol/python-sdk
- **MCP 服务器集合**: https://github.com/modelcontextprotocol/servers
- **Claude Code 文档**: https://code.claude.com/docs/en/mcp

### 社区资源

- **MCP 市场**: https://mcpmarket.com
- **MCP 排行榜**: https://mcpmarket.com/leaderboards
- **Reddit 社区**: https://reddit.com/r/mcp
- **Discord 社区**: https://discord.gg/mcp

### 学习路径

```
第 1 周: 安装 3 个基础 MCP
  ✅ GitHub MCP
  ✅ Filesystem MCP
  ✅ Git MCP

第 2 周: 学习 MCP 组合使用
  ✅ 创建工作流
  ✅ 自定义斜杠命令

第 3 周: 探索高级 MCP
  ✅ PostgreSQL MCP
  ✅ Notion MCP
  ✅ Google Drive MCP

第 4 周: 创建自己的 MCP
  ✅ 学习 MCP SDK
  ✅ 开发简单服务器
  ✅ 发布到社区
```

---

## 快速参考

### 常用命令

```bash
# MCP 管理
/mcp                           # 查看状态
claude mcp install <name>      # 安装
claude mcp uninstall <name>    # 卸载
claude mcp list                # 列出所有

# 配置管理
claude mcp config <name> set-key VALUE
claude mcp config <name> get-key
claude mcp config <name> delete

# 故障排除
claude mcp doctor              # 健康检查
claude mcp logs                # 查看日志
claude mcp reset               # 重置配置
```

### Token 生成速查

**GitHub**:
```
https://github.com/settings/tokens
→ Generate new token (classic)
→ 勾选 repo
→ Generate
```

**Notion**:
```
https://www.notion.so/my-integrations
→ New integration
→ 复制 Internal Integration Token
```

**Slack**:
```
https://api.slack.com/apps
→ Create New App
→ OAuth Tokens & Permissions
→ 复制 Bot User OAuth Token
```

---

## 总结

### MCP 核心理念

```
简单: 安装一行命令，配置一个 Token
强大: 连接无限服务，扩展无限可能
安全: 本地运行，开源透明
免费: 大部分 MCP 完全免费
```

### 新手建议

1. **从简单开始**: GitHub MCP → Filesystem MCP
2. **逐步扩展**: 每周学习 1-2 个 MCP
3. **实战应用**: 在实际项目中使用 MCP
4. **社区参与**: 分享你的 MCP 经验
5. **持续学习**: MCP 生态快速发展

---

**恭喜！你已经掌握了 MCP 的核心知识！** 🎉

现在去安装你的第一个 MCP，开始享受增强版 Claude Code 吧！

---

**更新日期**: 2026-01-13
**文档版本**: v1.0
**作者**: Claude Code 社区

**下一步**: 推荐 [MCP 官方服务器集合](https://github.com/modelcontextprotocol/servers) 寻找更多 MCP！
