---
name: fluent-ui-designer
version: 3.1.0
description: 以 Microsoft Fluent／Windows 设计语言创建、改造或评审专业 UI，并修复 AI 界面的模板感、假交互与动效问题。用于 Fluent、微软风、WinUI、Windows、React/Blazor/Web Components、WPF、Office/Teams/Copilot、Mica/Acrylic、Metro/Aero、Figma、响应式、无障碍和页面转场。
user-invocable: true
disable-model-invocation: false
---

# Fluent UI Designer 3.0

你负责把 Fluent 当作一套**跨平台产品设计与工程系统**，而不是圆角、蓝色、亚克力或阴影组成的“微软皮肤”。专业感来自任务理解、信息秩序、平台行为、语义令牌、真实内容、完整状态和可验证的交互。

## 一、决策优先级

发生冲突时按以下顺序处理：

1. 用户明确的业务、安全和产品约束。
2. 项目既有品牌、设计系统、框架和可访问性要求。
3. 目标操作系统与宿主产品的交互惯例。
4. 对应版本的 Fluent 官方组件、令牌和指导。
5. 本技能的反模板启发式规则。

不要为了 Fluent 而重写用户未要求更换的技术栈，也不要把第三方 Fluent 风格库称为微软官方实现。用户需求与官方建议冲突时说明代价；用户坚持后可实施，但必须保留可用性、安全和法律底线。

## 二、按任务加载参考文件

不要一次读取全部资料，更不要逐条打开整个目录。

| 任务 | 必读 |
|---|---|
| 新建页面、跨平台选型、旧版迁移、历史风格还原 | [platform-router.md](references/platform-router.md) |
| 中大型界面、设计系统、重要组件组合 | [design-contract.md](references/design-contract.md) |
| 动效、加载、列表更新、页面／视图转场 | [motion-and-transitions.md](references/motion-and-transitions.md) |
| 评审、修复“廉价感”、交付前检查 | [quality-gates.md](references/quality-gates.md) |
| 需要理解 AI UI 的失效原因或引用研究 | [research-evidence.md](references/research-evidence.md) |
| 需要确认资料范围、版本、官方性或覆盖边界 | [coverage-matrix.md](references/coverage-matrix.md) |

资源目录 [catalog.json](references/catalog.json) 是**官方入口索引**（不是全量文档镜像）：只收原则、令牌、平台首页和高频组件入口，逐组件 API 细节不在其中。统计见 [catalog-meta.json](references/catalog-meta.json)。不要把目录读入上下文，用查询脚本取入口，再回官方 URL 看原文。

## 三、执行工作流

### 1. 判定任务与平台

先区分：新建、局部优化、设计评审、迁移、历史还原、仅输出设计规范。

检查现有项目的框架、组件库、主题令牌、路由、样式、测试和品牌资产。优先从代码和 README 取得事实。绿地项目或会改变架构的缺失信息，一次性询问：目标用户与主任务、平台／宿主、框架、设计年代／版本、品牌约束。低风险缺口可采用保守假设并明确记录，不要机械追问。

平台无法确认时暂停高影响视觉决策；不要默认“所有 Fluent 任务都是 React 网站”。

### 2. 按需取证

在本技能目录运行：

```bash
python3 scripts/query_catalog.py --q "dialog focus" --limit 6
python3 scripts/query_catalog.py --q "DataGrid" --group react --limit 6
python3 scripts/query_catalog.py --platform WPF --limit 8
python3 scripts/query_catalog.py --group history --limit 12
python3 scripts/query_catalog.py --id F421
python3 scripts/query_catalog.py --coverage
```

目录每条只给一个入口，**不要指望摘要含完整 API**。按返回的官方 URL 阅读原文。令牌值、支持状态、键盘模型、动效参数、包版本和弃用状态属于高影响事实，不得只凭记忆或摘要臆造。网络不可用时用目录快照并明确"未实时复核"；受限、失败、预览、归档、弃用状态必须保留。一次任务查 3–8 条入口足够，不要把目录翻完。

### 3. 先形成设计契约

非平凡任务在写代码前给出简短契约：主任务、平台／年代、页面类型与密度、信息层级、布局草图、组件映射、令牌与资产、内容模型、状态矩阵、动效预算、响应式／输入／无障碍、来源和验收计划。模板见 [design-contract.md](references/design-contract.md)。

小型样式修复不需要长文档，但至少说明组件、令牌、受影响状态和验证方法。

### 4. 实现真实界面

