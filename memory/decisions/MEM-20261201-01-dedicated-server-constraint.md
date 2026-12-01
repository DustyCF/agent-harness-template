---
id: MEM-20261201-01
type: decision
domains: [ue-dev, moba-design]
task-context: MOBA_Demo 死亡与复活功能 1.0 的 openspec-explore 探索
date: 2026-12-01
status: active
keywords: 专用服务器, dedicated server, 联机, 网络, 服务端权威, server authority, Server RPC, 复制, replication, PIE, Play As Client, 监听服务器, listen server, 调试命令, 弱网, MOBA_Demo
effectiveness:
  - {date: 2026-12-01, task: add-death-and-respawn 清理方案修订, verdict: helpful, note: 约束清理只在服务器、验收看服务端日志}
---

# MOBA_Demo 是 dedicated server 架构，设计与验证一律按专用服务器

## 情境
死亡与复活功能的探索中，我先按 Listen Server 设计了 PIE 测试（"主机窗口是第一个玩家"），用户纠正：本项目是 dedicated server，没有主机玩家。

## 结论
1. 所有真人都是客户端，没有主机玩家。PIE 用 Play As Client 加多个玩家，由编辑器起专用服务器进程，不用 Listen Server。
2. 状态权威在服务端：属性、标签、队伍只在服务端写。客户端只读复制结果。
3. 调试命令和按键触发的开发功能，必须由客户端经 Server RPC 转到服务端执行。控制台命令默认只在输入它的客户端本地执行。
4. 服务端日志在专用服务器自己的日志窗口。ASC 用 Mixed 复制：GE 列表只对拥有者客户端可见，其他客户端只能看到标签和属性。所以"GE 是否清理干净"这类验收只能看服务端日志。
5. 代码不得假设存在本地玩家，不写 GetFirstPlayerController、GetPlayerController(0) 这类调用。
6. 要考虑弱网和服务端低 Tick（冲刺要点提到 10 到 16Hz）：倒计时用服务端计时器，不依赖帧数。

## 如何应用
- 任何涉及联机、复制、PIE 测试方案、调试命令设计的任务，先按以上六条检查方案。
- 看到"监听服务器""主机玩家""本地玩家"之类的假设，立即向用户确认是否与本约束冲突。
- 为验证设计测试方案时，默认写成"专用服务器加两个客户端"，并说明服务端日志去哪里看。
