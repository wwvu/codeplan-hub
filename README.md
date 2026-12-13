# CodePlan·比价

> 中立、免费的 AI 套餐对比站。覆盖 Coding / Token / Video / Image / Audio 五大场景 + 已下架归档，58 家展示平台（另有 1 家中转站数据保留未上线）、127 个套餐档位，一个页面全搞定。

**Coding 最近核验 2026.12.10** · 其他套餐显示各自核验日期 · 人工核对 · 非爬虫抓取 · 深/浅主题

---

## ✨ 特性

- **5 大场景 + 已下架归档**：Coding / Token / Video / Image / Audio / 已下架，分类 tab 切换（中转站 relay 数据保留但未上线，不计入展示）
- **平台目录**：按平台名、模型名或套餐名即时搜索；卡片展示星级、编辑点评、代表模型和最低价，点卡片筛选下方对比表
- **12 列对比大表**：平台 / 方案 / 开通 / 月付 / 季付折月均 / 年付折月均 / 5h额度 / 周额度 / 月总额度 / 支持模型 / 额外权益 / 备注
- **多维度筛选**：平台下拉、模型下拉、月付/季付折月均/年付折月均上限、计费方式（全部/Coding/Token/Credits），组合生效
- **跨币种折算**：美元套餐自动按 7.2 汇率折算人民币参与排序和价格筛选，显示 `$20 ≈¥144`
- **排行徽章**：入门 / 性价比 / 进阶 / 旗舰 / 活动 / 免费 / 按量 / 售罄 / 团队，同分内可置顶 featured 平台
- **深 / 浅主题**：跟随系统 + 手动切换，localStorage 持久化
- **响应式**：桌面 3 列卡片，移动单列；类别栏和对比表提供横向滑动提示；页面不横向溢出
- **纯静态**：单文件 HTML + JSON 数据，无构建工具，无后端

## 📂 分类与覆盖

| 分类 | 平台数 | 说明 |
|---|---|---|
| 💻 Coding | 29 | 按次订阅的编程套餐（智谱/稳明/字节方舟/Kimi/腾讯/WM AI/OpenDesign/CommandCode…） |
| 🎫 Token | 9 | 按 token 计费（阿里/小米/方舟/腾讯/TaoToken…） |
| 🎬 Video | 8 | 视频生成平台概览（可灵/即梦/Vidu/海螺…） |
| 🖼️ Image | 6 | 图片生成平台概览（Midjourney/即梦/Liblib…） |
| 🎵 Audio | 4 | 音频生成平台概览（Suno/Udio/Ace Studio…） |
| 📦 已下架 | 2 | 停服平台归档（京东云、百度·千帆经典 Coding Plan） |
| 🚇 中转站 | 1 | 数据保留但未上线（幻境 MirageAI，不展示） |

表内展示平台合计 58 家（Coding 29 + Token 9 + Video 8 + Image 6 + Audio 4 + 已下架 2）；另有 1 家中转站（relay-mirage）数据保留未上线，数据总量 59 家。

Video / Image / Audio / 已下架 / 中转站 类别暂仅含平台概览或保留数据，无套餐明细，数据持续整理中。

## 🛠 技术栈

- 纯静态单文件 `index.html`（HTML + 内联 CSS + 原生 JS，无框架）
- 数据：`data/providers.json`（平台）+ `data/plans.json`（套餐）
- 数据由 `data/_generate_data.py` **一条命令**生成（内部自动注入编辑点评）；Coding 平台先经 `data/_sync_coding.py` 从 AIPlanHub 快照映射为 `data/coding_data.py`
- `data/_add_reviews.py` 可单独运行更新点评；Token / Video / Image / Audio 数据仍直接维护在 `_generate_data.py`
- 字体：Inter + JetBrains Mono（Google Fonts）
- CSS 变量驱动主题，`color-mix()` 实现深浅色自适应

## 🚀 本地开发

无需构建，任意静态服务器即可：

```bash
python3 -m http.server 8765
# 打开 http://localhost:8765
```

或直接用 VS Code Live Server / `npx serve` 等。

静态 SEO 与平台数据契约回归：

```bash
python3 -m unittest discover -s tests
```

## 📁 项目结构

```
boke/
├── index.html                  # 站点主体（HTML + CSS + JS 单文件）
├── og-image.png                # 社交分享预览图（1200×630）
├── data/
│   ├── providers.json          # 58 家展示平台 + 1 家中转站保留未上线（共 59 条）
│   ├── plans.json              # 127 个套餐档位
│   ├── coding_data.py          # 自动生成：Coding 平台/套餐/额度（勿手改）
│   ├── _sync_coding.py         # AIPlanHub 快照 → coding_data.py 映射脚本
│   ├── _upstream/
│   │   └── coding-2026-12-10.json  # AIPlanHub 原始快照（plans + ratings）
│   ├── _generate_data.py       # 数据生成脚本（源）
│   └── _add_reviews.py         # 编辑点评补充脚本
├── docs/
│   └── AIPlanHub-幻境MirageAI-技术分析文档.md   # 外部参考资料/调研存档，非本项目代码文档
├── .gitignore
└── README.md
```

