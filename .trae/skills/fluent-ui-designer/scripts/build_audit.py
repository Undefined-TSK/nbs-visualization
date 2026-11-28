#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the SINGLE unified audit preview page: fluent-catalog-audit.html
Two tabs on one page / one URL:
  A) 现有目录去留 — catalog.full-backup.json (789), default checked = IDs in catalog.json (365)
  B) 新发现纳入   — catalog.candidates.json (135), default unchecked
Each tab exports its own ID file (keep-ids.txt / discoveries-keep-ids.txt).
Single source of truth: regenerate from the three JSON references, never hand-edit HTML."""
import json, html, re
from urllib.parse import urlparse
from collections import defaultdict, Counter
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references"
backup = json.load(open(REF / "catalog.full-backup.json", encoding="utf-8"))
catalog = json.load(open(REF / "catalog.json", encoding="utf-8"))
cand = json.load(open(REF / "catalog.candidates.json", encoding="utf-8"))

kept_ids = {e["id"] for e in catalog}

AUTH_LABEL = {"microsoft-official": "微软官方", "external-authority": "外部权威",
              "community": "社区", "third-party": "第三方"}
AUTH_COLOR = {"microsoft-official": "#0078d4", "external-authority": "#0b8043",
              "community": "#666", "third-party": "#ca5010"}

# ---- host display names (existing 46 from by-site + 16 new from discoveries) ----
NAMES = {
 "react.fluentui.dev": "Fluent UI React 文档站（组件 API / Storybook）",
 "learn.microsoft.com": "Microsoft Learn 文档",
 "fluent2.microsoft.design": "Fluent 2 设计系统官网",
 "microsoft.github.io": "Microsoft GitHub Pages（Fluent UI 工具链）",
 "github.com": "GitHub 仓库（Fluent UI 各平台源码）",
 "storybooks.fluentui.dev": "Fluent UI Charts Storybook",
 "www.figma.com": "Figma 社区设计套件",
 "developer.mozilla.org": "MDN Web 文档",
 "www.microsoft.com": "Microsoft.com（设计 / 下载）",
 "inclusive.microsoft.design": "微软包容性设计",
 "www.fluentui-blazor.net": "Fluent UI Blazor（第三方实现）",
 "www.w3.org": "W3C 标准（WCAG / ARIA / 设计令牌）",
 "fast.design": "FAST 设计系统",
 "web-components.fluentui.dev": "Fluent UI Web Components",
 "microsoft.design": "Microsoft Design 博客",
 "apps.microsoft.com": "Microsoft Store 应用页",
 "fluent1.microsoft.design": "Fluent 1 官网（归档）",
 "aka.ms": "aka.ms 短链",
 "developer.microsoft.com": "Microsoft 开发者中心",
 "devblogs.microsoft.com": "Microsoft 开发者博客",
 "accessibilityinsights.io": "Accessibility Insights",
 "tr.designtokens.org": "Design Tokens 格式标准",
 "open-ui.org": "Open UI 标准",
 "html.spec.whatwg.org": "HTML 规范（WHATWG）",
 "www.a11yproject.com": "A11Y Project",
 "inclusive-components.design": "Inclusive Components",
 "react.dev": "React 官方文档",
 "react-spectrum.adobe.com": "React Aria（Adobe）",
 "www.radix-ui.com": "Radix UI Primitives",
 "www.typescriptlang.org": "TypeScript 文档",
 "storybook.js.org": "Storybook 文档",
 "vite.dev": "Vite 文档",
 "playwright.dev": "Playwright 文档",
 "vitest.dev": "Vitest 文档",
 "testing-library.com": "Testing Library",
 "developer.apple.com": "Apple Human Interface Guidelines",
 "m3.material.io": "Material Design 3",
 "carbondesignsystem.com": "Carbon Design System",
 "atlassian.design": "Atlassian Design",
 "primer.style": "GitHub Primer",
 "www.nngroup.com": "Nielsen Norman Group",
 "caniuse.com": "Can I Use",
 "stackoverflow.com": "Stack Overflow",
 "blogs.windows.com": "Windows 官方博客",
 "pub.dev": "pub.dev（Flutter fluent_ui）",
 "download.microsoft.com": "微软下载中心",
 # --- new hosts (round 2/3 discoveries) ---
 "adaptivecards.io": "Adaptive Cards 官方站",
 "adaptivecards.microsoft.com": "Adaptive Cards 新文档中心",
 "pwabuilder.com": "PWA Builder（微软官方 PWA 打包工具）",
 "www.pwabuilder.com": "PWA Builder（微软官方 PWA 打包工具）",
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
}

# ---- version supersede map: old id -> (old label, superseded-by ref, family) ----
# Only entries that are genuinely REPLACED by a newer generation.
# NOT included: M021 connected animation (still current in Win11), history-era
# design docs (M002/M003/M004/M016/M017/M018/M053 = design history, not dup),
# WPF/WinForms (parallel frameworks, still shipping).
SUPERSEDE = {
 "F247": ("Fluent 1 官网", "Fluent 2 官网 F003", "Fluent 1→2"),
 "M020": ("Fluent 1 Reveal Focus", "Fluent 2 动效规范", "Fluent 1→2"),
 "M052": ("Fluent 1 RevealBrush API", "Fluent 2 材质", "Fluent 1→2"),
 "S059": ("WinUI 2 API 总目录", "WinUI 3 · F241", "WinUI 2→3"),
 "S061": ("WinUI 2 入门", "WinUI 3 · F241", "WinUI 2→3"),
 "S074": ("WinUI 2 发行说明", "WinUI 3 / WASDK", "WinUI 2→3"),
 "F257": ("Fluent UI 旧版开发站(v8)", "React v9 · F244", "React v8→v9"),
 "M043": ("UWP · Xbox/TV 设计（归档）", "Windows App SDK", "UWP→WASDK"),
}

def host(u):
    try: return urlparse(u or "").netloc.lower()
    except: return ""

def esc(s): return html.escape(s or "", quote=True)

def site_block(idx, h, ents, *, mode):
    """mode: 'keep' (section A, default checked by kept_ids) | 'add' (section B, default unchecked)"""
    total = len(ents)
    name = NAMES.get(h, h)
    homepage = "https://" + h + "/"
    auth = Counter(e["authority"] for e in ents)
    auth_tags = "".join(
        f'<span class="at" style="color:{AUTH_COLOR.get(a,"#666")}">{AUTH_LABEL.get(a,a)} {n}</span>'
        for a, n in auth.most_common())
    groups = Counter(e["group"] for e in ents)
    grp_html = " · ".join(f'<code>{g}</code><i>{n}</i>' for g, n in groups.most_common(6))
    ent_rows = []
    site_search = [h, name]
    n_anom = 0
    for e in ents:
        if mode == "keep":
            is_kept = e["id"] in kept_ids
            sup = SUPERSEDE.get(e["id"])
            default_on = is_kept and not sup      # 旧代默认不勾
            ver = e.get("verification", "verified")
            anom = ver != "verified"
            if anom: n_anom += 1
            if ver == "verified":
                ver_html = '<span class="v-ok">verified</span>'
            elif ver == "limited":
                ver_html = '<span class="v-lim">limited</span>'
            else:
                ver_html = '<span class="v-err">error</span>'
            if anom:
                ver_html += '<span class="ea" title="登录重定向 / 403 / limited / error">⚠</span>'
            if sup:
                st = '<td class="st d">⏳旧代</td>'
                vbadge = f'<div class="vbadge old" title="已被取代">⏳ {esc(sup[2])} 旧代 · 已被 <b>{esc(sup[1])}</b> 取代</div>'
            elif is_kept:
                st = '<td class="st k">✅保留</td>'; vbadge = ''
            else:
                st = '<td class="st d">✂删减</td>'; vbadge = ''
            checked = " checked" if default_on else ""
            title = f'{e.get("chinese_title","")} — {e.get("title","")}'.strip(" —")
            summary = e.get("summary", "")
            note_div = (f'<div class="note">{esc(summary)}</div>' if summary else "") + vbadge
            search = f'{e["id"]} {title} {e.get("url","")} {e.get("group","")} {e.get("category","")} {summary}'.lower()
            ent_rows.append(f'''<tr class="erow" data-id="{e['id']}" data-search="{esc(search)}">
  <td class="ck"><input type="checkbox"{checked} data-id="{e['id']}"></td>
  <td class="id">{e['id']}</td>
  {st}
  <td class="grp">{esc(e.get("group",""))}</td>
  <td class="auth" style="color:{AUTH_COLOR.get(e.get('authority'),'#666')}">{AUTH_LABEL.get(e.get('authority'),e.get('authority'))}</td>
  <td class="ver">{ver_html}</td>
  <td class="title">{esc(title)}{note_div}</td>
  <td class="url"><a href="{esc(e.get('url',''))}" target="_blank" rel="noopener">{esc(e.get('url',''))}</a></td>
</tr>''')
        else:  # add
            title = f'{e.get("chinese_title","")} — {e.get("title","")}'.strip(" —")
            search = f'{e["id"]} {title} {e.get("url","")} {e.get("group","")} {e.get("category","")} {e.get("note","")}'.lower()
            ent_rows.append(f'''<tr class="erow" data-id="{e['id']}" data-search="{esc(search)}">
  <td class="ck"><input type="checkbox" data-id="{e['id']}"></td>
  <td class="id">{e['id']}</td>
  <td class="grp">{esc(e.get("group",""))}</td>
  <td class="auth" style="color:{AUTH_COLOR.get(e.get('authority'),'#666')}">{AUTH_LABEL.get(e.get('authority'),e.get('authority'))}</td>
  <td class="cat">{esc(e.get("category",""))}</td>
  <td class="title">{esc(title)}<div class="note">{esc(e.get("note",""))}</div></td>
  <td class="url"><a href="{esc(e.get('url',''))}" target="_blank" rel="noopener">{esc(e.get('url',''))}</a></td>
</tr>''')
        site_search.append(search)
    # site data attrs
    if mode == "keep":
        n_kept = sum(1 for e in ents if e["id"] in kept_ids and e["id"] not in SUPERSEDE)  # 默认勾选数
        official = 1 if all(e.get("authority") == "microsoft-official" for e in ents) else 0
        n_old = sum(1 for e in ents if e["id"] in SUPERSEDE)
        data_attrs = f'data-total="{total}" data-kept="{n_kept}" data-anom="{n_anom}" data-official="{official}" data-old="{1 if n_old else 0}"'
        cnt_html = f'<span class="cnt"><b>{total}</b> 条 · 保留 <span class="gk">{n_kept}</span></span>'
        if n_old: cnt_html += f'<span class="anom" style="background:#fde7e9;color:#a4262c;border-color:#f3b6ba" title="该站有 {n_old} 条旧代版本">⏳ {n_old}</span>'
        if n_anom: cnt_html += f'<span class="anom" title="该站有 {n_anom} 条异常">⚠ {n_anom}</span>'
        thead = '<tr><th>保留</th><th>ID</th><th>状态</th><th>分组</th><th>权威</th><th>核验</th><th>标题 / 摘要</th><th>URL</th></tr>'
    else:
        data_attrs = f'data-total="{total}"'
        cnt_html = f'<span class="cnt">候选 <b>{total}</b> 条</span>'
        thead = '<tr><th>纳入</th><th>ID</th><th>分组</th><th>权威</th><th>类别</th><th>标题 / 说明</th><th>URL</th></tr>'
    return f'''<details class="site" {data_attrs} data-search="{esc(' '.join(site_search).lower())}">
  <summary>
    <span class="sc"><input type="checkbox" class="siteck" data-idx="{idx}" title="整站操作"></span>
    <span class="sname">{esc(name)}</span>
    <span class="home"><a href="{homepage}" target="_blank" rel="noopener">{esc(h)}</a></span>
    {cnt_html}
    <span class="auths">{auth_tags}</span>
    <span class="grps">{grp_html}</span>
  </summary>
  <div class="tscroll"><table class="etab"><thead>{thead}</thead><tbody>
  {''.join(ent_rows)}
  </tbody></table></div>
</details>'''

# ---------- Section A: existing 789 ----------
sitesA = defaultdict(list)
for e in backup:
    sitesA[host(e.get("url") or e.get("final_url"))].append(e)
site_listA = sorted(sitesA.items(), key=lambda x: -len(x[1]))
rowsA = [site_block(i, h, ents, mode="keep") for i, (h, ents) in enumerate(site_listA)]
totalA = len(backup)
keptA = sum(1 for e in backup if e["id"] in kept_ids and e["id"] not in SUPERSEDE)  # 默认勾选：现行版
oldA = sum(1 for e in backup if e["id"] in SUPERSEDE)
hostsA = len(site_listA)
anomA = sum(1 for e in backup if e.get("verification") != "verified")
cutSitesA = sum(1 for h, ents in site_listA if any(e["id"] not in kept_ids for e in ents))
oldSitesA = sum(1 for h, ents in site_listA if any(e["id"] in SUPERSEDE for e in ents))
officialSitesA = sum(1 for h, ents in site_listA if all(e.get("authority") == "microsoft-official" for e in ents))

# ---------- Section B: new 135 ----------
sitesB = defaultdict(list)
for e in cand:
    sitesB[e.get("host") or host(e.get("url"))].append(e)
site_listB = sorted(sitesB.items(), key=lambda x: -len(x[1]))
rowsB = [site_block(i, h, ents, mode="add") for i, (h, ents) in enumerate(site_listB)]
totalB = len(cand)
hostsB = len(site_listB)
existing_hosts = set(host(e.get("url") or e.get("final_url")) for e in backup)
brand_newB = sum(1 for h, _ in site_listB if h not in existing_hosts)
authB = Counter(e["authority"] for e in cand)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:"Segoe UI",system-ui,sans-serif;background:#f6f6f6;color:#1f1f1f;font-size:13px}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid #e0e0e0;padding:10px 16px;z-index:30;box-shadow:0 1px 4px rgba(0,0,0,.08)}
h1{margin:0 0 6px;font-size:15px}.meta{color:#666;font-size:12px;margin-bottom:8px;line-height:1.6}
.tabs{display:flex;gap:0;margin:8px 0 0;border-bottom:2px solid #e0e0e0}
.tabs button{padding:7px 16px;border:none;background:none;cursor:pointer;font-size:13px;color:#666;border-bottom:2px solid transparent;margin-bottom:-2px}
.tabs button.on{color:#0078d4;border-bottom-color:#0078d4;font-weight:600}
.tabs button .num{color:#aaa;font-weight:400}
.panel{display:none}.panel.on{display:block}
input[type=text]{width:100%;max-width:560px;padding:6px 10px;border:1px solid #ccc;border-radius:4px;font-size:13px}
.bar{display:flex;gap:6px;flex-wrap:wrap;margin-top:7px;align-items:center}
.bar button{padding:4px 10px;border:1px solid #ccc;background:#fff;border-radius:12px;cursor:pointer;font-size:12px}
.bar button.on{background:#0078d4;color:#fff;border-color:#0078d4}
.bar .export{background:#107c10;color:#fff;border-color:#107c10;margin-left:8px}
.stat{font-size:12px;color:#444;margin-left:auto}.stat b{color:#107c10}
.legend{font-size:11px;color:#888;margin-top:6px;line-height:1.5}
.warn{background:#fff4ce;border:1px solid #f0d060;color:#8a6d00;padding:8px 12px;border-radius:6px;margin:8px 0;font-size:12px;line-height:1.6}
.sites{padding:10px 14px 60px}
.tscroll{overflow-x:auto;overflow-y:visible;-webkit-overflow-scrolling:touch;max-width:100%}
details.site{background:#fff;border:1px solid #e0e0e0;border-radius:6px;margin-bottom:8px;overflow:hidden}
details.site[open]{box-shadow:0 1px 6px rgba(0,0,0,.06)}
summary{cursor:pointer;padding:10px 12px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;list-style:none;user-select:none}
summary::-webkit-details-marker{display:none}summary:hover{background:#fafafa}
.sc{display:flex;align-items:center}
.sname{font-weight:600;font-size:13px}
.home a{color:#0078d4;font-size:11px;font-family:monospace;text-decoration:none}.home a:hover{text-decoration:underline}
.cnt{font-size:12px;color:#444}.cnt .gk{color:#107c10;font-weight:600}
.at{font-size:11px;margin-right:8px;font-weight:600}
.anom{background:#fff4ce;color:#8a6d00;border:1px solid #f0d060;border-radius:10px;padding:1px 8px;font-size:11px;font-weight:600;cursor:help}
.grps{font-size:11px;color:#777;margin-left:auto;min-width:180px;text-align:right}
.grps code{background:#f0f0f0;padding:1px 5px;border-radius:3px;margin-left:4px}.grps i{color:#aaa;font-style:normal}
.etab{width:max-content;min-width:100%;border-collapse:collapse;border-top:1px solid #eee;font-size:12px}
.etab th,.etab td{padding:5px 9px;text-align:left;border-bottom:1px solid #f2f2f2;vertical-align:top}
.etab th{background:#fafafa;font-weight:600;white-space:nowrap}
td.ck{min-width:42px;width:42px;text-align:center}
td.id{font-family:monospace;color:#0078d4;white-space:nowrap;min-width:64px}
td.st{min-width:78px}
td.st.k{color:#107c10;font-weight:600;white-space:nowrap}td.st.d{color:#d13438;font-weight:600;white-space:nowrap}
td.grp,td.auth,td.ver,td.cat{white-space:nowrap;font-size:11px;min-width:80px}
td.title{min-width:300px;max-width:420px}td.url{min-width:260px}td.url a{color:#0078d4;word-break:break-all}
.note{font-size:11px;color:#888;margin-top:2px;line-height:1.4}
.v-ok{color:#107c10;font-weight:600}.v-lim{color:#ca5010}.v-err{color:#d13438;font-weight:600}
.vbadge{display:inline-block;font-size:10px;padding:2px 7px;border-radius:8px;margin-top:4px;font-weight:600}
.vbadge.old{background:#fde7e9;color:#a4262c;border:1px solid #f3b6ba}
.ea{color:#ca5010;margin-left:4px}
details.site.hide{display:none}
"""

