# 来源与打包范围

此仓库收录 241 个本机 Codex 私有适配入口，以及从同一账号的独立公开仓库 [Try the Flow](https://github.com/Bniya-cn/try-the-flow)收录的技能。仓库没有统一替第三方作品重新授权；随包许可证仍适用。

**这是工作流集合，不是开发机镜像。** 专项中保留动作、执行顺序及验证方法；不打包未确认分发权的媒体、第三方案例库、桌面程序、模型权重、私有会议模板与项目资料。旧的重型工具包在仓库中可能是精简流程，不承诺与本机完整附件等价。使用依赖第三方服务、渲染器、宿主工具或项目模板的技能前，请确认目标环境提供相应能力。

## 如何理解署名

- **上游技能适配／适配参考来源**：依据安装来源、原包说明或版权声明标注，中文整理、重命名和精简不会转移原作者署名。
- **参考工具或资料**：工具或案例库为工作流所用，不代表工具作者编写或认可该适配。
- **本仓流程编排**：指本仓编写的提问、分派与验收步骤，其调用的第三方技能仍单独署名。
- **来源待核实**：没有足够证据确定作者；保留这一状态，不据目录名、宿主名或 `codex-` 前缀猜测。

[逐项署名见完整目录](CATALOG.md)。新增条目须同步填写 `source` 和 `sourceType`，不要把维护者填成默认作者。

## 首批专项及公开源

| 上游／工具来源 | 对应技能 |
|---|---|
| [Bniya-cn/try-the-flow@4e79b05020bbb95acf22abc1ea287df25f70f59f](https://github.com/Bniya-cn/try-the-flow) | try-the-flow |
| [GuanYixuan/pyJianYingDraft](https://github.com/GuanYixuan/pyJianYingDraft) | codex-pyjianyingdraft |
| Manim Community Edition | codex-manim-ce |
| Remotion CLI / 官方文档 | codex-remotion-engine |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | codex-faster-whisper |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | codex-awesome-design-md |
| [YeJe-cpu/SeeCut](https://github.com/YeJe-cpu/SeeCut) | codex-seecut |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | codex-animate, codex-animate-expo, codex-animation-performance, codex-animation-vocabulary, codex-apple-design, codex-ask-emil, codex-ask-sonner, codex-break-ui, codex-choreograph, codex-emil-design-eng, codex-emil-prototype, codex-emil-review-animations, codex-find-animation-opportunities, codex-gestures, codex-improve-animations, codex-learn-taste, codex-mobile-native, codex-pick-ui-library, codex-remove-animations, codex-write-swift |
| [googlecolab/google-colab-cli](https://github.com/googlecolab/google-colab-cli) | codex-colab-operator |
| [heygen-com/hyperframes-launches](https://github.com/heygen-com/hyperframes-launches) | codex-hyperframes-launches |
| [magicuidesign/magicui](https://github.com/magicuidesign/magicui) | codex-magicui |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | codex-motion-canvas |
| [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | codex-gbro-collage-broll |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | codex-remotion-elements |
| [robbietilton/Editroom](https://github.com/robbietilton/Editroom) | codex-editroom |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) | codex-theatre-js |
| [vibe-motion/skills](https://github.com/vibe-motion/skills) | codex-3d-chladni-render, codex-brand-launch-video-star, codex-claude-typer, codex-colorize, codex-disney-animation-rule-skill, codex-fisheye-motion, codex-light-spotlight-render, codex-perspective-illusion, codex-pixel2motion, codex-printed-curtain-render, codex-procedural-fish-render, codex-remotion-3d-ticker, codex-remotion-candlestick, codex-remotion-vinyl-player, codex-ruler-progress-render, codex-threejs-earth-render, codex-wechat-2d-render |
| [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | codex-realesrgan |

Emil 系列保留其 MIT 许可；另有原包许可的工具在对应技能目录保留 LICENSE 或 license.txt。采用源项目名称仅作来源与兼容性说明。