## 📊 数据结构

### providers.json

```jsonc
{
  "id": "coding-wenming",          // {category}-{slug}
  "category": "coding",            // coding/token/video/image/audio/relay/discontinued
  "name": "稳明光语纪",
  "type": "aggregator",            // vendor 厂商 / aggregator 聚合 / relay 中转
  "url": "https://...",            // 官网/开通链接
  "blurb": "一句话简介",
  "rating": 4.0,                   // 主观评分 0-5
  "headline": "¥45 起 · 4 档",
  "tags": ["按次", "按 token"],
  "review": "编辑点评正文",          // 卡片主体内容
  "featured": false,               // true 则同分内置顶
  "asOf": "2026-12-10"
}
```

### plans.json

```jsonc
{
  "id": "coding-wenming-pro",
  "providerId": "coding-wenming",
  "planName": "Pro",
  "tier": "PRO",                   // 可空
  "billingMode": "CALL",           // CALL 按次 / TOKEN 按量 / CREDITS 积分制
  "quotaUnit": "call",             // call/token/credit/prompt/afp（CREDITS 模式下通常为 credit）
  "billingLabel": "月度按次",
  "price": 125,                    // 主价格
  "currency": "CNY",               // CNY / USD
  "originalPrice": null,
  "periodDays": 30,
  "billingCycles": { "monthly": 125, "quarterly": null, "annual": null, "note": "仅月付" },
  "usageWindow": { "fiveHour": null, "weekly": null, "monthly": null, "totalTokens": null },
  "models": [{ "code": "glm-5.2", "version": "5.2", "context": "1M", "concurrency": "...", "calls": 5000, "isBonus": false }],
  "benefits": ["每月5000次", "赠送 DeepSeek-V4-Flash"],
  "badge": "性价比",               // 入门/性价比/进阶/旗舰/活动/免费/按量
  "highlight": "日常使用，高性价比",
  "subscribeUrl": "https://...",
  "source": "https://...",
  "sourceType": "manual",          // manual 手动 / api 接口同步
  "isPlaceholder": false,
  "asOf": "2026-12-10"
}
```

**橙色「待核实」** 文字出现在对比表中 `usageWindow` 字段为 null 的单元格（如 5h 额度、周额度等），表示该配额数据尚未录入或待人工核实。`isPlaceholder` 字段当前全为 false，仅预留未来用于标记整条套餐为占位数据。

## 🔗 开通链接策略

本站中立，邀请链接策略透明：

- **6 个平台使用站方邀请码**：稳明光语纪、智谱 AI、字节·方舟、Kimi、OpenStarry、xKiro
- **其余平台一律官方直链**，不带任何第三方邀请码
- **ChatGPT** 的厂商卡片和套餐入口均直达官方 [`chatgpt.com/pricing`](https://chatgpt.com/pricing)；Business 为原 Team（美元计价，自动折算人民币对比）

如需更改邀请链接，Coding 平台改 `data/_sync_coding.py` 的 `PROVIDER_META`，其余分类改 `data/_generate_data.py`，然后运行 `python3 data/_sync_coding.py && python3 data/_generate_data.py` 重新生成（已自动包含编辑点评注入），或直接改 `data/providers.json` / `data/plans.json` 的 `subscribeUrl` / `url` 字段。

## 🎨 设计要点

- **卡片交互**：点卡片 = 选中该平台筛选对比表（单选）；卡片右下角外链图标 = 新标签打开官网，两动作分离
- **编辑点评为核心**：每张卡片有一段人工撰写的 `review` 文本，强调人声音而非纯数据罗列
- **color-mix 主题自适应**：卡片字母标、hover 边框用 `color-mix(in srgb, var(--c) N%, var(--surface))`，深浅主题自动适配
- **URL hash 路由**：分类切换写 `location.hash`，刷新可恢复、可分享
- **对比表防撑高**：模型列无规格时流式排列 chip + 一条「规格待核实」，不逐模型逐规格占行

## 📝 数据来源

- 部分平台结构与信息参考 [AIPlanHub](https://ai.hsnb.fun/aiplanhub) 开源项目
- 模型规格（版本/上下文/并发）据各厂商官方文档核实，如智谱 GLM-5.2（1M 上下文）、DeepSeek-V4-Flash（1M/并发 2500）
- 价格与用量均为公开信息，**橙圈**标记为待核实占位

## ⚠️ 免责声明

- 卡片评分为**主观印象**（满分 5），仅代表编辑综合判断，非客观数据
- 聚合平台套餐为模型二次转售，计费单位各异，实际成本受模型档位、缓存、限速影响
- 本站**不售卖任何套餐**，仅提供信息对比，以各厂商官方页面为准；部分平台使用站方邀请码/返利链接（策略透明，见上「🔗 开通链接策略」），其余一律官方直链
- 数据仅供参考，不构成购买建议

## 📄 License

数据与代码可自由使用，请注明来源。各平台名称、商标归各自所有。
