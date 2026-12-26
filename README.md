# ambitious-task-upgrader

## 目录

```text
ambitious-task-upgrader/
├── SKILL.md                 # 跨客户端通用入口
├── agents/openai.yaml       # Codex UI 元数据
├── manifest.json            # 包名、版本和文件清单
├── evals/acceptance.md      # L1/L2/L3 验收场景
├── evals/behavioral_cases.json # 结构化行为评测案例
├── scripts/validate_skill.ps1
├── scripts/release.ps1
├── CHANGELOG.md
└── LICENSE
```

## 版本

当前版本：**2.1.0**。版本遵循 SemVer：

- `MAJOR`：工作流不兼容变化；
- `MINOR`：向后兼容的新能力或新适配；
- `PATCH`：文字、示例、校验和文档修复。

## 安装

解压发布包，将含 `SKILL.md` 的目录命名为 `ambitious-task-upgrader`，放到对应的 skills 目录。请勿复制整个仓库，以免加载 `dist/_audit` 下的旧版入口。更新前将旧目录备份到 skills 目录之外。

- Codex 用户目录为 `$CODEX_HOME/skills`，未设置时使用 `~/.codex/skills`。
- Claude Code 可使用 `~/.claude/skills` 或项目内的 `.claude/skills`。

### Claude Code

Claude Code 会读取目录中的 `SKILL.md`。调用示例：

```text
/ambitious-task-upgrader
帮我做季度复盘，但我要更深版本，不是更长版本。
```

如果你的 Claude 客户端使用自定义 skills 目录，只需把 `SKILL.md` 放入该目录，并保留 frontmatter 的 `name` 和 `description`。

### Codex

Codex 会使用 `SKILL.md`；`agents/openai.yaml` 提供界面名称、默认提示词和自动调用策略。调用示例：

```text
$ambitious-task-upgrader
帮我制定客户流失分析计划，比较两种干预方案，说明如何判断值得投入。
```

### ChatGPT、Gemini、OpenCode 或其他支持 Markdown 指令的工具

把 `SKILL.md` 的完整内容作为项目级 instruction、system prompt、custom skill 或 workspace rule 导入。若工具支持目录型 skill，导入解压后含 SKILL.md 的目录；若只支持单文件，导入 `SKILL.md` 即可。

这份 skill 不依赖 MCP、网络服务、Python 包或厂商私有 API，因此同一份内容可在不同客户端复用。客户端特有的 UI 元数据只放在 `agents/openai.yaml`，不会影响其他工具。

## 科研模式

科研选题、创新性判断和论文实验设计会触发本模式。无需额外安装。示例请求如下。

> 从我提供的三篇论文中只选一个值得继续做的问题。检索最可能与它重复的工作，指出原文未证明的前提。设计能区分两种解释的最低成本实验。只有一张 24 GB 显卡和 72 GPU 小时，不能新增标注。

输出应说明已有工作覆盖了什么、哪些结论依赖源码、什么结果会改变立项决定。检索和实测取决于运行环境与授权。离线时可以提出待核实的方向。只要求摘要、翻译或润色时不附科研评审。

## 从 1.x 升级

默认在当前轮交付。信息缺失时先给带假设的可用初稿，档位仅用于内部选择分析深度。若旧客户端依赖人工审批，请明确写“先给升级版提示词，等待我确认后再执行”。结构化调用不再默认返回 `awaiting_confirmation` 或 `confirmation_skipped`。

## 第一次使用

| 请求 | 预期结果 |
|---|---|
| 帮我规划明年的产品开发 | 直接给分期路线图、取舍、资源假设和验证办法 |
| 帮我复盘利润下降的原因 | 有数据就复算，缺数据时交付可执行的拆解方案，保留未知项 |
| 只改写我的复盘提示词 | 仅交付提示词 |
| 先给回测设计，等我确认 | 输出设计后停下，修改后保留约束，确认当前版本后执行 |

行业研究会根据可用权限核对原始材料。离线时不声称核验过最新政策、市场或竞争信息。

## 适用场景

这个 skill 适合“任务本身不难，但容易做浅”的工作。它把“完成交付物”提升为“实现真正目的”，重点检查机制、原始证据、反例和验证方式。

| 场景 | 典型升级方向 |
|---|---|
| 季度或月度复盘 | 从汇总收入、成本和利润，升级为偏差归因、领先指标和预警机制 |
| 深度研究 | 从资料整理，升级为一手信源、假设树、反例和交叉验证 |
| 战略规划 | 从列建议，升级为定义赌注、可证伪假设和敏感性分析 |
| 业务诊断 | 从描述问题，升级为机制分析、异常信号和验证方案 |
| 方案设计 | 从功能清单，升级为目标、机制、约束和验收标准 |
| 风险与预警 | 从事后解释，升级为提前识别、阈值设计和历史回测 |
| 复杂决策 | 从单一模型意见，升级为红队、独立裁判和反例检查 |
| 提示词升级 | 从要求模型“像专家”，升级为要求模型执行专家的真实动作 |
| 个人工作流改进 | 从重复执行，升级为模板化、自动化和可复用机制 |

## 适用人群

- **创始人和管理者**：需要从报告和数据中发现真正的决策信号。
- **产品、运营和战略人员**：需要设计指标、机制、预警和复盘流程。
- **研究员、分析师和咨询顾问**：需要提高研究深度、证据质量和反例覆盖。
- **投资、风控、审计和法务会计人员**：需要识别异常、口径变化和下行风险。
- **AI 重度用户和提示词设计者**：希望模型执行专家真实动作，而不是模拟专家语气。
- **团队负责人和培训者**：希望建立统一的研究、诊断和决策工作流。

## 典型触发语

```text
帮我做季度复盘，但我要更深版本，不是更长版本。
不要只给建议，帮我找出背后的机制和可验证信号。
把这个提示词升级成顶尖从业者会使用的版本。
```

## 不适用场景

以下任务不应强行启动 L2/L3 全流程：

- 单点事实查询；
- 格式转换或明确的小任务；
- 用户明确只要快速草稿；
- 完全开放式的纯创意发散。

这类请求应使用 L1，直接给出最小充分交付。若用户随后明确要求“更深”，再升级档位。未独立验证时明确证据局限。

## 本地校验与发布

在 PowerShell 中运行：

```powershell
.\scripts\validate_skill.ps1
```

校验 frontmatter、名称、版本、关键工作流段落和清单文件。发布压缩包：

```powershell
.\scripts\release.ps1
```

脚本会先校验，再生成 `dist/ambitious-task-upgrader-v2.1.0.zip`。发布前建议把压缩包解压到临时目录，按 [验收场景](evals/acceptance.md) 和结构化案例完成一次 L1、L2 和 L3 验证。

Linux/macOS 可运行对应的 shell 入口：

```bash
bash scripts/validate_skill.sh
bash scripts/release.sh
```

## 发布到 GitHub/GitLab

```powershell
git init
git add .
git commit -m "release: ambitious-task-upgrader v2.1.0"
git tag v2.1.0
git remote add origin <你的仓库地址>
git push -u origin main --tags
```

随后在 GitHub Release 或 GitLab Release 中上传 `dist/ambitious-task-upgrader-v2.1.0.zip`，并把本 README 的安装段作为 release notes。没有远程仓库时，直接分发 zip 也能安装。

