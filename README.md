# Bniya Skills｜Agent 工作流与来源目录

本仓由 **Bniya-cn 整理、适配与维护**。收录的技能来自多个上游，包括 [Emil Kowalski](https://github.com/emilkowalski/skills)、[vibe-motion](https://github.com/vibe-motion/skills) 和 [Remotion](https://github.com/remotion-dev/skills) 等；原技能、代码和素材归各自作者或权利人，沿用各自许可。

本仓编写的部分包括「需求翻译与验收」以及前端、产品视频的分工流程。每项的来源和适配关系见[中文技能目录](CATALOG.md)；尚未核实作者的明确标注，不列为 Bniya 原创。

新需求从 **需求翻译与验收** 开始：先问想要什么效果，等回答后分派给前端或视频流程，最后拿实际页面、分镜、工程或成片对照原预期。

[中文技能目录（242 项）](CATALOG.md) · [机器可读清单](catalog.json) · [来源与打包范围](SOURCES.md)

| 我要做什么 | 从这里开始 |
|---|---|
| 先问清需求，再制作和验证 | [$codex-intent-to-result](skills/codex-intent-to-result/SKILL.md) |
| 开发页面、实现手势、修复交互 | [$codex-fe-flow](skills/codex-fe-flow/SKILL.md)：风格 → UI → 交互 → 动效 → 接入 → 验收，按需跳过 |
| 做纯代码产品片或修改已有镜头 | [$codex-film-flow](skills/codex-film-flow/SKILL.md)：策划与分镜 → 制作 → 验收与交付 |
| 从用户视角试玩网页、工具或导出结果 | [$try-the-flow](skills/try-the-flow/SKILL.md) |

## 安装

需要 Python 3.9+；私有仓库需要当前账号已有读取权限。在克隆目录执行：

```sh
python3 tools/install.py list
python3 tools/install.py --pack starter
python3 tools/install.py --pack starter --apply
```

第二行只预览，第三行才复制到 Codex 技能目录。也可以用 `--pack frontend` 或 `--pack film` 安装整类，用 `python3 tools/install.py try-the-flow --apply` 安装单项，用 `--all` 选择全部。安装会包含所选入口引用的核心技能；按需查阅的小类目录里还有可单独安装的专项。指定 `--dest <目录>` 可以试装到隔离位置。

已有同名技能如果内容不同，安装器会在复制前停止，**不会覆盖本机定制版**。新聊天里可用中文名称或精确的 `$技能-ID` 调用。安装器只复制技能，没有安装软件、模型、账号或 MCP 的副作用。

## 维护

每个技能独立放在 `skills/<id>/`，正文是 `SKILL.md`，界面名称和提示在 `agents/openai.yaml`。新增或移除技能时同步更新 `catalog.json` 和中文目录。运行 `python3 tools/check.py` 检查目录、依赖和入口。
