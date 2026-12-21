# Claude WebGen Kit

给 Claude Code 作者工作区使用的便携配置。包含一份 [CLAUDE.md](claude/CLAUDE.md)、17 个 Skills、8 个 Agents、离线安装器，以及一份可运行的本地浏览器检查示例。

**[中文安装说明 →](INSTALL.md)**　适用于 macOS、Linux 和 Windows。用公司允许的渠道取得 ZIP，解压后在含有 `install.py` 的目录运行。安装器只依赖 Python 3.9+ 标准库。

```sh
python3 install.py
python3 install.py --apply
python3 install.py --check
```

第一条仅预览。默认写入当前用户的 `~/.claude`，已有不同内容时停止。保留现有全局指令可为三条命令都加上 `--skip-instructions`。只想在一个作者工作区使用时，请先看[指定目录安装](INSTALL.md#scope)。

## 第一次使用

在公司批准的作者工作区打开新会话。一次只做一个阶段，以下三条可以分开使用。

```text
/webgen-benchmark-authoring inspect
只读检查正式说明、模板和已有文件。列出保护范围、依赖、验收命令和待确认事项。先不要修改。
```

```text
/threejs-realism
检查当前场景的主视角、接触部位近景和运动过程。用实际画面指出最影响真实感的三处问题，先给建议。
```

```text
/deterministic-simulation
检查相同输入在不同渲染节奏下能否得到一致结果，重点看碰撞拒绝、中途重置和快速连续输入。
```

独立评审时，可以直接要求 Claude 使用指定角色。例如「让 visual-reviewer 只读检查这组截图，再让 simulation-reviewer 独立核对运动规则。按证据汇总，不改代码。」

## Skills

| 使用方式 | 名称 | 适用场景 |
| --- | --- | --- |
| 自动匹配或手动 | [threejs-realism](claude/skills/threejs-realism/SKILL.md) | 真实尺度、光照、材质、接触和同机位复查 |
| 自动匹配或手动 | [deterministic-simulation](claude/skills/deterministic-simulation/SKILL.md) | 输入回放、碰撞、状态和重置 |
| 仅手动 | [webgen-benchmark-authoring](claude/skills/webgen-benchmark-authoring/SKILL.md) | 先核对内部权威材料，再按阶段编题、制作参考实现和验收。[附覆盖表示例](claude/skills/webgen-benchmark-authoring/coverage.md) |
| 自动匹配或手动 | frontend-design、impeccable | 设计方向、已有页面的细节打磨 |
| 自动匹配或手动 | webapp-testing、diagnosing-bugs、code-reviewer | 浏览器验证、定位问题、只读代码审查 |
| 仅手动 | ui-ux-pro-max、emil-design-eng、animate、review-animations、break-ui | 控件、交互动效、极端状态 |
| 仅手动 | codebase-design、grill-me、write-dev-spec、fix | 模块划分、需求澄清、技术说明、定向修复静态检查 |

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

所有角色使用 `model: inherit`。六个只读角色仅声明 Read、Glob 和 Grep 工具。提示词中的限制不能替代公司权限策略。

## 来源与边界

- `frontend-design` 随包提供 Anthropic 官方插件 1.1.1 中的技能文件和 [Apache 2.0 许可](claude/skills/frontend-design/LICENSE.txt)。[上游仓库](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design)。普通使用无需另装同名插件。
- 其余同名技能为此包独立编写的轻量工作流。未捆绑第三方完整插件、设计数据库、命令集或自动化钩子。浏览器示例针对本地验证重写。
- 不包含公司任务、内部模板、历史记录、凭据、模型账号、MCP、Hooks 或 `settings.json`。安装不会更改公司管理配置。离线只指安装过程，Claude 服务和项目依赖由使用环境提供。
- 作者配置与被测环境分开。不要把此目录、作者提示词、评分资料或参考实现放进候选输入。即使当前仓库是私有的，也不要在此维护公司材料。
