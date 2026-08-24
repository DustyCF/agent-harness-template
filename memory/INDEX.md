# 记忆库主索引

> 检索入口（两级）：① grep 本文件表行（domains / 标题 / task-open——task-open 用表行锚定模式 `\| task-open \|`，避免误命中本图例行）② 未命中再 grep 各卡片 frontmatter 的 keywords 行（本表不含 keywords 列）。
> 纪律：写卡、更新本索引、重建检索索引（retrieve.py --rebuild）、git commit 必须一条龙完成。
> 卡片状态：active（生效）/ superseded-by:MEM-xxx（被取代）/ task-open（未关闭的检查点）。

## judgment（判断标准——特定情境下的取舍）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20260819-07 | 2026-08-19 | 框架加"领域能力"（如回合制）的取舍标尺：机制原生、配置内聚、本体论不进核心 | unreal-dev, game-design | active |
| MEM-20260824-01 | 2026-08-24 | DSH 客户端没有 __DSH_MODULES__ 全局；模块系统是 cordis 服务 ctx.modules | general | active |

## lessons（教训——什么做法错了、正确的是什么）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20260819-01 | 2026-08-19 | 子代理会话无提权能力：shell 与文件操作必须结构性分工 | general | active |
| MEM-20260819-02 | 2026-08-19 | Windows 管道输出的 Python 脚本必须强制 UTF-8 stdout；文件一律 UTF-8 无 BOM | general | active |
| MEM-20260819-04 | 2026-08-19 | DSH 技能目录热加载是 SKILL.md frontmatter 的即时验证手段 | general | active |
| MEM-20260819-05 | 2026-08-19 | git -C 对非仓库目录会向上穿透到父仓库：查嵌套状态先 Test-Path .git | general | active |
| MEM-20260819-08 | 2026-08-19 | "给框架加能力"时先核对既有 authoring 模式，别默认发明新配置载体 | unreal-dev, general | active |
| MEM-20260821-02 | 2026-08-21 | DSH 下编译 UE 5.8 的要点与 UHT 限制 | unreal-dev | active |
| MEM-20260821-04 | 2026-08-21 | 改名时区分"泛指术语"与"版本事实"，禁止全局 sed | general | active |
| MEM-20260821-05 | 2026-08-21 | 技能改名三件套：git mv 保历史 + junction 名=技能名=frontmatter name 三处一致 | general | active |
| MEM-20260823-01 | 2026-08-23 | Windows 动态保留端口段会让代理端口绑定失败：netstat 看不见、报 WSAEACCES | general | active |
| MEM-20260823-02 | 2026-08-23 | Clash Verge Rev 端口以 GUI 状态为权威：改 verge.yaml 无效，运行期可用命名管道 API 改端口 | general | active |
| MEM-20260823-03 | 2026-08-23 | git 全局 http.proxy 残留旧端口会静默断掉推送：排查 git push 失败先查代理配置 | general | active |
| MEM-20260823-04 | 2026-08-23 | UnrealSharp 热重载触发条件与插件 Glue 清理开关（SkipGlueGeneration） | unreal-dev | active |
| MEM-20260824-02 | 2026-08-24 | DSH 插件排查/打补丁操作要点：lib 产物 + 热加载 + 更新覆盖 | general | active |

## decisions（决策记录——含 checkpoint 卡）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20260819-03 | 2026-08-19 | Checkpoint：干跑中断点 @ 个人 harness v1 执行 | general | active |
| MEM-20260819-06 | 2026-08-19 | Checkpoint：TBNS 设计定稿 + OpenSpec 提案待审批 | game-design, unreal-dev | task-open |
| MEM-20260819-09 | 2026-08-19 | Checkpoint：TCS 回合制设计定稿 + 两 OpenSpec 提案待审批 | unreal-dev, game-design | task-open |
| MEM-20260821-03 | 2026-08-21 | Checkpoint：TIS v1 已实现并编译通过 @ LAC 物品库存插件 | game-design, unreal-dev | task-open |

## preferences（协作偏好）

| id | 日期 | 标题 | domains | status |
|---|---|---|---|---|
| MEM-20260821-01 | 2026-08-21 | Tirefly 家族 UE 插件的工程约定 | unreal-dev | active |
