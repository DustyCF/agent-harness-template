---
id: MEM-20261226-01
type: lesson
domains: [general]
task-context: 调整手雷技能实现报告的总体思路 mermaid 图：默认横排 LR 在预览里被容器压缩得很小，用户连续要求"再大一点"和"改成竖着的走线，因为横着还是小"
date: 2026-12-26
status: active
keywords: mermaid, 竖排, 竖着走线, 竖版, 横排, 图太小, 字号太小, 看不清, 流程图, flowchart TB, flowchart LR, 图表尺寸, 放大, fontSize, useMaxWidth, init 指令, 文档插图, 宏观流程图
effectiveness: []
---

# Mermaid 图默认用竖排 TB 并显式放大，横排会被压小

## 情境
手雷技能实现报告写完初稿后，总体思路的 mermaid 图用了 `flowchart LR`（横向并排 9 个节点）。用户先要求把图调大（加 `fontSize` / `useMaxWidth: false` / 间距），但横排依然显得小，最后要求"改成竖着的走线"才解决。

## 结论
- 文档里的 Mermaid 流程图**默认用竖排 `flowchart TB`**，不要默认 `LR`：横向节点并排会被页面/预览容器按宽度压缩，字号和细节都会显得很小。
- 需要更大的图时，在代码块首行加 init 指令放大字号与间距，并关闭最大宽度压缩：
  `%%{init: {"themeVariables": {"fontSize": "20px"}, "flowchart": {"useMaxWidth": false, "htmlLabels": true, "nodeSpacing": 60, "rankSpacing": 85, "padding": 22, "diagramPadding": 24}}}%%`
- 竖排要真的变竖：把主流程节点**串成单链**自上而下排，箭头标签写步骤编号（①②③…）；子图里有节点连到外部时 mermaid 会忽略子图的 `direction TB`，别指望子图方向兜底。
- 用户说"还是小"时，优先把横向排布重排成竖排 + 放大配置，而不是继续只调字号。

## 如何应用
写或改 Markdown 报告、总结、说明文档里的 mermaid 图时检索本卡：先 TB 竖排，再按需加 init 尺寸配置；用户说"图太小 / 看不清 / 再大一点"时，先检查是不是 LR 横排导致的。
