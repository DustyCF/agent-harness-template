---
id: MEM-20261130-05
type: lesson
domains: [general]
task-context: 前台 use_agent 派 code-scout 做大范围源码梳理，报告中间被截断
date: 2026-11-30
status: active
keywords: 子代理, subagent, use_agent, ask_agent, 截断, truncated, 报告丢失, background, 后台派发, 追问
effectiveness:
  - {date: 2026-12-01, task: harness 原理讲解与子代理分派判据落地, verdict: unused, note: "被引用为派子代理的成本项支撑分析，本会话未派子代理，操作建议未被验证"}
---

# 预计报告很长的子代理任务要用后台派发，或者让子代理把报告写进文件

## 情境
前台 use_agent 返回的长报告被截掉了中间几节。之后想用 ask_agent 追问，报错"no background run found"，因为前台运行不能追问。

## 结论
- 前台 use_agent 的长输出会被截断，而且之后无法追问。
- 预计输出很长的子代理任务（大范围梳理、多节报告），应该用 background=true 派发，这样截断后还能用 ask_agent 补要。也可以在提示词里要求子代理把完整报告写进指定文件，只返回摘要。

## 如何应用
派发前预计报告超过约 300 行，或者有 4 节以上时：用后台派发，或者让子代理写文件。已经被截断时，不要再用 ask_agent 追前台运行，直接自己读关键源码补齐。
