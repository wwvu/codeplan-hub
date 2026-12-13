# 本地工具知识库（tools-kb）

> 机制：**本地优先，搜索兜底，30 天有效期**。
> 每次真实搜索验证过的工具知识，沉淀到本文件。下次遇到同类型项目：
> ① 先查本库——**命中且验证日期 ≤ 30 天内 → 本地优先**（除非用户明确要求
>    重新搜索）；
> ② **命中但超过 30 天 = 过期** → 必须重新搜索验证，用新结果更新本库条目
>    （更新验证日期）；
> ③ 未命中 → 真实搜索，搜完把结果回写本库（知识持续积累，不靠记忆）。
>
> **有效期规则（硬性）**：本库条目以「验证日期」为准，**30 天（含）内有效**。
> 超过 30 天视为过期，不得直接复用——工具/项目生态会演进，过期知识可能
> 已过时（star 变化/项目废弃/出现更优替代），必须重新搜索。除非用户明确
> 要求"直接用本地不用搜"，否则过期条目一律重新验证。
>
> 与「记忆库偷懒」的区别：本库是**本地文件证据**（有来源引用、有验证日期、
> 有有效期），不是 LLM 记忆——查本库 = 查沉淀的真实知识，跳过本库直接凭
> 记忆 = 偷懒；复用过期条目 = 用过期知识 = 偷懒。
>
> 维护：每搜一次新项目类型，把「测试类型 → 项目类型 → 工具 + 来源 + 验证
> 日期」追加到对应分类下。**过期条目用 `⏰` 标记并更新日期**（重新验证后）。
> 验证日期格式 `YYYY-MM-DD`，以当天日期为准计算是否过期（30 天窗口）。

---

## 黑盒测试工具

### Web/API（前后端分离）
| 工具 | 用途 | 来源 | 验证日期 |
|------|------|------|---------|
| postmcp | API 契约轰炸（REST/GraphQL/WS/断言） | npm 1.0.4；gitHead 对应 Bencibr/postmcp，npm 中 atomgit/postmcp 链接 404 | https://registry.npmjs.org/%40bencibro%2fpostmcp ; https://api.github.com/repos/Bencibr/postmcp | 2026-12-12 |
| playwright | UI 视觉/交互（多断点截图/几何断言；支持 --headless / --cdp-endpoint） | npm @playwright/mcp 0.0.87；Node >=20 | https://registry.npmjs.org/%40playwright%2fmcp ; https://github.com/microsoft/playwright-mcp | 2026-12-12 |
| axe-core | 无障碍自动审计（WCAG 2.x/3.x + best-practice 规则：名称/角色/状态/嵌套交互/对比度）；经 CDP 注入页面后 axe.run() | npm 4.14.1（MPL-2.0）；tgz 的 SHA-1/SHA-512 与 registry dist.shasum/integrity 一致 | https://registry.npmjs.org/axe-core/latest ; https://github.com/dequefoo/axe-core | 2026-12-13 |
| fuzz_input.py | 变异模糊矩阵 | 本仓库自研脚本；2026-12-12 `--help` 实测可用 | 2026-12-12 |
| minimize_repro.py | 异常输入最小化 | 本仓库自研脚本；2026-12-12 `--help` 实测可用 | 2026-12-12 |

### TUI/终端交互
| 工具 | 用途 | 来源 | 验证日期 |
|------|------|------|---------|
| agent-tty | terminal 版 Playwright（截图/录像） | npm 0.5.0（Node >=24,<27）；未归档，近期仍有提交 | https://registry.npmjs.org/agent-tty ; https://api.github.com/repos/coder/agent-tty | 2026-12-12 |
| pexpect | Python PTY 交互/断言 | PyPI 4.9.0；未归档，最近代码提交 2025-04 | https://pypi.org/pypi/pexpect/json ; https://api.github.com/repos/pexpect/pexpect | 2026-12-12 |
| expectrl | Rust PTY 交互 | crates.io 0.9.0；未归档，仓库近期更新 | https://crates.io/api/v1/crates/expectrl ; https://api.github.com/repos/zhiburt/expectrl | 2026-12-12 |

