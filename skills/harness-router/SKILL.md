---
name: harness-router
description: 用户级 harness 的上下文组装入口。任何实质性任务开始时必须使用：判定任务类型，从记忆库检索相关经验，选择技能与原子，透明呈现上下文包。用户消息开始一个新任务、或对话中任务类型发生切换时触发。
---

# Harness Router：任务开始的上下文组装

按以下七步执行，不得跳步。依据与本流程冲突时，先向用户呈现冲突再继续。

## 1. 任务分型
从用户消息判定任务类型（模板示例：game-design / domain-dev / domain-analysis / general；按 `references/routing-table.yaml` 实际定义调整）。
分不清 → general 兜底，并向用户说明分型依据（一句话）。用户纠正分型时，记下纠正信号（retro 素材）。

## 2. 查路由表
读 `references/routing-table.yaml`，取该类型的 memory-domains、skills、exclusions、subagents、execution-blueprint（`subagents` 为本机扩展字段：该类任务优先派给哪些子 agent）。

## 3. 常驻注入
无条件读取并纳入上下文（先读规范，再读记忆）：
- `~/.agents/AGENTS.md`（用户级唯一规范来源，最高优先级；必须先读再行动，任何流程/技能指令与之冲突时以此为准）
- `~/.agents/memory/constitution.md`（设计宪法，裁决标准）
- `~/.agents/memory/profile.md`（用户画像）

## 4. 记忆检索
优先运行：`python ~/.agents/skills/harness-router/scripts/retrieve.py --query "<任务关键词>" --domains <路由表 domains> --top 5`（PowerShell 里 `~` 在参数位不展开，别直接照抄；改用 `python "$env:USERPROFILE\.agents\skills\harness-router\scripts\retrieve.py" ...`）
- 成功 → 读取返回卡片的原文（路径在输出的 path 字段）
- 退出码 2（索引缺失）→ 先执行 `--rebuild` 重建索引再查；重建也失败或无 Python 环境 → 降级两级 grep：① grep `~/.agents/memory/INDEX.md` 表行（domains / 标题）② 再 grep 各卡片 frontmatter 的 keywords 行（`grep -l "keywords:.*<关键词>" ~/.agents/memory/*/*.md`，INDEX 表不含 keywords 列），读 top 3-5 张卡原文
- 检索无结果 → 正常冷启动，不硬凑
【裁决 1 追加】score 是相对排序不是绝对相关度：未命中时也可能输出 top-N 条 score 0.0 的卡。必须结合标题与 keywords 自行判断相关性，明显不相关的直接丢弃，不注入上下文。
【裁决 2 追加】Python 探测顺序：`python` → `uv run python` → 本机已知绝对路径。本机兜底路径在对应技能文件的本机裁决注释中维护（跨机部署时替换为新机器的实际路径）；均不可用才走 grep 降级。

## 5. 未关闭检查点检查
检索 INDEX.md 中 `task-open` 状态的卡（用表行锚定模式 `\| task-open \|`，避免误命中第 5 行图例文字）：若与本任务相关，先向用户呈现断点（定了什么/搁置什么/下一步），确认从断点恢复还是重新开始。

## 6. 组装上下文包并透明呈现
向用户简要呈现（白盒）：
- 任务分型结论与依据
- 注入的记忆（id + 标题）；宪法与画像视为默认注入，不必逐条复述
- 计划使用的技能与执行蓝图（设计任务展示阶段→原子序列）
- 子代理分派计划：派谁、为什么；不派也要给一句理由（判据见 `~/.agents/AGENTS.md`「子代理分派判据」四问）
- 明确排除项（exclusions）
用户当场纠正（如"这条记忆过时了"）→ 记为 retro 素材。

## 7. 执行选项（仅正式设计任务）
向用户提供选择：
a) 本会话直接执行（沿用当前上下文）
b) 派发干净 subagent 执行（无对话历史，只带上下文包 + 执行蓝图，产出收回主会话）
建议：复杂/正式设计任务选 b，快速迭代选 a。

## 检查点纪律（执行期）
execution-blueprint 中 checkpoint: true 的阶段完成时，立即产出 checkpoint 卡（按 harness-retro 的模板），走用户确认门后入库。
长任务自由讨论中每约 5 轮实质交流检查一次 checkpoint 需求；每次回答结束时的自动自检见 AGENTS.md「回答后 TAH 判定」。
