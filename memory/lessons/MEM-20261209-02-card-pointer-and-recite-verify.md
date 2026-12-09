---
id: MEM-20261209-02
type: lesson
domains: [general]
task-context: 重做 Lyra 分析时发现旧卡指向的文档已不存在，且我转述卡片内容时把派发词里的假设当成了卡片原文
date: 2026-12-09
status: active
keywords: 记忆卡, memory card, 过期, 失效链接, 文档改名, supersede, 转述, 二次引用, INDEX
---

# 卡片里的文档指针要能验证，转述卡片前先重读原文

## 情境
旧卡指向 `Docs/技能系统/Lyra投射物系统分析.md`，该文件已不存在；同时我把派发子代理提示词里的假设（"服务器 ApplyGameplayEffectSpecToTarget"）当成旧卡结论汇报了。

## 结论
- 卡片里别只写死路径：至少同时写文档标题 + 所在目录，改名后还能搜到。
- 引用或汇报卡片结论前先打开原文核对，不靠上下文里的转述。
- 卡片被证伪或指针失效 → supersede，旧卡保留并在 INDEX 标 superseded-by，不就地改历史。

## 如何应用
写卡时顺手 `Test-Path` 校验卡内路径；发现失效就在下次 retro 提 supersede。
