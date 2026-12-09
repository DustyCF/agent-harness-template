---
id: MEM-20261209-01
type: decision
domains: [tech-analysis]
task-context: 重做 Lyra（UE5.7 LyraStarterGame）射击与投射物 C++ 分析，产出 Docs/技能系统/Lyra射击与投射物C++分析.md
date: 2026-12-09
status: active
keywords: Lyra, 射击, hitscan, 射线命中, 投射物, projectile, 手雷, grenade, bProjectileWeapon, TargetData, ClientConfirmTargetData, LyraDamageExecution, 伤害计算, 蓝图施加, 客户端权威, MOBA_Demo
---

# Lyra 射击：客户端 hitscan、C++ 无投射物、伤害 GE 在蓝图侧

## 情境
重做 Lyra 射击/投射物 C++ 分析，产出 `MOBA_Demo/Docs/技能系统/Lyra射击与投射物C++分析.md`。
本卡取代 MEM-20261130-04：旧卡结论方向对，但指向的文档已不存在，且漏了两处关键边界。

## 结论
- 命中：开火那台机器本地射线（玩家=客户端，AI=服务器）。服务器不重算、不校验；`bIsTargetDataValid` 写死 true（LyraGameplayAbility_RangedWeapon.cpp:495）。
- `bProjectileWeapon` 是局部恒 false 变量（:497），只包住"服务器回 ClientConfirmTargetData"；改 true 只丢 hit marker，不产生投射物。
- C++ 无投射物：全工程 grep `Projectile|Grenade` 只命中 3 行、2 个文件；手雷与炸弹只在资产里（未分析蓝图）。
- C++ 链路止于 `OnRangedWeaponTargetDataReady`（BlueprintImplementableEvent，:539）；全工程 C++ 无 `ApplyGameplayEffectSpecToTarget`，伤害 GE 由蓝图施加。
- 伤害 = BaseDamage(源端 CombatSet) × 距离衰减 × 材质倍率 × 队伍许可；无护甲。`WITH_SERVER_CODE` 编辑器=1，仅打包纯客户端为 0。
- hit marker 两段式：客户端先记未确认，服务器 `ClientConfirmTargetData` 后才画 → 天生一个 RTT 延迟。
- 两个坑：`LastFireTime` 从未赋值（`SpreadRecoveryCooldownDelay` 失效）；伤害日志把正伤害取负。
- 武器每帧 Tick 由控制器上的 `ULyraWeaponStateComponent` 驱动，C++ 无创建点（资产挂的）。

## 如何应用
再问 Lyra 射击/投射物，直接读新文档第 3、4、6 节，不要重新 grep。
对 MOBA：只抄分层（Execution + AbilitySource + TargetData 带业务字段）；**别抄**客户端权威命中与"伤害在蓝图施加"；投射物要自写服务器权威实现。
