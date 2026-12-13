# bug-hunter 测试报告 — codeplan-hub（boke）

> 终局报告 · 2026-09-04 · 模式：自动修复（用户确认）
> 目标：纯静态单文件站 index.html + data 生成管线（Python3 stdlib）

## 总览

| 指标 | 值 |
|---|---|
| 存活轮数 | 10 轮（R1–R10） |
| 累计发现 | **17 项**（计命）+ 1 项同根因去重（R10 死 CSS 第二轮） |
| 修复状态 | **18 项全部 fixed**（0 unfixed / 0 不可修复 / 0 欺诈） |
| 寿命终点 | life=8（初值 1，净 +7） |
| 模块覆盖 | **8/8 = 100%**（全部「已覆盖」） |
| 提交 | 每轮独立提交：b2049e7 / 9717b22 / 50fd669 / 71062e1 / 5760982 / e5e8021 / aaea61c / 181f105 / bce283a 等，全部已推送 origin/main |

## 发现清单（按严重度排序）

### 安全级（2）

**11. esc 纪律契约违规（潜在 XSS）** — fixed · R6 · e5e8021
- 证据：index.html 自声明「所有 JSON 数据插入 innerHTML 必须经过 esc」，但 `m.concurrency` / `m.calls`(×2) / `prov.rating` / `plan.inputPricePerMillion` 五处插槽漏转义
- 红：注入 `<img src=x onerror>` 载荷后 DOM 出现真实 img 元素（data-id 可被页面内验证）
- 绿：补 esc/Number 约束后同载荷仅显示为文本；README 明确邀请用户直接编辑 JSON，数据面不可信，防御纵深成立

**15/16. 错误路径与存储访问加固** — fixed · R8 · 181f105
- 15：catch 分支 `e.message` 未转义，JSON 解析错误消息嵌响应体原文——损坏数据文件可注入（绿测试：载荷以转义文本显示，onerror 不触发）
- 16：主脚本 `initTheme/toggleTheme` 裸访问 localStorage（头部内联脚本有 try/catch、主脚本没有），隐私加固配置下整段主脚本死亡（fetch/事件绑定全不执行）。两函数兜底后回归 dark↔light 切换与持久化正确

### 功能级（5）

**1. 促销价语义颠倒** — fixed · R1 · b2049e7
- 15 条套餐 originalPrice 误存首月促销价，页面渲染「现价¥40 + 划线~~¥7.9~~」；源头置 None（促销信息保留在 benefits），红测试 15→0 转绿，Live 复验「¥40 仅月付」无错误划线、稳明正确划线（¥30 ~~¥99~~）保留

**2. 移动端整页横向溢出** — fixed · R1 · b2049e7
- 375px 视口 scrollWidth 442>375（67px），根因 `.billing-tabs` 无响应式处理（同族 `.cat-tabs` 有 overflow-x 而 billing 遗漏）；@media≤860px flex-wrap 后 Live 复验溢出=false

**3. hash 路由单向** — fixed · R1 · b2049e7
- switchCategory 写 location.hash 无 hashchange 监听，后退后 URL=#token 页面停留 video；补监听后后退/前进双向回归通过

**9. 「当前：undefined」上屏** — fixed · R5 · 5760982
- catNames 映射缺 discontinued 键；改复用 CAT_LABELS 单一来源，6 分类绿测试全过、全页无 undefined

**10. 周付订阅误标买断价** — fixed · R5 · 5760982
- OpenStarry 星序版(周) 三处显示「一次性」（¥9.9 会被误读为永久买断）；build_billing_note 按 billingLabel 区分「仅周付」，稳明限购活动语义不变

### 契约/语义级（4）

**5. 季/年付列口径歧义** — fixed · R2 · 9717b22
- 列值是月均价（$4.50=$5×0.9）但列头「季付均价」可读成季总价（3 倍偏差）；列头/筛选器/README 统一「季付折月均/年付折月均」

**6. headline 与 plans 数据脱节** — fixed · R3 · 50fd669
- 腾讯 Token「8档/¥28起」实际 4 档 ¥39 起；Kimi「¥39起」为已废弃首月价（实际 ¥49）；修复后 56 家起步价全量审计 PASS

**13. 数据加载失败错误路径不完整** — fixed · R7 · aaea61c
- 404 时提示难懂 SyntaxError 且误导；空筛选栏/计费 tab 在错误态残留。fetchJSON 加 r.ok 检查、catch 隐藏控件；黑盒复验 404 提示真因+控件隐藏

**4. sitemap 6 条 hash URL 无效** — fixed · R2 · 9717b22
- 搜索引擎忽略 fragment，等于首页重复声明 6 次；精简为唯一可索引首页

