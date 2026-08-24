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

1. 克隆本仓库，把内容合并进 `~/.agents/`（该目录下可能已有其他来源的 skills，不冲突——本仓库只含 harness 专属文件）
2. 按你的领域改写 `AGENTS.md` 中的 `<尖括号>` 占位；按你的偏好填充 `memory/profile.md`
3. 重建检索索引（`.index.jsonl` 不入库，可再生）：

   ```
   python skills/harness-router/scripts/retrieve.py --rebuild
   ```

4. 完成。记忆骨架、原子库、技能、规范全部就位，之后随使用逐步积累你自己的记忆卡。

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