### Android 移动应用
| 工具 | 用途 | 来源 | 验证日期 |
|------|------|------|---------|
| MobSF | APK 静态安全扫描；v4.7.1（12-07），未归档，代码更新 12-10 | https://github.com/MobSF/Mobile-Security-Framework-MobSF/releases.atom | 2026-12-12 |
| jadx | APK→Java 反编译；1.5.7（11-18），未归档，代码更新 12-09 | https://github.com/skylot/jadx/releases.atom | 2026-12-12 |
| apktool | 资源/Manifest 反编译；3.0.3（07-20），未归档，代码更新 12-07 | https://github.com/iBotPeaches/Apktool/releases.atom | 2026-12-12 |
| objection | Frida 运行时探索；PyPI 1.12.5（06-02），未归档，代码更新 10-27 | https://pypi.org/pypi/objection/1.12.5/json ; https://github.com/sensepost/objection/releases.atom | 2026-12-12 |
| Frida | 运行时 hook；17.31.1（12-08），未归档，代码更新 12-12 | https://pypi.org/pypi/frida/17.31.1/json ; https://github.com/frida/frida/releases.atom | 2026-12-12 |
| Appium | 跨平台 UI 自动化；npm 4.1.0（12-09），未归档，代码更新 12-12 | https://registry.npmjs.org/-/v1/search?text=appium&size=20 ; https://github.com/appium/appium/releases.atom | 2026-12-12 |
| SoloPi | Android 自动化测试；SoloPiHarness 2.0.1（12-07），未归档，代码更新 12-12 | https://github.com/alipay/SoloPi/releases.atom | 2026-12-12 |
| Detox | RN 端到端；npm 20.51.4（06-16），未归档，代码更新 11-19 | https://registry.npmjs.org/-/v1/search?text=detox&size=20 ; https://github.com/wix/Detox/releases.atom | 2026-12-12 |
| Kaspresso | Kotlin UI 测试；1.6.1（04-08），未归档，代码更新 10-13 | https://github.com/KasperskyLab/Kaspresso/releases.atom | 2026-12-12 |
| adb | Android SDK Platform-Tools 设备控制；37.0.4，官方制品 Last-Modified 12-08 | https://dl.google.com/android/repository/repository2-1.xml ; https://dl.google.com/android/repository/platform-tools_r37.0.4-darwin.zip | 2026-12-12 |

### iOS 移动应用
| 工具 | 用途 | 来源 | 验证日期 |
|------|------|------|---------|
| OWASP MASTG | 移动应用安全测试指南；v2.0.0（06-30），未归档，代码更新 12-12 | https://github.com/OWASP/mastg/releases.atom | 2026-12-12 |
| appium-xcuitest-driver | iOS UI 自动化；npm 13.9.5（12-12），未归档，代码更新 12-12 | https://registry.npmjs.org/-/v1/search?text=appium-xcuitest-driver&size=20 ; https://github.com/appium/appium-xcuitest-driver/releases.atom | 2026-12-12 |
| AutoMate | XCTest 扩展助手；1.8.0（2020-07），未归档，代码更新 2023-11，维护较少 | https://github.com/PGSSoft/AutoMate/releases.atom | 2026-12-12 |
| frida-ios-dump | 越狱设备脱壳拉取 decrypted ipa；无 GitHub Release，代码更新 11-02，未归档 | https://github.com/AloneMonkey/frida-ios-dump/releases.atom | 2026-12-12 |
| objection | Frida 运行时探索（跨平台）；PyPI 1.12.5（06-02），未归档，代码更新 10-27 | https://pypi.org/pypi/objection/1.12.5/json ; https://github.com/sensepost/objection/releases.atom | 2026-12-12 |
| Keychain-Dumper | Keychain 项检查；1.2.0（2023-05），未归档，代码更新 2024-08，维护较少 | https://github.com/ptoomey3/Keychain-Dumper/releases.atom | 2026-12-12 |
| truegaze | iOS/Android 静态分析；0.1.7（2021-04），仓库已归档 | https://github.com/nightwatchcybersecurity/truegaze/releases.atom | 2026-12-12 |
| iOS_Reverse_Engineering | IPA 逆向参考；无 GitHub Release，代码更新 2024-01，未归档 | https://github.com/LaurieWired/iOS_Reverse_Engineering/releases.atom | 2026-12-12 |
| ivan-sincek/ios-penetration-testing-cheat-sheet | iOS 渗透测试速查；无 GitHub Release，代码更新 2026-02，未归档 | https://github.com/ivan-sincek/ios-penetration-testing-cheat-sheet/releases.atom | 2026-12-12 |