JS = """
function initPanel(panel, exportName){
  const sites=[...panel.querySelectorAll('details.site')];
  const q=panel.querySelector('input.pq');
  const stat=panel.querySelector('.stat');
  const exp=panel.querySelector('.export');
  let curF='';
  function siteCheckedCount(s){return s.querySelectorAll('.etab input[type=checkbox]:checked').length;}
  function flt(){
    const v=(q.value||'').trim().toLowerCase();
    let shown=0,checked=0;
    sites.forEach(s=>{
      const ds=s.dataset; let ok=true;
      if(curF==='anom' && +ds.anom===0)ok=false;
      if(curF==='cut' && +ds.kept>=+ds.total)ok=false;
      if(curF==='old' && +ds.old!==1)ok=false;
      if(curF==='ms' && +ds.official!==1)ok=false;
      if(curF==='3p' && +ds.official===1)ok=false;
      if(v && !ds.search.includes(v))ok=false;
      s.classList.toggle('hide',!ok);
      if(ok){shown++; if(v)s.open=true;}
      checked+=siteCheckedCount(s);
      const ck=s.querySelector('.siteck'); const t=+ds.total, k=siteCheckedCount(s);
      ck.checked=k===t; ck.indeterminate=k>0&&k<t;
      const gk=s.querySelector('.cnt .gk'); if(gk)gk.textContent=k;
    });
    stat.innerHTML='显示 <b>'+shown+'</b> 站 / 已勾选 <b style="color:#107c10">'+checked+'</b> 条';
    exp.textContent='📥 导出勾选 ID（'+checked+'）';
  }
  q.addEventListener('input',flt);
  panel.querySelector('.bar').addEventListener('click',e=>{
    const b=e.target.closest('button[data-f]'); if(!b)return;
    panel.querySelectorAll('.bar button[data-f]').forEach(x=>x.classList.remove('on'));
    b.classList.add('on'); curF=b.dataset.f; flt();
  });
  panel.querySelectorAll('.siteck').forEach(ck=>ck.addEventListener('change',e=>{
    e.stopPropagation();
    const s=ck.closest('details.site');
    s.querySelectorAll('.etab input[type=checkbox]').forEach(c=>c.checked=ck.checked);
    flt();
  }));
  panel.querySelectorAll('summary').forEach(sm=>sm.addEventListener('click',e=>{
    if(e.target.closest('.sc'))e.preventDefault();
  }));
  panel.querySelectorAll('.etab input[type=checkbox]').forEach(c=>c.addEventListener('change',flt));
  panel.querySelector('[data-act="open"]').addEventListener('click',()=>{sites.forEach(s=>s.open=true);});
  panel.querySelector('[data-act="close"]').addEventListener('click',()=>{sites.forEach(s=>s.open=false);});
  panel.querySelector('[data-act="all"]').addEventListener('click',()=>{panel.querySelectorAll('.etab input[type=checkbox]').forEach(c=>c.checked=true);flt();});
  panel.querySelector('[data-act="none"]').addEventListener('click',()=>{panel.querySelectorAll('.etab input[type=checkbox]').forEach(c=>c.checked=false);flt();});
  exp.addEventListener('click',()=>{
    const ids=[...panel.querySelectorAll('.etab input[type=checkbox]:checked')].map(c=>c.dataset.id);
    const blob=new Blob([ids.join('\\n')],{type:'text/plain'});
    const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=exportName;a.click();
  });
  flt();
}
initPanel(document.getElementById('panelA'),'keep-ids.txt');
initPanel(document.getElementById('panelB'),'discoveries-keep-ids.txt');
// tab switch
document.querySelectorAll('.tabs button').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('.tabs button').forEach(x=>x.classList.remove('on'));
  document.querySelectorAll('.panel').forEach(p=>p.classList.remove('on'));
  b.classList.add('on');
  document.getElementById(b.dataset.tab).classList.add('on');
}));
"""

