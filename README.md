# Claude Skills Kit

一套可按项目或用户安装的 Claude Code 配置，覆盖代码审查、调试、前端设计、浏览器测试、3D 仿真和交互评测。包含一份 [CLAUDE.md](claude/CLAUDE.md)、17 个 Skills、8 个 Agents、离线安装器，以及一份可运行的本地浏览器检查示例。

**[中文安装说明 →](INSTALL.md)**　适用于 macOS、Linux 和 Windows。在 GitHub 仓库页面选择 **Code → Download ZIP**，解压后在含有 `install.py` 的目录运行。安装器只依赖 Python 3.9+ 标准库。

```sh
python3 install.py
python3 install.py --apply
python3 install.py --check
```

第一条仅预览。默认写入当前用户的 `~/.claude`，已有不同内容时停止。保留现有全局指令可为三条命令都加上 `--skip-instructions`。只想在一个项目中使用时，请先看[指定目录安装](INSTALL.md#scope)。

## 第一次使用

在目标项目中打开新的 Claude Code 会话，按需选择一条命令。

**审查代码**

```text
/code-reviewer
只读审查当前改动。按严重程度列出可复现的问题、对应代码位置和需要补的测试。
```

**验证界面**

```text
/webapp-testing
用本地浏览器走一遍主要操作，检查错误恢复和键盘操作。分别报告已验证和未验证的行为。
```

**检查 3D 场景**

```text
/threejs-realism
比较主视角、近景和运动画面，指出最影响真实感的问题，先给建议。
```

也可以指定角色，例如「让 principal-architect 只读分析模块边界，再让 test-log-analyzer 根据现有日志归纳失败原因。」

## Skills

| 使用方式 | 名称 | 适用场景 |
| --- | --- | --- |
| 自动匹配或手动 | webapp-testing、diagnosing-bugs、code-reviewer | 浏览器验证、定位问题、只读代码审查 |
| 自动匹配或手动 | frontend-design、impeccable | 设计方向、已有页面的细节打磨 |
| 仅手动 | codebase-design、grill-me、write-dev-spec、fix | 模块划分、需求澄清、技术说明、定向修复静态检查 |
| 仅手动 | ui-ux-pro-max、emil-design-eng、animate、review-animations、break-ui | 控件、交互动效、极端状态 |
| 自动匹配或手动 | [threejs-realism](claude/skills/threejs-realism/SKILL.md) | 真实尺度、光照、材质、接触和同机位复查 |
| 自动匹配或手动 | [deterministic-simulation](claude/skills/deterministic-simulation/SKILL.md) | 输入回放、碰撞、状态和重置 |
| 仅手动 | [interactive-benchmark-authoring](claude/skills/interactive-benchmark-authoring/SKILL.md) | 为交互应用设计评测任务、参考实现与验收标准。[附覆盖表示例](claude/skills/interactive-benchmark-authoring/coverage.md) |

## Agents

| 角色 | 可用工具与职责 |
| --- | --- |
| implementation-engineer | 读取、编辑、写入和 Bash，在约定范围内实现和验证 |
| test-log-analyzer | 读取和 Bash，执行已授权的检查并归纳失败。Bash 具备写入能力 |
| visual-reviewer | 只读查看实际画面，指出具体区域和可复核的问题 |
| simulation-reviewer | 只读检查运动、碰撞、输入、附着和复位 |
| benchmark-auditor | 只读交叉检查题面、测试、评分依据与交付边界 |
| principal-architect | 只读分析跨模块决策和并行分工 |
| root-cause-investigator | 只读分析故障机制与证据缺口 |
| performance-engineer | 只读分析性能记录，提出可区分原因的测量方案 |

所有角色使用 `model: inherit`。六个只读角色仅声明 Read、Glob 和 Grep 工具。请按实际环境配置工具权限。

## 来源与边界

- `frontend-design` 随包提供 Anthropic 官方插件 1.1.1 中的技能文件和 [Apache 2.0 许可](claude/skills/frontend-design/LICENSE.txt)。[上游仓库](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design)。普通使用无需另装同名插件。
- 其余同名技能为此包独立编写的轻量工作流。未捆绑第三方完整插件、设计数据库、命令集或自动化钩子。浏览器示例针对本地验证重写。
- 安装包不含凭据、模型账号、MCP、Hooks 或 `settings.json`。安装不会更改组织管理配置。离线只指安装过程，Claude 服务和项目依赖由使用环境提供。
- 制作评测任务时，请隔离作者配置和被测环境。请勿将敏感信息提交到公开仓库、Issue 或 PR。
