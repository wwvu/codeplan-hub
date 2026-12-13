# 模块覆盖清单（终局）

| # | 模块 | 路径/范围 | 难度 | 命中 | 主工具 | 负责任务 | 依赖 | 状态 | 发现数 | 证据/测试 | 备注 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | index.html 全量（渲染状态机/价格折算/CSS 响应式/SEO/错误路径/主题持久化/焦点与 ARIA） | index.html | 3 | 5 | 白盒读码 + Headless Chrome/CDP | R1-R11 | data JSON | 已覆盖 | 16 | index.html:392,471,475,761,798,1053,1206 :: tests/test_site_contracts.py + Chrome CDP R11 | 4 项新问题修复（子路径链接、select 名称、选卡焦点、错误态搜索）+ 最新核验日期显示；SEO 占位元数据/OG 图为此前已知遗留，R11 已闭环 |
| 2 | 数据生成管线与一致性（含点评注入） | data | 2 | 4 | python3 白盒 + 标准库一致性测试 | R1/R3/R5/R11 | - | 已覆盖 | 6 | data/_generate_data.py:21,23,26,28,66,68,72,85-92 :: tests/test_site_contracts.py | R11 对 token 文案/行数错配四例作同根因（R3摘要/明细脱节）修复，不另计命；管线重跑与数据契约 PASS |
| 3 | robots/sitemap/README/gitignore/社交资源契约 | README.md | 1 | 2 | 白盒 + curl HTTP 核对 | R2/R7/R9/R11 | - | 已覆盖 | 2 | index.html:8,15,28; sitemap.xml:5; robots.txt:3; og-image.png | R11 修复此前已知的 example.com/缺失 OG 图并统一项目 URL；GitHub Pages 子路径 robots 不能替代 host-root robots，作为部署限制记录 |
