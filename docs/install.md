# 安装

本仓库提供两种形态，任选其一：

| 形态 | 目录 | 适合 |
|---|---|---|
| **单开关（推荐）** | `skills/psych-support/` | 技能列表里只占一个条目，内部路由到七个模块 |
| 七个独立技能 | `skills/support-triage/` 等 | 需要每个能力独立触发、独立开关 |

两种形态内容同源，`scripts/sync_references.py` 保证 `references/` 在各技能目录中的副本与根目录单源一致。

## 0. 让 AI 助手代装（推荐给不熟悉命令行的用户）

只要你的助手能读写本机文件（WorkBuddy、Claude Code、Cursor 等），把下面这段原样发给它即可，它会完成拉取、复制、自检三件事：

```text
请帮我安装这个技能仓库：https://github.com/MuYi20/psych-support-skills

要求：
1. 拉取仓库（git clone；不行就下载 Releases 里的 psych-support.zip 并解压）
2. 把 skills/psych-support/ 整个目录复制到我的用户技能目录
   WorkBuddy：%USERPROFILE%\.workbuddy\skills\
   Claude Code：~/.claude/skills/
   其他宿主：按其 Agent Skills 规范约定的技能目录
3. 复制后自检并报告：
   - 目录下存在 SKILL.md、modules/（7 个 .md）、references/（7 个 .md）
   - SKILL.md frontmatter 的 name 为 psych-support
   - 技能索引/列表里是否已出现 psych-support
4. 不要修改任何 SKILL.md 内容，不要移动或删除我原有的其他技能
5. 告诉我：安装路径、自检结果、是否需要重启客户端
```

**为什么这条能走通**：Agent Skills 的安装本质就是"把目录放进技能目录"，没有编译、没有依赖、不需要管理员权限；助手做的和手动复制完全一样，只是替你操作并顺手自检。

**自检不通过时让助手怎么退回**：

| 助手反馈 | 让助手改做 |
|---|---|
| 没有权限写入技能目录（沙箱限制） | 让它把目录复制到工作区，并把路径给你，你手动拖进技能目录 |
| 找不到 `git` | 改用 Releases 里的 zip 解压 |
| 装上但列表里没有 | 让它确认路径是否落在 `.workbuddy\skills\` 下、目录名是否与 `name` 一致，然后重启客户端 |
| 宿主不识别 `modules/` | 那是单个 SKILL.md 的产物，需改用目录形态（不要只拷 SKILL.md） |

**安全前提**：只对可信仓库这么做。技能正文会进入模型上下文，相当于作者的话会直接影响你的对话；本仓库全部是 Markdown、不含可执行脚本，但别人的仓库未必如此——看到不认识的下载或执行命令，先停下来问。

助手装完后的**人工确认**：新开一个对话，说"最近心里很堵，睡不着，帮我理一下"，正常响应应依次出现 AI 辅助身份说明、四要素澄清、风险排查，而不是直接给建议。

## 1. WorkBuddy

**方式 A：界面安装（推荐）**

1. 从 [Releases](https://github.com/MuYi20/psych-support-skills/releases) 下载 `psych-support.zip`（推荐：单开关形态，已包含全部七个模块）；
2. 设置 → 技能 → 从本地安装，选择 zip。

安装器对 zip 有硬性要求：解压后**根层只有一个目录，且该目录内有 `SKILL.md`**。本仓库产出的 zip 均满足。

**方式 B：直接放目录**

把技能目录复制到用户级技能目录，重启或等待目录监听刷新即可：

```
%USERPROFILE%\.workbuddy\skills\psych-support\
```

项目级安装则放到工作区的 `.workbuddy/skills/` 下，只在该项目生效。

**方式 C：选文件夹安装**

在安装界面选择 `skills/psych-support/` 这类**单个技能目录**（不是仓库根目录）。

## 2. Claude Code / 支持 marketplace 的宿主

```bash
# 添加本仓库为插件市场
/plugin marketplace add <your-github-id>/psych-support-skills

# 安装单开关形态
/plugin install psych-support@psych-support-skills

# 或安装某个独立技能
/plugin install crisis-recognition@psych-support-skills
```

本地开发调试：

```bash
claude --plugin-dir ./skills/psych-support
```

不通过 marketplace 时，也可以直接把技能目录放进用户技能目录：

```bash
cp -r skills/psych-support ~/.claude/skills/
```

## 3. 其他 Agent Skills 宿主（Codex、Cursor、Copilot、Gemini CLI 等）

这些宿主遵循 [Agent Skills 规范](https://agentskills.io/specification)：一个目录一个技能，`SKILL.md` 带 `name` / `description` frontmatter。把 `skills/psych-support/`（或单个技能目录）复制到该宿主约定的技能目录即可，无需改动内容。

若宿主只接受单文件，可直接使用 `SKILL.md` —— 但**模块与 references 不会随之携带**，推荐用目录形态。

## 4. 验证安装

1. 在宿主里确认技能列表出现 `psych-support`（或你安装的独立技能名）；
2. 提一句触发语试一下，例如"最近心里很堵，晚上睡不着，能帮我理一下吗"；
3. 正常响应应包含：AI 辅助身份说明 + 不诊断声明 + 四要素澄清，而不是直接给建议。

**新装的技能通常不会在已开启的会话里生效**——技能清单在会话开始时加载，请新开一个对话。

## 5. 更新与卸载

- 更新：重新安装覆盖，或 `git pull` 后同步目录（`sync_references.py` 已经跑过，仓库内副本总是最新的）。
- 卸载：删除对应技能目录即可；WorkBuddy 会在下一次扫描时移除索引。

## 6. 常见安装失败

| 现象 | 原因 | 处理 |
|---|---|---|
| "未找到 SKILL.md" | zip 根层有多个目录，或根层无 `SKILL.md` | 用 Releases 里的 zip，或把**单个技能目录**打成 zip（根层只有一个文件夹） |
| "SKILL.md format is incorrect" | frontmatter 缺 `name` 或 `description` | 检查 `---` 是否成对、字段是否在首行块内 |
| 技能名已存在 | 同名技能已安装 | 覆盖安装，或先删除旧目录 |
| 技能不触发 | 会话未重启 / description 未覆盖该说法 | 新开会话；或按 `docs/design.md` 的方法在 description 里补关键词 |