### 一致性/文档级（4）

**7. badge 枚举映射缺口** — fixed · R3 · 50fd669：售罄/团队无映射 fallback 灰色，补 b-soldout（红）/b-team（青）含深色主题
**12. fReset 状态矛盾** — fixed · R6 · e5e8021：重置按钮能清 billing 却在 billing-only 时禁用；active 判定补 billing
**14. .gitignore 资产陷阱** — fixed · R7 · aaea61c：`*.png` 会静默忽略规划中的 og-image.png，加 `!og-image.png` 例外
**17. README 徽章枚举失真** — fixed · R9 · bce283a：7 种 vs 实际 9 种，补全

### 死代码（2）

**8. 死 CSS 64 行**（13 组选择器）— fixed · R4 · 71062e1 前身
**18. 死 CSS 残留 5 行**（.rm/.add-hint/.model-spec/.k）— fixed · R10 · 71062e1（R4 同根因去重不计命）
- 全量 141 class 使用率扫描死类清零；index.html 1110 → 1055 行

## 模块覆盖清单（终局校验）

| 模块 | 状态 | 发现数 |
|---|---|---|
| index.html/JS 渲染与状态机 | 已覆盖 | 3（Bug3/9/12） |
| index.html/价格与数字处理 | 已覆盖 | 2（Bug1/5） |
| index.html/CSS 布局与响应式 | 已覆盖 | 2（Bug2/8+18） |
| index.html/SEO meta 与结构 | 已覆盖 | 1（Bug4） |
| data/_generate_data.py | 已覆盖 | 2（Bug1/6/10 相关） |
| data/_add_reviews.py | 已覆盖 | 0 |
| data JSON 一致性 | 已覆盖 | 3（Bug6/7/17 相关） |
| robots/sitemap/LICENSE/README/.gitignore | 已覆盖 | 2（Bug14/17） |

**已覆盖 8/8 = 100%**

## 测试覆盖情况

- 白盒：JS 全部渲染函数/状态机/映射表逐插槽审计；Python 生成管线逐函数审查
- 黑盒 UI：browser-use 活体验证——6 分类循环、筛选组合（平台/模型/计费/价格上限含负数/小数/科学计数法/NaN 边界）、卡片单击/双击/键盘 Enter、hash 后退/前进、主题切换持久化、375/768/1024/1440 四断点溢出检测、暗色对比度抽检、404 降级路径
- 模糊：畸形数据 14 项变异矩阵（4 项 THROW 均安全降级到错误卡）
- 每项修复：红测试（或红复现）→ 修复 → 绿测试 → 浏览器 Live 复验原场景 → 全量回归

## 遗留风险与未修复项（截至 R12 / 2026-12-13）

无未修复 bug。以下为**需用户决策**的已知事项（非 bug，不擅自改动）：
1. **对比度（WCAG 1.4.3）**——R10 只抽检了暗色次级文字（3.7–4.0，AA 大字达标、正文级不达标）；R12 用 axe-core 全量实测，范围比当时记录的大得多：
   - 次级文字 `--ink-4`：浅色 `#9a9a9a` 仅 2.4–2.8:1，暗色 `#71717a` 3.1–4.0:1；
   - 平台强调色直接当文字色/白字底色：29 张 Coding 卡片中 20 张的 CTA 文字不达标（暗色下 13 张），「开通」按钮 64 处白字不达标，最低 1.74:1（美团 `#4ade80`）；
   - 状态色：「待核实」`#d97706` 3.19:1（浅色主题 238 处），徽章/赠送标签 104 处在 2.4–4.0:1。
   修后 axe 除 `color-contrast` 外零违规；修复方式 = 调整配色（会改变视觉层级），是否执行待确认。
2. **桌面端对比表横向溢出但无滑动提示**：>860px 时提示 `display:none`，1440 视口下表格溢出 242px，而 README 写「对比表提供横向滑动提示」（R12-NOTE-01）。
3. **GitHub Pages 项目站 robots 限制**：`/codeplan-hub/robots.txt` 可访问，但主机根 `/robots.txt` 为 404，sitemap 需经 Search Console 手动提交（R11 记录）。

已关闭：`codeplan.example.com` 占位域名与缺失 `og-image.png`（R11）；AtomCode、京东云空官网链接（R11）。

## R11 follow-up（2026-12-13）

