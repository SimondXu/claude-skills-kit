# 安装与验证

## 1. 准备

确认使用的是公司允许的 **Claude Code**。在 Claude Code 中输入 `/status` 查看配置来源。组织管理的策略优先。通过获准渠道取得配置包，在提交目录和待评测环境之外解压。无需把个人 GitHub 登录信息带到另一台电脑。

在终端进入包含 `install.py` 和 `claude/` 的目录。检查脚本与预览清单。安装需 Python 3.9 或以上，不需要 pip、管理员权限或网络。已有 Claude Code 账号、模型和权限保持不变。

<a id="scope"></a>
## 2. 选择安装范围

**仅用于一个作者工作区** 时，建议用 `--target` 指向该工作区的 `.claude` 目录。把示例路径替换为实际位置，确保它在正式提交目录之外。若项目要求目录内容完全固定，选择专用作者账号下的用户级安装。

```sh
python3 install.py --target "/path/to/author-workspace/.claude"
python3 install.py --target "/path/to/author-workspace/.claude" --apply
python3 install.py --target "/path/to/author-workspace/.claude" --check
```

**用户级安装** 适合空白的专用作者账号。它会影响该用户的所有 Claude Code 项目。若同一台机器也运行独立评测，确保评测运行环境不会读取作者配置。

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

在目标作者工作区启动新的 Claude Code 会话。输入 `/` 查找 `threejs-realism`、`deterministic-simulation` 和 `webgen-benchmark-authoring`。试用下列只读请求。

```text
/webgen-benchmark-authoring inspect
仅列出当前目录有证据支持的要求和缺失材料。没有正式材料时说明未知项，不执行命令或写文件。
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

安装完成后不依赖原压缩包。升级时先将新版本装到另一个空目录，比较差异。移除时仅处理当时清单中由本次安装新增且未修改的文件。请保留已有的全局配置、账号目录和其他人的修改，切勿整体删除 `.claude`。

维护者可以在包根目录运行 `python3 -B -m unittest discover -s tests -v`。测试使用临时目录。