# filter bar for A only (anom/cut/ms/3p); B has none
barA = f'''<div class="bar">
  <button data-f="" class="on">全部 {hostsA} 站</button>
  <button data-f="anom">⚠ 仅看有异常 ({sum(1 for h,ents in site_listA if any(e.get("verification")!="verified" for e in ents))})</button>
  <button data-f="cut">✂ 仅看被删减过 ({cutSitesA})</button>
  <button data-f="old">⏳ 仅看含旧代版本 ({oldSitesA})</button>
  <button data-f="ms">🏢 仅微软官方 ({officialSitesA})</button>
  <button data-f="3p">🧩 仅含第三方/社区 ({hostsA-officialSitesA})</button>
  <span style="width:1px;height:18px;background:#ccc;margin:0 4px"></span>
  <button data-act="open">全部展开</button>
  <button data-act="close">全部折叠</button>
  <button data-act="all">全部保留</button>
  <button data-act="none">全部不选</button>
  <button class="export">📥 导出勾选 ID（0）</button>
  <span class="stat"></span>
</div>
<div class="legend">权威色：<span style="color:#0078d4">■ 微软官方</span> <span style="color:#0b8043">■ 外部权威</span> <span style="color:#ca5010">■ 第三方</span> <span style="color:#666">■ 社区</span> · 异常 {anomA} 条（limited / error，需人工复核）。<b>默认勾选 = 现行版 {keptA} 条</b>；另有 <b>⏳旧代 {oldA} 条</b>（Fluent 1 / WinUI 2 / React v8 / UWP，已被新代取代）默认<b>不勾</b>。设计史料（XP/Vista/Metro/NEON）与 WPF/WinForms 属并行/历史资料，照常保留。</div>'''

