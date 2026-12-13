# 模块覆盖清单（终局）

| # | 模块 | 路径/范围 | 难度 | 命中 | 主工具 | 负责任务 | 依赖 | 状态 | 发现数 | 证据/测试 | 备注 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | index.html 全量（渲染状态机/价格折算/CSS 响应式/SEO/错误路径/主题持久化/焦点与 ARIA） | index.html | 3 | 5 | 白盒读码 + axe-core + Headless Chrome/CDP | R1-R12 | data JSON | 已覆盖 | 21 | index.html:171,253,566,744,854 :: tests/test_site_contracts.py + axe-core 4.14.1 + Chrome CDP R12 | R12（无障碍与交互语义）：卡片 CTA 改原生按钮并补平台名、主题切换暴露状态、星级文本替代、评分归一、选中角标遮挡共 5 项计命；另修悬停动效与免费徽章暗色（不计命）。修后 axe 除 color-contrast 外零违规；对比度属调色决策，见 test-report 遗留项 |
| 2 | 数据生成管线与一致性（含点评注入） | data | 2 | 4 | python3 白盒 + 标准库一致性测试 | R1/R3/R5/R11/R12 | - | 已覆盖 | 6 | data/_generate_data.py:21,23,26,28,66,68,72,85-92 :: tests/test_site_contracts.py | R11 对 token 文案/行数错配四例作同根因（R3摘要/明细脱节）修复，不另计命；R12 增加评分数值范围数据契约（当前 59 家全部合格） |
| 3 | robots/sitemap/README/gitignore/社交资源契约 | README.md | 1 | 2 | 白盒 + curl HTTP 核对 | R2/R7/R9/R11 | - | 已覆盖 | 2 | index.html:8,15,28; sitemap.xml:5; robots.txt:3; og-image.png | R11 修复此前已知的 example.com/缺失 OG 图和京东云空外链；GitHub Pages 子路径 robots 不能替代 host-root robots，作为部署限制记录 |
