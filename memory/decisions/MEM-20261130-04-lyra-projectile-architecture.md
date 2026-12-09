---
id: MEM-20261130-04
type: decision
domains: [tech-analysis]
task-context: 分析 Lyra（UE5.7 LyraStarterGame）的投射物系统，产出 Docs/技能系统/Lyra投射物系统分析.md
date: 2026-11-30
status: superseded-by:MEM-20261209-01
keywords: Lyra, 投射物, 子弹, 手雷, projectile, hitscan, 射线命中, grenade, ProjectileMovement, LyraDamageExecution, RangedWeapon, 伤害计算
effectiveness:
  - {date: 2026-11-30, task: GE 组件选型文档, verdict: unused, note: 分析 GE 组件时被路由命中但与投射物无关，未使用}
  - {date: 2026-12-09, task: 重做 Lyra 射击/投射物 C++ 分析, verdict: helpful, note: 结论方向对且省了重检索；但指向文档已不存在、C++ 止于蓝图事件这层边界未写清，已由 MEM-20261209-01 取代}
---

# Lyra 没有投射物 C++ 系统：枪是射线命中，手雷是纯蓝图

> **已被 MEM-20261209-01 取代**：文档指针失效（`Lyra投射物系统分析.md` 已不存在），并补上了「C++ 链路止于蓝图事件」的边界。以下保留原文。

## 情境
用户要参考 Lyra 的投射物做法。完整分析见 MOBA_Demo/Docs/技能系统/Lyra投射物系统分析.md。

## 结论
- 枪械：ULyraGameplayAbility_RangedWeapon 由客户端本地射线命中，结果作为 TargetData 用 RPC 发给服务器。服务器不重新校验（bIsTargetDataValid 写死为 true），只回 ClientConfirmTargetData 确认 hit marker。bProjectileWeapon 写死为 false，是预留位置。
- 手雷：ShooterCore 下的 B_Grenade 是纯蓝图（AActor + ProjectileMovement），由服务器生成，靠复制同步，没有客户端预测。爆炸用 SphereOverlapActors 对范围内的 Pawn 施加 GE_Damage_Grenade。
- 两条路线共用 ULyraDamageExecution：BaseDamage × 距离衰减 × 材质倍率 × 队伍许可。衰减系数由 ULyraGameplayAbility::MakeEffectContext 塞入的 AbilitySource（武器实例）提供。

## 如何应用
再遇到"参考 Lyra 做投射物 / 子弹 / 命中"这类问题时，直接读上面那份文档，不用重新搜一遍。Lyra 里可借鉴的是"命中、数值、参数三层分开"和"Execution 不关心伤害来源"。可预测投射物和服务器校验 Lyra 都没有做，要找其他参考。
