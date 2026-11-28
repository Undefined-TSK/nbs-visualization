# 平台、产品宿主与设计年代路由

先选正确的规范集合，再谈视觉。下表中的 ID 用 `scripts/query_catalog.py --id <ID>` 查原文。状态以官方页面和目录快照为准。

## 1. 现行平台与框架

| 目标 | 默认路线 | 关键边界 | 起始条目 |
|---|---|---|---|
| Web／React 新产品 | Fluent UI React v9、Griffel、FluentProvider、主题令牌 | 不混入无计划的 v8／v0；SSR、主题和图标包体要验证 | F284、F421、F293、F392 |
| 框架无关 Web／标准组件 | Fluent UI Web Components v3、FAST | 核对包版本和与 React／其他框架互操作，不把 Web Components 当原生 Windows 控件 | S005、S003、F295 |
| .NET／Blazor | Fluent UI Blazor 当前文档 | 核对主要版本、迁移与“尽力支持”等实际状态 | S001、S002、S009 |
| 新 Windows 桌面 | WinUI 3＋Windows App SDK | 使用系统材料、XAML 样式和原生输入；检查 WASDK 发布通道与系统支持 | F241、F243、S050、S056 |
| UWP 维护 | WinUI 2 | 属于维护路线，不冒充新 Windows 桌面默认；关注命名空间和发布说明 | S061、S059、S074 |
| WPF | WPF＋对应 .NET 能力；.NET 9 可评估 Fluent 主题／ThemeMode | WPF 不是天然 Fluent；主题、模板、控件行为和系统支持分别验收 | M024、M025、M026 |
| Windows Forms | WinForms＋对应 .NET 新特性 | 暗色模式或部分现代能力不等于完整 Fluent 2 | M027、M028 |
| 经典 Win32 桌面 | Win32 UX Guide＋系统控件 | Windows 7 指南明确不是现代视觉规范；原则可借鉴，外观须服从当前系统 | M005、M007、M013 |
| iOS／macOS | Fluent UI Apple，并服从 Apple HIG | 共享品牌和令牌，不强套 Web 布局、Windows 材料或鼠标模型 | F248、S014、S015 |
| Android | Fluent UI Android，并服从 Android 平台惯例 | 不用 iOS／Web 控件截图直接复刻 | F249、S020 |
| React Native | Fluent UI React Native，按 Windows／macOS／移动宿主分流 | 主题共享不代表所有平台像素一致 | F250、S016 |
| 数据可视化 | Fluent Charts／DataGrid 等适用组件 | 图表单位、来源、极值、空数据和可访问表格不可省略 | S075、F415、S094 |
| 图标／Emoji／Contrib | 官方资产与扩展库 | 保持图标风格、尺寸、方向和许可；Contrib 成熟度单独核对 | F246、F251、S116 |
| Figma 与设计交付 | Fluent 2 Core／Copilot／Labs 及对应平台官方套件 | 不用来源不明的复制件；组件属性、Variables 与代码令牌要对应 | F004、F532、F533、F534、S032 |
| Copilot／AI 体验 | Fluent 2 AI 内容、评估、Responsible AI 与 Copilot 套件 | 区分“为 AI 产品设计”与“AI 生成 UI 的质量”；透明、用户控制和人工接管优先 | F020、F030、F037、F004 |
| 声音／触觉／插画 | Windows 官方非视觉反馈与 Fluent 插画 | 有明确因果，不能作为唯一结果提示；遵守平台和资产许可 | F133、M011、M044 |

## 2. Microsoft 产品宿主

宿主规范优先于通用 Fluent 页面模板。先确认宿主表面、包版本、主题继承和支持级别。