---

## 白盒测试工具

### Java
| 工具 | 用途 | 来源 | 验证日期 |
|------|------|------|---------|
| mvn/gradle | 构建 | Maven 3.10.3（4.0.0-rc-7 仍预览）；Gradle 9.9.4 | https://maven.apache.org/download.cgi ; https://services.gradle.org/versions/current | 2026-12-12 |
| JUnit 5 | 单测 | 5.14.5；当前稳定主版 JUnit 6.1.3 | https://docs.junit.org/current/release-notes/ | 2026-12-12 |
| JaCoCo | 覆盖率（未覆盖分支=定向挖点） | 0.8.16 | https://github.com/jacoco/jacoco/releases/latest | 2026-12-12 |
| SpotBugs/PMD | 静态分析 | SpotBugs 4.10.5；PMD 7.30.0 | https://github.com/spotbugs/spotbugs/releases/latest ; https://github.com/pmd/pmd/releases/latest | 2026-12-12 |
| jstack/jmap/jstat/jcmd | JDK 27 诊断；jstack/jmap/jstat 标为实验/不支持，jcmd 有正式手册 | https://jdk.java.net/27/ ; https://docs.oracle.com/en/java/javase/27/docs/specs/man/jcmd.html | 2026-12-12 |
| CFR | 反编译；最新二进制 0.152（2021），仓库 2026 年仍有源码活动，二进制发布滞后 | https://www.benf.org/other/cfr/ ; https://api.github.com/repos/leibnitz27/cfr | 2026-12-12 |

### Rust
| 工具 | 用途 | 来源 | 验证日期 |
|------|------|------|---------|
| cargo | 构建/测试；Rust 稳定工具链 1.100.1 | https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/ ; https://doc.rust-lang.org/stable/cargo/ | 2026-12-12 |
| tarpaulin | 覆盖率 0.38.1 | https://crates.io/api/v1/crates/cargo-tarpaulin/0.38.1 | 2026-12-12 |
| clippy | 静态分析；随 Rust 1.100.1 稳定工具链 | https://doc.rust-lang.org/stable/clippy/installation.html ; https://api.github.com/repos/rust-lang/rust-clippy | 2026-12-12 |
| cargo miri | unsafe 未定义行为；无稳定版号，通过 nightly 组件安装，仓库活跃 | https://raw.githubusercontent.com/rust-lang/miri/master/README.md ; https://api.github.com/repos/rust-lang/miri | 2026-12-12 |
| cargo geiger | unsafe 热点统计 0.14.0 | https://crates.io/api/v1/crates/cargo-geiger/0.14.0 | 2026-12-12 |
| cargo-fuzz / honggfuzz-rs | 深度模糊；cargo-fuzz 0.13.2；crates.io 包 honggfuzz 0.5.63 | https://api.github.com/repos/rust-fuzz/cargo-fuzz/releases/latest ; https://crates.io/api/v1/crates/honggfuzz/0.5.63 | 2026-12-12 |
| cargo-audit | 依赖漏洞 0.23.0 | https://crates.io/api/v1/crates/cargo-audit/0.23.0 | 2026-12-12 |
| egui-driver | egui GUI 自动化；无 crates.io 包/GitHub Release，仓库最近代码更新 2022-06，缺少近期维护证据 | https://api.github.com/repos/ryo33/egui-driver ; https://crates.io/api/v1/crates/egui-driver | 2026-12-12 |
| tauri-webdriver | Tauri macOS E2E；danielraffel 相关 crates 0.1.3（2026-02），另一个同名 crate 0.2.0 是不同项目 | https://api.github.com/repos/danielraffel/tauri-webdriver ; https://crates.io/api/v1/crates/tauri-webdriver/0.2.0 | 2026-12-12 |
| conduct | Tauri 跨平台 driver；实际为 Haskell 项目，无 GitHub Release，最近代码更新 2024-07，crates.io 同名项目无关 | https://api.github.com/repos/matthunz/conduct ; https://crates.io/api/v1/crates/conduct/0.0.1 | 2026-12-12 |

