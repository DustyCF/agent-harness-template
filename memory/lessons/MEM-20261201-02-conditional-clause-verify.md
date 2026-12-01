---
id: MEM-20261201-02
type: lesson
domains: [general]
task-context: AGENTS.md 的 OpenSpec 段是条件句，我当成不适用跳过，实际工程里 OpenSpec 已在运行
date: 2026-12-01
status: active
keywords: 条件句, 前置条件, 适用性, 规范解读, openspec, 核实, 默认不适用, AGENTS.md, conditional
effectiveness: []
---

# 规范里的条件句要当场核实条件，别当成「不适用」跳过

## 情境
AGENTS.md 的 OpenSpec 段以「若你的项目采用 OpenSpec 契约层」开头。我按条件待定处理，直接跳过了。实际 `D:\EpicUnrealProjects\MOBA_Demo\openspec\` 里 `config.yaml`（`schema: spec-driven`）、`specs/`、`changes/` 都在跑，条件早就成立。核实成本是一次目录检查。

## 结论
- 条件句式的规范条目（「若…」「适用于…时」）不是可选装饰，是**待验证的前置条件**。
- 核实的典型成本是一次目录 / 配置检查，远低于误判代价（漏掉一个角色或一整条流程）。
- 条件不确定时，默认动作是**去查**，不是按「不适用」处理。

## 如何应用
读到「若…」，先回答「这个条件在本机成不成立、证据是什么」；答不上来就去查，查完再决定执不执行该条目。