| 宿主 | 必须核对 | 起始条目 |
|---|---|---|
| Office Add-ins | Office 任务流与界面区域；React 与非 React 路线；Fabric Core 的历史命名和 Web Components 替代方向 | M029、M030 |
| Microsoft Teams | Teams UI Kit、布局、头像、图标、字体、颜色、形状、海拔、文案和场景模板 | M031、M032、M033 |
| SharePoint／SPFx | 页面宿主主题、Web 部件布局、Fluent 集成与响应式 | M034、M035 |
| Power Apps／Power Platform | Creator Kit 环境要求、Preview／支持状态、Canvas 与 Custom Page 差异 | M036、M037 |
| Dynamics 365 | 业务任务、数据密度、模型驱动宿主和业务可用性 | M038 |
| Visual Studio 扩展 | IDE 宿主 UX、2026 Fluent 语义颜色令牌、Light／Dark／High Contrast | M040 |
| Azure Communication Services | 通话／聊天场景和 UI Library Design Kit，只用于明确通信需求 | M041 |
| Mixed Reality／HoloLens | MRTK3 空间 UI、三维控件、输入和人体工学 | M042 |
| Xbox／TV UWP 维护 | 十英尺体验、手柄焦点、方向导航、过扫描和归档状态 | M043 |
| VS Code Webview 旧扩展 | 仓库已于 2025-01-06 归档；维护可用，新项目不得默认采用 | M048 |

## 3. 历史语言与还原任务

| 年代 | 可识别特征与研究重点 | 规范来源 | 禁止误用 |
|---|---|---|---|
| 经典 Windows／2006 归档 | 视觉沟通、系统控件、窗口、文本、图标和输入一致性 | M002、F129 | 把归档截图当现代令牌 |
| Windows XP Luna | 鲜明蓝色与绿色、柔和曲线、光感、拟物图标 | M003、M004 | 与 Aero／Fluent 圆角和阴影混配 |
| Windows Vista／7 Aero | 经典桌面 UX、窗口和控件规范、Aero 视觉与图标、声音 | M005、M007、M009、M010、M011 | 把半透明等同任意 CSS 玻璃拟态 |
| Windows 8／Metro／Modern | 内容优先、Typography、动态磁贴、应用栏、触控和导航 | M016、M017 | 在 Fluent 2 工具页无故复活磁贴 |
| Microsoft Design Language 2016 | 官方 67 页 PDF：原则、语气、网格、排版、色彩、图标和实用动效 | M053 | 把历史品牌色板和网格当现行 Fluent 2 令牌 |
| Windows 10／MDL2／Project NEON | MDL2 资产、NEON 演进、Fluent 1 的形成 | F155、M018、F247 | 把 NEON 当独立现行框架 |
| Fluent 1 | Light、Depth、Motion、Material、Scale；Acrylic、Reveal Highlight／Focus、Connected animations | F247、F148、M020、M021、M052 | 把 Reveal 或 Acrylic 当 Fluent 2 必填装饰；M052 明确不推荐继续使用 |
| Windows 11／Fluent 2 | 语义令牌、几何、分层、Mica／Acrylic 分工、Segoe Fluent Icons、功能性动效 | F128、F010、F135、F149、F154 | 把所有平台都做成 Windows 11 窗口 |

历史项目必须记录目标年代、资料版本和“保留／现代化”的明确决策；重要结论尽量用规范与设计史／案例交叉核对。历史资料用于还原与研究，不作为新项目的默认技术建议。

## 4. 跨平台共享与差异

可以共享：信息架构、领域内容、品牌色 ramp、语义令牌职责、图标含义、状态模型、无障碍目标和验收标准。

不可盲目共享：像素尺寸、窗口材料、导航模式、鼠标悬停、焦点外观、滚动行为、默认密度、弹层模型、系统字体、返回行为、触摸／手柄输入和权限模式。

“Natural on every platform”优先于“每个平台看起来完全一样”。

## 5. 第三方实现

M049（WPF UI）、M050（FluentAvalonia）、M051（Flutter fluent_ui）仅在对应技术栈需要时评估。采用前核对许可证、维护、版本、主题、键盘／读屏、RTL、高对比和社区支持；对外报告中始终称“第三方实现”，不得称“微软官方 Fluent”。
