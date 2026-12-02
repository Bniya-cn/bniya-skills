---
name: codex-stitch-design-taste
description: "Create or review a Stitch-compatible semantic DESIGN.md using the original seven-part structure, visual descriptions, exact colors and typography, component states, responsive layouts, motion contracts, and anti-patterns. Preserve project brand, stack, facts and approved animation architecture. Local document work requires no Stitch MCP; remote generation is a separate user-authorized operation."
---

# Codex Stitch 语义设计文档

该技能输出可交给 Stitch 和开发 Agent 的语义设计合同，不把静态设计图当成已实现页面。支持新建、基于已有素材提取和有界修订；实际写文件须属于用户已授权的文档任务，已授权时直接完成，不重复询问。

## 执行顺序

1. 读取与当前任务相关的品牌、tokens、组件、技术栈、内容与动画合同。先检查目标 DESIGN.md 是否存在及工作区改动；只改授权部分，不能自动覆盖现有设计权威。
2. 从项目实际样例提取风格词汇和精确值。预设只是风格候选，旧品牌/已批准方向优先；不能因 Inter、多 accent、对称布局、原生滚动等与预设不同而强制替换。
3. 按视觉方向、色彩、字体、组件、布局、动效及反例七部分输出完整内容，语义描述与精确值并存。颜色必须有 HEX/RGBA、功能角色；字体/组件/布局必须有可实现尺寸和状态，不只堆形容词。
4. 未知事实或素材显式标记待补，不发明数字、姓名、日期、反馈或完成能力。记录每个新值是继承、用户指定还是待采纳建议。
5. 动效继承项目合同：按语义决定 reveal/scrub/interactive 等类型、生命周期、取消/销毁与响应式重建；不强制引入 Spring/Framer Motion，不强制所有卡片无限循环。保留静态、reduced-motion、print 规则和业务状态边界。
6. 核对七部分完整、精确值一致、组件各状态/断点可落实、引用可访问、现有合同未被覆盖。纯文档验收与页面/动效实际验证分开报告。

## Stitch 与宿主能力

- 本地起草或保存 DESIGN.md 无需 Google Stitch、账号或 MCP。没有远端能力时仍可完整交付本地文档。
- 仅当用户要求在 Stitch 上生成/更新时，按当前实际可用工具 schema 执行；缺工具报告具体阻塞，不伪造远端项目或上传成功。已有远端生成授权不再重问。
- 输出路径从用户项目与当前任务确定。
- 使用现有文件/命令工具；中文说明、实际文件链接、已执行与未执行的验证边界。
