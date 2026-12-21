# 安装与验证

## 1. 准备

请先准备好 **Claude Code**。在 Claude Code 中输入 `/status` 查看配置来源。组织管理的策略优先。将配置包解压到项目目录之外。

在终端进入包含 `install.py` 和 `claude/` 的目录。检查脚本与预览清单。安装需 Python 3.9 或以上，不需要 pip、管理员权限或网络。已有 Claude Code 账号、模型和权限保持不变。

<a id="scope"></a>
## 2. 选择安装范围

**仅用于一个项目** 时，用 `--target` 指向该项目的 `.claude` 目录。把示例路径替换为实际位置。若不希望改动项目文件，可选择用户级安装。

```sh
python3 install.py --target "/path/to/project/.claude"
python3 install.py --target "/path/to/project/.claude" --apply
python3 install.py --target "/path/to/project/.claude" --check
```

**用户级安装** 适合在多个项目中复用同一套配置。它会影响该用户的所有 Claude Code 项目。若同一台机器也运行独立评测，确保评测运行环境不会读取作者配置。

macOS / Linux

```sh
python3 --version
python3 install.py
python3 install.py --apply
python3 install.py --check
```

Windows PowerShell

```powershell
py -3 --version
py -3 install.py
py -3 install.py --apply
py -3 install.py --check
```

若系统使用 `python` 命令，确认版本后替换命令前缀。安装器默认目标为当前用户主目录下的 `.claude`。自定义配置目录需要显式传入 `--target`。每次预览、写入和校验请使用相同的范围参数。

## 3. 解读预览和冲突

- `WOULD COPY` 表示缺失，`UNCHANGED` 表示内容一致。仅 `--apply` 写入，成功的新增项标记为 `COPIED`。保留这份清单以便日后移除。
- 如果只与已有 `CLAUDE.md` 冲突，给预览、安装和校验都加上 `--skip-instructions`。需要的规则可以自行比较后合并。
- 如果已有同名 Agent 或 Skill 且内容不同，安装器会在预检时停止。已有同名技能目录缺文件或有额外文件也会停止。不要删除原配置来强行安装。可先装到独立空目录，再比较差异、选择性复制需要的文件。已启用同名插件时注意避免重复。
- 如果发生磁盘或权限故障，已新增的文件可能保留。检查清单和实际目录后再继续。安装器不执行自动删除、回滚或升级。
- 如需手动安装，将 `claude/CLAUDE.md` 放到目标配置目录，逐个复制所需的完整技能目录至 `skills/`、角色文件至 `agents/`。保留相对路径和许可文件。不要覆盖已有文件。

## 4. 在 Claude Code 中验证

`--check` 逐文件比较内容，全部一致时退出码为 0。它只验证文件，无法判断平台策略、模型权限或自动调用效果。

在目标项目启动新的 Claude Code 会话。输入 `/` 查找 `code-reviewer`、`webapp-testing` 和 `threejs-realism`。试用下列只读请求。

```text
/code-reviewer
只读审查当前改动。如果没有改动，请说明情况并停止。
```

再试「请用 principal-architect 只读审阅这个目录的模块边界，报告依据，不要修改文件」。若找不到配置，核对工作目录、同名技能、组织设置和当前版本。可参考 [Claude Code 设置](https://code.claude.com/docs/en/settings)、[Skills](https://code.claude.com/docs/en/skills) 和 [Subagents](https://code.claude.com/docs/en/sub-agents)。

## 5. 可选的浏览器检查

只有运行浏览器示例才需要已获准的 Python Playwright 和 Chromium。先确认项目是否提供正式测试入口；正式验收使用项目入口。下面的示例用于可信的本机测试页，要求页面已有一个可见的精确文本。将地址、文本、输出路径换成实际值。

```sh
python3 claude/skills/webapp-testing/examples/local_smoke.py --help
python3 claude/skills/webapp-testing/examples/local_smoke.py http://127.0.0.1:8123/ "Ready" frame.png
```

输出文件必须是新文件。示例尝试拦截其他来源的 HTTP 请求，不能替代网络隔离。截图后请实际打开图片检查。页面出现文本无法证明 3D 渲染正确。

## 6. 维护和移除

安装完成后不依赖原压缩包。升级整套配置时，先将新版本装到另一个空目录，比较差异。

**只更新全局指令** 时，先备份当前的 `~/.claude/CLAUDE.md`。可在新版包根目录用 VS Code 对比两个文件，左侧为新版，右侧为已安装版本。自定义安装请替换右侧路径。

```sh
code --diff "claude/CLAUDE.md" "$HOME/.claude/CLAUDE.md"
```

没有 `code` 命令时，可在编辑器中手动比较。将需要的规则合并到右侧的本地配置文件，保留已有定制和组织要求。新版默认用中文回复，可在第一节调整。避免把个人规则写回公开仓库。

手动合并后，`--check` 会将定制文件列为 `DIFFERENT`。若其余组件已安装，可用 `python3 install.py --check --skip-instructions` 单独检查 Skills 和 Agents。重新开启会话后检查全局指令是否载入。

移除时仅处理当时清单中由本次安装新增且未修改的文件。请保留已有的全局配置、账号目录和其他人的修改，切勿整体删除 `.claude`。

维护者可以在包根目录运行 `python3 -B -m unittest discover -s tests -v`。测试使用临时目录。
