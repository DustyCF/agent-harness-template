---
id: MEM-20261130-01
type: decision
domains: [general]
task-context: 把 agent-harness-template 部署到 ~/.agents，并让 DSH 认出两个用户级技能
date: 2026-11-30
status: active
keywords: harness 部署, 技能根, skill root, agentsHome, DSH 用户级技能, rank 500, 单源, junction, 不复制
effectiveness:
  - {date: 2026-12-01, task: harness 原理讲解与子代理分派判据落地, verdict: helpful, note: "用于解释技能分级披露；发现漂移：文档现为 6 个技能根（多 bundled rank 600），已修订正文"}
---

# DSH 上的 harness 落位：~/.agents 单源，靠 DSH 原生扫描，不建链接不复制

## 情境
部署用户级 harness 时，模板要求"技能只存一份、各工具指向 `~/.agents/skills`"。需要确认 DSH 是否支持这种指向，否则就要建 junction 或复制。

## 结论
- DSH 原生扫描 6 个技能根，按优先级：100 `<项目>/.dsh/skills`、200 `<项目>/.agents/skills`、300 `customSkillDirs`、400 `~/.dsh/skills`、500 `~/.agents/skills`、600 `bundled`（仅配置 `Config.bundledSkillDir` 时生效；来源：安装包 `@deepseek-ai/dsh-skill-filesystem` README 与 `docs/subsystems/skills`）。
- 指令加载链：`~/.dsh/AGENTS.md` → `~/.agents/AGENTS.md` → 项目链（项目根 = 最近含 `.git` 的祖先，逐级向下，另支持 `AGENTS.local.md`）。
- 所以模板的"单源"在 DSH 上零配置达成：技能放 `~/.agents/skills/<name>/SKILL.md` 即可，**不要建 junction、不要复制**。
- 绝不要把副本放进 `~/.dsh/skills`：它排在 400，会压过 500 的正本，形成副本漂移。
- 发现是"一层深"：只认 `<根>/<名字>/SKILL.md` 与 `<根>/<名字>.md`，嵌套目录里的 `SKILL.md` 不会被扫到。

## 如何应用
新增工具时先查它的技能根表，能原生指向 `~/.agents/skills` 就不做链接。排查"技能不出现"时先看三件事：技能是否正好在根下一层、根目录是否存在（不存在不报错，只是空）、有没有同名副本占用了更高优先级的根。
