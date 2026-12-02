---
name: codex-gsap-scrolltrigger
description: "实现或审查 GSAP 滚动叙事、pin、scrub、响应式与清理，基于当前工程建立可验证的动画合同。"
---

# GSAP 滚动叙事

用于项目已采用或用户明确选择GSAP的滚动动画。完整API方法和示例见ScrollTrigger专业指南；按当前问题读取对应小节，不因使用技能加入滚动劫持或更换技术栈。

## 实施合同

每个场景明确：触发元素、唯一pin拥有者、自然流高度、start/end和滚动距离、scrub/reveal/交互类别、内部动画对象、进入/退出/逆滚状态及导航位置。跨章连续要求必须有实际锚点与可见交接，不能用DOM身份不变替代视觉连续证据。

React管理离散状态；连续值直接更新DOM/SVG。集中注册插件，使用项目既有useGSAP/context与gsap.matchMedia；清理本场景的tween、trigger、observer和listener，避免全局getAll().kill()伤及其他场景。

滚动动画总距离、scrub跟随延迟、交互动画秒数是不同量。保存阅读位置时覆盖完整章节与覆盖转场区间，不只保存动画timeline结束前的进度。pinSpacing=false需由明确的布局间距补偿。被pin的节点不承担自身变换，动画作用于其子节点。

内容/图像/字体变更走统一refresh队列；失效回调不可恢复旧布局。断点跨越须revert后重建；窄屏、短窗口、reduced和print各自定义可读静态布局，不能只撤销JS动画而留绝对定位。

## 关键纠正

- refreshPriority较大者先刷新（1先于0）；优先按文档流顺序创建，确有依赖再设置优先级。
- 横向像素位移用x；xPercent是元素自身尺寸的百分数，不能直接塞入像素差。
- containerAnimation需线性ease；其子触发器不支持pin/snap。示例中的范围应由实际scrollWidth与容器宽测量。
- 数值start/end的独立ScrollTrigger可不指定trigger，不把常用示例当作所有配置的限制。

以上校正在2026-10-06核对[GSAP官方文档](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)。执行时仍以项目锁定版本、实际类型与官方行为为准。

## 验证

至少验证涉及场景的首/中/末帧、快速逆滚、目录跳转、长文案、素材加载、断点两侧、reduced、卸载/重挂和打印恢复。用实际元素边界与遮挡检查补足截图；保存截图不等于视觉验收。对用户指定浏览器/设备逐项记录已通过/已失败/未执行，不缩减原矩阵。
