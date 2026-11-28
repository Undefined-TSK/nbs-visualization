# AI 生成 UI 的失效模式与证据

调研日期：2026-11-28。目标不是凭几个"AI 味"例子制定美学禁令，而是把可观察症状转成可验证规则。

## 1. 证据分级

- **A：AI 相关实证／可靠案例**——论文、基准、NN/g 真实项目评估；只支持其样本与任务，不外推为普遍发生率。
- **B：从业者观察**——用于发现风险信号，不是科学定律，也不能据此"检测 AI"。
- **C：权威标准**——W3C、Fluent、平台指南、Web 性能与设计令牌规范；用于制定验收线，不代表该问题为 AI 特有。

根因均为高概率解释，必须在具体项目中验证。

## 2. 症状 → 根因 → 验收规则

| # | 症状 | 高概率根因 | 可验收规则 |
|---|---|---|---|
| 1 | 万能 hero＋三卡／bento，品牌可互换 | 缺任务简报，模板收敛 | 先批准受众、主任务、品牌与 IA；布局可追溯简报 |
| 2 | 所有模块同等醒目、多个主 CTA | 逐屏拼图，无任务排序 | 声明唯一主任务和扫描顺序；视觉权重对应 |
| 3 | 内容稀疏却卡片重重，或工具拥挤 | 模板均分空间 | 按任务选密度；禁止"一句话一张卡" |
| 4 | 随意字号字重、巨标题配浅灰小字 | 没有排版角色 | 用 Fluent 语义 type ramp 和平台字体 |
| 5 | 紫渐变、高饱和色遍地 | 装饰先于语义 | 建立背景／文本／品牌／反馈角色；渐变须有品牌理由 |
| 6 | 统一大圆角、软阴影、玻璃和卡中卡 | 把质感等同特效 | 圆角／阴影取语义令牌；阴影表达层级，不作填充 |
| 7 | margin 漂移、对齐混乱 | 任意像素值 | 用 Fluent 4px 基元和间距令牌；例外记录理由 |
| 8 | `div` 按钮、无名图标、错误控件 | 只复刻外观 | 优先原生／Fluent 组件；名称、角色、值、状态可读取 |
| 9 | 组件只有默认态 | 静态截图思维 | 验收 hover／focus／pressed／selected／disabled |
| 10 | 跨页导航、术语和次要操作漂移 | 缺全局 IA | 共用路由、标签和顺序；当前位置、深链、返回可预测 |
| 11 | 看似可点却无反应、效果错对象 | 生成止于静态外观 | 所有 affordance 有真实行为；未实现不伪装 |
| 12 | Lorem、整齐假数据、无单位图表 | 缺内容模型 | 用真实或标注的演示数据；覆盖长文本／空值／极值 |
| 13 | 白屏、满页 spinner、永远加载 | 只设计 happy path | 短等待不闪 loader；长任务给真实状态，可恢复 |
| 14 | 空、错、成功、无权限缺席 | 未建状态矩阵 | 每个异步区域验收加载／空／局部／错／成功／权限 |
| 15 | placeholder 当标签、错误只红字 | 表单语义缺失 | 常驻 label；错误关联字段并给修复建议 |
| 16 | 键盘丢焦点、弹窗无法退出 | 未实现 APG | 验收 Tab／方向键／Enter／Space／Esc；弹窗归还焦点 |
| 17 | 触控目标小、只靠悬停或拖拽 | 桌面鼠标偏向 | 目标 ≥24×24 CSS px；悬停／拖拽有替代 |
| 18 | 桌面相似、手机溢出、缩放截断 | 固定截图思维 | 320px reflow、200% 缩放不丢功能；测长译文 |
| 19 | 灰字、淡边框、状态只靠红绿 | 美感优先于感知 | 正文 ≥4.5:1；状态有文字／形状冗余 |
| 20 | 全页漂浮、悬停皆动、页面大幅横滑 | 把动效当抛光 | 动效只解释关系、变化和结果；顶层转场优先快速淡化 |
| 21 | 动画不可打断、减少动态仍缩放 | 单向时间线 | 连点／Back／Esc 后状态正确；支持减少动态 |
| 22 | 字体图片推挤布局、动画掉帧 | 尺寸缺失、动画触发布局 | 预留媒体尺寸；优先 transform／opacity；测 LCP／INP／CLS |
| 23 | 暗色／高对比失真、跨平台强行同皮 | 硬编码忽视平台惯例 | 语义令牌覆盖浅／深／高对比；控件服从平台 |
| 24 | 复制组件、hex／px 散落 | 无令牌和组件契约 | 建立语义令牌与单一数据源；换主题不改逐组件码 |

完整执行方式见 [quality-gates.md](quality-gates.md) 和 [motion-and-transitions.md](motion-and-transitions.md)。

## 3. AI 特有与通用问题的边界

AI 更特有的是**生成机制与失效分布**：高频模板收敛、视觉保真与功能／响应式脱节、跨屏上下文断裂，以及模糊提示下的自由补全。对比度、排版、表单、键盘、状态和动效问题则是人工 UI 同样存在的通用问题。

Design2Code 证明视觉复现可评估，不等于结果已具备可用性；Interaction2Code 把交互纳入基准；NN/g 真实项目显示详细上下文和参考资产能改善结果，但仍需设计判断。技能因此采用"简报→取证→契约→实现→验收"，而非简单的负面样式列表。

不得凭 Inter、紫色、圆角或卡片"检测 AI"。

## 4. 来源（入口，按需查阅）

- **A 实证**：[Design2Code](https://salt-nlp.github.io/Design2Code/)、[Interaction2Code](https://arxiv.org/html/2411.03292)、[Breaking Bad Design (a11y)](https://dl.acm.org/doi/full/10.1145/3706599.3716220)、[The GenUI Study](https://arxiv.org/html/2501.13145)、NN/g [AI Prototyping](https://www.nngroup.com/articles/ai-prototyping/)。
- **B 观察**：[Why AI Builds Look the Same](https://techblog.geekyants.com/why-everything-your-ai-builds-looks-the-same)、[Why AI Design Looks Generic](https://superdesign.dev/blog/why-ai-design-looks-generic)——仅用于收集风险信号。
- **C 标准**：[WCAG 2.2](https://www.w3.org/TR/WCAG22/)、Fluent 2 [Layout](https://fluent2.microsoft.design/layout)／[Motion](https://fluent2.microsoft.design/motion/)／[Typography](https://fluent2.microsoft.design/typography)／[Color](https://fluent2.microsoft.design/color/)、[Design Tokens Format](https://www.designtokens.org/tr/2025.10/format/)（非 W3C Standard）。

## 5. 对技能的约束

1. 先补上下文与内容模型，不用更长但空泛的 prompt。
2. 视觉相似度与交互、响应式、无障碍分别验收。
3. 反廉价感不等于强制新奇字体、更多渐变或更多动效。
4. 所有"事实"区分实测、官方规范、案例观察和未复核项。
5. 详细指导能提高输出，但不能取消人工设计判断和真实任务走查。
