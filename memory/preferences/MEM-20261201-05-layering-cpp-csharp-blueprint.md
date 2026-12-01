---
id: MEM-20261201-05
type: preference
domains: [ue-dev]
task-context: MOBA_Demo add-death-and-respawn 修订时用户明确分层与 GameMode 职责
date: 2026-12-01
status: active
keywords: 分层, C++ 工具, UnrealSharp, C#, 蓝图连线, 蓝图变量, GameMode 职责, 游戏规则, 编排, 技能里做流程, layering, orchestration, blueprint config
effectiveness: []
---

# C++ 写工具、C# 写流程、蓝图只配变量；GameMode 只管游戏规则

## 情境
死亡与复活原方案把九步流程全写在 C++ GameMode。用户纠正：流程应挪进技能，GameMode 只负责游戏规则。

## 结论
1. C++：底层工具函数与性能路径（冻结 Pawn、按来源清 GE、handle 登记、回满属性等）。
2. UnrealSharp C#：代替蓝图连线，负责流程编排（例如死亡技能：施加 Dead GE → 取消技能 → 清外来 GE → 等待 → 复活）。
3. 蓝图子类：只配置变量（GE 类、时长、Montage），不连逻辑。
4. GameMode：只放游戏规则（分队、出生点、Pawn 类、RestartPlayer、释放 Pawn），不放单位的状态流程与计时。

## 如何应用
设计新功能时按这四层分配职责；方案里出现"GameMode 里倒计时/施加 GE"或"蓝图里连流程"时，先停下改归属。
