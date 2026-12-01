---
id: MEM-20261201-03
type: lesson
domains: [general]
task-context: 用户问 agent 干活前是否会主动判断该派哪个子代理，我从路由表字段反推判据，漏掉第四个已注册代理
date: 2026-12-01
status: active
keywords: 判据, 检查表, checklist, 全集, 候选池, 结构化字段, 负向证据, subagents, 子代理, 漏角色, 反推, roster
effectiveness: []
---

# 判据要从角色全集反推，不能从某个结构化字段反推

## 情境
用户问「agent 干活前会不会主动判断该派哪个子代理」。我从 `routing-table.yaml` 的 `subagents` 字段倒推出三条判据（code-scout / search-scout / cpp-sharp），漏掉已注册的第四个 openspec-writer，用户当场指出。字段里没有它，是因为当初刻意不把 openspec 塞进每个开发任务（MEM-20261130-02），**不是因为它不该被考虑**。

## 结论
- 结构化字段（`subagents`、`skills`）表达的是「本类任务优先派谁 / 优先加载谁」，是**负向证据**：字段里没有 ≠ 不该用。
- 候选全集要取自**注册清单本身**：本机 `~/.dsh/agents/*.md` 四个代理（code-scout / search-scout / cpp-sharp / openspec-writer），逐个给触发条件与免除条件。
- 任何「该不该做 X」的判据，先列 X 的全集，再给每项一个「命中」和一个「不命中 / 免除」的例子。只写命中条件的判据必然漏角色。

## 如何应用
写判据、清单、检查表之前，先找这类东西的权威全集（注册表、枚举、目录清单），对照全集逐项写触发；如果某个角色只能靠「我想到」才出现，说明全集找错了。
分配编号 / 文件名这类**由目录状态决定**的东西，写之前重新列一次目录，别用会话早期的清单。
