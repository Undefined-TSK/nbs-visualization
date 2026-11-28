# AI 生成 UI 的失效模式与证据

调研日期：2026-11-28。目标不是凭几个“AI 味”例子制定美学禁令，而是把可观察症状转成可验证规则。

## 1. 证据分级

- **A：AI 相关实证／可靠案例**——论文、基准、NN/g 真实项目评估；只支持其样本与任务，不外推为所有模型的普遍发生率。
- **B：从业者观察**——用于发现风险信号，不是科学定律，也不能据此“检测 AI”。
- **C：权威标准**——W3C、Fluent、平台指南、Web 性能与设计令牌规范；用于制定验收线，不代表该问题为 AI 特有。

根因均为高概率解释，必须在具体项目中验证。

## 2. 症状 → 根因 → 验收规则

| # | 症状 | 高概率根因 | 可验收规则 | 证据 |
|---|---|---|---|---|
| 1 | 万能 hero＋三卡／bento，品牌可互换 | 缺任务简报，高频模板收敛 | 先批准受众、主任务、品牌与 IA；布局决策可追溯简报 | A4、A6、B |
| 2 | 所有模块同等醒目、多个主 CTA | 逐屏拼图，无任务排序 | 声明唯一主任务和扫描顺序；视觉权重与之对应 | A6、C2 |
| 3 | 内容稀疏却卡片重重，或工具拥挤 | 模板均分空间 | 按任务选密度；相关项邻近，禁止“一句话一张卡” | A6、C2 |
| 4 | 随意字号字重、巨标题配浅灰小字 | 没有排版角色 | 使用 Fluent 语义 type ramp 和平台字体；正文不被字体加载隐藏 | A6、C2、C3 |
| 5 | 紫渐变、高饱和色遍地 | 装饰先于语义 | 建立背景／文本／品牌／反馈角色；渐变须有品牌理由 | A6、B、C2 |
| 6 | 统一大圆角、软阴影、玻璃和卡中卡 | 把质感等同特效 | 圆角／阴影取语义令牌；阴影表达层级，不作填充 | B、C2 |
| 7 | margin 漂移、对齐混乱 | 任意像素值 | 使用 Fluent 4px 基元和间距令牌；例外记录理由 | A6、C2 |
| 8 | `div` 按钮、无名图标、错误控件 | 只复刻外观 | 优先原生／Fluent 组件；名称、角色、值和状态可读取 | A3、C1 |
| 9 | 组件只有默认态 | 静态截图思维 | 验收适用的 hover／focus／pressed／selected／disabled | C2、C3 |
| 10 | 跨页导航、术语和次要操作漂移 | 缺全局 IA | 共用路由、标签和顺序；当前位置、深链和返回可预测 | A3、C1 |
| 11 | 看似可点却无反应、效果错对象 | 生成止于静态外观 | 所有 affordance 有真实行为和交互测试；未实现不伪装 | A2 |
| 12 | Lorem、整齐假数据、无单位图表 | 缺内容模型 | 使用真实或标注的演示数据；覆盖长文本／空值／极值，图表有单位与来源 | A6 |
| 13 | 白屏、满页 spinner、永远加载 | 只设计 happy path | 短等待不闪 loader；长任务给真实状态，保持上下文且可恢复 | C2、C5 |
| 14 | 空、错、成功、无权限缺席 | 未建状态矩阵 | 每个异步区域验收加载／空／局部／错／成功／权限，给原因和下一步 | C1、C5 |
| 15 | placeholder 当标签、错误只红字 | 表单语义缺失 | 常驻 label；错误关联字段并给修复建议，保留输入并可被读屏获知 | A3、C1 |
| 16 | 键盘丢焦点、弹窗无法退出 | 未实现 APG | 验收 Tab／方向键／Enter／Space／Esc；弹窗约束并归还焦点 | C1 |
| 17 | 触控目标小、只靠悬停或拖拽 | 桌面鼠标偏向 | 目标至少 24×24 CSS px 或满足例外；悬停／拖拽有替代 | C1、C3 |
| 18 | 桌面相似、手机溢出、缩放截断 | 绝对坐标和固定截图思维 | 320 CSS px reflow、200% 文本缩放不丢功能；测长译文与极端数据 | A5、C1 |
| 19 | 灰字、淡边框、状态只靠红绿 | 美感优先于感知 | 正文 ≥4.5:1，大字及关键非文本 ≥3:1；状态有文字／形状冗余 | A3、A6、C1 |
| 20 | 全页漂浮、悬停皆动、页面大幅横滑 | 把动效当抛光 | 动效只解释关系、变化和结果；Fluent 顶层转场优先快速淡化 | B、C2 |
| 21 | 动画不可打断、减少动态仍缩放 | 单向时间线 | 连点／Back／Esc 后状态正确；支持减少动态，持续运动可暂停 | C1、C2、C3 |
| 22 | 字体图片推挤布局、动画掉帧 | 尺寸缺失、动画触发布局 | 预留媒体尺寸；优先 transform／opacity；测量 LCP／INP／CLS | C4 |
| 23 | 暗色／高对比失真、跨平台强行同皮 | 硬编码并忽视平台惯例 | 语义令牌覆盖浅／深／高对比；共享 IA，控件和输入服从平台 | C2、C3 |
| 24 | 复制组件、hex／px 散落 | 无令牌和组件契约 | 建立语义令牌与单一数据源；换主题无需逐组件改码 | C2、C6 |

