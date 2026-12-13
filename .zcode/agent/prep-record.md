# 准备记录 — R1（2026-09-04）

## 项目识别
- 纯静态单文件站：index.html（HTML + 内联 CSS + 原生 JS，~1100 行）
- 数据：data/providers.json（56 平台）+ data/plans.json（95 套餐）
- 生成管线：data/_generate_data.py（含点评注入）+ data/_add_reviews.py（独立更新）
- 无后端/无数据库/无构建/无测试体系；本地 http.server 即可起服
- 技术栈：原生 JS（fetch + innerHTML 渲染）、Python3 stdlib

## 测试类型
- 白盒为主：通读 index.html 内联 JS + 两个数据脚本，追状态机/数据流/边界
- 黑盒 UI 面为辅：浏览器驱动打交互/断点/主题/几何断言
- 组合类型：白盒 + 黑盒(UI)；无 API/DB/TUI 接口面（项目不存在）

## 工具调研

验证日期：2026-09-04
- 本地知识库 .zcode/agent/tools-kb.md：45 条目，全部 ≤30 天有效
  （launch_bug_hunter.py pre 已校验通过，本地命中：browser-use 插件用于 UI 面，
  python3/node/git 系统工具用于白盒与自动化，均新鲜可用，无需重搜）
- 未走网络搜索：本地命中已覆盖本项目所需全部工具类型（本地优先原则）

## 工具选择
- 白盒：Read/Grep 读码 + node --check 语法 + python3 运行验证
- 黑盒 UI：browser-use:control-browser 插件（多断点/交互/主题/截图）
- 数据探针：python3 脚本校验 JSON 一致性
- 不选 postmcp/agent-tty/DB 工具：无对应接口面（因地制宜，不装用不到的）

## 工具就绪
- python3 / node / git：系统自带，本会话已多次使用验证 ✓
- browser-use:control-browser：本会话前轮回归测试已验证可用 ✓
- 可以开工：是

## 多工具协作
- 白盒读码发现可疑点 → browser-use 动态复现验证（上游喂下游）
- 数据探针脚本筛异常 → 白盒定位根因 → 浏览器 Live 复验修复
- 一模块一主工具：JS/数据脚本=白盒主攻，CSS 布局=浏览器主攻，互为辅助

## 准备结论
- 全部工具就绪且已验证，模块清单已建立（8 模块），可以开工：是

# 准备记录 — R11（2026-12-12）

## 项目识别
- CodePlan 比价站：静态 HTML、内联 CSS/原生 JavaScript 与 JSON 数据；无后端 API、无数据库、无构建配置。
- 数据规模：59 家 provider、127 个 plan；Coding 29 家/101 档；近期提交 3cdb5fe（UI/官方 ChatGPT 入口）与 dad2bfe（Coding 数据管线）。
- 本轮关注范围：index.html 卡片搜索、类别/对比表交互、键盘与 ARIA；data/_sync_coding.py + data/_generate_data.py；README、canonical、Open Graph、sitemap/robots 与 GitHub Pages 项目子路径。
- 项目入口 index.html；本地静态运行入口 python3 -m http.server 8765；线上为 GitHub Pages。

## 测试类型
- 白盒：原生 JS 搜索/筛选状态、Python 数据管线、静态页面和 SEO 资源契约。
- 黑盒 UI：Headless Chrome/CDP 实测桌面/移动视口、导航、滚动、链接和可访问性状态。
- 自动化：Python JSON/跨文件一致性断言、node --check、HTTP 与 SHA-256 线上资源对照。

## 工具调研
- 本地命中：.zcode/agent/tools-kb.md 于 2026-12-12 重新核验，45 条表格工具条目均通过 30 天有效期校验；项目需要的浏览器/脚本工具有官方来源。
- 浏览器工具：本机 Chrome 158 + Node 24.18.0 的 CDP/WebSocket 可运行真实页面测试；npm @playwright/mcp latest 0.0.87、Playwright latest 1.66.0，官方 README 支持 --headless 与 --cdp-endpoint。
- 来源：Playwright MCP registry https://registry.npmjs.org/%40playwright%2fmcp；Playwright registry https://registry.npmjs.org/playwright；工具知识来源与日期见 .zcode/agent/tools-kb.md（2026-12-12）。
- Python/Node/Chrome/Git 版本于 2026-12-12 本机实测；项目无 pytest.ini、package.json 或 JS 测试目录，使用本机 Python/Node 与无头 Chrome。
- NPM CLI 元数据查询因本机缓存权限报错；通过 HTTPS 直查官方 npm registry 获取版本信息。

