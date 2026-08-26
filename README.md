# agent-harness-template

用户级 Agent Harness 模板：让 AI 不再每次从迷宫入口出发。

基于千水《为什么游戏设计师需要搭建自己的 harness》（[原博客](https://indienova.com/u/1000water/blogread/38843) · [原视频](https://www.bilibili.com/video/BV16Xbm6VEzd/?share_source=copy_web&vd_source=b44f7feaca55d7f5e88214d7f8a829d6) · [作者 Steam 页](https://store.steampowered.com/curator/37765503)）的思想搭建的用户级 harness 模板，部署于 `~/.agents/`，跨项目、跨工具生效。**公开模板**：不含任何个人记忆与个人配置，克隆后按你的习惯填充即可。

## 结构

| 路径 | 职责 |
|---|---|
| `AGENTS.md` | 规范层：跨工具强制规则（含 Harness Workflow 与"回答后 TAH 判定"）|
| `atoms/primitives/` | 十个认知原语定义（模式识别 / 因果推理 / 心理模拟 / …）|
| `atoms/design/` | 十颗派生设计原子（原语 × 技法；铁律：一颗原子只含一个原语）|
| `skills/harness-router/` | 任务开始：分型 → 路由 → 记忆检索（retrieve.py 双轨：BM25 + 可选向量）→ 上下文包 |
| `skills/harness-retro/` | 任务结束：回顾 → 起草记忆卡 → 人工门控 → 入库一条龙 |
| `memory/constitution.md` | 设计宪法（≤10 条 always-on 裁决标准，模板）|
| `memory/profile.md` | 用户画像（always-on 注入，占位模板）|
| `memory/INDEX.md` | 记忆主索引（两级检索入口，空表模板）|
| `memory/{judgment,lessons,decisions,preferences}/` | 四类记忆卡（空骨架，随 harness-retro 写入）|

## 采用到你的机器

1. **把本仓库克隆为 `~/.agents`**：将本地工作空间命名为 `.agents`，放在用户主目录下（macOS/Linux 为 `~/.agents`；Windows 为 `C:\Users\<你的用户名>\.agents`）。如此命名后，本仓库的 `AGENTS.md` 即成为唯一的用户级规范源（见下文「唯一规范源」）。若 `~/.agents` 已存在其他来源的 skills，可合并进该目录——本仓库只含 harness 专属文件，不冲突
2. 按你的领域改写 `AGENTS.md` 中的 `<尖括号>` 占位；按你的偏好填充 `memory/profile.md`
3. 重建检索索引（`.index.jsonl` 不入库，可再生）：

   ```
   python skills/harness-router/scripts/retrieve.py --rebuild
   ```

4. 完成。记忆骨架、原子库、技能、规范全部就位，之后随使用逐步积累你自己的记忆卡。

## 唯一规范源：让本仓库的 AGENTS.md 成为唯一的用户级指令

主流 Agent CLI 都支持"用户级指令文件"，在会话开始时把内容嵌入上下文。若每个工具各维护一份完整规则副本，会累积两类成本：

- **上下文冗余**：同一套规则被每个工具分别嵌入，工具越多、被嵌入次数越多，挤占检索预算与上下文窗口；
- **规则漂移**：规则分散在多处，改一处漏一处，工具间行为逐渐不一致。

本仓库的设计原则是**单一规范源（Single Source of Truth）**：本仓库的 `AGENTS.md` 是唯一权威的用户级指令；其余所有 CLI 的指令文件只保留一个指向 `~/.agents/AGENTS.md` 的薄存根，不复制任何规则内容。改动规则时只改这一处，所有工具立即一致。

### 落地三步

1. **把本仓库克隆为 `~/.agents`**（即把本地工作空间命名为 `.agents`，放在用户主目录下；Windows 为 `C:\Users\<你的用户名>\.agents`），让本仓库的 `AGENTS.md` 成为唯一规范源；
2. **其余 CLI 的指令文件一律改为薄存根**：每个文件只写"以 `~/.agents/AGENTS.md` 为唯一规范，冲突时以它为准"，不复制规则内容（仓库 `AGENTS.md` 的「全局指令归属」一节已内置该约定）；
3. **技能资源同理**：各工具的技能根指向 `~/.agents/skills`（如 OpenCode 的 `skills.paths`），或建立 symlink / junction 链接，绝不复制技能内容。

> 收益：**检索效率最大化**——规则只存在一处、只被索引一次；**上下文嵌入最小化**——每个工具只读取一行存根，而不是整份规则副本。

### 主流 CLI 工具的指令文件常用位置

| 工具 | 用户级指令文件（常用位置） | 处理方式 |
|---|---|---|
| **Claude Code** | `~/.claude/CLAUDE.md` | 内容改为指向 `~/.agents/AGENTS.md` 的存根 |
| **OpenAI Codex** | `~/.codex/AGENTS.md` | 内容改为指向 `~/.agents/AGENTS.md` 的存根 |
| **GitHub Copilot CLI** | `~/.copilot/instructions/*.instructions.md`（如 `global-collaboration.instructions.md`）| 内容改为存根；仓库级为 `.github/instructions/` |
| **OpenCode** | `~/.config/opencode/AGENTS.md`（`OPENCODE_CONFIG_DIR`）| 内容改为存根；技能根用 `skills.paths` 指向 `~/.agents/skills` |
| **ZCode（智谱）** | `~/.zcode/` | 配置目录随版本演进（v2 在 `~/.zcode/v2/`），指令/规则机制以官方文档为准 |
| **CodeBuddy（腾讯云代码助手）** | `~/.codebuddy/rules/*.mdc` | 放一条"以 `~/.agents/AGENTS.md` 为准"的规则（.mdc 格式）|
| **Cursor** | `~/.cursor/rules/*.mdc`（全局）/ `.cursor/rules/`（项目）| 放一条指向规则 |
| **Windsurf** | `~/.windsurf/rules/`（全局）/ `.windsurf/rules/`（项目）| 放一条指向规则 |
| **Cline** | `~/.clinerules/`（全局）/ `.clinerules/`（项目）| 放一条指向规则 |
| **Roo Code** | `~/.roo/rules/`（全局）/ `.roo/rules/`（项目）| 放一条指向规则 |
| **Gemini CLI** | `~/.gemini/GEMINI.md`（全局）/ `.gemini/GEMINI.md`（项目）| 内容改为指向 `~/.agents/AGENTS.md` 的存根 |

> 注：表格为常用默认位置，各工具版本更新可能调整，以官方文档为准。目标始终一致——**一份规范、处处生效**。

## Harness 工作流（摘自 AGENTS.md）

- 任务开始先 `harness-router`：判定任务类型 → 从记忆库检索相关经验 → 选择技能与原子 → 透明呈现上下文包
- 任务结束走"回答后 TAH 判定"：命中触发即提议 `harness-retro`，回顾会话、起草记忆卡，经人工门控后入库
- 记忆卡只经 harness-retro 人工门控写入；只追加不删除，过时卡以 superseded-by 取代
- 检查点（task-open 卡）在阶段边界产出，任务完成时关闭并同步 INDEX
- 详见 `AGENTS.md` 的 Harness Workflow 节

## 与个人版的关系

本仓库是脱敏后的公开模板（不含个人记忆/画像/机器路径）。作者个人的私有版在此基础上多一份个人记忆库与领域定制，不对外公开。使用本模板产生的记忆属于你自己，可自由维护在你的私有仓库。

## 鸣谢

- 千水《为什么游戏设计师需要搭建自己的 harness》—— 本 harness 的设计思想来源（[原博客](https://indienova.com/u/1000water/blogread/38843) · [原视频](https://www.bilibili.com/video/BV16Xbm6VEzd/?share_source=copy_web&vd_source=b44f7feaca55d7f5e88214d7f8a829d6) · [作者 Steam 页](https://store.steampowered.com/curator/37765503)）
- OpenSpec —— 项目契约层：新能力/破坏性变更先提案后实现（https://github.com/Fission-AI/OpenSpec）
- Superpowers 工作流 —— 流程类技能与技能优先纪律的参考