### Python / Go / JS
| 语言 | 测试 | 覆盖率 | 静态分析 | 来源 | 验证日期 |
|------|------|--------|---------|------|---------|
| Python | pytest 9.2.0 | coverage 7.18.0 | ruff 0.17.7 / mypy 2.4.1 / bandit 1.9.4 | https://pypi.org/pypi/pytest/json ; https://pypi.org/pypi/coverage/json ; https://github.com/astral-sh/ruff/releases/latest ; https://pypi.org/pypi/mypy/json ; https://pypi.org/pypi/bandit/json | 2026-12-12 |
| Go | Go 1.27.5 go test | go test -cover | go vet / staticcheck 2026.2.2 | https://go.dev/VERSION?m=text ; https://api.github.com/repos/dominikh/go-tools/releases/latest | 2026-12-12 |
| JS/TS | Vitest 5.1.2 / Jest 30.5.2 | c8 12.0.0 | ESLint 10.17.0 / TypeScript 7.0.2 | https://registry.npmjs.org/vitest ; https://registry.npmjs.org/jest ; https://registry.npmjs.org/c8 ; https://registry.npmjs.org/eslint ; https://registry.npmjs.org/typescript | 2026-12-12 |

---

## 数据库/数据工具（黑盒造数据+观测）

| 工具 | 用途 | 说明 |
|------|------|------|
| redis-cli | Redis 缓存/会话观测 | 无 MCP 时用 CLI |
| psql | PostgreSQL 查询/造数 | 无 MCP 时用 CLI |
| sqlite3 | SQLite 读写 | Android 应用常用 |
| 数据库 MCP | 统一观测接口 | 按项目配 |

---

## 待验证/备忘
- Rust GUI 工具已于 2026-12-12 核验：egui-driver 长期无更新；tauri-webdriver/conduct 需按上游语言与维护状态选择
- Android/iOS 工具链已于 2026-12-12 核验版本与归档状态；本项目无移动端，不适用
- ✅ 自研 corpus_fetch.py 已支持按项目定制：`--query "json parser"`（按项目类型
  搜，种子贴合被测材质）+ `--repo serde-rs/json`（指定仓库提取）——遇解析器/
  格式类目标时用项目类型 query 拉同类项目种子，命中率高于纯语言种子
- 本库 46 条表格工具条目：45 条已于 2026-12-12 按官方 registry/release/API 重新核验，axe-core 于 2026-12-13 核验版本与下载包完整性，当前均在 30 天有效期内；个别项目长期无 release 或已归档的状态已在对应行标明。
- axe-core 使用要点（2026-12-13 实测）：注入后对整页 `axe.run(document, {runOnly:{type:'tag', values:[wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa, best-practice]}})`；color-contrast 对视口外/被 sticky 顶栏遮挡的节点会归入 incomplete，扫描前把视口高度设为文档高度可显著减少；短文本（≤2 字符、符号）也会进 incomplete，违规数会低估真实对比度问题。
