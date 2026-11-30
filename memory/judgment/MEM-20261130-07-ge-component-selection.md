---
id: MEM-20261130-07
type: judgment
domains: [ue-dev]
task-context: MOBA_Demo 自定义 GE Component 选型，产出 Docs/技能系统/自定义GE组件选型.md
date: 2026-11-30
status: active
keywords: GAS, GE组件, GameplayEffectComponent, GEComponent, 选型, 判断, ExecCalc, 伤害加成, Inhibit, 休眠, 被动, 阈值, 光环, 反伤, 客户端预测, 击退, RootMotionSource
effectiveness: []
---

# 技能需求是否做成自定义 GE 组件的判断顺序

## 情境
为 MOBA_Demo 四个英雄的技能逐个判断哪些适合做成自定义 GE Component。完整结论在项目文档 Docs/技能系统/自定义GE组件选型.md。

## 结论
按顺序判断，前一条命中就停：
1. 属于技能流程（位移、投射物、镜头、Spawn），而不是"挂上就生效"的效果规则 → 放在 Ability/Task/Actor 里。
2. 自带组件（Immunity、RemoveOther、TargetTags、Block/CancelAbilityTags、TargetTagRequirements）能配出来 → 不写代码。
3. 需要改别的 GE 的伤害数值（加伤、易伤、下次翻倍）→ 放进 ExecCalc，读 Tag 乘系数。
4. 需要客户端预测（击退、击飞）→ 走 CMC/RootMotionSource。Executed 只在服务器上跑。
5. 剩下的才写自定义组件。组件没有状态，运行时数据绑在委托参数上，`OnEffectRemoved` 里解绑；参考 TargetTagRequirementsGameplayEffectComponent.cpp。

## 如何应用
设计新技能或新被动、并考虑"要不要写 GE 组件"时，先过一遍这个顺序。复用价值最高的是属性阈值开关（按属性条件 Inhibit），可以同时服务被动、塔护盾和 Boss 狂暴。
