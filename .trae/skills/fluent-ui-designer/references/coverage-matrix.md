# 资源覆盖矩阵、证据与维护边界

快照：2026-11-28。机器可读统计见 [catalog-meta.json](catalog-meta.json)。

## 1. 当前目录规模

| 类别 | 数量 | 说明 |
|---|---:|---|
| 微软官方资源 | **744** | 原字典 543＋此前生态补充 158＋本轮新增 43 |
| 外部权威资料 | **37** | W3C、MDN、web.dev、NN/g、设计体系、标准与工程资料 |
| 社区入口 | **5** | Fluent／WinUI 讨论、issue 与 Stack Overflow |
| 明确标注的第三方实现 | **3** | WPF UI、FluentAvalonia、Flutter fluent_ui |
| **总计** | **789** | 每条含 URL、中文摘要、平台、类型、来源、状态和快照 |

全目录核验状态：752 条 verified、36 条 limited、1 条 error。limited／error 不会被伪装成已读正文；使用时必须显示状态并在可能时回到浏览器复核。

## 2. 可按明确集合核对的完整覆盖

| 官方清单 | 覆盖结果 | 边界 |
|---|---:|---|
| 原始技能字典 | 543／543 | 原条目全部保留，含需要复核的状态 |
| Fluent 2 sitemap | 公共可访问 126／126；另 5 条 AAD 重定向 | 不声称可读取需要组织权限的内容 |
| React 主 Storybook docs | 272／272 | 873 个 stories 不当作独立文档条目 |
| Charts Storybook | 21／21 | 以审计时文档清单为准 |
| System Icons Storybook | 16／16 | 不等于逐一收录每个图标资产文件 |
| Contrib Storybook | 41／41 | Contrib 目录另含仓库和导航入口 |

这些“完整”只对上述明确 URL 集合成立，不外推为整个微软生态绝对无遗漏。

## 3. 本轮扩展覆盖

| 领域 | 新增／现有入口 | 覆盖重点 |
|---|---|---|
| 经典 Windows 与 Luna | M002–M004 | 2006 视觉设计归档、XP 视觉元素与图标 |
| Aero／Win32 经典桌面 | M005、M007、M009–M015（9 条） | 总指南、控件、图标、字体、声音、消息、键盘、鼠标、触控 |
| Metro／Modern 与 NEON | M016–M018、M053 | Windows 8 归档、Metro 源流、Windows 10 案例、2016 官方 67 页设计 PDF |
| Fluent 1 | M020、M021、M052，连同 F247、F148 | Reveal Focus／Highlight、Connected animations、Acrylic 与 Fluent 1 门户；保留不推荐状态 |
| WPF | M024–M026 | 框架、样式／模板、.NET 9 Fluent 主题与 ThemeMode |
| WinForms | M027、M028 | 框架与 .NET 10 新特性；不误称完整 Fluent 2 |
| Office Add-ins | M029、M030 | 宿主设计、非 React Fabric Core 与替代方向 |
| Teams | M031–M033 | UI Kit、设计基础、总览和场景模板 |
| SharePoint／SPFx | M034、M035 | Fluent 集成与宿主设计 |
| Power Platform | M036、M037 | Creator Kit、Preview 状态、官方仓库 |
| Dynamics 365 | M038 | 业务应用 UI／UX 原则 |
| Visual Studio／VS Code | M040、M048 | VS 2026 Fluent 令牌；Webview Toolkit 归档状态 |
| 通信与空间／大屏 | M041–M043 | ACS UI Library、MRTK3、Xbox／TV UWP |
| 插画、字体许可、品牌、语言 | M044–M047 | 非组件资产、许可和本地化风格指南 |
| 第三方实现 | M049–M051 | 仅作选型参考，永远标第三方 |

本轮 53 个候选中：接受 43 条官方和 3 条第三方；3 条与原目录重复、1 条近重复、3 条失效地址未纳入。排除原因保留在 `catalog-meta.json`，不是静默漏掉。

## 4. 仍未宣称穷尽的范围

- 所有 Microsoft Learn API 成员、所有 GitHub 文件、所有版本文章和历史博客。
- 所有 Microsoft 产品的全部设计文档；当前只补与 Fluent／Windows UI 有直接关系的重要宿主入口。
- 所有图标、Emoji、插画、字体文件及其每个变体。
- 所有社区主题、Figma 复制件和第三方 Fluent 风格包。
- 需要 AAD、组织权限或许可才能访问的内部套件与文档。
- 实时页面变化；目录是带日期的快照，不是持续同步服务。

## 5. 长期维护矩阵

以“**时代语言 × 产品宿主 × 框架／包版本 × 基础要素 × 输入／设备 × 无障碍／国际化**”为轴。每格记录：

- 规范 URL、代码仓库、设计套件、发布史、存档和替代关系。
- `current / preview / archived / deprecated / third-party / N/A`。
- 负责人、许可证、最后核验日、canonical URL 和存档快照。
- `verified / limited / error`，以及失败原因；不允许只保存 200 状态而无正文证据。

### 建议频率

- 每月：检查重定向、404、GitHub archived、release 和包版本。
- 每季度：人工复核 Fluent 2、WASDK、Teams、SPFx、Power Platform、Visual Studio 的发布说明。
- 历史条目：锁定版本和快照，不因现行指南变化而悄然改写历史结论。
- 新增候选：先查重，再访问正文，再分类；失效、别名、排除均记录原因。

## 6. 使用边界

官方组件文档与官方设计原则优先；第三方权威用于独立标准与交叉验证；社区用于线索和已知问题，不能代替规范。归档指南用于维护和还原，不默认推荐给新项目。Creator Kit、Blazor、Contrib、Labs、预览包和第三方实现的支持状态必须逐项核对。
