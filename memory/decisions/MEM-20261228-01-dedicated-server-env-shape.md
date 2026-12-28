---
id: MEM-20261228-01
type: decision
domains: [ue-dev, moba-design]
task-context: add-gunner-grenade-skill 第 6 组验收（2026-12-28）：本机内存跑不动 RunUnderOneProcess=False，用户裁定不强制单/多进程，但必须保持 dedicated server 与 50-100ms
date: 2026-12-28
status: active
supersedes: MEM-20261201-01
keywords: 专用服务器, dedicated server, 联机, 网络, 服务端权威, server authority, 复制, replication, PIE, Play As Client, RunUnderOneProcess, 单进程, 多进程, 独立进程, listen server, 监听服务器, 单机, standalone, 弱网, 延迟, 50-100ms, Network Emulation, Clients Only, 日志窗口, PIEServer, MOBA_Demo
effectiveness: []
---

# MOBA_Demo 验收固定 dedicated server + ≥2 客户端 + 50-100ms，RunUnderOneProcess 不强制

## 情境
原卡 MEM-20261201-01 写了“由编辑器起专用服务器进程 / 服务端日志在专用服务器自己的日志窗口”。2026-12-28 实测 RunUnderOneProcess=False（3 个 UnrealEditor 进程）本机内存吃紧、一个客户端窗口帧数很低，用户裁定：不强行 RunUnderOneProcess=True（也不强制 False），但必须保持 dedicated server 和 50-100ms。

## 结论
1. 固定 dedicated server + 客户端：PIE 用 Play As Client，Number of Clients = 2，所有真人都是客户端，没有主机玩家；不考虑单机（Standalone）和 Listen Server，方案/调试/验收都不要按这两种形态写。
2. 进程形态不强制：`RunUnderOneProcess=False`（独立专用服务器进程 + 客户端进程）或 `True`（单进程内无窗口服务器世界 + 2 个客户端世界）都算 dedicated server；本机内存/帧率吃紧时优先 True。验收记录里写明当轮形态。
3. 常驻 50-100ms 延迟不变：Network Emulation 开启，Target = Clients Only，出/入各 Min 50 / Max 100、Loss 0；不以 0ms 结果验收。
4. 状态权威在服务端：属性/标签/队伍只在服务端写，客户端只读复制结果；调试命令/按键功能走 Server RPC。
5. 服务端日志看服务器世界输出：独立进程看专用服务器窗口/`Saved/Logs/MOBA_Demo_PIEServer.log`；单进程看主日志 `Saved/Logs/MOBA_Demo.log` 里仅服务器世界输出的 `[EFFECT]` / `[Damage]` 行（客户端世界不会输出）。ASC 是 Mixed 复制，GE 列表只有拥有者客户端可见，结算/GE 是否生效以服务端日志为准。
6. 不假设存在本地玩家（不写 GetFirstPlayerController/GetPlayerController(0)）；弱网与服务端低 Tick（10-16Hz）下倒计时用服务端计时器，不依赖帧数。

## 如何应用
- 写/改联机验收方案、PIE 调试步骤、日志排查时按上面 6 条核对。
- 看到强制要求 RunUnderOneProcess=True/False、把单进程多世界误当 Listen Server/Standalone、或 0ms 验收时，立即纠正。
- 找服务端日志：False → PIEServer.log/专用服务器窗口；True → 主日志里的 `[EFFECT]`/`[Damage]` 行。
