#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build catalog.candidates.json + fluent-catalog-discoveries.html from
round-2 exhaustive web-search findings. Dedupes against catalog.full-backup.json
at the URL level (both `url` and `final_url`). Candidates get N-prefixed IDs."""
import json, html, re
from urllib.parse import urlparse
from collections import defaultdict, Counter
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references"
backup = json.load(open(REF / "catalog.full-backup.json", encoding="utf-8"))

# ---- existing URL set (url + final_url normalized, trailing slash tolerant) ----
def norm(u):
    u = (u or "").strip()
    return u.rstrip("/")

existing = set()
for e in backup:
    for k in ("url", "final_url"):
        v = norm(e.get(k))
        if v:
            existing.add(v)
            existing.add(v.lower())
# also consider without locale prefix for learn (en-us/zh-cn) to avoid dup across locales
learn_paths = set()
for e in backup:
    p = urlparse(e.get("url") or "").path
    m = re.match(r"^/(?:en-us|zh-cn)(/.*)$", p)
    if m:
        learn_paths.add(m.group(1).rstrip("/").lower())

def is_dup(url):
    n = norm(url)
    if n in existing or n.lower() in existing:
        return True
    p = urlparse(url).path
    m = re.match(r"^/(?:en-us|zh-cn)(/.*)$", p)
    if m and m.group(1).rstrip("/").lower() in learn_paths:
        return True
    return False

AUTH_LABEL = {"microsoft-official": "微软官方", "external-authority": "外部权威",
              "community": "社区", "third-party": "第三方"}
AUTH_COLOR = {"microsoft-official": "#0078d4", "external-authority": "#0b8043",
              "community": "#666", "third-party": "#ca5010"}

NAMES = {
 "adaptivecards.io": "Adaptive Cards 官方站",
 "adaptivecards.microsoft.com": "Adaptive Cards 新文档中心",
 "pwabuilder.com": "PWA Builder（微软官方 PWA 打包工具）",
 "docs.pwabuilder.com": "PWA Builder 文档",
 "fluentui.dev": "Fluent UI 入口别名（→ fluent2）",
 "dotnet.microsoft.com": ".NET MAUI 官方产品/学习门户",
 "www.nuget.org": "NuGet 官方包仓库（WinUI / WASDK / MAUI）",
 "www.npmjs.com": "npm 包仓库（Fluent UI RN / 社区 Vue 移植）",
 "cocoapods.org": "CocoaPods（Fluent UI Apple 分发）",
 "central.sonatype.com": "Maven Central（Fluent UI Android 分发）",
 "swiftpackageindex.com": "Swift Package Index（Fluent UI Apple）",
 "reactnative.dev": "React Native 官方文档（RN Windows/macOS 生态）",
 "platform.uno": "Uno Platform（跨平台 WinUI / WASDK API 实现，第三方）",
 "creator-sn.github.io": "VFluent3 社区文档站",
 "docs.microsoft.com": "docs.microsoft.com（遗留，301 → learn）",
 "mvnrepository.com": "Maven Repository 索引（第三方）",
 "learn.microsoft.com": "Microsoft Learn 文档（补缺失板块）",
 "microsoft.github.io": "Microsoft GitHub Pages（补缺失子站）",
 "github.com": "GitHub 仓库（补缺失仓库）",
 "devblogs.microsoft.com": "微软开发者博客（补缺失频道）",
}

# ---- candidate pool: (url, title, chinese_title, group, authority, category, note) ----
CANDIDATES = [
 # ---------------- adaptivecards.io (NEW official) ----------------
 ("https://adaptivecards.io/", "Adaptive Cards", "Adaptive Cards 官方主页", "platforms", "microsoft-official", "卡片框架", "微软开源的平台无关 JSON UI 卡片框架，Teams/Outlook/Windows 原生渲染，与 Fluent 深度集成"),
 ("https://adaptivecards.io/samples", "Adaptive Cards Samples", "Adaptive Cards 卡片示例库", "platforms", "microsoft-official", "卡片框架", "官方卡片示例集合，覆盖各宿主渲染效果"),
 ("https://adaptivecards.io/explorer", "Schema Explorer", "Adaptive Cards Schema 浏览器", "platforms", "microsoft-official", "卡片框架", "交互式 schema 探索器，查看所有元素与属性"),
 ("https://adaptivecards.io/blog", "Adaptive Cards Blog", "Adaptive Cards 官方博客", "platforms", "microsoft-official", "发布动态", "含 WinUI 3 Renderer、无障碍更新等公告"),
 # ---------------- adaptivecards.microsoft.com (NEW official) ----------------
 ("https://adaptivecards.microsoft.com/", "Adaptive Cards 文档中心", "Adaptive Cards 新文档中心", "platforms", "microsoft-official", "卡片框架", "adaptivecards.io 推荐的一站式文档中心，含 Designer 与新功能"),
 ("https://adaptivecards.microsoft.com/designer", "Adaptive Cards Designer", "Adaptive Cards 在线设计器", "platforms", "microsoft-official", "工具", "可视化卡片设计器"),
 # ---------------- pwabuilder (NEW official) ----------------
 ("https://www.pwabuilder.com/", "PWA Builder", "PWA Builder 官方主页", "platforms", "microsoft-official", "PWA", "微软官方 PWA 构建工具，分析就绪度并生成可上架 Microsoft Store 的包"),
 ("https://docs.pwabuilder.com/", "PWA Builder Docs", "PWA Builder 官方文档", "platforms", "microsoft-official", "PWA", "PWABuilder 套件文档与打包上架流程"),
 # ---------------- fluentui.dev alias (NEW) ----------------
 ("https://fluentui.dev/", "Fluent UI 门户别名", "Fluent UI 入口别名（重定向到 Fluent 2）", "resources", "microsoft-official", "入口", "Fluent UI 短域名别名，301 重定向到 fluent2.microsoft.design"),
 # ---------------- dotnet.microsoft.com (NEW official) ----------------
 ("https://dotnet.microsoft.com/en-us/apps/maui", ".NET MAUI", ".NET MAUI 官方产品页", "platforms", "microsoft-official", "跨平台框架", ".NET 多平台应用 UI 官方产品页，Windows 端经 WinUI 3 获得 Fluent 外观"),
 ("https://dotnet.microsoft.com/en-us/learn/maui", ".NET MAUI 学习门户", ".NET MAUI 官方学习门户", "platforms", "microsoft-official", "学习路径", "MAUI 官方教程、学习路径与示例入口"),
 ("https://dotnet.microsoft.com/en-us/download/e-book/maui/pdf", ".NET MAUI 电子书", ".NET MAUI 官方电子书（PDF）", "platforms", "microsoft-official", "学习资源", "微软官方 MAUI 电子书下载"),
 # ---------------- nuget (NEW official registry) ----------------
 ("https://www.nuget.org/packages/Microsoft.UI.Xaml", "Microsoft.UI.Xaml (WinUI 2)", "WinUI 2 / UWP Fluent 控件包", "windows", "microsoft-official", "包", "WinUI 2 for UWP 官方 NuGet 包"),
 ("https://www.nuget.org/packages/Microsoft.WindowsAppSDK", "Microsoft.WindowsAppSDK", "Windows App SDK（WinUI 3）包", "windows", "microsoft-official", "包", "WinUI 3 / Windows App SDK 官方 NuGet 包"),
 ("https://www.nuget.org/packages/Microsoft.Maui.Controls", "Microsoft.Maui.Controls", ".NET MAUI 主控件包", "platforms", "microsoft-official", "包", ".NET MAUI 主包 NuGet 页"),
 ("https://www.nuget.org/packages/CommunityToolkit.Maui", "CommunityToolkit.Maui", ".NET MAUI Community Toolkit 包", "platforms", "community", "包", "MAUI 社区工具包（扩展控件/行为）"),
 # ---------------- npm (NEW - official registry, mixed community) ----------------
 ("https://www.npmjs.com/package/@fluentui-react-native/overflow", "@fluentui-react-native/overflow", "Fluent UI React Native 包示例", "platforms", "microsoft-official", "包", "Fluent UI RN 组件包发布于 npm，仓库指向 microsoft/fluentui-react-native"),
 ("https://www.npmjs.com/package/@mrpvi/fluentui-vue", "@mrpvi/fluentui-vue", "Fluent UI Vue 3 社区移植", "third-party", "community", "组件库", "Vue 3 原生组件，移植自 Fluent UI React v9，不含 React 运行时；作者声明非官方"),
 ("https://www.npmjs.com/package/@ntkrnl64/fluentui-vue-components", "@ntkrnl64/fluentui-vue-components", "Fluent UI v9 的 Vue 3 完整移植", "third-party", "community", "组件库", "@fluentui/react-components 的完整 Vue 3 移植，保留令牌系统与 Griffel 原子 CSS；非官方"),
 ("https://www.npmjs.com/package/@creatorsn/vfluent3", "VFluent3", "VFluent3 Vue 3 Fluent 风格组件库", "third-party", "community", "组件库", "Vue 3 Fluent 风格组件库，含图标/阴影/Acrylic 表面/Reveal 交互"),
 # ---------------- cocoapods (NEW) ----------------
 ("https://cocoapods.org/pods/MicrosoftFluentUI", "MicrosoftFluentUI", "Fluent UI Apple 的 CocoaPods 页", "platforms", "microsoft-official", "包", "Fluent UI Apple（iOS/macOS）通过 CocoaPods 分发"),
 # ---------------- maven central (NEW) ----------------
 ("https://central.sonatype.com/artifact/com.microsoft.fluentui/FluentUIAndroid", "FluentUIAndroid", "Fluent UI Android Maven Central 页", "platforms", "microsoft-official", "包", "Fluent UI Android 发布于 Maven Central，groupId=com.microsoft.fluentui"),
 ("https://mvnrepository.com/artifact/com.microsoft.fluentui/FluentUIAndroid", "FluentUIAndroid @ mvnrepository", "Maven 仓库第三方索引", "platforms", "third-party", "包索引", "第三方 Maven 索引，可浏览 com.microsoft.fluentui 全部 artifact"),
 # ---------------- swift package index (NEW, third-party index of official pkg) ----------------
 ("https://swiftpackageindex.com/microsoft/fluentui-apple", "Fluent UI Apple @ Swift Package Index", "Fluent UI Apple 的 SwiftPM 索引", "platforms", "third-party", "包索引", "第三方索引，指向 microsoft/fluentui-apple 官方包"),
 # ---------------- reactnative.dev (NEW official, ecosystem) ----------------
 ("https://reactnative.dev/", "React Native", "React Native 官方文档", "platforms", "external-authority", "跨平台框架", "React Native 官方文档；生态中列出 RN Windows/macOS 为官方支持的扩展平台"),
 # ---------------- uno platform (NEW third-party) ----------------
 ("https://platform.uno/", "Uno Platform", "Uno Platform 主页", "third-party", "third-party", "跨平台框架", "跨平台实现 WinUI / Windows App SDK API（含 Fluent 风格），非微软官方"),
 ("https://platform.uno/docs/", "Uno Platform Docs", "Uno Platform 文档", "third-party", "third-party", "跨平台框架", "Uno Platform 官方文档"),
 # ---------------- creator-sn.github.io (NEW community) ----------------
 ("https://creator-sn.github.io/VFluent3/guide/", "VFluent3 文档", "VFluent3 社区组件库文档站", "third-party", "community", "组件库", "VFluent3 的在线指南文档"),
 # ---------------- docs.microsoft.com (legacy redirect, NEW host) ----------------
 ("https://docs.microsoft.com/", "docs.microsoft.com", "微软旧文档域（301 → learn）", "resources", "microsoft-official", "入口", "旧版文档主域，已全部重定向到 learn.microsoft.com，旧链接仍可用"),

 # ===== 已有主站 · 补缺失重要板块 =====
 # ---------------- learn.microsoft.com ----------------
 ("https://learn.microsoft.com/windows/apps/design/", "Design Windows apps", "Windows 应用设计指南总入口（Fluent Design for Windows）", "windows", "microsoft-official", "设计原则", "Windows 11 Fluent 设计指南中心，所有设计原则/控件/材质/动效的权威入口"),
 ("https://learn.microsoft.com/windows/apps/design/design-principles", "Design principles for Windows apps", "Windows 应用设计原则", "windows", "microsoft-official", "设计原则", "Windows 11 应用的核心设计原则"),
 ("https://learn.microsoft.com/windows/apps/design/signature-experiences/color", "Color", "Windows 签名体验 - 颜色", "windows", "microsoft-official", "色彩", "Windows 11 色彩设计规范"),
 ("https://learn.microsoft.com/windows/apps/design/signature-experiences/geometry", "Geometry", "Windows 签名体验 - 几何/圆角", "windows", "microsoft-official", "形状", "Windows 11 几何与圆角规范"),
 ("https://learn.microsoft.com/windows/apps/design/signature-experiences/layering", "Layering", "Windows 签名体验 - 分层", "windows", "microsoft-official", "布局", "Windows 11 分层与 z-depth 规范"),
 ("https://learn.microsoft.com/windows/apps/design/signature-experiences/materials", "Materials", "Windows 签名体验 - 材质", "windows", "microsoft-official", "材质", "Mica/Acrylic 等材质总览"),
 ("https://learn.microsoft.com/windows/apps/design/signature-experiences/motion", "Motion", "Windows 签名体验 - 动效", "windows", "microsoft-official", "动效", "Windows 11 动效与时间曲线规范"),
 ("https://learn.microsoft.com/windows/apps/design/signature-experiences/typography", "Typography", "Windows 签名体验 - 排版", "windows", "microsoft-official", "排版", "Windows 11 排版与字体规范（Segoe UI Variable 等）"),
 ("https://learn.microsoft.com/windows/apps/design/style/mica", "Mica", "Mica 材质", "windows", "microsoft-official", "材质", "Mica 不透明材质的使用规范与代码"),
 ("https://learn.microsoft.com/windows/apps/design/style/acrylic", "Acrylic", "Acrylic 材质", "windows", "microsoft-official", "材质", "Acrylic 半透明材质的使用规范"),
 ("https://learn.microsoft.com/windows/apps/design/style/xaml-theme-resources", "XAML theme resources", "XAML 主题资源", "windows", "microsoft-official", "主题", "WinUI XAML 主题资源字典与明暗主题"),
 ("https://learn.microsoft.com/windows/apps/design/layout/responsive-design", "Responsive design", "响应式布局设计", "windows", "microsoft-official", "布局", "Windows 应用响应式布局与断点"),
 ("https://learn.microsoft.com/windows/apps/design/basics/titlebar-design", "Title bar design", "标题栏设计", "windows", "microsoft-official", "窗口", "Windows 11 应用标题栏设计规范"),
 ("https://learn.microsoft.com/windows/apps/design/iconography/segoe-fluent-icons-font", "Segoe Fluent Icons font", "Segoe Fluent 图标字体", "windows", "microsoft-official", "图标", "Windows 11 系统图标字体规范与字形码"),
 ("https://learn.microsoft.com/windows/apps/design/accessibility/accessibility-overview", "Accessibility overview", "Windows 应用无障碍总览", "windows", "microsoft-official", "无障碍", "Windows 应用无障碍设计与开发总览"),
 ("https://learn.microsoft.com/windows/apps/winui/winui3/", "WinUI 3", "WinUI 3 框架文档首页", "windows", "microsoft-official", "UI 框架", "WinUI 3（Windows App SDK）官方文档，推荐的 Windows 桌面原生 UI 框架"),
 ("https://learn.microsoft.com/windows/apps/winui/winui3/create-your-first-winui3-app", "Create your first WinUI 3 app", "创建首个 WinUI 3 应用", "windows", "microsoft-official", "入门", "WinUI 3 快速入门"),
 ("https://learn.microsoft.com/windows/apps/winui/winui2/getting-started", "WinUI 2 getting started", "WinUI 2（UWP）入门", "windows", "microsoft-official", "UI 框架", "WinUI 2 for UWP 入门"),
 ("https://learn.microsoft.com/windows/winui/api/", "WinUI API reference", "WinUI API 参考总目录", "windows", "microsoft-official", "API", "WinUI 2 & 3 API 参考总目录"),
 ("https://learn.microsoft.com/windows/apps/windows-app-sdk/", "Windows App SDK", "Windows App SDK 文档首页", "windows", "microsoft-official", "SDK", "Windows App SDK 官方文档中心（为所有桌面应用提供现代 UI/API）"),
 ("https://learn.microsoft.com/windows/apps/windows-app-sdk/release-channels", "Windows App SDK release channels", "Windows App SDK 发布通道", "windows", "microsoft-official", "发布动态", "WASDK 稳定/预览/实验通道说明"),
 ("https://learn.microsoft.com/windows/uwp/", "UWP", "UWP 文档首页", "windows", "microsoft-official", "UI 框架", "通用 Windows 平台文档"),
 ("https://learn.microsoft.com/windows/uwp/xaml-islands/xaml-islands", "XAML Islands", "XAML Islands（在 WPF/WinForms/Win32 中承载现代 XAML）", "windows", "microsoft-official", "互操作", "在经典桌面应用中宿主 UWP XAML 控件"),
 ("https://learn.microsoft.com/fluent-ui/web-components/", "Fluent UI Web Components", "Microsoft Learn 上的 Fluent UI Web Components 文档", "react", "microsoft-official", "组件库", "Learn 上的 Web Components 镜像文档（与 web-components.fluentui.dev 互补）"),
 ("https://learn.microsoft.com/fluent-ui/web-components/integrations/vue", "Fluent UI Web Components + Vue 集成", "微软官方推荐的 Vue 用法", "react", "microsoft-official", "框架集成", "官方文档：在 Vue 中使用 @fluentui/web-components（微软无官方 Vue 专属库）"),
 ("https://learn.microsoft.com/graph/toolkit/", "Microsoft Graph Toolkit", "Microsoft Graph Toolkit 文档", "external", "microsoft-official", "组件库", "基于 Fluent UI Web Elements 的组件，内置明暗主题"),
 ("https://learn.microsoft.com/adaptive-cards/", "Adaptive Cards", "Learn 上的 Adaptive Cards 文档", "platforms", "microsoft-official", "卡片框架", "Adaptive Cards 在 Microsoft Learn 上的文档中心"),
 ("https://learn.microsoft.com/dotnet/maui/", ".NET MAUI", ".NET MAUI 文档", "platforms", "microsoft-official", "跨平台框架", ".NET 多平台应用 UI 官方文档"),
 ("https://learn.microsoft.com/dotnet/communitytoolkit/windows/", "Windows Community Toolkit", "Windows Community Toolkit 文档（新）", "windows", "community", "工具包", "配合 WinUI 的扩展控件与帮助器（SettingsCard 等）"),
 ("https://learn.microsoft.com/windows/msix/", "MSIX", "MSIX 打包文档", "windows", "microsoft-official", "打包", "MSIX 打包与部署官方文档"),
 ("https://learn.microsoft.com/windows/apps/publish/publish-your-app/pwa/turn-your-website-pwa", "Turn your website into a PWA", "将网站转为高质量 PWA（Windows）", "platforms", "microsoft-official", "PWA", "在 Windows 上将网站打包为 PWA 并上架 Store"),
 ("https://learn.microsoft.com/en-us/training/paths/build-apps-with-dotnet-maui/", "Build apps with .NET MAUI", ".NET MAUI 官方学习路径", "platforms", "microsoft-official", "学习路径", "8 模块约 6.5 小时的 MAUI 官方学习路径"),
 ("https://learn.microsoft.com/windows/apps/design/downloads/", "Design downloads", "Windows 设计工具包与示例下载", "windows", "microsoft-official", "资源", "WinUI Gallery、Template Studio、Fluent XAML Theme Editor、Figma Windows UI Kit 入口"),
 ("https://learn.microsoft.com/windows/apps/develop/ui/windowing-overview", "Windowing", "窗口化（AppWindow）总览", "windows", "microsoft-official", "窗口", "Windows App SDK 窗口化 API"),
 ("https://learn.microsoft.com/windows/apps/develop/title-bar", "Title bar customization", "标题栏自定义", "windows", "microsoft-official", "窗口", "自定义应用标题栏"),
 ("https://learn.microsoft.com/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design", "Screen sizes and breakpoints", "响应式设计的屏幕尺寸与断点", "windows", "microsoft-official", "布局", "Windows 响应式断点规范"),
 ("https://learn.microsoft.com/en-us/windows/dev-environment/javascript/react-native-for-windows", "React Native for Windows", "React Native for Windows 开发入口", "platforms", "microsoft-official", "跨平台框架", "在 Windows 上用 React Native 构建原生应用"),
 # ---------------- microsoft.github.io ----------------
 ("https://microsoft.github.io/react-native-windows/", "React Native for Windows Docs", "React Native for Windows 文档站", "platforms", "microsoft-official", "跨平台框架", "RNW 官方文档（GitHub Pages）"),
 ("https://microsoft.github.io/react-native-macos/", "React Native for macOS Docs", "React Native for macOS 文档站", "platforms", "microsoft-official", "跨平台框架", "RN macOS 官方文档"),
 # ---------------- github.com (missing valuable repos) ----------------
 ("https://github.com/dotnet/maui", "dotnet/maui", ".NET MAUI 源码", "platforms", "microsoft-official", "源码", ".NET 多平台应用 UI 源码仓库"),
 ("https://github.com/dotnet/maui-samples", "dotnet/maui-samples", ".NET MAUI 示例", "platforms", "microsoft-official", "示例", "MAUI 官方示例集合"),
 ("https://github.com/CommunityToolkit/Maui", "CommunityToolkit/Maui", ".NET MAUI Community Toolkit", "platforms", "community", "工具包", "MAUI 扩展控件与行为"),
 ("https://github.com/CommunityToolkit/Lottie-Windows", "CommunityToolkit/Lottie-Windows", "Lottie-Windows 动画库", "windows", "community", "动效", "在 Windows 10/11 上渲染 Lottie 动画"),
 ("https://github.com/microsoft/TemplateStudio", "microsoft/TemplateStudio", "Windows Template Studio", "windows", "microsoft-official", "工具", "向导加速创建 WinUI 3 / WPF / UWP 应用"),
 ("https://github.com/microsoft/Xaml-Controls-Gallery", "microsoft/Xaml-Controls-Gallery", "XAML Controls Gallery（WinUI 2 示例）", "windows", "microsoft-official", "示例", "WinUI 2 控件示例应用源码"),
 ("https://github.com/microsoft/fluent-xaml-theme-editor", "microsoft/fluent-xaml-theme-editor", "Fluent XAML Theme Editor", "windows", "microsoft-official", "工具", "Fluent Design XAML 主题编辑器（已归档）"),
 ("https://github.com/microsoft/react-native-windows", "microsoft/react-native-windows", "React Native for Windows 源码", "platforms", "microsoft-official", "源码", "用 React 构建原生 Windows 应用的框架"),
 ("https://github.com/microsoft/AdaptiveCards", "microsoft/AdaptiveCards", "Adaptive Cards 源码", "platforms", "microsoft-official", "源码", "Adaptive Cards 框架源码"),
 ("https://github.com/microsoft/fluentui-emoji-animated", "microsoft/fluentui-emoji-animated", "Fluent 动画版 Emoji", "icons", "microsoft-official", "资产", "Microsoft 动画版 emoji 集合"),
 ("https://github.com/microsoft/microsoft-ui-xaml-specs", "microsoft/microsoft-ui-xaml-specs", "WinUI API 规范仓库", "windows", "microsoft-official", "规范", "WinUI 的 API 规范（已归档）"),
 ("https://github.com/microsoft/fluentui-token-pipeline", "microsoft/fluentui-token-pipeline", "Fluent UI Token Pipeline", "resources", "microsoft-official", "工具", "由设计 token 生成各库源码的管线（已归档）"),
 ("https://github.com/microsoft/fluentui-charting-contrib", "microsoft/fluentui-charting-contrib", "Fluent UI Charting Contrib", "charts", "microsoft-official", "图表", "Fluent UI 图表库贡献者工具与指南"),
 ("https://github.com/CommunityToolkit/WindowsCommunityToolkit", "CommunityToolkit/WindowsCommunityToolkit", "Windows Community Toolkit（归档）", "windows", "community", "工具包", "已归档，活跃仓库迁至 CommunityToolkit/Windows"),
 ("https://github.com/microsoft/WindowsAppSDK-Samples", "microsoft/WindowsAppSDK-Samples", "Windows App SDK 示例", "windows", "microsoft-official", "示例", "WASDK 功能示例"),
 # ---------------- devblogs.microsoft.com (missing channels) ----------------
 ("https://devblogs.microsoft.com/dotnet/", ".NET Blog", ".NET 官方博客", "external", "microsoft-official", "博客", "覆盖 .NET MAUI、Windows App SDK、WinUI、WPF/WinForms 动态"),
 ("https://devblogs.microsoft.com/ifdef-windows/", "#ifdef Windows", "#ifdef Windows 频道", "windows", "microsoft-official", "博客", "Windows 开发实操教程与工具公告"),
 ("https://devblogs.microsoft.com/oldnewthing/", "The Old New Thing", "The Old New Thing（Raymond Chen）", "win32", "microsoft-official", "博客", "Windows / Win32 内部机制经典博客"),
 ("https://devblogs.microsoft.com/react-native/", "React Native Blog", "React Native 官方博客", "platforms", "microsoft-official", "博客", "含 RN Windows/macOS 公告"),
 ("https://devblogs.microsoft.com/insidemsix/", "Inside MSIX", "Inside MSIX 频道", "windows", "microsoft-official", "博客", "MSIX 打包与部署深度内容"),
 ("https://devblogs.microsoft.com/microsoft365dev/", "Microsoft 365 Developer Blog", "M365 开发者博客", "office", "microsoft-official", "博客", "含 Fluent UI Web、Teams 设计相关更新"),
]

def host(u):
    try: return urlparse(u).netloc.lower()
    except: return ""

existing_hosts = set(host(e.get("url") or e.get("final_url")) for e in backup)

# ---- filter dups, assign IDs ----
kept, dups = [], []
for url, title, zh, group, auth, cat, note in CANDIDATES:
    if is_dup(url):
        dups.append(url); continue
    kept.append({"url": url, "title": title, "chinese_title": zh, "group": group,
                 "authority": auth, "category": cat, "note": note, "host": host(url)})

for i, c in enumerate(kept, 1):
    c["id"] = f"N{i:03d}"
    c["source"] = "discovery-2026-11-28"
    c["status"] = "pending"
    c["verification"] = "pending"
    c["final_url"] = c["url"]

json.dump(kept, open(REF / "catalog.candidates.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

# ---- group by host for HTML ----
sites = defaultdict(list)
for c in kept:
    sites[c["host"]].append(c)
site_list = sorted(sites.items(), key=lambda x: -len(x[1]))
new_host_count = len(site_list)

rows_html = []
for idx, (h, ents) in enumerate(site_list):
    total = len(ents)
    auth = Counter(e["authority"] for e in ents)
    name = NAMES.get(h, h)
    homepage = (urlparse(ents[0]["url"]).scheme or "https") + "://" + h + "/"
    auth_tags = "".join(
        f'<span class="at" style="color:{AUTH_COLOR.get(a,"#666")}">{AUTH_LABEL.get(a,a)} {n}</span>'
        for a, n in auth.most_common())
    groups = Counter(e["group"] for e in ents)
    grp_html = " · ".join(f'<code>{g}</code><i>{n}</i>' for g, n in groups.most_common(6))
    ent_rows = []
    site_search = [h, name]
    for e in ents:
        title = f'{e["chinese_title"]} — {e["title"]}'.strip(" —")
        search = f'{e["id"]} {title} {e["url"]} {e["group"]} {e["category"]} {e["note"]}'.lower()
        site_search.append(search)
        ent_rows.append(f'''<tr class="erow" data-id="{e['id']}" data-search="{html.escape(search,quote=True)}">
  <td class="ck"><input type="checkbox" data-id="{e['id']}"></td>
  <td class="id">{e['id']}</td>
  <td class="grp">{html.escape(e['group'])}</td>
  <td class="auth" style="color:{AUTH_COLOR.get(e['authority'],'#666')}">{AUTH_LABEL.get(e['authority'],e['authority'])}</td>
  <td class="cat">{html.escape(e['category'])}</td>
  <td class="title">{html.escape(title)}<div class="note">{html.escape(e['note'])}</div></td>
  <td class="url"><a href="{html.escape(e['url'],quote=True)}" target="_blank" rel="noopener">{html.escape(e['url'])}</a></td>
</tr>''')
    rows_html.append(f'''<details class="site" data-total="{total}" data-search="{html.escape(' '.join(site_search).lower(),quote=True)}">
  <summary>
    <span class="sc"><input type="checkbox" class="siteck" data-idx="{idx}" title="整站纳入"></span>
    <span class="newbadge">🆕</span>
    <span class="sname">{html.escape(name)}</span>
    <span class="home"><a href="{homepage}" target="_blank" rel="noopener">{html.escape(h)}</a></span>
    <span class="cnt">候选 <b>{total}</b> 条</span>
    <span class="auths">{auth_tags}</span>
    <span class="grps">{grp_html}</span>
  </summary>
  <table class="etab"><thead><tr><th>纳入</th><th>ID</th><th>分组</th><th>权威</th><th>类别</th><th>标题 / 说明</th><th>URL</th></tr></thead><tbody>
  {''.join(ent_rows)}
  </tbody></table>
</details>''')

total_new = len(kept)
brand_new_hosts = [h for h, _ in site_list if h not in existing_hosts]
official_new = sum(1 for c in kept if c["authority"] == "microsoft-official")
community_new = sum(1 for c in kept if c["authority"] == "community")
third_new = sum(1 for c in kept if c["authority"] == "third-party")
ext_new = sum(1 for c in kept if c["authority"] == "external-authority")

doc = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>Fluent 目录 · 本轮新发现待审核（{total_new} 条候选 / {new_host_count} 主站）</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:"Segoe UI",system-ui,sans-serif;background:#f6f6f6;color:#1f1f1f;font-size:13px}}
header{{position:sticky;top:0;background:#fff;border-bottom:1px solid #e0e0e0;padding:10px 16px;z-index:20;box-shadow:0 1px 4px rgba(0,0,0,.08)}}
h1{{margin:0 0 6px;font-size:15px}}.meta{{color:#666;font-size:12px;margin-bottom:8px;line-height:1.6}}
input[type=text]{{width:100%;max-width:560px;padding:6px 10px;border:1px solid #ccc;border-radius:4px;font-size:13px}}
.bar{{display:flex;gap:6px;flex-wrap:wrap;margin-top:7px;align-items:center}}
.bar button{{padding:4px 10px;border:1px solid #ccc;background:#fff;border-radius:12px;cursor:pointer;font-size:12px}}
.bar button.on{{background:#0078d4;color:#fff;border-color:#0078d4}}
.bar .export{{background:#107c10;color:#fff;border-color:#107c10;margin-left:8px}}
.bar .back{{background:#666;color:#fff;border-color:#666}}
.stat{{font-size:12px;color:#444;margin-left:auto}}.stat b{{color:#107c10}}
.legend{{font-size:11px;color:#888;margin-top:6px}}
.warn{{background:#fff4ce;border:1px solid #f0d060;color:#8a6d00;padding:8px 12px;border-radius:6px;margin:8px 0;font-size:12px;line-height:1.6}}
.sites{{padding:10px 14px 60px}}
details.site{{background:#fff;border:1px solid #e0e0e0;border-radius:6px;margin-bottom:8px;overflow:hidden}}
details.site[open]{{box-shadow:0 1px 6px rgba(0,0,0,.06)}}
summary{{cursor:pointer;padding:10px 12px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;list-style:none;user-select:none}}
summary::-webkit-details-marker{{display:none}}
summary:hover{{background:#fafafa}}
.sc{{display:flex;align-items:center}}.newbadge{{font-size:14px}}
.sname{{font-weight:600;font-size:13px}}
.home a{{color:#0078d4;font-size:11px;font-family:monospace;text-decoration:none}}
.home a:hover{{text-decoration:underline}}
.cnt{{font-size:12px;color:#444}}
.at{{font-size:11px;margin-right:8px;font-weight:600}}
.grps{{font-size:11px;color:#777;margin-left:auto;min-width:180px;text-align:right}}
.grps code{{background:#f0f0f0;padding:1px 5px;border-radius:3px;margin-left:4px}}.grps i{{color:#aaa;font-style:normal}}
.etab{{width:100%;border-collapse:collapse;border-top:1px solid #eee;font-size:12px}}
.etab th,.etab td{{padding:5px 9px;text-align:left;border-bottom:1px solid #f2f2f2;vertical-align:top}}
.etab th{{background:#fafafa;font-weight:600;position:sticky;top:110px}}
td.id{{font-family:monospace;color:#6b3fb3;white-space:nowrap}}
td.grp,td.auth,td.cat{{white-space:nowrap;font-size:11px}}
td.title{{max-width:360px}}td.url a{{color:#0078d4;word-break:break-all}}
.note{{font-size:11px;color:#888;margin-top:2px;line-height:1.4}}
details.site.hide{{display:none}}
</style></head><body>
<header>
<h1>🆕 本轮新发现 · 待审核是否纳入 <span style="font-weight:400;color:#888">{total_new} 条候选 / {new_host_count} 个主站（其中全新主站 {len(brand_new_hosts)} 个）</span></h1>
<div class="meta">第二轮全方位搜索发现的候选资源，<b>尚未</b>进入 catalog。按主站归纳：点开看逐条说明，勾选你要<b>纳入</b>的（左侧整站框可一键全选），最后点"导出纳入 ID"给我。我会用同样的摘要标准补全后并入 catalog。默认全部<b>未勾选</b>。</div>
<input type="text" id="q" placeholder="搜索：主站名 / host / 分组 / 标题 / 说明…" oninput="flt()">
<div class="bar">
  <button class="back" onclick="location.href='fluent-catalog-by-site.html'">← 返回现有目录审核（789 去留）</button>
  <span style="width:1px;height:18px;background:#ccc;margin:0 4px"></span>
  <button onclick="openAll(true)">全部展开</button>
  <button onclick="openAll(false)">全部折叠</button>
  <button onclick="selAll(true)">全部纳入</button>
  <button onclick="selAll(false)">全部不选</button>
  <button class="export" onclick="exportIds()">📥 导出纳入的 ID（0）</button>
  <span class="stat" id="stat"></span>
</div>
<div class="legend">构成：微软官方 {official_new} · 外部权威 {ext_new} · 社区 {community_new} · 第三方 {third_new}。⚠ 社区/第三方非微软官方，使用时不得称为"Fluent UI 官方库"；Vue 无微软官方专属库（官方推荐 Web Components 接入）。</div>
</header>
<div class="warn">📌 去重说明：已自动剔除与现有 catalog（789 条全量备份）URL 完全重复的 {len(dups)} 条（含 en-us/zh-cn 跨语种重复）。候选的摘要尚为一句话说明，纳入后我会按 catalog 标准补全 summary / key_points / verification。</div>
<div class="sites">
{''.join(rows_html)}
</div>
<script>
const sites=[...document.querySelectorAll('details.site')];
function flt(){{
  const q=document.getElementById('q').value.trim().toLowerCase();
  let shown=0,checked=0;
  sites.forEach(s=>{{
    const ok=!q||s.dataset.search.includes(q);
    s.classList.toggle('hide',!ok);
    if(ok){{shown++; if(q)s.open=true;}}
    const k=s.querySelectorAll('.etab input[type=checkbox]:checked').length;
    const ck=s.querySelector('.siteck'); const t=+s.dataset.total;
    ck.checked=k===t; ck.indeterminate=k>0&&k<t;
    checked+=k;
  }});
  document.getElementById('stat').innerHTML=`显示 <b>${{shown}}</b> 站 / 已勾选纳入 <b style="color:#107c10">${{checked}}</b> 条`;
  document.querySelector('.export').textContent=`📥 导出纳入的 ID（${{checked}}）`;
}}
document.querySelectorAll('.siteck').forEach(ck=>ck.addEventListener('change',e=>{{
  e.stopPropagation();
  const s=ck.closest('details.site');
  s.querySelectorAll('.etab input[type=checkbox]').forEach(c=>c.checked=ck.checked);
  flt();
}}));
document.querySelectorAll('summary').forEach(sm=>sm.addEventListener('click',e=>{{
  if(e.target.closest('.sc'))e.preventDefault();
}}));
document.querySelectorAll('.etab input[type=checkbox]').forEach(c=>c.addEventListener('change',flt));
function openAll(v){{sites.forEach(s=>s.open=v);}}
function selAll(v){{document.querySelectorAll('.etab input[type=checkbox]').forEach(c=>c.checked=v);flt();}}
function exportIds(){{
  const ids=[...document.querySelectorAll('.etab input[type=checkbox]:checked')].map(c=>c.dataset.id);
  const blob=new Blob([ids.join('\\n')],{{type:'text/plain'}});
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='discoveries-keep-ids.txt';a.click();
}}
flt();
</script></body></html>'''

open("/workspace/fluent-catalog-discoveries.html", "w", encoding="utf-8").write(doc)

# ---- report ----
print(f"候选总数(去重后): {total_new}")
print(f"  全新主站候选 host:")
for h, ents in site_list:
    print(f"    {len(ents):>3}  {h}  [{AUTH_LABEL.get(Counter(e['authority'] for e in ents).most_common(1)[0][0],'')}]")
print(f"去重跳过 {len(dups)} 条:")
for u in dups: print("   dup:", u)
print(f"\n官方 {official_new} / 外部权威 {ext_new} / 社区 {community_new} / 第三方 {third_new}")
print("written:", REF / "catalog.candidates.json")
print("written: /workspace/fluent-catalog-discoveries.html")