barB = f'''<div class="bar">
  <span style="font-size:12px;color:#666">默认全部<b>未勾选</b>，勾选你要纳入的。</span>
  <span style="width:1px;height:18px;background:#ccc;margin:0 4px"></span>
  <button data-act="open">全部展开</button>
  <button data-act="close">全部折叠</button>
  <button data-act="all">全部纳入</button>
  <button data-act="none">全部不选</button>
  <button class="export">📥 导出勾选 ID（0）</button>
  <span class="stat"></span>
</div>
<div class="legend">构成：微软官方 {authB.get("microsoft-official",0)} · 外部权威 {authB.get("external-authority",0)} · 社区 {authB.get("community",0)} · 第三方 {authB.get("third-party",0)}。其中 {brand_newB} 个主站为现有目录从未收录的全新主站。⚠ 社区/第三方非微软官方，Vue 无微软官方专属库（官方推荐 Web Components 接入）。</div>'''

doc = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>Fluent 目录 · 最终审核（最新版）</title>
<style>{CSS}</style></head><body>
<header>
<h1>🗂 Fluent 目录 · 最终审核（最新版）<span style="font-weight:400;color:#888">  一页搞定：现有目录去留 + 新发现纳入</span></h1>
<div class="meta">同一个审核界面，两个标签页。① 现有 789 条决定<b>去留</b>（默认勾<b>现行版 {keptA} 条</b>，旧代 {oldA} 条默认不勾）；② 新发现 135 条决定<b>是否纳入</b>（默认全未勾）。各自导出一个 ID 文件给我，我严格按你的勾选重建 catalog，不擅自增删。</div>
<div class="tabs">
  <button data-tab="panelA" class="on">① 现有目录去留 <span class="num">789 条 / {hostsA} 主站</span></button>
  <button data-tab="panelB">② 新发现纳入 <span class="num">135 条候选 / {hostsB} 主站（{brand_newB} 全新）</span></button>
