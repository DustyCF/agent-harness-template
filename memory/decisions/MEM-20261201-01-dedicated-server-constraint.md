---
id: MEM-20261201-01
type: decision
domains: [ue-dev, moba-design]
task-context: MOBA_Demo 死亡与复活功能 1.0 的 openspec-explore 探索；2026-12-26 用户补充测试环境与延迟约束
date: 2026-12-01
status: superseded-by:MEM-20261228-01
keywords: 专用服务器, dedicated server, 联机, 网络, 服务端权威, server authority, Server RPC, 复制, replication, PIE, Play As Client, 监听服务器, listen server, 单机, standalone, 调试命令, 弱网, 延迟, 50-100ms, Network Emulation, 网络模拟, MOBA_Demo
effectiveness:
  - {date: 2026-12-01, task: add-death-and-respawn 清理方案修订, verdict: helpful, note: 约束清理只在服务器、验收看服务端日志}
  - {date: 2026-12-27, task: add-gunner-grenade-skill 第 6 组验收重排, verdict: helpful, note: 用户提醒后重读；按卡改为专用服务器 + 客户端并常驻 50-100ms，补看服务端日志窗口}
  - {date: 2026-12-28, task: add-gunner-grenade-skill 6.1 验收与单进程日志, verdict: helpful, note: 约束仍成立；进程形态与日志窗口按新卡放宽}
---

# MOBA_Demo 测试固定用 dedicated server + 客户端并常驻 50-100ms 延迟，暂不考虑单机和 listen server

## 情境
死亡与复活功能的探索中，我先按 Listen Server 设计了 PIE 测试（"主机窗口是第一个玩家"），用户纠正：本项目是 dedicated server，没有主机玩家。2026-12-26 用户进一步明确：测试环境完全以 dedicated server 情况下的 client 进行，暂时不考虑单机和 listen server；并且要常驻 50-100ms 延迟。

## 结论
1. 测试环境固定为 dedicated server + client：PIE 用 Play As Client 加客户端，由编辑器起专用服务器进程。暂不考虑单机（Standalone）和 Listen Server，测试方案、调试流程、验收步骤都不要按这两种形态设计。
2. 测试常驻 50-100ms 延迟：联机玩法、技能、复制相关验证都在这个延迟下做，不以 0ms 本地延迟的效果作为验收依据；设计时按有延迟考虑表现与判定（客户端预测/服务端校正、命中反馈延迟等）。
3. 所有真人都是客户端，没有主机玩家。
4. 状态权威在服务端：属性、标签、队伍只在服务端写。客户端只读复制结果。
5. 调试命令和按键触发的开发功能，必须由客户端经 Server RPC 转到服务端执行。控制台命令默认只在输入它的客户端本地执行。
6. 服务端日志在专用服务器自己的日志窗口。ASC 用 Mixed 复制：GE 列表只对拥有者客户端可见，其他客户端只能看到标签和属性。所以"GE 是否清理干净"这类验收只能看服务端日志。
7. 代码不得假设存在本地玩家，不写 GetFirstPlayerController、GetPlayerController(0) 这类调用。
8. 要考虑弱网和服务端低 Tick（冲刺要点提到 10 到 16Hz）：倒计时用服务端计时器，不依赖帧数。

## 如何应用
- 任何涉及联机、复制、PIE 测试方案、调试命令设计、验收标准设计的任务，先按以上八条检查方案。
- 看到"监听服务器""主机玩家""本地玩家""单机跑一下"之类的假设，立即按本约束纠正或向用户确认。
- 为验证设计测试方案时，默认写成"专用服务器加客户端（至少两个）"并常驻 50-100ms 延迟，同时说明服务端日志去哪里看。