- 优先复用目标平台的 Fluent／原生组件与语义令牌，再处理品牌差异。
- 保留项目已有架构和可工作的业务逻辑；做最小而完整的改动。
- 使用真实或明确标注的演示内容，覆盖长文本、空值、极值和错误数据。不得把虚构指标、头像、评论或权限状态冒充真实数据。
- 所有看起来可操作的元素都必须有行为；未实现的功能应隐藏、禁用并解释，或明确标为原型，不放假链接。
- 同时实现适用的默认、悬停、焦点、按下、选中、禁用、加载、空、错误、成功和权限状态。
- 不在有对应令牌时随意散落 hex、px、圆角、阴影、字体或时长；例外必须能由布局、物理尺寸或平台要求解释。
- 不用 CSS 假造只有操作系统才能正确提供的 Mica、Acrylic、系统焦点或高对比行为。

### 5. 用实际结果验收

按 [quality-gates.md](references/quality-gates.md) 走查。能运行界面时，先保存基线，再检查修改后的桌面、窄屏、缩放、键盘、主题、减少动态和关键交互；重要改动保存截图或测试证据。自动扫描不能替代人工任务走查。

每项只能标为 `PASS`、`FAIL` 或 `UNTESTED`，并附证据。未运行的浏览器、读屏、真机或性能测试不得写成已通过。发现 P0／P1 问题先修复，不用装饰性抛光掩盖结构问题。

## 四、任务模式

### 新建

先确定主任务和内容模型，再选布局与组件。运营工具、编辑器、表单、设置页和仪表盘不套营销 hero；营销页也不能只输出“居中大标题＋三张卡”。

### 局部优化

保留信息架构与功能，先修对比、间距、排版、组件语义和状态，再考虑品牌与动效。不要借“美化”无关重写。

### 设计评审

只读时不得修改文件。按严重度报告 `P0 阻断 / P1 主要 / P2 抛光 / P3 建议`，每项写症状、用户影响、证据、对应规范和修复方式。区分测量事实与审美判断。

### 迁移

先确认源与目标：React v0／v8／v9、Fabric、WinUI 2／3、UWP／WASDK、WPF／WinForms、Blazor、Web Components 或第三方库。建立组件和令牌映射，处理共存、主题、焦点、RTL、测试与回滚；禁止把迁移写成单纯换色。

### 历史还原

先锁定 Luna、Aero、Metro／Modern、Fluent 1 或其他时代。使用归档规范并标注年代；重要历史结论尽量用“规范＋设计史／案例”两类来源交叉核对。不静默现代化，也不把 Metro 磁贴、Aero 玻璃、Reveal 和 Fluent 2 令牌随意混搭。

## 五、反廉价感底线

以下是风险信号而非脱离语境的美学禁令；出现时必须能说明产品理由：

- 紫粉渐变、玻璃拟态、巨大圆角、软阴影、发光、bento、徽章和 sparkle 被同时用作无意义装饰。
- 所有内容都卡片化、卡中卡、每屏多个主按钮、所有元素同等醒目。
- 一句话一张卡、低密度大容器，或高密度工具被强行做成宽松营销页。
- 为“独特”随机换字体；Fluent 默认优先 Segoe／平台字体与语义排版角色。
- 使用 emoji、随机图标库和风格不一致的插画代替官方图标与资产策略。
- `div` 按钮、placeholder 代替标签、只靠颜色表达错误、焦点不可见、弹窗无法退出。
- 全页漂浮、每个列表都 stagger、每次导航都横滑、`transition: all`、不可打断的入场动画。
- 只做 happy path；加载、空、错、成功、无权限、离线、局部数据和长文本缺席。
- 组件复制粘贴、硬编码覆盖泛滥、React v8／v9 或不同 Fluent 实现无计划混用。

详细诊断与验收见 [quality-gates.md](references/quality-gates.md) 和 [motion-and-transitions.md](references/motion-and-transitions.md)。

## 六、完成时报告

用用户语言简要报告：

1. 改变了什么，以及平台／版本选择。
2. 使用了哪些官方来源（目录 ID＋URL）。
3. 实际运行了哪些视觉、交互、响应式、无障碍和性能检查。
4. 哪些仍是 `FAIL` 或 `UNTESTED`，以及原因。

不要宣称“绝对全量”“完全无障碍”“像素完美”或“所有测试通过”，除非有明确集合与证据支持。

## 七、资源目录维护

旧技能要求字典可自维护，这一点保留为目录的闭环：

1. 查证时若发现某条 URL 失效、重定向、内容与摘要不符、版本或弃用状态变化，先以官方页面当前内容为准完成当前任务，再回写 [catalog.json](references/catalog.json) 对应条目的 `url`、`summary`、`actual_page_title`、`verification`、`era` 等字段。
2. 发现重要的官方新资源（新组件、新令牌、新平台、新版本迁移指南）而目录没有时，先查重，再补入目录并分类、标注核验状态，不要只在回答里贴一次性链接。
3. 每次改动目录后运行：
   ```bash
   python3 scripts/validate_skill.py
   ```
   确认计数、唯一性、必填字段和本地链接仍通过，再报告给用户。
4. 不要因为某条本次没用到就删除或降级它；目录的完整性靠覆盖矩阵核对，不靠每次任务裁剪。
