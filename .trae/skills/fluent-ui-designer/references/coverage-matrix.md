# 覆盖范围与使用边界

本目录是**设计决策索引**，不是官方文档的全量镜像。快照日期见 `catalog-meta.json`。

## 覆盖什么

按"时代语言 × 产品宿主 × 框架"组织，保留三类条目：

1. **原则与令牌**：Fluent 2 与 Windows 的布局、排版、颜色、材料、动效、无障碍、主题与设计令牌入口。
2. **平台与宿主入口**：React v9、Web Components、Blazor、WinUI 2/3、WPF、WinForms、Win32、Apple、Android、React Native，以及 Office、Teams、SharePoint、Power Platform、Dynamics、Visual Studio、MRTK、Xbox 等宿主的官方文档首页。
3. **高频组件入口**：表单、导航、数据展示、反馈、浮层等最常用组件的官方文档入口；每个组件只保留一条，不收录其 API 参考、版本迁移和无障碍专页。

历史语言（Luna、Aero、Metro、NEON、Fluent 1、Windows 11/Fluent 2）各保留关键规范入口，用于还原与研究，不作为新项目默认建议。

## 不覆盖什么（边界）

- 逐组件的 API 成员、属性表和示例全集——查到入口后回官方站点实时复核。
- 所有 Microsoft Learn API 成员、所有 GitHub 仓库文件、所有版本文章与历史博客。
- 所有图标、Emoji、插画、字体的每个变体文件。
- 所有社区主题、Figma 复制件和第三方 Fluent 风格包。
- 需要 AAD、组织权限或许可才能访问的内部套件与文档。
- 实时页面变化——目录是带日期的快照。

## 使用约束

令牌值、弃用状态、键盘模型、动效参数和包版本属于高影响事实，**不得凭目录摘要臆造**，必须回到官方页面确认。`limited`／`error` 状态的条目不得伪装成已读正文。全量 789 条备份存于 `catalog.full-backup.json`，仅存档不加载。