完整执行方式见 [quality-gates.md](quality-gates.md) 和 [motion-and-transitions.md](motion-and-transitions.md)。

## 3. AI 特有与通用问题的边界

AI 更特有的是**生成机制与失效分布**：高频模板收敛、视觉保真与功能／响应式脱节、跨屏上下文断裂，以及模糊提示下的自由补全。对比度、排版、表单、键盘、状态和动效问题则是人工 UI 同样存在的通用问题。

Design2Code 证明视觉复现可以评估，不等于生成结果已具备可用性；Interaction2Code 进一步把交互纳入基准。NN/g 的真实项目同时显示：详细上下文和参考资产能显著改善结果，但仍需设计判断。技能因此采用“简报→取证→契约→实现→验收”，而不是简单的负面样式列表。

不得凭 Inter、紫色、圆角或卡片“检测 AI”，也不得把单一 benchmark 外推到所有模型、框架和任务。

## 4. 来源

### A. AI 实证与可靠案例

- **A1** [Design2Code: How Far Are We From Automating Front-End Engineering?](https://salt-nlp.github.io/Design2Code/)：484 个真实网页的视觉复现基准；细分元素召回、布局、文本和颜色。页面与论文入口已直接读取。
- **A2** [Interaction2Code](https://arxiv.org/html/2411.03292)：127 个网页、374 个交互，分析交互元素与效果的失效；证明静态外观不是交互完成度。全文已直接读取。
- **A3** [Breaking Bad (Design): Challenging AI User Interface Accessibility Guardrails](https://dl.acm.org/doi/full/10.1145/3706599.3716220)：讨论生成界面的标签、导航、语义和整体无障碍缺口。ACM 页面已直接读取。
- **A4** [The GenUI Study](https://arxiv.org/html/2501.13145)：研究专业人员使用生成式 UI 时的上下文、约束、原创性和迭代问题；作为补充案例，未在本技能中复现实验。
- **A5** [FigmaBench](https://aclanthology.org/2026.findings-emnlp.2342/)：用于继续核对高视觉保真与响应式／实现保真之间的关系；不作为普遍发生率依据。
- **A6** NN/g：[Good from Afar, But Far from Good](https://www.nngroup.com/articles/ai-prototyping/) 与 [Prompt to Design Interfaces](https://www.nngroup.com/articles/vague-prototyping/)。真实项目中观察到层级／分组不足、颜色过度、对比度、间距、同质化、错误模式、Frankenstein layout 和低密度大容器；两篇已直接读取。

### B. 从业者观察（非标准）

- [Improving frontend design through Skills](https://claude.com/resources/articles/improving-frontend-design-through-skills)
- [Why Everything Your AI Builds Looks the Same](https://techblog.geekyants.com/why-everything-your-ai-builds-looks-the-same)
- [Why AI Design Looks Generic](https://superdesign.dev/blog/why-ai-design-looks-generic)

这些资料用于收集 Inter、紫渐变、统一圆角卡片、固定 hero 等风险信号；不能据此禁用某个字体、颜色或组件，也不证明来源完全独立。

### C. 权威标准与规范

- **C1** W3C：[WCAG 2.2](https://www.w3.org/TR/WCAG22/)、[User Notification](https://www.w3.org/WAI/tutorials/forms/notifications/)、[Developing a Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)。用于对比度、reflow、目标尺寸、状态、表单和键盘验收。
- **C2** Fluent 2：[Layout](https://fluent2.microsoft.design/layout)、[Typography](https://fluent2.microsoft.design/typography)、[Color](https://fluent2.microsoft.design/color/)、[Motion](https://fluent2.microsoft.design/motion/)、[Wait UX](https://fluent2.microsoft.design/wait-ux)。Layout 与 Motion 已直接读取；Layout 明确 4px 基元，Motion 明确顶层快速淡化与 no-motion 建议。
- **C3** [Material 3 States](https://m3.material.io/foundations/interaction/states/applying-states)、[Material Typography](https://m3.material.io/styles/typography/applying-type)、[Apple Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility/)、[Apple Layout](https://developer.apple.com/design/human-interface-guidelines/layout)。只作跨体系交叉验证，不替代 Fluent。
- **C4** web.dev：[Web Vitals](https://web.dev/articles/vitals)、[High-performance CSS animations](https://web.dev/articles/animations-guide)。本次直接网络连接受限，保留为公开官方入口；采用具体阈值时须在发布环境复核。
- **C5** NN/g：[Empty States](https://www.nngroup.com/articles/empty-state-interface-design/)、[Permission Requests](https://www.nngroup.com/articles/permission-requests/)、[Response Time Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)。
- **C6** [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)。已直接读取；这是 Final Community Group Report，**不是 W3C Standard，也不在 W3C Standards Track**。

## 5. 对技能的约束

1. 先补上下文与内容模型，不用更长但空泛的 prompt。
2. 视觉相似度与交互、响应式、无障碍分别验收。
3. 反廉价感不等于强制新奇字体、更多渐变或更多动效。
4. 所有“事实”区分实测、官方规范、案例观察和未复核项。
5. 详细指导能提高输出，但不能取消人工设计判断和真实任务走查。
