# Claude Code 斜杠命令完全指南 📚

> 快速掌握 Claude Code 的斜杠命令功能，提升开发效率

---

## 📖 目录

1. [什么是斜杠命令](#什么是斜杠命令)
2. [内置斜杠命令速查表](#内置斜杠命令速查表)
3. [自定义斜杠命令](#自定义斜杠命令)
4. [命令参数系统](#命令参数系统)
5. [高级功能](#高级功能)
6. [实战示例](#实战示例)
7. [最佳实践](#最佳实践)

---

## 什么是斜杠命令

斜杠命令（Slash Commands）是 Claude Code 的快捷指令系统，通过 `/命令名` 的方式快速执行常用操作。

### 核心优势

- **快速调用**: 无需重复输入长指令
- **参数支持**: 可传递动态参数
- **多级组织**: 项目级/用户级/插件级
- **团队共享**: 项目命令可加入版本控制

---

## 内置斜杠命令速查表

### 🎯 常用命令（Top 10）

| 命令 | 功能 | 使用场景 |
|------|------|---------|
| `/help` | 显示帮助信息 | 查看所有可用命令 |
| `/clear` | 清除对话历史 | 开始新话题 |
| `/plan` | 进入计划模式 | 复杂功能设计 |
| `/review` | 代码审查 | 提交前检查 |
| `/commit` | 创建 Git 提交 | 保存代码变更 |
| `/memory` | 编辑 CLAUDE.md | 更新项目记忆 |
| `/cost` | 显示 token 统计 | 监控使用量 |
| `/config` | 打开设置界面 | 调整配置 |
| `/todos` | 列出待办事项 | 查看任务进度 |
| `/export` | 导出对话 | 保存会话记录 |

### 📋 完整命令分类

#### 会话管理
```bash
/clear                    # 清除对话历史
/resume [session]         # 恢复会话
/rename <name>           # 重命名当前会话
/compact [instructions]  # 压缩对话
/exit                    # 退出 REPL
```

#### 配置与设置
```bash
/config              # 打开设置
/status              # 查看状态
/model               # 选择模型
/theme               # 更改主题
/permissions         # 查看权限
/privacy-settings    # 隐私设置
/vim                 # Vim 模式
```

#### 开发工作流
```bash
/plan              # 计划模式
/review            # 代码审查
/security-review   # 安全审查
/pr-comments       # PR 评论
```

#### Git 操作
```bash
/install-github-app  # 设置 GitHub Actions
```

#### 高级功能
```bash
/agents          # 管理子代理
/plugin          # 管理插件
/mcp             # 管理 MCP 服务器
/hooks           # 管理钩子
/add-dir         # 添加工作目录
/rewind          # 回溯对话
/sandbox         # 启用沙盒
```

#### 账户与统计
```bash
/login        # 切换账户
/logout       # 登出
/cost         # Token 统计
/usage        # 订阅使用量
/stats        # 可视化统计
```

#### 实用工具
```bash
/terminal-setup    # 安装快捷键
/statusline        # 状态栏设置
/doctor           # 健康检查
/bug              # 报告错误
/release-notes    # 发布说明
/context          # 上下文可视化
```

---

## 自定义斜杠命令

### 命令存储位置

```
项目级命令（团队共享）
└── .claude/commands/
    ├── optimize.md         → /optimize
    ├── deploy.md           → /deploy
    └── frontend/           → 命名空间
        └── component.md    → /component (project:frontend)

用户级命令（个人使用）
└── ~/.claude/commands/
    ├── security-review.md  → /security-review
    └── code-review.md      → /code-review

插件命令
└── my-plugin/commands/
    └── hello.md            → /my-plugin:hello
```

### 创建第一个命令

**步骤 1**: 创建命令目录
```bash
mkdir -p .claude/commands
```

**步骤 2**: 创建命令文件
```bash
# .claude/commands/optimize.md
分析以下代码的性能问题并提供优化建议：
$ARGUMENTS
```

**步骤 3**: 使用命令
```bash
> /optimize src/auth.js
```

### 命令文件结构

```markdown
---
description: 命令的简短描述
argument-hint: [可选参数提示]
allowed-tools: Read, Grep, Bash
---

这里是命令的提示词内容...

支持多行文本
和复杂指令
```

---

## 命令参数系统

### 方式 1: 捕获所有参数 `$ARGUMENTS`

**命令定义**:
```markdown
# .claude/commands/fix-issue.md
修复 GitHub Issue #$ARGUMENTS
按照我们的编码标准实现功能并添加测试。
```

**使用**:
```bash
> /fix-issue 123 high-priority
# $ARGUMENTS = "123 high-priority"
```

### 方式 2: 位置参数 `$1`, `$2`, ...

**命令定义**:
```markdown
# .claude/commands/review-pr.md
审查 PR #$1
优先级: $2
分配给: $3
```

**使用**:
```bash
> /review-pr 456 high alice
# $1 = "456"
# $2 = "high"
# $3 = "alice"
```

### 方式 3: Bash 命令执行 `!`

**命令定义**:
```markdown
---
allowed-tools: Bash(git:*), Bash(npm:*)
description: 查看项目状态
---

当前 Git 状态: !`git status`
当前分支: !`git branch --show-current`
最近提交: !`git log --oneline -5`
```

### 方式 4: 文件引用 `@`

**命令定义**:
```markdown
# .claude/commands/refactor.md
重构以下文件中的代码：
@src/utils/helpers.js

保持 API 兼容性，添加类型注解。
```

**使用**:
```bash
> /refactor
```

---

## 高级功能

### 1. Frontmatter 配置

| 字段 | 说明 | 默认值 |
|------|------|-------|
| `description` | 命令描述 | 第一行提示词 |
| `argument-hint` | 参数提示 | 无 |
| `allowed-tools` | 允许的工具列表 | 继承对话设置 |
| `model` | 指定模型 | 继承对话设置 |
| `hooks` | 执行钩子 | 无 |
| `disable-model-invocation` | 禁止 Skill 调用 | false |

**示例**:
```markdown
---
description: 部署到生产环境
argument-hint: <environment>
allowed-tools: Bash(docker:*), Bash(kubectl:*)
model: claude-3-5-sonnet-20241022
hooks:
  PreToolUse:
  - type: command
    command: "./scripts/validate.sh"
---

部署到 $ARGUMENTS 环境
```

### 2. 命令命名空间

使用子目录组织相关命令：

```
.claude/commands/
├── frontend/
│   ├── component.md   → /component (描述: frontend)
│   └── page.md        → /page (描述: frontend)
└── backend/
    ├── api.md         → /api (描述: backend)
    └── service.md     → /service (描述: backend)
```

**优先级**: 项目命令 > 用户命令 > 插件命令

### 3. 钩子系统

在命令执行前后触发自定义脚本：

```markdown
---
description: 部署并进行健康检查
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/pre-deploy-check.sh"
          once: true
  PostToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/health-check.sh"
---

部署流程：
1. 运行测试
2. 构建镜像
3. 部署到服务器
4. 验证健康状态
```

### 4. MCP 斜杠命令

MCP 服务器可以提供自定义命令：

```bash
# 格式: /mcp__<server>__<prompt>
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue "Bug" high
```

---

## 实战示例

### 示例 1: 代码审查命令

```markdown
---
description: 执行深度代码审查
argument-hint: <file-pattern>
allowed-tools: Read, Grep, Glob, Bash
---

审查以下代码模式：
$ARGUMENTS

检查清单：
✓ 安全漏洞（SQL 注入、XSS、认证缺陷）
✓ 性能问题（N+1 查询、内存泄漏）
✓ 代码风格（命名、缩进、注释）
✓ 错误处理（边界条件、异常）
✓ 可维护性（复杂度、重复代码）
✓ 测试覆盖（单元测试、集成测试）

输出格式：
1. 问题摘要
2. 严重程度（高/中/低）
3. 修复建议
4. 示例代码
```

**使用**: `/review src/auth/*.js`

### 示例 2: 部署命令

```markdown
---
description: 自动化部署流程
allowed-tools: Bash(git:*), Bash(npm:*), Bash(docker:*)
argument-hint: [environment]
---

部署到环境: ${1:-staging}

流程：
1. 检查当前分支: !`git branch --show-current`
2. 拉取最新代码: !`git pull origin main`
3. 运行测试: !`npm test`
4. 构建镜像: !`docker build -t myapp:latest .`
5. 停止旧容器: !`docker stop myapp || true`
6. 启动新容器: !`docker run -d --name myapp -p 3000:3000 myapp:latest`
7. 健康检查: !`curl -f http://localhost:3000/health || exit 1`

部署完成！
```

**使用**:
```bash
/deploy              # 默认 staging
/deploy production   # 指定环境
```

### 示例 3: 文档生成命令

```markdown
---
description: 为函数生成 JSDoc
argument-hint: <function-name>
allowed-tools: Read, Grep
---

为以下函数生成完整的 JSDoc 注释：
$ARGUMENTS

要求：
- 清晰的功能描述
- 所有 @param 标签（类型和说明）
- @returns 标签（类型和说明）
- @throws 标签（可能抛出的异常）
- 使用示例
- 相关 @see 或 @link

输出格式：
```javascript
/**
 * [功能描述]
 *
 * @param {类型} 参数名 - 参数说明
 * @returns {类型} 返回值说明
 * @throws {错误类型} 错误说明
 *
 * @example
 * // 示例代码
 * const result = functionName(args);
 */
```
```

**使用**: `/doc-generate authenticateUser`

### 示例 4: Bug 修复命令

```markdown
---
description: 修复 Bug 工作流
argument-hint: <bug-id>
---

修复 Bug #$ARGUMENTS

步骤：
1. 阅读 @docs/bugs/$ARGUMENTS.md 了解详情
2. 定位问题代码
3. 编写修复代码
4. 添加回归测试
5. 更新相关文档
6. 自我审查：符合 KISS/YAGNI 原则吗？
```

**使用**: `/fix-bug 1024`

---

## 最佳实践

### 命令设计原则

1. **简洁性**: 单一职责，一个命令做一件事
2. **描述性**: 使用清晰的 `description` 和 `argument-hint`
3. **可重用**: 使用参数增加灵活性
4. **文档化**: 在命令中包含使用说明

### 命名约定

```bash
# ✅ 好的命名
/deploy-staging
/test-unit
/refactor-auth
/security-review

# ❌ 不好的命名
/do-stuff        # 不清晰
/fix             # 太宽泛
/command1        # 无意义
```

### 斜杠命令 vs Skills

| 特性 | 斜杠命令 | Skills |
|------|---------|--------|
| **适用场景** | 快速、简单的提示词 | 复杂工作流、多步骤 |
| **文件组织** | 单个 `.md` 文件 | 多文件、目录结构 |
| **参数处理** | 简单参数替换 | 复杂逻辑、条件判断 |
| **团队协作** | 易于共享 | 需要更多配置 |
| **学习曲线** | 低 | 中等 |

**决策指南**:
- 用 **斜杠命令**: 快速调用、简单提示、单文件
- 用 **Skills**: 复杂流程、需要脚本、标准化工作流

### 常见陷阱

1. **命令冲突**: 项目级和用户级同名命令
   - **解决**: 重命名或删除其中一个

2. **权限问题**: 命令需要未授权的工具
   - **解决**: 添加 `allowed-tools` 配置

3. **参数解析错误**: 特殊字符未转义
   - **解决**: 使用引号包裹参数

4. **路径问题**: 相对路径不正确
   - **解决**: 使用绝对路径或 `~` 符号

### 调试技巧

```bash
# 1. 查看所有可用命令
/help

# 2. 检查命令是否加载
# → 在 /help 输出中查找命令名

# 3. 测试命令参数
/command-name test-params

# 4. 查看命令文件
cat .claude/commands/your-command.md

# 5. 检查文件权限
ls -la .claude/commands/
```

---

## 快速上手模板

### 模板 1: 简单提示词

```markdown
---
description: 简短描述
---

你的提示词内容...
```

### 模板 2: 带参数

```markdown
---
description: 命令描述
argument-hint: <必需参数> [可选参数]
---

处理参数: $1
可选参数: ${2:-默认值}
所有参数: $ARGUMENTS
```

### 模板 3: 完整配置

```markdown
---
description: 完整功能描述
argument-hint: <param1> <param2>
allowed-tools: Read, Grep, Glob, Bash(git:*)
model: claude-3-5-sonnet-20241022
hooks:
  PreToolUse:
  - type: command
    command: "./scripts/pre-check.sh"
---

# 命令说明

## 步骤
1. 第一步
2. 第二步

## 检查清单
- [ ] 检查项 1
- [ ] 检查项 2

执行操作: $ARGUMENTS
```

---

## 相关资源

- [官方文档 - Slash Commands](https://code.claude.com/docs/en/slash-commands)
- [官方文档 - Skills](https://code.claude.com/docs/en/skills)
- [官方文档 - Hooks](https://code.claude.com/docs/en/hooks-guide)
- [官方文档 - MCP](https://code.claude.com/docs/en/mcp)
- [Claude Code GitHub](https://github.com/anthropics/claude-code)

---

## 更新日志

- **2026-01-13**: 创建文档，涵盖核心功能和最佳实践

---

**提示**: 将此文档加入书签，随时查阅！遇到问题时，直接用 `/help` 查看实时命令列表。