</div>
</header>

<div class="panel on" id="panelA">
<div class="warn">📌 去留说明：这里是 <b>catalog.full-backup.json</b> 全量 {totalA} 条。✅保留 = 现行版本（默认勾选）；⏳旧代 = 已被新代取代（Fluent 1 / WinUI 2 / React v8 / UWP，默认<b>不勾</b>）；✂删减 = 精简时砍掉的。你会保留的 = 导出 <code>keep-ids.txt</code>。</div>
<div style="padding:10px 14px 0"><input type="text" class="pq" placeholder="搜索：主站名 / host / 板块 / 标题 / ID / 摘要…"></div>
{barA}
<div class="sites">
{''.join(rowsA)}
</div>
</div>

<div class="panel" id="panelB">
<div class="warn">📌 纳入说明：这里是本轮（含官方 GitHub 仓库深挖）发现的 <b>{totalB}</b> 条候选，<b>尚未</b>进入 catalog。按主站归纳，点开看逐条说明；候选摘要尚为一句话，纳入后我会按 catalog 标准补全 summary / key_points / verification。最后导出 <code>discoveries-keep-ids.txt</code>。</div>
<div style="padding:10px 14px 0"><input type="text" class="pq" placeholder="搜索：主站名 / host / 分组 / 标题 / 说明…"></div>
{barB}
<div class="sites">
{''.join(rowsB)}
</div>
</div>

<script>{JS}</script>
</body></html>'''

out = Path("/workspace/fluent-catalog-audit.html")
out.write_text(doc, encoding="utf-8")

print(f"written: {out}  ({out.stat().st_size} bytes)")
print(f"  panelA: {totalA} entries / {hostsA} hosts / default-keep {keptA} / superseded-old {oldA} / anomaly {anomA} / cut-sites {cutSitesA}")
print(f"  panelB: {totalB} entries / {hostsB} hosts / brand-new {brand_newB}")
