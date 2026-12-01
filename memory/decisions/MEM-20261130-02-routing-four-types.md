---
id: MEM-20261130-02
type: decision
domains: [general]
task-context: 本地化 harness-router 的路由表，替换模板占位符
date: 2026-11-30
status: active
keywords: 路由表, routing table, 任务分型, domains 词表, 四型, moba-design, ue-dev, tech-analysis, general, subagents
effectiveness:
  - {date: 2026-12-01, task: harness 原理讲解与子代理分派判据落地, verdict: helpful, note: "subagents 字段是负向证据（本类优先派谁），不等于候选全集；据字段反推判据漏掉字段外的 openspec-writer，见 MEM-20261201-01"}
---

# 路由表定为四型，domains 与分型同名，跨型经验归 general

## 情境
模板给的四型（game-design / domain-dev / domain-analysis / general）与实际工作不符：主线是 UE + GAS + UnrealSharp 实现，与"查原因、追源码、压性能"混在一起会互相污染；且当时记忆库 0 张卡，改名零成本，有卡后再改要批量迁移 frontmatter 与索引。

## 结论
- 四型：`moba-design`（玩法/技能机制/数值/体验）、`ue-dev`（实现/修 bug/重构/编译）、`tech-analysis`（源码追踪/性能/弱网/方案对比/外部调研）、`general`（兜底）。
- domains 词表 = 分型名 + `general`，不另造映射；跨类型的经验一律写 `general`。
- `skills` 字段只填"该类任务一开工就必须加载"的技能；本机暂时为空，不硬塞 openspec（会让每个开发任务被提案流程拦住）。
- 新增本机扩展字段 `subagents`，与该类任务优先派发的子 agent 对应；同时须在 `harness-router/SKILL.md` 第 2 步声明该字段，否则读表时会漏掉。
- `exclusions` 是负向指针：设计型排除"实现"，开发/分析型排除"design-methodology"。

## 如何应用
新任务先按四型分型；分不清就走 general 并说明依据。以后要改分型或域名，先确认库里有多少张卡需要跟着迁移，再动手。
