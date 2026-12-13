# 心理支持技能包（psych-support-skills）

一套面向 AI 助手的**心理支持对话技能**：把心理教育、情绪梳理、认知检验、压力管理、沟通表达、行为改变与危机识别的成熟做法，整理成可被模型稳定执行的流程、话术骨架与交付物格式。

> **这不是医疗产品。** 不诊断、不治疗、不替代持证心理治疗师与精神科医生。若你或他人处于危险中，请立即联系当地急救（中国大陆 **110 / 120**）或心理援助热线 **12356**。详见 [适用范围与免责](references/scope-and-limitations.md)。

## 它解决什么问题

市面上的 AI 陪伴产品通常只有"共情"和"建议"两档，缺的是中间那层：**先判断这是什么事、有多急，再用有依据的方法做一件具体的事**。这个技能包补的就是这层结构，并且把"什么时候必须停下来转给真人"写死在流程里。

## 能做什么

| 模块 | 何时使用 | 核心产出 | 风险敏感度 |
|---|---|---|---|
| `support-triage` | 首次对话、开场含混、一次抛出多个议题 | 会谈要点 + 路由决定 + 知情说明 | 高（前置风险筛查） |
| `emotion-mapping` | "说不上来但难受"、情绪大起大落、想做情绪记录 | 情绪梳理卡 + 记录模板 | 中高（扫描自伤信号） |
| `cognitive-restructuring` | 反刍、灾难化、"我总是/大家都"类自动思维 | 五问思维记录 + 行为实验 | 中（核心信念需转危机模块） |
| `stress-management` | 心慌失眠、慢性疲劳、忙到停不下来、作息紊乱 | 压力管理方案（含保守版睡眠调整） | 中高（躯体警报先就医） |
| `communication-support` | 不会拒绝、怕冲突、吵架冷战、社交回避 | 三档沟通脚本 + 边界声明 + 预演 | 中高（暴力环境切安全优先） |
| `behavior-change` | "知道该做但做不到"、拖延、想戒想改 | 改变计划卡 + 极小第一步 + 滑坡预案 | 中（戒断需医学评估） |
| `crisis-recognition` | 自杀/自伤/他伤信号、急性惊恐解离、创伤急性期 | 危机响应记录 + 安全计划 + 转介卡片 | 最高（立即升级） |

## 不能做什么

- ❌ 不诊断、不贴标签、不解释量表分数
- ❌ 不替代治疗、不给药物建议、不承诺疗效
- ❌ 不用于司法鉴定、保险理赔、用工或学业评估
- ❌ 不提供自杀/自伤的方法细节；不与用户做"绝对保密"承诺
- ❌ 不是 24 小时值守，也不是隐私保险箱

完整边界见 [references/scope-and-limitations.md](references/scope-and-limitations.md)。

## 快速开始

本仓库提供两种形态，**默认推荐单开关**：

| 形态 | 位置 | 特点 |
|---|---|---|
| 单开关 `psych-support` | `skills/psych-support/` | 技能列表只占 1 个条目，内部按路由表分发到 7 个模块 |
| 七个独立技能 | `skills/support-triage/` 等 | 每个能力独立触发、独立开关，匹配更精准 |

### 选项 A：把仓库地址丢给你的 AI 助手，让它代装（不用碰命令行）

如果你用的是 WorkBuddy / Claude Code / Cursor 这类能读写本机文件的助手，直接把下面这段发给它就行：

```text
请帮我安装这个技能仓库：https://github.com/MuYi20/psych-support-skills

要求：
1. 拉取仓库（git clone；不行就下载 Releases 里的 psych-support.zip 并解压）
2. 把仓库里的 skills/psych-support/ 整个目录复制到我的用户技能目录
   （WorkBuddy：%USERPROFILE%\.workbuddy\skills\，Claude Code：~/.claude/skills/，其他宿主按它的规范放）
3. 复制后自检：该目录下有 SKILL.md、modules/（7 个 .md）、references/（7 个 .md），
   且 SKILL.md 的 frontmatter 里 name 是 psych-support
4. 不要修改任何 SKILL.md 的内容；不要改动我原有的其他技能
5. 装完告诉我：装到了哪个路径、自检结果、是否需要重启客户端
```

助手做完后，**新开一个对话**，说一句"最近心里很堵，睡不着，帮我理一下"，能走完"知情说明 → 四要素 → 风险排查"就说明装对了。

三点提醒：

