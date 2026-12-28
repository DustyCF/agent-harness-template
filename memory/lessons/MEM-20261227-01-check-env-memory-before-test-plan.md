---
id: MEM-20261227-01
type: lesson
domains: [ue-dev, general]
task-context: add-gunner-grenade-skill 第 6 组验收任务重排；未先查记忆库，按 PIE 默认 Listen Server 写了验收环境，被用户纠正
date: 2026-12-27
status: active
follows: MEM-20261201-01
keywords: 验收方案, 测试方案, 测试任务, 验收步骤, 测试环境, PIE, Play As Client, dedicated server, 专用服务器, listen server, 监听服务器, 单机, standalone, 常驻延迟, 50-100ms, 网络模拟, Network Emulation, 记忆卡片, harness-router, 环境约束, MOBA_Demo
effectiveness: []
---

# 动验收/测试方案前先查环境约束记忆卡，别按 PIE 默认 Listen Server 写

## 情境
add-gunner-grenade-skill 重排第 6 组验收任务时，我没有先走 harness-router 检索记忆库，直接按 UE 常见的 PIE Listen Server + 1 客户端写了环境约定。用户纠正："我目前不需要 listen server，记忆卡里没有相关内容吗"——记忆库里已有 MEM-20261201-01：MOBA_Demo 固定用 dedicated server + 客户端（Play As Client）并常驻 50-100ms 延迟，不考虑单机和 Listen Server。

## 结论
- 改验收任务 / 测试步骤 / PIE 调试流程也是实质性任务，动笔前先走 harness-router 查环境约束卡；"只改文档"不是跳过检索的理由。
- MOBA_Demo 的默认验收形态是专用服务器 + 客户端（至少两个，Play As Client），全程常驻 50-100ms 延迟，服务端日志看服务器世界输出（独立进程看专用服务器日志窗口/`PIEServer.log`，单进程看主日志的 `[EFFECT]`/`[Damage]` 行；进程形态见 MEM-20261228-01）；不要写成 Listen Server、主机玩家或单机。
- 任务清单里的环境约定要在开头统一写一次，并让 spec / proposal / design 的验证口径同步，避免只改 tasks 留矛盾。

## 如何应用
收到"重排验收任务 / 写测试步骤 / 设计 PIE 验证方案"类请求，先把 MEM-20261201-01 摆到桌面上核对，再写环境约定；看到自己写出"监听服务器""Host 玩家""单机跑一下"立即停下改正。
