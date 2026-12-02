# Specialist selection

Look up the requested outcome only. Select one owner. Similar source names may map to the same private specialist. Return to the requested outcome when it finishes.

| 中文用途 | 私有技能 ID | 适用任务 |
|---|---|---|
| 视频｜音频驱动克拉尼粒子 | `codex-3d-chladni-render` | 把音频/振型映射成克拉尼粒子动画，可出 MP4 或透明 ProRes。 |
| 视频｜提示词打字镜头 | `codex-claude-typer` | 生成 Claude 风格的逐字输入视频；默认走远端 Remotion 站点，不算纯离线。 |
| 视频｜远程渲染算力 | `codex-colab-operator` | 用 CLI 管理 Colab 会话、同步文件和运行脚本；本轮未登录或启动云资源。 |
| 视频｜黑白渐变旋焦镜头 | `codex-colorize` | 把已有素材做成黑白→彩色、旋焦和横向揭色短片；需要源图或源视频。 |
| 视频｜本地桌面剪辑 | `codex-editroom` | 桌面剪辑入口，可用于手动调整；已发现 App，未做打开、登录和实际导出验收。 |
| 视频｜离线语音转写 | `codex-faster-whisper` | 本地离线转写，输出分段文字和时间戳。今天用现有 small 权重做了短样本测试，结果见验证表。 |
| 视频｜鱼眼推镜与功能聚焦 | `codex-fisheye-motion` | 在某个功能位置推镜，叠加鱼眼、扫描线和高亮，用来引导视线。 |
| 视频｜纸拼贴口播插镜 | `codex-gbro-collage-broll` | 先拟视觉隐喻，批准后生成纸拼贴静帧，再批准才生成视频；是生成式流程，不是纯代码。 |
| 视频｜聚光灯文字揭示 | `codex-light-spotlight-render` | 生成摆动灯光扫过文字的 HTML 动画。 |
| 视频｜图形原理讲解动画 | `codex-manim-ce` | 把图形、坐标、步骤渲成讲解动画。当前 PATH 未发现 LaTeX，依赖 TeX 的公式路径待补。 |
| 视频｜程序化讲解动画 | `codex-motion-canvas` | 用 TypeScript 写程序动画并在时间线编辑器预览；是项目入口，未给所有业务仓安装。 |
| 视频｜二维转三维透视镜头 | `codex-perspective-illusion` | 做扁平插画转深透视的循环镜头，适合空间揭示。 |
| 视频｜标志矢量重建与动效 | `codex-pixel2motion` | 重建平滑 SVG，编排笔画、显现和收束，交付可运行的 HTML 标志动画。 |
| 视频｜交互线帘图像装置 | `codex-printed-curtain-render` | 把图织进独立摆动的线帘；先得到可交互的浏览器作品，导片需另走渲染。 |
| 视频｜程序鱼群运动镜头 | `codex-procedural-fish-render` | 用现有程序鱼项目渲染运动视频；不是通用角色绑定系统。 |
| 视频｜三维作品滚动墙 | `codex-remotion-3d-ticker` | 做多列循环滚动、带透视视差的 3D 作品墙。 |
| 视频｜金融蜡烛图镜头 | `codex-remotion-candlestick` | 逐帧绘制金融 K 线和价格变化镜头；品牌示意数据应与真实行情区分。 |
| 视频｜视频组件库接入 | `codex-remotion-elements` | 加入现成的标题、字幕、图表等视频组件；不会自行写出整支片的故事。 |
| 视频｜逐帧视频工程 | `codex-remotion-engine` | 定位本机示例、脚手架与 CLI，建立可重复的时间线；该入口负责引擎用法。 |
| 视频｜黑胶唱机产品镜头 | `codex-remotion-vinyl-player` | 生成黑胶唱片和唱臂的播放器镜头。 |
| 视频｜标尺刻度进度镜头 | `codex-ruler-progress-render` | 从专用示例渲染刻度推进视频；示例不是业务进度状态。 |
| 视频｜口播精剪与证据配画 | `codex-seecut` | 编排字幕、卡片、节奏和音效，目标是成片与分层工程；安装记录标为非商业，未验全链。 |
| 视频｜可视化关键帧时间线 | `codex-theatre-js` | 给物体、材质或相机加可视化关键帧轨道；动画编辑器本身不替你输出最终视频。 |
| 视频｜三维地球航线 | `codex-threejs-earth-render` | 输出三维地球飞线、航线动画或帧序列。 |
| 视频｜微信风对话镜头 | `codex-wechat-2d-render` | 渲染仿微信二维聊天动效；用于叙事或样片，不是产品真实聊天记录。 |
| 可编辑三维场景 | `codex-blender-art-engineer` | 制作可编辑 Blender 场景和资产，组织建模、材质、灯光、渲染与审阅。 |
| 三维几何专项 | `codex-blender-geometry-specialist` | 处理网格、曲线、倒角、布尔和拓扑；为 Blender 主入口供给几何阶段，不是独立全流程。 |
| 三维材质与灯光 | `codex-blender-lookdev-specialist` | 调整材质、纹理、PBR 贴图与表面质感；需先有几何和参考。 |
| 可编辑模型制作 | `codex-blender-modeler` | Blender 建模专项；输出可编辑模型的具体操作应以对应宿主与项目为准。 |
| 三维画面评审 | `codex-blender-visual-critic` | 审查渲染证据的形体、质感和参考一致性，定位返工点；不直接改场景。 |
| 已有视频字幕叠加 | `codex-captions-overlay` | 在既有画面上叠放字幕；需时间轴和文字来源。 |
| 声音效果制作 | `codex-chatcut-audio-processing-gen` | 按音频处理规范制作可用的音频处理效果；与新作曲是不同任务。 |
| 产品演示录屏 | `codex-chatcut-auto-screen-recorder` | 将桌面实际操作录成素材供宣传或演示；需要已授予系统录屏权限。 |
| 字幕模板制作 | `codex-chatcut-caption-template-impl` | 实现可在编辑器中复用的字幕样式与动态图形模板。 |
| 剪辑器动态图形 | `codex-chatcut-create-motion-graphics` | 在编辑器内制作文字、图形、叠加层和可重复使用的动效组件。 |
| 素材像素效果 | `codex-chatcut-create-pixel-processor` | 按渲染合同创建可套用在素材上的像素处理或特效；不是自动剪辑。 |
| 数字人口播 | `codex-chatcut-digital-human` | 根据已授权的人物和音频生成出镜数字人口播；依赖生成服务。 |
| 剪辑工程图片生成 | `codex-chatcut-image-gen` | 用可用图像模型生成或编辑产品、角色、场景等参考图，模型与额度另验。 |
| 成片口型对齐 | `codex-chatcut-lipsync` | 使现有人物视频的口型跟最终音轨同步，需人物画面和最终声音。 |
| 片段素材挑选 | `codex-chatcut-media-offer` | 媒体素材相关的辅助入口；具体选取与使用流程以宿主为准，不算生成引擎。 |
| 多机位对白对齐 | `codex-chatcut-multicam-sync` | 对比多机位或录音素材的转写，并分析同步偏移。 |
| 片中音乐制作 | `codex-chatcut-music` | 生成背景器乐或带人声歌曲；产物需另验时长、听感与使用条件。 |
| 视频背景替换 | `codex-chatcut-replace-background` | 在编辑器处理素材前景和背景替换；边缘、运动与遮挡需复核。 |
| 口播节目剪辑 | `codex-chatcut-talking-head-guide` | 把口播原片、逐字稿、字幕、多机位与 B-roll 编成口播节目。 |
| 素材时间码转写 | `codex-chatcut-transcription` | 把音视频对白变成带定位的逐字稿，为字幕与文本剪辑提供依据。 |
| 剪辑工程视频生成 | `codex-chatcut-video-gen` | 把提示词和参考素材交给已支持的视频模型，然后检查和组装返回镜头；非纯代码生成。 |
| 视频字幕与配音本地化 | `codex-chatcut-video-translation` | 为已有视频组织翻译、本地化与必要的字幕或配音环节。 |
| 产品旁白制作 | `codex-chatcut-voice` | 生成配音和调整表达；已授权音色与当前服务能力决定可用选择。 |
| 原声人声分离 | `codex-chatcut-voice-isolation` | 对既有声音使用人声增强或隔离，减少噪声；不等于重录。 |
| 镜头速度曲线 | `codex-cut-the-curve` | 有 GSAP 动效实现示例，作为节奏或曲线参考；完整能力未验证。 |
| 机械拆解镜头 | `codex-cutaway` | 从单张机械物体参考用 Three.js 重建并拍摄部件拆解、爆炸与回装动画；推断出的内构不是工程图。 |
| 静态设计转动态镜头 | `codex-design-to-motion` | 将已定稿的平面布局转成动效，兼顾原设计保真、运动和导出。 |
| 多镜头视频组装 | `codex-general-video` | 组织多镜头视频的制作、素材分包和组装；片型与素材仍需指定。 |
| 按帧修订代码动效 | `codex-huashu-motion` | 把卖点和讲解写成可编辑的动效代码，可按具体帧修改镜头。 |
| HTML 逐帧视频制作 | `codex-hyperframes` | 用 HTML、CSS 和脚本组织镜头、字幕与音轨，预览并渲染说明片或产品片。 |
| HTML 镜头运动编排 | `codex-hyperframes-animation` | 在 HyperFrames 组合中实现元素运动与时间轴；属框架专项，不是独立模板库。 |
| HTML 镜头工程结构 | `codex-hyperframes-core` | 建立 HTML 镜头、资源与确定性渲染规则，避免预览和逐帧导出的画面不一致。 |
| HTML 关键帧与时间插值 | `codex-hyperframes-keyframes` | 在关键时间点定义位置、透明度等属性，构成可控的动画段落。 |
| HTML 镜头组件选用 | `codex-hyperframes-registry` | 查找、添加或维护 HyperFrames 的组件和镜头块，供项目复用。 |
| 镜头图片处理 | `codex-image-processing` | Manus 图片处理入口，未验证具体编辑或导出能力。 |
| 栅格视觉素材 | `codex-imagegen` | 生成或编辑照片、插画、贴图等栅格素材，可供网页、产品片合成；不是矢量或视频渲染器。 |
| 创意图像草案 | `codex-imagine` | 创意图像草案；先确认当前运行环境，再报告实测结果。 |
| 机械剖视制作 | `codex-mechanical-cutaway` | 按参考图制作外壳、内部几何和拆解镜头，并检查被遮挡部分是否真正露出。 |
| 媒体工具与素材 | `codex-media-tools` | 选择本机确实存在的图像、音频或视频工具，并检查产生的文件。 |
| 媒体素材适配 | `codex-media-use` | 组织素材、音频、调色和处理方案，供镜头合成复用；不等于授权素材库。 |
| 图文梗图制作 | `codex-meme-factory` | 将文字与图像编排为梗图，可作社交素材或视频插图。 |
| 动态图形与信息包装 | `codex-motion-graphics` | 制作动态文字、数据图、Logo、地图、新闻条、角标等可复用包装镜头。 |
| 动效制作与引擎选择 | `codex-motion-production` | 按目标选择现有动效实现和渲染链，验证时间轴与输出；是选型和制作入口，不是新渲染器。 |
| 音乐节拍剪辑 | `codex-music-to-video` | 从节拍与段落安排蒙太奇、分镜并组装画面；需音乐输入和有权使用的资产。 |
| 物证剧场项目制作 | `codex-object-theatre` | 在指定六大物证项目里用分阶段审阅重做展示资产；属于项目专用，不代表通用建模能力。 |
| 纸雕立体镜头 | `codex-papercraft` | 用 Three.js、Canvas、SVG 或 CSS 生成纸雕弹出书风格网页、互动场景或视频；不提供实体纸模图纸。 |
| 特殊格式图片读取 | `codex-read-special-images` | Manus 特殊图片读取入口；未验证支持格式。 |
| React 视频工程分工 | `codex-remotion-best-practices` | 将 Remotion 请求分流到搭建、素材、动效或导出等工作流。 |
| React 视频字幕编排 | `codex-remotion-captions` | 转写、展示、动画化字幕；转写和字幕样式是两个步骤。 |
| React 视频工程搭建 | `codex-remotion-create` | 创建 Remotion 工程与布局骨架，需要另做真实镜头。 |
| Remotion 接口核对 | `codex-remotion-docs` | 查 Remotion 文档与 API；不生成动画。 |
| 视频参数与编辑面板 | `codex-remotion-interactivity` | 把合成中的效果或参数做成可在 Remotion Studio 调整的项。 |
| 地图路径与地理镜头 | `codex-remotion-maps` | 在 Remotion 中做地图、路径等地理叙事镜头；地图服务或底图按方案另配。 |
| React 镜头画面排版 | `codex-remotion-markup` | 在 React 合成中实现文字、画面效果、色彩和素材排版。 |
| 音视频素材属性探测 | `codex-remotion-multimedia` | 在浏览器端探测音视频的时长、尺寸等素材属性，供编排使用。 |
| 视频预览与渲染应用 | `codex-remotion-saas` | 将预览播放器、编辑输入和渲染接入一个面向用户的视频应用。 |
| React 时间线预览 | `codex-remotion-studio` | 逐段预览、检查 Remotion 合成；预览不等于已导出。 |
| 逐帧工程迁移到 HTML | `codex-remotion-to-hyperframes` | 参照 API、字体、媒体和参数映射迁移 Remotion 合成到 HyperFrames；复杂效果需复核。 |
| Remotion 版本迁移 | `codex-remotion-upgrade` | 协调 Remotion 与配套包升级；不产生可见镜头。 |
| 镜头接缝修整 | `codex-seam-craft` | 镜头或动效衔接相关的历史条目；具体机制与产物未核实，不计为已具备的生产能力。 |
| 图文幻灯视频 | `codex-slideshow` | 制作由页面、图片或文字构成的幻灯式视频段落。 |
| 口播去冗与节奏重剪 | `codex-talking-head-recut` | 围绕已有口播素材编排剪辑、信息卡、画面和字幕。 |
| 生成式视频制作 | `codex-video-model-workflow` | 按已授权的素材和分镜组织生成式视频、参数与核验；结果取决于模型权限和服务。 |
| 画布与媒体作业 | `codex-xyq-skill` | 通过对应 CLI 管理画布、上传素材、出图出视频、查任务或执行超分等，不是本地视频引擎。 |

For animation acting/timing in any engine use `codex-disney-animation-rule-skill`. For correcting one camera or scene, leave the rest of the owning composition intact.
