# 记忆库主索引

> 检索入口（两级）：① grep 本文件表行（domains / 标题 / task-open——task-open 用表行锚定模式 `\| task-open \|`，避免误命中本图例行）② 未命中再 grep 各卡片 frontmatter 的 keywords 行（本表不含 keywords 列）。
> 纪律：写卡、更新本索引、重建检索索引（retrieve.py --rebuild）、git commit 必须一条龙完成。
> 卡片状态：active（生效）/ superseded-by:MEM-xxx（被取代）/ task-open（未关闭的检查点）。

## judgment（判断标准——特定情境下的取舍）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20261130-07 | 2026-11-30 | 技能需求是否做成自定义 GE 组件的判断顺序 | ue-dev | active |

## lessons（教训——什么做法错了、正确的是什么）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20261130-03 | 2026-11-30 | UE 编译命令从 Target.cs 推导并实跑验证 | ue-dev | active |
| MEM-20261130-05 | 2026-11-30 | 长报告子代理用后台派发或写文件，防截断 | general | active |
| MEM-20261130-06 | 2026-11-30 | GE 自带 Stacking Overflow 能实现"第 N 次命中触发"，先查源码再判断要不要写组件 | ue-dev | active |
| MEM-20261201-02 | 2026-12-01 | 规范里的条件句要当场核实条件，别当成「不适用」跳过 | general | active |
| MEM-20261201-03 | 2026-12-01 | 判据要从角色全集反推，不能从某个结构化字段反推 | general | active |
| MEM-20261209-02 | 2026-12-09 | 卡片里的文档指针要能验证，转述卡片前先重读原文 | general | active |
| MEM-20261226-01 | 2026-12-26 | Mermaid 图默认竖排 TB 并显式放大，横排会被压小 | general | active |
| MEM-20261227-01 | 2026-12-27 | 动验收/测试方案前先查环境约束记忆卡，别按 PIE 默认 Listen Server 写 | ue-dev, general | active |

## decisions（决策记录——含 checkpoint 卡）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20261130-01 | 2026-11-30 | DSH 上的 harness 落位：~/.agents 单源，靠原生扫描 | general | active |
| MEM-20261130-02 | 2026-11-30 | 路由表定为四型，domains 与分型同名 | general | active |
| MEM-20261130-04 | 2026-11-30 | Lyra 没有投射物 C++ 系统：枪是射线命中，手雷是纯蓝图 | tech-analysis | superseded-by:MEM-20261209-01 |
| MEM-20261209-01 | 2026-12-09 | Lyra 射击是客户端 hitscan、C++ 无投射物、伤害 GE 在蓝图侧 | tech-analysis | active |
| MEM-20261201-01 | 2026-12-01 | MOBA_Demo 测试固定用 dedicated server + 客户端并常驻 50-100ms 延迟，暂不考虑单机和 listen server | ue-dev, moba-design | superseded-by:MEM-20261228-01 |
| MEM-20261228-01 | 2026-12-28 | MOBA_Demo 验收固定 dedicated server + ≥2 客户端 + 50-100ms，RunUnderOneProcess 不强制 | ue-dev, moba-design | active |
| MEM-20261201-04 | 2026-12-01 | 死亡时 GE 按归属和来源清理，不按 AssetTags 白名单 | ue-dev, moba-design | active |

## preferences（协作偏好）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20261201-05 | 2026-12-01 | C++ 写工具、C# 写流程、蓝图只配变量；GameMode 只管游戏规则 | ue-dev | active |
| MEM-20261223-01 | 2026-12-23 | 总结文档要有跨模块整体宏观流程图 | general | active |
