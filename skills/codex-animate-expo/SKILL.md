---
name: codex-animate-expo
description: "用 Reanimated 等实现原生手势、转场、反馈；不能直接粘到 uni-app 小程序里。"
---

# 移动原生动效

Use this for React Native/Expo, not Vue or mini programs. Keep gesture updates in Reanimated shared values on the UI thread. Pass final intent once to the JS owner; preserve velocity on release and cancel the animation before the next drag. Check reduced motion and interruption on the target device. Check installed Reanimated/Gesture Handler versions before choosing APIs.

Consult only the resource needed for this case: [RECIPES.md](RECIPES.md).