- 关闭 R10 留下的站点地址与社交图片问题：canonical/OG/JSON-LD/sitemap/robots 统一到 GitHub Pages 项目 URL；新增 1200×630 og-image.png；品牌链接改为相对项目路径；补齐京东云已下架卡片的空官网链接。
- 关闭已知空官网链接遗留：AtomCode 使用官方站点，已下架京东云卡片使用 https://www.jdcloud.com/；新增回归检查，provider 卡片 URL 不得为空。
- 新修：平台/模型筛选关联可访问 label；键盘选卡后焦点转至结果区；加载错误时禁用搜索以保留真实诊断；更新全站日期措辞并在每行显示 plan.asOf。
- 修正 Token 端 ChatGPT、阿里 Token、Alaya、腾讯 Token 的旧评论/档位声明与生成套餐行不一致；此类重复 R3“摘要与明细脱节”根因，未另计命。
- 验证：python3 -m unittest discover -s tests（14 passed）；site metadata/data/freshness 红绿合同测试全绿；Chrome 158 CDP 在 375×844 验收筛选名称、焦点移动、error/search 与逐套餐日期；数据生成与 Python/JS 语法检查通过。
- 平台限制：GitHub Pages 项目站的 /codeplan-hub/robots.txt 可访问，但 origin-root /robots.txt 返回 404，故 Sitemap directive 不会通过标准 root robots 自动发现；如需自动提交，需 Search Console 手动提交 sitemap 或配置用户根站点。

## R12 follow-up（2026-12-13，接续当日中断的轮次）

- 背景：R12 由上一会话于 21:49 开局（`pre` 快照 = R11 终态）后在 22:22 左右中断，工作区留有 3 处未提交改动且没有 findings 留痕。本轮先用 CDP 对这 3 处逐条做修前/修后实测，再继续挖掘。
- 主题：无障碍与交互语义。axe-core 4.14.1 全量规则 × 15 组配置（明/暗 × 375/1440 × coding/token/video × 选中/搜索空态）+ CDP 行为取证。
- 计命修复 5 项：
  - R12-01 卡片 CTA：`div[role=button]` 内嵌 `<a>`（axe nested-interactive×29）→ 原生 `<button>`；补全遗留版本丢失的平台名上下文（名称 = 视觉隐藏「平台名，」+ 可见文案，选中态由 `aria-pressed` 表达）。
  - R12-02 主题切换按钮暴露 `aria-pressed`，初始化与每次切换后同步。
  - R12-03 星级 SVG 补 `role="img"` + 文本替代（原先是无名 image）。
  - R12-04 非数值评分归一（原先 `clip-path: inset(0 NaN% 0 0)` 被丢弃 = 满星，且排到前列）。
  - R12-05 选中卡片 ✓ 角标不再遮挡类型徽章（原相交 107px²）。
- 不计命修复 2 项：R12-06 卡片 CTA 悬停箭头动效从未生效（超出单轮上限）；R12-DUP-01「免费」徽章缺暗色变体（R3 徽章覆盖同族复发）。
- 回退 1 项：R12-REJECT-01 滚动提示去 `aria-hidden`——实测 HEAD 本就能算出 region 描述，改动无效且会造成重复播报。
- 验证：`python3 -m unittest discover -s tests`（21 passed，其中 5 个为本轮红→绿契约、1 个为数据契约护栏）；CDP Live 复验 36/36；修后 axe 除 `color-contrast` 外零违规；320/360/512/768/1024 视口无整页横向溢出；分类切换、hash 后退、搜索/空态、数据 404 错误态回归通过；HEAD 与修后的卡片顺序逐项一致。
- 结算：credited=5，delta=+4，life 12→16，found_total 22→27，rounds_completed=12。
- 留给用户：对比度（遗留项 1）与桌面端滑动提示（遗留项 2）需决定是否处理。

## 下次重启建议

- 错题集 `.zcode/agent/mistake-book.md` 已沉淀 32 条根因模式（双头映射漏键 ×3、摘要与明细脱节 ×3、esc 纪律、错误路径收尾、响应式同族排查、嵌套交互控件、状态未暴露、图形无文本替代、畸形数值、浮层未预留空间等），复用价值高于重挖
- UI 面优先用 axe-core 全量扫描起手（tools-kb 有条目），再用 CDP 对规则违规与几何/焦点/状态做修前修后取证；接手中断轮次时先实测继承的未提交改动
- 数据变动时运行 `python3 -m unittest discover -s tests` 与数据生成管线；检查 provider 概要与 plan 行数/价格、originalPrice>price、badge 枚举与 BADGE_CLASS（含暗色变体）、rating 数值范围
- Bug Hunter 外部基线：每轮使用 `launch_bug_hunter.py pre` 实际输出的 BH_PRE_BASELINE；不要将 R1 示例值当作当前基线。
