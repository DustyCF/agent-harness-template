---
id: MEM-20261201-04
type: decision
domains: [ue-dev, moba-design]
task-context: MOBA_Demo add-death-and-respawn 的 openspec-explore 修订
date: 2026-12-01
status: active
keywords: 死亡清理, 清 GE, GameplayEffect 清理, KeepOnDeath, handle, 句柄, ActiveGameplayEffectHandle, 归属, 来源, instigator, 外来 GE, 装备永久增益, death cleanup, effect ownership, Lyra
effectiveness: []
---

# 死亡时 GE 按归属和来源清理，不按 AssetTags 白名单

## 情境
原方案死亡时扫描全部 GE，AssetTags 含 Effect.Lifetime.KeepOnDeath 的保留，其余清除。用户依据 Lyra 蓝图（死亡技能保存 GE handle、EndAbility 按 handle 移除）推翻了它。

## 结论
1. 自施加且要随技能消失的 GE：由仍在激活的技能持有 handle，EndAbility 时移除（C++ 基类工具，C# 技能使用）。
2. 外来 GE：死亡时按 GE Context 的 instigator ASC 清除所有不是自己施加的。
3. 冷却、成长等自施加但无技能持有的 GE 自然保留，不需要生命周期标签。
4. 后续待做：区分自施加的临时增益（技能 Buff）与永久增益（装备系统），本次不做。

## 如何应用
- 设计任何"某状态下要清哪些 GE"的规则时，先问"谁施加、谁持有 handle"，不要先加标签。
- 做装备系统时回到第 4 条，补自施加 GE 的临时/永久区分。