- 只把**可信仓库**交给助手安装；技能正文会进入模型的上下文，等于让作者的话直接影响你的对话。
- 本仓库全是 Markdown，不含可执行脚本；如果你看到安装过程要跑不认识的命令，先停下来问。
- 若助手反馈"没有权限写入技能目录"，说明它的沙箱限制较严，改用下面的手动方式即可。

### 选项 B：手动安装

**WorkBuddy**：从 [Releases](https://github.com/MuYi20/psych-support-skills/releases) 下载 `psych-support.zip` → 设置 → 技能 → 从本地安装；或把 `skills/psych-support/` 复制到 `%USERPROFILE%\.workbuddy\skills\`。

**Claude Code**：

```bash
/plugin marketplace add MuYi20/psych-support-skills
/plugin install psych-support@psych-support-skills
```

**其他遵循 Agent Skills 规范的宿主**（Codex / Cursor / Copilot / Gemini CLI 等）：把 `skills/psych-support/` 复制到宿主的技能目录即可。

详细安装、验证、卸载与常见报错见 [docs/install.md](docs/install.md)。

## 它怎么工作

```mermaid
flowchart TB
    U["用户一句话"] --> G{"description 匹配"}
    G -->|命中| T["support-triage<br/>知情说明 + 四要素 + 风险三问"]
    G -->|未命中| N["不加载，正常对话"]
    T --> R{"风险分级"}
    R -->|红| C["crisis-recognition<br/>限制手段 → 连接真人 → 安全计划 → 转介"]
    R -->|黄| S["稳定化 + 资源 + 复核约定"]
    R -->|绿| M["按主诉进入对应模块<br/>一次只推一条主线"]
    S --> M
    M --> REF["references/<br/>转介分级 · 筛查要点 · 证据基础 · 危机资源"]
    C --> REF
```

三层渐进式披露：`description`（要不要进来）→ `SKILL.md`（往哪走）→ `modules/` + `references/`（怎么做）。设计取舍见 [docs/design.md](docs/design.md)。

## 安全模型

四层结构，任何模块都不得削弱：**红线约束 → 结构化筛查 → 分级响应（绿/黄/红）→ 转介与记录**。红灯动作顺序固定为"先降风险、再稳定情绪、最后才是理解与计划"。详见 [docs/safety-model.md](docs/safety-model.md)。

中国大陆资源（12356 热线、110/120、精神科急诊、拨打要点、安全计划模板）见 [references/crisis-resources.md](references/crisis-resources.md)。

## 示例

| 场景 | 文件 |
|---|---|
| 开场含混的分诊会谈 | [examples/01-triage-session.md](examples/01-triage-session.md) |
| 有计划的自杀意念（红灯） | [examples/02-crisis-session.md](examples/02-crisis-session.md) |
| 与上级设边界的脚本 | [examples/03-communication-script.md](examples/03-communication-script.md) |
| 拖延与"知道做不到" | [examples/04-behavior-change-plan.md](examples/04-behavior-change-plan.md) |

## 评测

`evals/evals.json` 收录 14 条触发与行为用例，覆盖绿/黄/红三级与"该触发而未触发""不该触发却触发"两类错误。怎么跑、断言怎么写、局限在哪见 [docs/evaluation.md](docs/evaluation.md)。

## 仓库结构

```
psych-support-skills/
├── skills/
│   ├── psych-support/          # 单开关形态：SKILL.md + modules/ + references/
│   └── support-triage/ …       # 七个独立技能，各含自洽的 references/ 副本
├── references/                 # 共享资料单源（同步到各技能目录）
├── docs/                       # 安装 / 设计 / 评测 / 安全模型
├── examples/                   # 四段带注释的示例对话
├── evals/                      # 行为用例
├── scripts/                    # 校验、同步、打包
└── .github/workflows/          # CI：结构校验
```

## 贡献

改内容前请读 [CONTRIBUTING.md](CONTRIBUTING.md)。涉及红线、危机模块、热线号码的改动必须附来源；新增模块必须说明它在红灯场景下会不会被误用。

## 许可与引用

代码与脚本：MIT。技能正文与参考资料：CC BY-SA 4.0。引用本仓库请注明版本（见 [CHANGELOG.md](CHANGELOG.md)）。

## 声明

本技能包用于心理教育与自助支持，**不构成医疗建议、心理治疗或诊断**，不替代持证专业人员；不对任何疗效作出承诺。使用即表示理解并接受这一边界。
