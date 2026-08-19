# TireflyAgentHarness

个人 Agent Harness：让 AI 不再每次从迷宫入口出发。

基于千水《为什么游戏设计师需要搭建自己的 harness》的思想搭建的用户级 harness，部署于 `~/.agents/`，跨项目、跨工具（DSH / Claude Code / OpenCode / Codex）生效。**私有仓库**：记忆库与用户画像随库备份，不对外分享。

## 结构

| 路径 | 职责 |
|---|---|
| `AGENTS.md` | 规范层：跨工具强制规则（含 Personal Harness Workflow 五条）|
| `atoms/primitives/` | 十个认知原语定义（模式识别 / 因果推理 / 心理模拟 / …）|
| `atoms/design/` | 十颗派生设计原子（原语 × 技法；铁律：一颗原子只含一个原语）|
| `skills/harness-router/` | 任务开始：分型 → 路由 → 记忆检索（retrieve.py 双轨：BM25 + 可选向量）→ 上下文包 |
| `skills/harness-retro/` | 任务结束：回顾 → 起草记忆卡 → 人工门控 → 入库一条龙 |
| `memory/constitution.md` | 设计宪法（≤10 条 always-on 裁决标准）|
| `memory/profile.md` | 用户画像（always-on 注入）|
| `memory/INDEX.md` | 记忆主索引（两级检索入口）|
| `memory/{judgment,lessons,decisions,preferences}/` | 四类记忆卡 |

## 恢复到新机器

1. 克隆本仓库，把内容合并进 `~/.agents/`（该目录下可能已有其他来源的 skills，不冲突——本仓库只含 harness 专属文件）
2. 重建检索索引（`.index.jsonl` 不入库，可再生）：

   ```
   python skills/harness-router/scripts/retrieve.py --rebuild
   ```

3. 完成。记忆、原子库、技能、规范全部就位。

## 记忆纪律（摘自 AGENTS.md）

- 记忆卡只经 harness-retro 人工门控写入；只追加不删除，过时卡以 superseded-by 取代
- 检查点（task-open 卡）在阶段边界产出，任务完成时关闭并同步 INDEX
- 详见 `AGENTS.md` 的 Personal Harness Workflow 节
