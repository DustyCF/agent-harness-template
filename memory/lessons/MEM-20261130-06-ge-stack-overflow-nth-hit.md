---
id: MEM-20261130-06
type: lesson
domains: [ue-dev]
task-context: MOBA_Demo 自定义 GE Component 选型，产出 Docs/技能系统/自定义GE组件选型.md
date: 2026-11-30
status: active
keywords: GAS, GameplayEffect, 叠层, 堆叠, Stacking, Overflow, OverflowEffects, bClearStackOnOverflow, bDenyOverflowApplication, StackLimitCount, 满层触发, 第N次命中, GE组件, GEComponent, 自带功能
effectiveness: []
---

# GE 自带 Stacking Overflow 能实现"第 N 次命中触发"，先查源码再判断要不要写组件

## 情境
分析刺客普攻"叠四层，满层给 DoT"时，我先凭印象说"自带 Overflow 要到第 5 次才触发，满足不了"，建议写一个叠满层的自定义 GE 组件。写文档时核对 UE 5.7 源码后发现这个说法不准确。

## 结论
- `GameplayEffect.cpp` 中的 `HandleActiveGameplayEffectStackOverflow`（5.7 约第 3640 行）：层数已经到上限后再施加一次，就会施加 `OverflowEffects`。
- "第 N 次命中触发"的配法：`StackLimitCount = N-1`，`OverflowEffects = [触发的 GE]`，勾上 `bDenyOverflowApplication` 和 `bClearStackOnOverflow` 清空层数。
- 只有当第 N 层需要真实存在（比如 HUD 要显示 N 层）时，才需要自定义组件去绑定 `OnStackChanged`。

## 如何应用
- 判断"引擎自带的 GE 功能做不到，需要写组件"之前，先读 GameplayEffect.h/.cpp 中对应字段的处理代码，不要凭印象下结论。
- 遇到叠层、满层触发、印记引爆这类需求，先试 Overflow 配置。