## 工具选择
- HTML/CSS/JS：Chrome Headless + DevTools Protocol 做 Live DOM/交互/多断点断言，Node 24.18.0 做内联 JS 语法检查。
- 数据与生成：Python 3.14.4 标准库解析 JSON、复跑 _sync_coding.py 与 _generate_data.py、检查链接/ID/平台引用。
- 部署：curl 对照线上 HTML/providers/plans；gh API 核对 Pages build commit/status；不使用 API/数据库工具。

## 工具就绪
- python3 3.14.4、Node v24.18.0、npm 11.16.0、Git 2.33.0、Chrome 158.0.8127.108 可用。
- .zcode/agent/fuzz_input.py 与 minimize_repro.py 的 --help 冒烟通过；项目测试主路径为静态/浏览器验证。
- Launch Bug Hunter 前置工具知识检查于 2026-12-12 通过，模块覆盖清单结构检查 3/3 通过；可以开工：是。

## 多工具协作
- 页面交互/响应式由 Chrome/CDP 实测；数据来源与生成由 Python/JSON 探针核对；线上发布由 gh API/curl 核对。
- 每个模块一个主工具：index.html—Chrome/CDP + Node；data—Python；SEO/部署契约—静态资源对照 + gh API。

## 准备结论
- 准备完成；本轮可以开工：是。

# 准备记录 — R12（2026-12-13，接续当日中断的轮次）

## 项目识别
- CodePlan 比价站：静态单文件 index.html（内联 CSS + 原生 JS）+ data/providers.json、data/plans.json；无后端、无构建、无 CI。
- 本轮范围：无障碍与交互语义（可访问名称/状态/键盘/嵌套交互/对比度）、近期新增的平台搜索与卡片 CTA、数据面畸形输入的渲染健壮性；HEAD=ea5fbb6（R11 收尾）。
- 入口：本地静态服务（python3 -m http.server，仓库通过符号链接挂载为 /work/，HEAD 版本导出为 /head/）；线上为 GitHub Pages 项目站 /codeplan-hub/。

## 测试类型
- 黑盒 UI：Headless Chrome 158 + DevTools Protocol 驱动真实页面——无障碍树（Accessibility.queryAXTree）、可信键盘/鼠标输入（Input.dispatch*）、DOM 几何断言、多视口与明暗主题。
- 自动化：axe-core 4.14.1 全量规则扫描，覆盖 15 组「主题 × 视口 × 分类 × 状态」组合；Python 标准库契约测试。
- 白盒：通读内联 JS 渲染函数与 CSS，对可疑点写定向探针（评分畸形值矩阵、遮挡几何、悬停位移）。

## 工具调研
- 本地命中：.zcode/agent/tools-kb.md 于 2026-12-12 核验，45 条表格条目在 30 天有效期内；Playwright/CDP 类 UI 工具条目命中，本机 Chrome 158.0.8127.108 + Node v24.18.0 的 CDP/WebSocket 实测可用。
- 未命中并补搜：无障碍自动审计专用工具在库内无记录，2026-12-13 直查 npm registry——axe-core 最新 4.14.1（MPL-2.0），来源 https://registry.npmjs.org/axe-core/latest 与 https://github.com/dequefoo/axe-core；已回写 tools-kb.md。
- 下载包完整性：axe-core-4.14.1.tgz 的 SHA-1 与 registry dist.shasum、SHA-512 与 dist.integrity 均一致（2026-12-13 核对）；包解压在独立目录，仅注入一次性无头浏览器页面。
- 版本：Python 3.14.4、Git 2.33.0 本机实测；项目无 package.json/pytest 配置，测试入口为 python3 -m unittest discover -s tests。

## 工具选择
- axe-core 4.14.1：WCAG 2.x/3.x + best-practice 规则全量扫描与修后回归（UI 无障碍面主工具）。
- Headless Chrome + CDP：axe 覆盖不到的行为取证——修前/修后的 AX 名称与状态、焦点迁移、点击路由、遮挡几何、悬停位移、评分畸形值矩阵。
- Python 标准库 unittest：静态契约与数据契约（tests/test_site_contracts.py）。

## 工具就绪
- axe-core 4.14.1 注入页面后 axe.version=4.14.1；CDP 驱动的页面就绪、键盘、鼠标、AX 查询、截图均实测可用；每次运行起一次性无头 Chrome，结束即清理。
- python3 -m unittest discover -s tests 可运行；可以开工：是。

## 多工具协作
- axe 全量扫描筛出规则违规 → CDP 取修前/修后证据 → 改码 → axe + CDP 复验（上游喂下游）。
- 一模块一主工具：index.html 无障碍面 = axe-core + CDP；数据与静态契约 = Python unittest。

## 准备结论
- 准备完成；本轮可以开工：是。
