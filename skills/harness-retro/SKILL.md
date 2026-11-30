---
name: harness-retro
description: 用户级 harness 的经验沉淀出口。每次回答结束时由 AGENTS.md「回答后 TAH 判定」评估触发：设计/分析任务产出交付物、失败后重试成功、用户纠正了 agent 判断、做出高影响决策、或长任务会话将尽时，必须主动提议使用：回顾会话起草记忆卡，经用户逐张门控后入库。
---

# Harness Retro：任务结束的经验沉淀

## 触发条件（满足其一即提议）
- 设计/分析任务产出交付物
- 失败后重试成功
- 用户纠正了 agent 的判断
- 做出不可逆或高影响的决策
- 长任务会话将尽且存在未关闭 checkpoint（→ 产出新 checkpoint）

> 触发评估由 AGENTS.md「回答后 TAH 判定」在每次回答结束时强制执行：命中任一条件即加载本技能并主动提议，无需用户显式声明"执行 TAH 检查"。提议后等待用户决定；草稿与入库仍走人工门控，绝不自动写卡。

## 跳过条件
纯查询、格式微调、单文件小改动。跳过时不必说明。
同一会话刚执行过 retro 且此后无新触发 → 不重复提议。

## 流程（六步，不得跳步）

### 1. 会话回顾
本次任务：尝试了什么 → 什么失败了 → 用户纠正了什么 → 用户应用了什么判断标准。

### 2. effectiveness 回写
本次注入的记忆哪些 helpful / misleading / unused？逐张写回对应卡片 effectiveness 字段（追加一条 {date, task, verdict, note}）。
连续 ≥2 次 misleading 的卡：主动向用户提议 supersede。

### 3. 起草候选卡
每任务最多 3 张，宁缺毋滥。按四类归位（judgment/lessons/decisions/preferences），用 `../harness-router/templates/memory-card.md` 模板。
- keywords 必须含同义词（中英），保证字面检索可命中语义近邻
- 与现有卡冲突 → 起草 supersede 关系（旧卡 status 改 superseded-by 的操作在采纳后的一条龙中执行，起草期不动旧卡），不并列共存
- checkpoint 卡用 `templates/checkpoint-card.md`，一律写入 `~/.agents/memory/decisions/`（写入其他目录会被检索索引静默跳过）

### 4. 人工门控
按 `references/gate-workflow.md` 执行：逐张呈现草稿，用户 [采纳 / 修改后采纳 / 丢弃]；用户可口述补充。未过门控的草稿一律丢弃。

### 5. 入库一条龙（仅采纳的卡）
写卡片文件 → 更新 `~/.agents/memory/INDEX.md` 对应表（追加一行）→ 重建检索索引 → `git -C ~/.agents add memory && git -C ~/.agents commit -m "memory: <卡片标题>"`（memory 由外层仓库跟踪，add 范围限定 memory，不裹挟其他改动）。
【PowerShell 注意】`~` 在 PowerShell 的参数位不会展开，会被原样传给程序并报 path not found。PowerShell 里一律写绝对路径，本机照抄这三条：

```powershell
python "$env:USERPROFILE\.agents\skills\harness-router\scripts\retrieve.py" --rebuild
git -C "$env:USERPROFILE\.agents" add memory
git -C "$env:USERPROFILE\.agents" commit -m "memory: <卡片标题>"
```
【裁决追加】Python 探测顺序：`python` → `uv run python` → 本机已知绝对路径。本机兜底路径在对应技能文件的本机裁决注释中维护（跨机部署时替换为新机器的实际路径）。
四步必须连续完成，中断则回滚已完成步骤（删卡/还原 INDEX）后重来。
入库前顺手 grep 校验：INDEX 中该 id 唯一。

### 6. 无卡收场
确实没有值得沉淀的 → 明确说"本次无沉淀"并结束。这是纪律，不是失败。
若步骤 2 已回写 effectiveness，单独提交该改动（`git -C "$env:USERPROFILE\.agents" add memory` 后 `commit -m "memory: effectiveness 回写"`，路径写法见步骤 5 的 PowerShell 注意）。

## 关闭 checkpoint
任务完成时：将相关 task-open 卡 status 改为 active，正文追加"## 收束"一节写最终结论，走门控后提交。
同步更新 `~/.agents/memory/INDEX.md` 对应行的 status 列（避免幻影断点：router 靠 grep INDEX 找 task-open），并执行 `retrieve.py --rebuild`。
