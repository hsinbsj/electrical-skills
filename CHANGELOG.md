# Changelog

本项目维护频度：每次新增技能、修复判据、平台适配都会记录。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [Semantic Versioning](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### Added

- 计划：配电柜成套装配（照明/应急照明已交付 v0.11.0，见 [ROADMAP.md](ROADMAP.md)）

## [0.18.0] - 2027-01-02

### Added

- **技能框架对齐（技能层面，借鉴 agentskills.io 三级披露与同类仓库惯例）**：12 个 `SKILL.md` 统一 **9 节骨架**（目的 → 核心原则 → 何时不用 → 查询路由 → 查不到时怎么办 → 工作流程 → 关键判据 → 输出格式 → 参考资料）；可选节限白名单（`常见误区校准`、`报警五分类`、`调参计算`、`品牌故障码总览`）；旧标题（「关键判据速查」「品牌故障码总览（15 品牌）」等）禁用并纳入门禁
- **每个技能新增 `## 查询路由` 表**：3~8 行把常见提问指到对应场景 / 小节 / `scripts/*.py`，表内没有的问题按「查不到时怎么办」处理
- **「查不到时怎么办」抽为单一真源**：新增 `shared/lookup-fallback.md`（中英各一段，`<!-- shared:lookup-fallback:start -->` … `end` 标记块）；`scripts/sync_shared.py` 扩展为「整文件 + 标记块」双真源同步（`--check` 覆盖 12 技能 × 中英）；各技能专属检索渠道保留在标记块之外
- **references 目录（TOC）**：12 份超过 100 行的主题参考文件开头新增 `## 目录`（锚点 6~52 条，按 GitHub slug 规则生成；`safety.md` 74 行不加）
- **4 个计算型技能新增确定性脚本**（纯标准库、纯算术，系数只取 `SKILL.md` / `references/` 已有数值，各自带 `--selftest` 断言书内算例）：
  - `skills/cable-sizing/scripts/cable_calc.py` — 计算电流、电压降 `P·L/(S·C)`、断路器配合 `IB ≤ In ≤ Iz`（GB 50054-2011 6.3.3）
  - `skills/lighting-emergency/scripts/lighting_calc.py` — 灯数（利用系数法）、LPD、正常/应急回路限额（GB/T 50034-2024 7.2.2、GB 51309-2018 3.3.5/3.3.6）
  - `skills/power-calculation/scripts/load_calc.py` — 需要系数法负荷（单组/多组 + 同时系数）、变压器标准容量序列、无功补偿 `Qc = P(tanφ1 − tanφ2)`
  - `skills/servo-motion-troubleshooting/scripts/servo_calc.py` — 电子齿轮比（约分 CMX/CDV）、惯量比判据、再生能量与平均再生功率估算
- **行为评测 36 → 42 条**：新增 KW03（接触器按 AC-4 降容 0.4~0.6 反推 AC-3 额定）、P02（RS485 终端电阻仅两端各 120Ω）、FE03（BX1 空载电压 60-80V / GB/T 15579.1）、MP03（手持工具每年绝缘检测 2/7/1MΩ）、PC03（10kV 专变报装 scope）、X05（FANUC SRVO-050 fallback）；现覆盖 12 技能每技能 ≥3 条、scope 2 条、fallback 4 条

### Changed

- **`description` 精简为「中文描述 + 英文触发句」≤600 字符**（实测 227~398 字符，英文触发句以 `Use when` 开头）；完整英文描述保留在 `i18n/SKILL.en.md`
- **去重**：`cable-sizing` / `factory-equipment` / `maintenance-plan` / `production-lines` 四个 `SKILL.md` 中与 references 重复的大表改为指针（「见 `references/<file>.md` 第 X 节」）；全库 `SKILL.md` ↔ `references` 表格行重叠率 ≤14%（多数为 0%）
- **措辞校准**：「按概率排序 / 按概率」改为「按常见程度排序（经验排序）/ 按现场常见程度」，9 份 `SKILL.md` 与英文译本同步（`field-frequency-ranked`）
- **`scripts/validate.py` 新增技能框架门禁**（`check_skill_framework` / `check_eval_coverage`）：9 节骨架与旧标题禁回潮、`SKILL.md` ↔ `references` 表格行重复率 ≤25%、>100 行参考文件必有 `## 目录` 且锚点 ≥3、`lookup-fallback` 标记块完整、`skills/*/scripts/*.py --selftest` 退出 0、`description` ≤600 且含 `Use when`、evals 每技能 ≥3 条且 scope ≥2 条
- **`scripts/audit_claims.py`**：跳过 `## 目录` 节与导航行、`## 查询路由` / `## Query routing` 节，以及指向 `references/` 的纯交叉引用句（章节号不计为判据）；审计结果：强出处 72%（850 条），弱出处 234 条（基线 242），仅文件级 0、无出处 0
- **CI**：新增「Skill calculation scripts self-test」step（4 个脚本 `--selftest`）；ruff 覆盖 `skills`；评测注释 42 条
- **文档与元数据**：README×2（目录结构、技能层面统一约定、校验节、42 条评测表、审计数字）、`docs/architecture.md`（脚本/共享块/框架门禁/新增技能清单）、`CONTRIBUTING.md`（9 节骨架、共享块、references 目录、scripts 要求、每技能 ≥3 条用例）、`evals/README.md`、重生成 `docs/claims-audit.md`；安装命令版本固定 `v0.18.0`；`manifest.json` / `CITATION.cff` → 0.18.0

- **负向验证**：8 类缺陷注入（旧标题 / 白名单外小节 / 表格行 61% 重复 / 删 `## 目录` / 删共享块标记 / 脚本 `--selftest` 断言失败 / description 缺 `Use when` / 超 600 字符）逐项确认 `validate.py` 退出码 1 并给出对应错误，恢复后 0 错 0 警；`sync_shared.py --check` 改块内文字即报 `[DIFF]`；`evals` 的 forbid 断言在 MP03 上真实拦下过一次误伤并已修正

## [0.17.0] - 2027-01-02

### Added

- **仓库框架对齐 Agent Skills 规范**：原仓库根 `SKILL.md` 迁为 `docs/routing.md`（文档，不是技能入口）；仓库根不再放 `SKILL.md`，避免扫描器把整个仓库误识别为一个技能
- **英文译本迁入 `skills/<name>/i18n/SKILL.en.md`**：不再与 `SKILL.md` 并列同名，技能目录顶层只保留唯一的机器入口 `SKILL.md`
- **框架与治理文档**：新增 `docs/architecture.md`（目录职责、双语约定、质量门禁、版本单一真源与发版流程、新增技能清单）与 `docs/claims-audit.md`（`audit_claims.py` 生成的出处审计快照，删去空章节）
- **社区健康文件**：`SECURITY.md`（供应链/内容安全报告渠道）、`CODE_OF_CONDUCT.md`（基于 Contributor Covenant 2.1）、`CITATION.cff`；4 个高风险技能（cable-sizing / lightning-grounding / motor-control / power-calculation）补 `README.md` 人类简介；`.gitignore` 补 `.pytest_cache/`、`.ruff_cache/`、`*.egg-info/`
- **双许可**：内容（技能文本、参考、文档、`demo/data.js`）保持 CC BY-NC-SA 4.0（`LICENSE`）；脚本代码（`install.sh`、`install.ps1`、`scripts/`、`tests/`、`evals/*.py`、`.github/workflows/`、`demo/index.html`）改为 MIT（`LICENSE-CODE`）

### Changed

- **12 个 `SKILL.md` 的 `description` 改为中英并列**：中文描述在前、英文触发词在后（英文取自对应 `i18n/SKILL.en.md`，英文半角 `: ` 改为 ` — ` 避免 YAML 解析歧义），英文提问也能触发技能；lighting-emergency / lightning-grounding 英文段压缩到 1024 字符上限内
- **`scripts/validate.py`**：新增 `check_structure()`（仓库根无 `SKILL.md`、技能目录顶层只允许一个 `SKILL*.md` 且必须是 `SKILL.md`、`i18n/` 只放 `SKILL.en.md`、README 技能表 ↔ `manifest.json` ↔ `skills/` 目录一致）与 `check_version_consistency()`（README 安装命令版本、`CITATION.cff` version 必须等于 `manifest.json.version`）；`check_skill_en()` 改为只比对中英**正文**（frontmatter description 不参与判据比对）；`check_license()` 适配内容 CC + 代码 MIT 双许可，仅允许「历史版本」或「LICENSE-CODE/代码」语境出现 MIT
- **`scripts/audit_claims.py`**：英文译本路径与去重映射同步为 `i18n/SKILL.en.md`
- **文档同步**：README×2 的目录结构树、校验说明、许可节；`CONTRIBUTING.md`（技能结构与双语 description 要求、许可）；`ROADMAP.md`（多语言条目注记新路径）；`templates/SKILL.en.md.template`（文件命名与双许可规则）；`demo/index.html` 许可行
- **安装命令版本固定为 `v0.17.0`**（README×2 一行安装与 `--ref` 示例）

### Fixed

- `docs/routing.md` 中 vfd-fault-codes 品牌名 `Sanlan` 更正为 `Hope Senlan`，与 v0.16.1 的归属更正一致

## [0.16.1] - 2027-01-02

### Fixed

- **vfd-fault-codes 快速规则消除跨品牌 EF/CF 归组冲突**（外部收录审查反馈）：`SKILL.md` / `SKILL.en.md` 的「接地（GF/EF 类）」「通讯（CE/CF/COM 类）」改为以 GF 类 / CE/COM 类为主，写明 EF 在富士是对地短路、在台达是外部端子异常、在英威腾是外部故障；CF 在施耐德 CFF/CFI 是配置错误、在台达 cF1~cF3 是存储器/内部线路异常——必须回品牌表确认，不得按码名跨品牌归组
- **vfd-fault-codes 森兰品牌归属更正**：`references/vfd-fault-codes.md` 第 9 节标题由「森兰（SUNFAR）」改为「森兰（Hope Senlan，品牌 SLANVERT）」（SB200 官方手册封面：Hope Senlan Science & Technology Holding Corp., Ltd.，官网 slanvert.com）；`SKILL.en.md` 的 "Sanlian SB200" 改为 "Hope Senlan SB200"
- **vfd-fault-codes description 精简**：中文 253→152 字符、英文 521→197 字符（保留 15 品牌名与故障码示例），满足外部收录的 200 字符上限
- **共享安全红线补齐三项缺口**：`shared/safety.md`（同步到全部 12 个技能）——低压档位改「交流 1000V 及以下」覆盖 381~1000V（660V/690V 等中间等级）不再漏档；新增「所有能量源断开确认」（双路/备用电源、发电机、UPS/EPS、变频器直流母线电容、电容柜、长电缆分布电容、光伏/储能、控制电源、被外力带动反发电的电机）、「完全无电压验证」（所有相间 L1-L2/L2-L3/L3-L1 + 各相对地、进线/出线侧端子逐一验电）、「安全重启（仅由合格人员执行）」三条

### Changed

- **安装命令固定发布版本**：README.md / README.en.md 一行安装由 `main` 分支改为 `v0.16.1` tag + `--ref v0.16.1`（脚本与源码包 SHA256SUMS 校验，不再依赖可变主分支）
- **CI**：macOS gate 由 `macos-latest`（arm64 托管池多次抢不到机器被 cancel）改为 `macos-13`（Intel x64），并新增 concurrency 组避免多 commit 并发抢 runner

## [0.16.0] - 2027-01-01

### Added

- **英文技能模板与 12 技能全译**：新增 `templates/SKILL.en.md.template`（英文 frontmatter 规范、必备小节、免责/查不到/标准口径与中英同步规则），并为 12 个技能各补一份 `SKILL.en.md` 逐节对应英文参考译本；全部标准编号、条号、品牌型号与带单位判据数值与中文版逐项一致，不新增任何工程结论
- **参考译本边界**：英文版首屏声明「判据数值与标准体系标注以中文 `SKILL.md` 为准」，`select-standard.sh` / `select-standard.ps1` 不单独标注英文版，避免双份文件口径打架
- **防漂移门禁**：`scripts/validate.py` 新增 `check_skill_en()`，校验模板要素、12 份英文版 frontmatter、关键口径、小节数、标准编号集合与带单位判据数值逐项一致；`scripts/audit_claims.py` 纳入 `SKILL.en.md`（补英文强/弱出处与经验声明识别，中英平行译本按技能去重避免双计），`--strict --max-weak 242` 通过（实际 238/242，仅文件级 0、无出处 0）
- 双语 README 同步结构树与门禁说明，ROADMAP 多语言条目全部标记完成

## [0.15.5] - 2027-01-01

### Added

- **演示页检索体验打磨**：`demo/index.html` 新增精确代码命中优先排序（精确 > 代码前缀 > 其余，同级保持表内原顺序）、`/` 或 Ctrl/Cmd+K 聚焦搜索与 `Esc` 清空/失焦、结果卡片一键复制排查要点（仅转录表内字段，Clipboard API + `execCommand` 降级）；`demo/data.js` 与判据数值零改动
- **防漂移门禁**：`scripts/validate.py` 新增 `check_demo_ux()`，校验演示页三项交互锚点存在，避免后续改动误删；`README.md` / `README.en.md` 同步说明，ROADMAP 多语言条目按实际拆分为「英文 README 已交付 / SKILL.md 英文模板待办」

## [0.15.4] - 2027-01-01

### Added

- **英文 README**：新增 `README.en.md`，与中文 `README.md` 全部 12 节逐节对应（安装、标准体系选择、演示、12 技能表、目录结构、兼容性、安全说明、适用范围与已知限制、校验、36 条评测表、参与、CC BY-NC-SA 4.0 许可），保留全部免责与地域口径，标准编号与判据数值零改动
- **英文防漂移门禁**：`scripts/validate.py` 新增 `check_readme_en()`，校验关键口径句、中英文互链、评测规模/分类表、12 技能条目、标准编号集合与版本引用双向一致，防止单侧漏改
- **英文入口互链**：`README.md` 与 `README.en.md` 顶部互链，gh-pages 首页补 `English` 入口

## [0.15.3] - 2027-01-01

### Added

- **文档与元数据防漂移门禁**：`scripts/validate.py` 新增 `check_docs_sync()`，自动核对 `evals/cases.json` 的 36 条规模与类型分布（13/6/7/6/3/1）在 `README.md`、`evals/README.md`、`CONTRIBUTING.md`、CI 注释中的一致性，以及 `manifest.json` 版本与 `CHANGELOG.md` 最新版同步；同步修正此前残留的「28 条」与 `manifest.json` 版本 0.15.0
- **标准时效防复发门禁**：新增 `standards/obsolete-standards.md`（12 条已逐条核实废止/替代关系的标准编号），`validate.py` 新增 `check_obsolete_standards()` 扫描技能判据与评测答案，命中已废止编号即报错；「已废止/代替」沿革说明按上下文豁免，只拦把旧编号当现行依据的引用；门禁只拦编号，不自动修改任何判据数值

### Changed

- **安装器升级沿用标准体系**：`install.sh` / `install.ps1` 在清理 `PROFILE.md` 前读取已安装选择，升级时若未显式指定 `--profile` / `-Profile` / `ELECTRICAL_SKILLS_PROFILE` 自动沿用上次体系；同步补齐显式 `--profile` / `-Profile` 参数与白名单校验，`--dry-run` 零写入

## [0.15.2] - 2027-01-01

### Changed

- **许可可查性说明**：`README.md` 与 `DISCLAIMER.md` 补充说明 GitHub 自动许可识别清单（`/licenses`）不含 CC BY-NC-SA 4.0，仓库页许可证栏因此显示 `Other / NOASSERTION`，实际许可以 `LICENSE` 全文为准；同时更正 v0.15.1 关于「便于 GitHub 自动识别」的不准确表述

## [0.15.1] - 2027-01-01

### Fixed

- **标准时效逐项复核修复**：`DL/T 572-2010` 已于 2021-10-26 废止，全部改引现行 **DL/T 572-2021**——变压器顶层油温 95℃ 限值 / 一般不宜经常超过 85℃ 对应 5.1.3 与表 1（数值未变，条款号更新）；中性线电流按现行 5.1.5「应监视最大一相电流，YNyn0 接线大、中型变压器允许的中性线电流按制造厂及有关规定」，删除已不再作为通用标准限值的「≤25% In」写法（`power-calculation`、`maintenance-plan`、`evals/answers/MP02.md`）
- **DL/T 887 引用范围纠正**：DL/T 887-2004 已于 2025-06-25 废止，现行 DL/T 887—2024《杆塔工频接地电阻测量方法》仅适用于架空输电线路杆塔（三极法/回路阻抗法），不再作为建筑防雷钳表法依据；`lightning-grounding` 改以 GB/T 21431-2023 5.5.3.10.3、附录 E（三极法）为检测依据，钳表法只描述通用回路条件
- **DL/T 664 补年份**：相对温差判据 δ≥35%/80%/95%、热点 >100℃/>140℃ 经现行 DL/T 664—2025 表 I.1 原文核对无误，标注版本号消除歧义
- **LICENSE 顺序调整**：官方 CC BY-NC-SA 4.0 法律文本前置、中文项目非商业声明后置，法律文本与声明内容均未改动（GitHub 自动许可识别清单不含 CC BY-NC-SA 4.0，仓库页仍显示 Other，实际许可以 LICENSE 全文为准）

## [0.15.0] - 2027-01-01

### Added

- **许可一致性门禁**：`scripts/validate.py` 新增 `check_license()`——校验 `LICENSE` 中 CC BY-NC-SA 4.0 官方 Section 1–8 与 `NonCommercial` 定义完整，并核对 README / CONTRIBUTING / DISCLAIMER / ROADMAP / demo 页脚口径；仅放行明确标注历史版本（v0.13.0 及之前）的 MIT 说明，防止今后误改回 MIT 或漏同步，由三平台 CI 自动执行
- **行为评测补齐（28 → 36 条）**：新增 8 条用例覆盖此前零覆盖的 `maintenance-plan`、`power-calculation`、`production-lines` 与薄弱的 `contactor-wiring`、`factory-equipment`，含「查不到时不猜」与「改程序前必须备份」安全断言；每条 grounding 锚点逐字取自现有判据文本，不新增数值
- **demo 查询可直接分享**：`demo/index.html` 新增 URL hash 同步（`#q=<关键词>&b=<品牌>`）、「复制链接」按钮与移动端布局适配；`demo/data.js` 与判据数据不变，保持离线零外部依赖

### Changed

- `install.sh` / `install.ps1` 帮助示例由 `v0.11.2` 更新至 `v0.14.0`，补充 `ELECTRICAL_SKILLS_PROFILE` 静默指定标准体系用法；安装逻辑零改动

## [0.14.0] - 2027-01-01

### Changed

- **许可协议由 MIT 变更为 CC BY-NC-SA 4.0**（署名-非商业性使用-相同方式共享 4.0 国际）：允许个人学习、研究与非商业分享（须署名、改编版以相同许可共享）；**禁止商业使用**，包括但不限于销售、付费课程或培训、打包进商业产品或服务、商业性再分发，以及抓取本仓库内容后用于上述商业用途，商用须事先取得书面授权。`LICENSE` 收录 Creative Commons 官方法律文本原文（英文版具法律效力）；`README.md` / `CONTRIBUTING.md` / `ROADMAP.md` / `DISCLAIMER.md` / `demo/index.html` 同步更新。v0.13.0 及之前的历史提交、tag 与 Release 资产仍按当时随附的 MIT License 授权，不追溯变更。

## [0.13.0] - 2027-01-01

### Added

- **安装后标准体系选择（默认 IEC 国际，面向全球读者）**：新增 `scripts/select-standard.sh` / `select-standard.ps1`（安装末尾自动弹出，也可单独重跑）——选择 **iec（默认，直接回车）/ gb / nec / en / skip**，只向各技能 SKILL.md 顶部插入/移除体系标注块（`<!-- region-profile:start/end -->` 包裹，幂等可重跑切换），**绝不修改任何判据数值**；当前选择记录到安装目录 `electrical-skills-standards/PROFILE.md`
- **`standards/cross-reference.md`**：国际标准 ↔ 中国标准编号对照表——只记编号对应与采用关系（采标情况均经 SAMR 官方详情页核实），不做跨体系数值换算：GB/T 16895.6-2014 等同采用（IDT）IEC 60364-5-52:2009；GB/T 14048.4-2020 / 14048.5-2017 / 14048.10-2025 均为**修改采用（MOD）**，明确"数值不能直接按 IEC 引用"；中国自有规范（照明/防雷/应急）与 NEC、EN 体系给出对照方向
- **安装器同步 standards/**：install.sh / install.ps1 安装时把 `standards/` 复制到技能目录旁 `electrical-skills-standards/`；安装结束调用 select-standard（交互式弹菜单；`ELECTRICAL_SKILLS_PROFILE` 环境变量可静默指定）
- **validate.py**：新增 region-profile 标注块成对性检查（start/end 成对、最多 1 对）

### Fixed

- **contactor-wiring 标准时效**（SAMR 核实）：GB/T 14048.10-2016 已于 2026-05-01 废止 → 引用更新为 **GB/T 14048.10-2025**（修改采用 IEC 60947-5-2:2019）；GB/T 14048.4 标注为 14048.4-2020（修改采用 IEC 60947-4-1:2018）；GB/T 14048.5 标注为 14048.5-2017 现行（14048.5-2026 已发布、2027-05-01 实施代替）；线圈电压条款号改为"对应条款"表述，避免绑定旧版条款号

## [0.12.1] - 2027-01-01

### Added

- **单一真源**：`shared/safety.md` 作为安全红线唯一真源（合并原 3 份分叉的照明/防雷/伺服专项红线），`scripts/sync_shared.py --check` 接入 CI，12 个技能的 `references/safety.md` 不一致即标红
- **`manifest.json`**：机器可读技能元数据（12 技能、`risk: high/standard`）；`validate.py` 校验清单与目录一致、高风险技能首屏须有边界声明
- **真模型对照评测**：`evals/run_llm_eval.py`（`EVAL_API_KEY` 开关，无 key 打印 skip 退出 0；支持任意 OpenAI 兼容接口，按同一套 answer 规则判分并导出对照表）
- **pytest 用例**：`tests/test_mdparse.py` 覆盖 frontmatter、围栏代码块、CRLF、表格列数不齐 4 类边界
- **发布资产脚本**：`scripts/make_release_assets.sh` 生成 `electrical-skills-<tag>.tar.gz/.zip` + `SHA256SUMS`
- **演示页最近查询**：`demo/index.html` 用 localStorage 记录最近 8 条查询（零网络、无个人信息，保留离线可跑）

### Changed

- **出处审计分强弱两级**（`audit_claims.py`）：强出处=标准号/表号/条款/附录/《书名》/OSHA 等可定位位置；弱出处=仅「手册/规范/标准/样本」等泛词，单独统计并可 `--list weak`；裸「经验」豁免收紧为「经验值/工程经验/经验判据」等带限定语写法；CI 改为 `--strict --max-weak 242` 基线棘轮（当前强出处 68% / 656 条，弱出处只降不升）
- **共享 markdown 解析**：`scripts/lib/mdparse.py` 统一 `validate.py` / `audit_claims.py` / `gen_demo.py` / `run_eval.py` 的 frontmatter、围栏代码块与表格解析；`gen_demo.py` 结构下限移到 `demo/expectations.json`（19 表/494 条/15 品牌基线）
- **安装脚本**：`install.sh` / `install.ps1` 幂等（先删旧技能目录再整目录复制，升级不留旧文件）；`--dry-run`/`-DryRun`；默认只装本机已存在的平台目录（一个都没有时回退通用 agents 目录）；`--ref vX.Y.Z` 下载 release 资产并校验 `SHA256SUMS`（`--no-verify` 可跳过）
- **CI 加固**：ubuntu / macos / windows 三平台矩阵（含 install 脚本 dry-run），shellcheck + ruff 静态检查，`actions/checkout` 与 `actions/setup-python` pin 到 commit SHA，顶层 `permissions: contents: read`

### Fixed

- `validate.py`：删除永远不成立的 `should_report()` 死代码；敏感模式命中只报位置与模式类别，不再把命中原文写进公开 CI 日志
- 安全红线 12 份副本分叉（9 份相同 + 3 份各自不同）统一并回单一真源

## [0.12.0] - 2027-01-01

### Fixed

- **全库标准时效修复（逐表按现行原文重核，不再沿用已废止版本）**：
  - 照明：`lighting-emergency` 判据与用例按 **GB/T 50034-2024**（代替 GB 50034-2013）全面重写——照度表改引表 5.2.1/5.2.2/5.3.2/5.3.3/5.3.6/5.3.8/5.4.1/5.5.1，**病房 100→200lx（参考平面改 0.75m 水平面）、居住走廊 50→100lx、新增卧室床头阅读 200lx/厨房操作台 300lx/卫生间化妆台 300lx、仓库改 1.0m 水平面、电梯前厅与自动扶梯新增**；设计照度偏差改为 **+20% 且不得负偏差（4.1.5）**；LPD 改为双列——**现行值按强制性规范 GB 55015-2021 表 3.3.7**、目标值按 GB/T 50034-2024 表 6.3.1~6.3.15（普通办公室 300lx 由旧版 9.0 改为 ≤8.0，目标值 ≤6.5）；第 7 章条款号换 2024 版（端电压 7.1.3、分支线 7.2.7、插座/I 类接地/SELV/中性线并入 7.2.2 第 3/6/7/8/9 款）；删除 2013 版 7.2.7 功率因数与 7.2.8 高频镇流器两条 2024 版已取消条款并说明现行替代（GB 55015-2021 3.3.2；GB/T 50034-2024 4.4 与 GB 55016-2021 3.3.7）；照度测量改引 **GB/T 5700-2023**（6.1.1 矩形网格中心布点与表 1 间距、6.1.9/6.1.10 平均与均匀度、6.3 反射比、6.4 色温显色、6.5 眩光、6.6 频闪、6.7 LPD）；补 LED 1923 等新条款（4.2.4 墙面顶棚照度、4.4.2 SVM≤1.3、4.5.2 色温、4.5.4 色容差、7.2.4 PoE、7.2.5 启动冲击电流、7.3.1~7.3.8 控制、7.2.9/7.2.11）
  - 防雷接地：`lightning-grounding` 全部条款号按 **GB/T 21431-2023**（代替 2015 版，标准名改《建筑物雷电防护装置检测技术规范》）更新——接地电阻 5.5.3.10（表 5/表 6）、引下线电气连接 5.5.2.12（≤0.2Ω）与表 4 间距、磁屏蔽 5.5.4.2、等电位连接 5.5.5（位置 5.5.5.1.1、跨接性能 5.5.5.5、连接性能 5.5.5.6、ERP 5.5.5.7）、SPD 5.5.6（压敏电压 5.5.6.9、泄漏电流 5.5.6.10、绝缘电阻 5.5.6.11 ≥50MΩ）、电气贯通 5.5.3.9（≤1Ω）、人工接地体埋深 5.5.3.6（≥0.5m）、距墙 5.5.3.7、记录保存 5 年与报告 8.1~8.3；土壤电阻率温纳法改引附录 F（ρ=2πaR 适用条件 b≤0.1a）、三极法改引附录 E、过渡电阻附录 D；顶部「尚未逐条核对」说明改为已核对
  - 电缆选型：GB/T 16895.15（2002 版已废止）→ **GB/T 16895.6-2014**（等同 IEC 60364-5-52:2009），去掉旧版表号 52-D1/52-E1/52-E4；同步修正 C01/C02 参考答案与 `cases.json` 的 C02 断言
  - 供配电：GB/T 6451-2015→**-2023**、GB/T 10228-2015→**-2023**（短路阻抗档位经原文核对未变）、GB 20052-2020→**-2024**（去掉未核实的「一级比三级低 20%~35%」百分数表述）；S13-630/10 损耗示例按 2023 版更新为 Po 0.52kW/Pk 6.2kW（50% 负载 25%、20% 负载 68%）；LPD 引用改 GB 55015-2021 表 3.3.7
  - 共享 `shared/safety.md` 及 12 个技能副本同步（SELV 限值改 GB/T 50034-2024 7.1.1/7.1.2/7.2.2，气象条件改 GB/T 21431-2023）

### Added

- **免责声明与适用范围**：README 顶部与 `DISCLAIMER.md` 明确「只整理资料，不给具体工程结论」；12 个 SKILL.md 顶部统一加免责声明行；`lighting-criteria.md`、`grounding-criteria.md`、README、DISCLAIMER 写明判据数值转录自中国现行标准、仅适用于中国大陆，并给出其他地区对照标准（IEC 60364 / IEC 62305 / EN 12464-1 / EN 1838 / NEC 等）

## [0.11.1] - 2027-01-01

### Fixed

- 标准时效说明：`lighting-emergency` 与 `lightning-grounding` 的参考文件顶部新增「标准时效（2027-01 核对）」——**GB 50034-2013 已被 GB/T 50034-2024 替代**（2024-08-01 实施；照明功率密度现行值改由强制性规范 GB 55015-2021 第 3.3.7 条规定，普通办公室 300lx 由 9.0 降为 ≤8.0 W/m²；第 7 章条款号有调整：16A/25 个仍为 7.2.2，端电压由 7.1.4 调为 7.1.3，分支线截面由 7.2.11 调为 7.2.7）；**GB/T 21431-2015 已被 GB/T 21431-2023 替代**（2024-07-01 实施，标准名改为《建筑物雷电防护装置检测技术规范》；等电位连接 5.5.5、SPD 5.5.6、附录 D/E/F 测量、附录 G 换算）
- 两份文件均标明尚未逐条重核的范围（照度表/LPD 目标值表、2015 版条款号），提醒引用前核对新版原文

## [0.11.0] - 2027-01-01

### Added

- **安装脚本升级**：`install.sh` / `install.ps1` 增加 `--ref <tag>`（从 Release 资产安装并强制校验 SHA256SUMS）、`--dry-run`、默认只装到本机已存在的平台；`validate.py` 敏感信息扫描不再在 CI 日志回显命中的原文；README 安装小节同步；Release 资产新增 `electrical-skills-vX.Y.Z.tar.gz/.zip` 与 `SHA256SUMS`
- 新技能 `lighting-emergency`（照明与应急照明回路）：
  - 五个场景：①按场所定照度、灯具数量与 LPD（GB 50034-2013 第 4/5/6 章、GB 55016-2021 3.3）②照明配电回路与开关控制（GB 50034-2013 第 7 章）③消防应急照明与疏散指示（GB 51309-2018 3.1/3.2/3.3/3.4/4.3/4.5，照度分档 10/5/3/1lx、持续供电 1.5/1.0/0.5h、响应 0.25s/5s、回路 60 只/80%/6A/10A、配电箱 8/12 路、集中电源 5kW/1kW、控制器 3200 只）④照度与照明质量测量（GB/T 5700-2008 中心/四角布点法、均匀度 U1/U2、LPD 实测）⑤灯闪/频闪/跳闸/灯暗/应急灯不转换排查
  - `references/lighting-criteria.md`：照度标准值表（公共/居住/工业/通用）、LPD 限值表、照明质量要求、照明配电限额、应急照明全表（选型/照度时间响应/标志灯/配电/安装/维护）、照度测量与验收、现场经验故障表
  - `references/safety.md`：共享红线 + 照明补充（关开关≠断电、登高换灯、SELV 限值、0 类灯具禁用与 70℃ 表面温度、荧光灯管含汞、应急照明属消防设施不得擅自停用）
- 评测从 25 条扩到 28 条：T01 人员密集场所楼梯间疏散照度 10.0lx、T02 16A 照明回路 25 个 LED 灯具限额（不能按电流反算）、T03 应急照明回路不得装 RCD/带插座；负向验证三条均能 FAIL 后恢复 PASS；修正 cases.json 描述里的旧条数（22→28）
- 根 `SKILL.md` 路由表与英文 description、README 技能表/限制说明/评测表、CHANGELOG、ROADMAP、`evals/README.md`、CONTRIBUTING 同步

## [0.10.0] - 2027-01-01

### Added

- 交互式演示页 `demo/index.html`（[在线试玩](https://hsinbsj.github.io/electrical-skills/demo/)）：变频器故障码速查，支持按故障码 / 关键词 / 品牌筛选与命中高亮，附常用码示例、查码四步、安全红线；表内查不到时展示技能里的「查不到时怎么办」规则（不猜、先查官方手册、查不到明说未核实）
- `demo/data.js` 由 `scripts/gen_demo.py` 从 `skills/vfd-fault-codes/references/vfd-fault-codes.md` 的 19 张表、494 条记录（15 个品牌）直接生成，与技能内容逐字一致；`--check` 模式供 CI 做漂移门禁
- CI 新增 `python3 scripts/gen_demo.py --check` 步骤：故障码表改动后未重新生成 `demo/data.js` 即失败

### Changed

- README「演示」小节新增在线试玩入口，目录结构、校验清单、CONTRIBUTING 同步补充演示页与数据生成命令；修正 workflow 注释里的评测条数（22 → 25）
- `scripts/validate.py` 的敏感信息扫描范围加入 `.html` / `.js`，交互演示页同样受检
- 落地页新增「在线试玩：故障码速查」按钮

## [0.9.0] - 2027-01-01

### Added

- 新技能 `lightning-grounding`（防雷接地与等电位）：
  - 六个场景：接地电阻测量（三极法/钳表法/土壤电阻率，含 6 类假读数）、阻值偏高的降阻顺序、等电位连接与过渡电阻、SPD 检查（外观→接线→配合→劣化）、防雷装置定期检测与自查（接闪网格/滚球半径/引下线间距/搭接焊/防接触电压）、PE 带电与干扰接地排查
  - `references/grounding-criteria.md`：防雷分类与滚球/网格、接地体规格与搭接、等电位截面、过渡电阻、SPD 参数（连接线截面/首级 Iimp/Uc/退耦/劣化）、检测周期、仪表与现场记录
  - `references/safety.md`：共享红线 + 防雷接地补充（雷雨天禁测、拆断接卡前先跨接、高处作业、不得为合格读数浇水埋盐、检测资质边界）
  - 判据全部带标准条号：GB 50057-2010、GB/T 21431-2015、GB 50343-2012、GB 50169-2016、GB/T 18216.4、DL/T 887；土壤电阻率参考表标为经验值
- 评测扩充到 25 条：新增 L01（一类防雷冲击接地电阻 10Ω）、L02（SPD 连接导线 ≤0.5m）、L03（雨后 3Ω vs 晴天 9Ω 取晴天），负向验证把 10Ω 改成 30Ω 即 FAIL
- 根 `SKILL.md` 路由表、README 技能列表/校验/评测/限制说明、ROADMAP、`evals/README.md`、CONTRIBUTING 同步

## [0.8.10] - 2027-01-01

### Added

- 行为评测（`evals/`）：22 条真实电工提问，把「按技能回答会不会答错、编造、漏红线」变成可重复断言，不依赖 API key
  - `evals/cases.json`：7 查码 + 4 计算 + 4 排障 + 3 安全红线 + 3 表外兜底 + 1 超范围；每条含 grounding（技能资料里确有该事实：锚点行含预期关键词、不含禁止词；表外问题断言资料里查无此串）与 answer（参考答案必须带出处或「未核实」声明、含必需要点、不含编造断言）
  - `evals/answers/*.md`：22 份参考答案（加载对应技能资料后按技能输出格式写出）
  - `evals/run_eval.py`：标准库实现，`--case` 单跑、`--ids` 列用例；支持 CI 判分
  - `evals/README.md`：用例分布、运行方法、结果与局限（参考答案由维护者助手写出，非盲测多模型对比）
  - 陷阱题举例：MD500 没有 Err24（表中从 Err23 跳到 Err25）、Err88 不存在、ACS880 参数 60.01 未收录、V90 只给查码路径，考的是「敢说未核实」而不是硬答
  - 负向验证：参考答案写错即 FAIL（must_all 未命中 / 没写出处 / 没声明，退出码 1）；absent 断言写错会报出具体文件行号；锚点不存在直接报错
- CI（`.github/workflows/validate.yml`）新增第三步 `python3 evals/run_eval.py`；README 新增「评测（行为评测）」小节与目录结构，CONTRIBUTING 同步校验命令

## [0.8.9] - 2026-12-31

### Fixed

- `install.sh` 兼容 macOS 自带 bash 3.2：去掉关联数组 `declare -A`（平台目录改用 `case` 分支查询），`${BASH_SOURCE[0]}` 取值前临时关闭 `set -u`，避免报 `declare: -A: invalid option` 或未绑定变量导致安装中断
- `install.sh` 管道运行（`curl ... | bash`）不再误取当前目录的 `skills/`：管道下 `BASH_SOURCE` 为空、`$0` 为 `bash`，原逻辑会把 `dirname` 解析到当前工作目录，若 cwd 恰好有 `skills/`（例如别的仓库）就会装错技能；现仅在脚本文件真实存在时使用脚本旁的 `skills/`，否则一律下载 main 分支，并按解压后的已知目录名 `electrical-skills-main/skills` 定位（不依赖 `find -maxdepth`）

## [0.8.8] - 2026-12-31

### Added

- 出处审计纳入 CI：`scripts/audit_claims.py` 新增 `--strict` 模式（仅文件级出处或全篇无出处不为 0 时退出码 1），`.github/workflows/validate.yml` 在合规校验之后自动执行
- README「校验」与 CONTRIBUTING「质量与校验」补审计脚本说明与判据写法约定

### Verified

- 正向：当前 491 条判据（行内 207 + 段落 219 + 已声明 65）严格模式退出码 0
- 负向：临时注入一条无出处的数值判据后退出码 1，恢复后回到 0

## [0.8.7] - 2026-12-31

### Changed

- 出处审计扩到 `skills/*/SKILL.md`（此前只扫 references，导致 SKILL 速查表旧值漏检）：`scripts/audit_claims.py` 现覆盖 10 个 SKILL.md + 全部 references，并跳过 YAML frontmatter
- 补齐 SKILL.md 45 条无出处数值判据（逐条按参考文件已有出处回填，未新增未核实来源）：
  - cable-sizing：场景 1 速查表加表前出处（Y2 样本 + GB 50054-2011 6.3.3）、场景 3 电压降式加推导与出处、漏保补 GB/T 13955-2017、D 型脱扣补 GB/T 10963.1、用量/报装系数标经验估算
  - contactor-wiring：端子编号补 GB/T 14048.5；触点 ≈0Ω 标现场经验
  - factory-equipment：砂轮机红线补 GB 4674-2009 第 4.8、4.11 条；maintenance-plan：油温补 DL/T 572-2010 4.1.3
  - motor-control：星三角适用补铭牌、时间整定标经验、JY1 补样本、反接制动 10× 标经验；“6 根线”改“六根线”
  - plc-vfd：「70% 以上报警」改为「现场经验约七成」、DC24V 电平补 PLC 手册、继电器寿命补厂家样本
  - servo-motion：惯量比 30 倍/线间距 20cm 标经验、电池 3.6V 补随机手册、齿轮比补手册、再生能量加引导语出处
  - vfd-fault-codes：RS485 补 TIA/EIA-485-A；品牌总览引导语补手册出处
- 为缺「资料来源」汇总段的文件补齐出处清单（10 份 safety.md + 7 份 references：cable-sizing、factory-equipment、maintenance-plan、motor-control、plc-vfd、power-distribution、production-lines），只列文件内已出现的标准/手册，未新增未引来源
- 审计结果：491 条（含 SKILL.md）= 行内 207 + 段落 219（426，87%）+ 文件级 0 + 无出处 0 + 已声明 65

## [0.8.6] - 2026-12-31

### Fixed

- 复核发现两处 SKILL 速查表与参考文件口径不一致（审计脚本只扫 references，未覆盖 SKILL.md），已同步：
  - cable-sizing `SKILL.md` 场景 2 载流量打折表按参考文件的 GB/T 16895.15 表 52-D1 / 52-E1 重写：原「穿管 ×0.8、高温 ×0.8-0.9、多根并排 ×0.7-0.85、桥架多层 ×0.7-0.8、铝芯 75%~80%」为经验粗值，且「桥架多层 ×0.7-0.8」与参考文件「多层无表列系数、不要套固定系数」冲突；电压降系数铝芯 46.3→46.2（与 C=γU²/10⁵、γ铝=32 一致）
  - maintenance-plan：电解电容口径由「5~10 年 / 容量下降 20%+」统一为「每年测容量、降至额定 80% 以下更换（三菱样本；FR-A800 Pr.258 老化显示 ≤85% 输出 Y90 预警）、正常环境约 10 年」，与 plc-vfd-troubleshooting 一致（参考文件与 SKILL.md 共 3 处）

## [0.8.5] - 2026-12-31

### Changed

- 码表出处收紧到小节级：变频器 15 品牌、伺服 4 品牌的各小节标题补「手册名 + 章节/表号」，不再只靠文末「资料来源」（`scripts/audit_claims.py`：仅文件级 68→0，可核对出处 233→302 条，占比 70%→90%）
  - vfd-fault-codes：MD500E、G120/MM440、ACS580/ACS880、ACS550/ACS510、ATV320/630/650、FREQROL、VFD-E、Goodrive20、PowerFlex 520/750、FC301/302、FRENIC-MEGA、3G3MX2、SAMCO vm06 等小节标题补对应官方手册 / FAQ；G120X 改为「西门子官方支持文档 109781534」
  - servo-alarm-codes：三菱 MR-J4、安川 Σ-7、台达 ASDA-B3、松下 MINAS A6 四节标题补手册名与章节（如 ASDA-B3 使用手册 13.1 Alarm list、MINAS A6 技术手册 7.1 保护功能一览）
  - 通用排查判据汇总加表前出处说明；「三相平衡偏差 ≤2%」标为现场经验值；查码四步补机型示例说明

## [0.8.4] - 2026-12-31

### Changed

- 最后 5 条无出处判据逐条核实并补出处（`scripts/audit_claims.py`：全库无出处 5→0）
  - factory-equipment 角磨机安全：护罩要求补 GB/T 3883.203-2025（2026-05-01 实施，全部代替 GB/T 3883.3-2007，等同 IEC 62841-2-3:2020）；“砂轮片规格不超过机身标注转速”改为砂轮标注最高工作速度不低于工具额定空载转速（原句逻辑含糊）；漏电保护器 ≤30mA 补 GB/T 13955-2017 5.7 a)
  - factory-equipment 砂轮机 36V 照明：补安全生产标准 AQ 7007-2013 5.3.2.5（机床局部或移动照明应采用 36V 或 24V 安全电压）
  - factory-equipment 机床控制变压器 380V → 110V/36V/24V：补 GB/T 5226.1-2019 9.1.1/9.1.2（独立绕组隔离、AC 控制电压 50Hz 不宜超过 230V）与 15.2.2（局部照明宜不超过 50V、专用隔离变压器）
  - production-lines 气源压力 0.5~0.7MPa 标为经验值、以设备说明书/铭牌为准
  - production-lines 故障台账“80% 停机集中在少数几个点”与 maintenance-plan 统一为帕累托法则（管理经验规律，非统计标准）
- factory-equipment / production-lines 的 SKILL.md 同步上述表述

## [0.8.3] - 2026-12-31

### Changed

- safety.md（10 份副本同步，9 份完全相同 + 伺服专用 3 条）5 条无出处判据逐条核实并补出处（`scripts/audit_claims.py`：safety.md 无出处 5→0）
  - 高/低压分界补 GB 26860-2011 3.6/3.7：低压为交流 1000V 及以下，高压为超过低压（原“380V 及以下 / 1kV 以上”保留为作业分级口径并注明标准定义）
  - 带电作业安全距离补 GB 26860-2011 表 1：设备不停电时 10kV 及以下 0.70m；另注明带电作业人身与带电体 10kV 不小于 0.4m（原把 0.7m 直接写在“带电作业”行，属设备不停电口径、非带电作业最小距离）
  - 通用红线第 1 条顺序由“上锁 → 验电 → 放电”改为“上锁 → 释放储能（放电）→ 验电”，与 OSHA 29 CFR 1910.147(d) 及 README / SKILL 安全前置的“断电→挂牌上锁→放电→验电”统一
  - 直流母线安全值补厂商口径：安川 GA700 手册（母线 <50V DC 时充电指示灯灭）、施耐德 Altivar FAQ（50V DC 为 ELV 安全阈值）；施耐德部分机型（Altivar 61/71 备件手册、Lexium）要求 <42V DC，标注以随机手册为准
  - 收口话术补“放电”：停电→挂牌上锁→放电→验电；同步 vfd-fault-codes / servo-alarm-codes 收口与 maintenance-plan SKILL 输出格式
- vfd-fault-codes、servo-motion-troubleshooting 的 SKILL.md 与参考文件同步 <50V 的厂商差异说明（伺服部分机型 <42.4V DC）

## [0.8.2] - 2026-12-31

### Changed

- plc-vfd 参考文件剩余 5 条无出处判据逐条核实并补出处（`scripts/audit_claims.py`：该文件无出处 5→0）
  - RS485 终端电阻补 TIA/EIA-485-A 依据（仅总线两端各 1 只 120Ω，匹配 120Ω 特性阻抗）；屏蔽单端接地标明为工程常规（控制柜侧）
  - 加速时间“大惯性负载常需 ≥10s”标为经验值、非标准
  - 直流母线 <50V 补安川 GA700 手册判据（充电指示灯熄灭对应母线降至 50V DC 以下）
  - 电解电容由“容量下降约 20% 以上、常见 5~10 年”改为：容量降至额定 80% 以下更换（三菱更换基准；FR-A800 Pr.258 老化显示 85% 以下输出 Y90 预警），正常环境寿命约 10 年（三菱）
  - 进线电抗器由“如 3%”改为 Danfoss 设计指南的 3%~5% 常用阻抗，谐波限值指向 GB/T 14549
- plc-vfd SKILL.md（5 处）与 motor-control SKILL.md（3% → 3%~5%）同步

## [0.8.1] - 2026-12-31

### Changed

- maintenance-plan 参考文件 7 条无出处判据逐条核实并补出处（`scripts/audit_claims.py`：该文件无出处 7→0）
  - 变频器清灰周期由“1-6 个月（按粉尘）”改为“每年至少 1 次，粉尘大时按积尘缩短”：ABB ACS880 维护表为年度点检（IP54 滤网在粉尘环境需更频繁更换）、Danfoss FC 280 手册为内部每年清洁且必要时更频繁、西门子 G120 按污染程度定期清理，手册均无“1-6 个月”固定值
  - 接触器预防性更换“3-5 年”标为经验做法（无标准周期），按动作次数对照样本电气寿命核算
  - 巡检表油温补 DL/T 572-2010 4.1.3（油浸一般不宜经常超过 85℃、40℃ 环境限值 95℃）
  - 故障台账 70%-80% 停机时间标为帕累托法则（管理经验规律）；备件清单的“2~3 种容量 / 备 1 台 / 20~50m”统一标经验配置
- maintenance-plan SKILL.md 同步上述 7 处
- plc-vfd 参考文件与 SKILL.md 同步变频器清灰周期表述

## [0.8.0] - 2026-12-31

### Changed

- motor-control 参考文件 7 条无出处判据逐条核实并补出处（`scripts/audit_claims.py`：该文件无出处 7→0）
  - 电流估算 37kW 由 74A 改为 Y2 系列 4 极样本值 70.4A（7.5kW 15.6A），标为经验估算 + 样本值
  - 直接启动电流由“4~7 倍”改为“4~8 倍（Y2 样本堵转电流倍数 5.5~7.5）”，星三角 1/3 标为电机学结论
  - 三相电流不平衡 ≤10%、空载电流 20%~40% 标为现场经验判据、非标准限值（以出厂试验单或样本为准）
  - 380/660V 补说明“380V 时△接、660V 时 Y 接，以铭牌接线图为准”
  - 星三角热继 0.58×In（位置 1/3）与 1.0×In（位置 2）两条各自补内联依据
  - 能耗制动参数改为《实用机床设计手册》口径：(1.5~2)× 额定电流 或 (3~5)× 空载电流；制动时间改“按停机要求整定，机床类常 1~2 s”（经验）
- motor-control SKILL.md 同步电流估算、启动倍数与能耗制动判据
- cable-sizing SKILL.md 速查表与参考文件一致化：原表仍为旧值（1.5kW 3.5A、37kW 74A、55kW 110A、75kW 150A 等），改回 Y2 系列 4 极样本值（3.7/15.6/22.5/30.0/42.9/58/70.4/85/103/140 A），并注明 1kW≈2A 仅供粗估

## [0.7.9] - 2026-12-31

### Changed

- 低压电器参考文件（contactor-wiring）10 条无出处判据逐条核实并补出处（`scripts/audit_claims.py`：该文件无出处 10→0）
  - 端子编号补 GB/T 14048.5（IEC 60947-5-1）两位数字规则（个位 3-4 常开、1-2 常闭，十位为组号）；主触点 1L1/3L2/5L3、2T1/4T2/6T3 标为厂商说明书常用标注
  - 接触器吸合/释放电压补 GB/T 14048.4 第 8.2.1.2 条：85%~110% Uc 可靠闭合，75%~85% 为不确定区，交流 20%~75% Uc 释放
  - 热继电器整定由“1.0~1.15 倍，轻载 0.95~1.0”改为 GB 50055-2011 第 2.3.9 条（接近但不小于电动机额定电流），并补 GB/T 14048.4 脱扣特性（1.05 倍 2h 不动作、1.2 倍 2h 动作、1.5 倍 2min 动作）；“轻载 0.95 倍”与规范“不小于”冲突，删除
  - 95-96 常闭 / 97-98 常开标为 IEC/GB 体系与主流样本通用编号（施耐德 LRD、西门子 3RU、正泰 NR2）
  - 速度继电器由“约 100 r/min 量级”改为 JY1 样本/教材值：约 120~150 r/min 动作、100 r/min 以下复位（以随机样本为准）
  - 接近开关补 GB/T 14048.10（IEC 60947-5-2）三线制色标棕 + / 蓝 − / 黑输出与 NPN/PNP 电平，检测距离标为样本标称值
  - 中间继电器“4 组转换”改为 2~4 组（以样本为准）；触点通断“接近 0Ω”标为经验、无统一阈值
  - 文末补「资料来源」小节（4 项标准 + 厂商样本）
- contactor-wiring / motor-control 的 SKILL.md 与 motor-control 参考文件同步上述整定、线圈电压与速度继电器表述

## [0.7.8] - 2026-12-31

### Changed

- power-calculation 的 22 条无出处数值判据逐条核实并补出处（`scripts/audit_claims.py`：该文件无出处 22→0）
  - 需要系数与同时系数改按《工业与民用配电设计手册》：冷加工机床 0.14~0.27、通风机 0.7~0.75、泵 0.65~0.7；同时系数车间干线 0.85~0.95（原“大型连续生产车间 0.8~0.9”“机床类 0.5~0.7”无依据）
  - 算例按新系数改为 500kW×0.3→150kW→187.5kVA→250kVA（原 630kVA 示例基于偏高的 Kx）
  - 单位面积指标改引地方园区供电指引附录（小型机床部 100~290、中型 300~500、装配 150~350 W/㎡）；照明改按 GB 50034-2013 LPD 限值（删除办公 15~25 W/㎡）
  - 变压器选型改按 GB/T 13462-2008 经济运行区（βJZ²~1、最佳 1.33βJZ²~0.75）与 JGJ 176-2009 4.4.2（长期 <20% 宜改造），删除“75%~90% 经济运行”“空载损耗占 30%~50%”等无依据数字，改为 S13-630 算例
  - 大电机启动改引 GB 50055-2011 2.2.2（母线电压 90%/85%/80%）；“单台 ≤30% 变压器容量”标为经验；台数选择标经验并补 GB 50052-2009 3.0.2/3.0.7
  - 短路阻抗改按 GB/T 6451-2015 表 1（油浸 4.0%/4.5%/5.0%）与 GB/T 10228-2015 表 1（干式 4.0%/6.0%/8.0%）
  - 无功补偿 0.42 kvar/kW 补 tanφ 换算与手册补偿表出处
  - 巡检：油温改引 DL/T 572-2010 4.1.3（95℃ 限值、85℃ 宜控）；干变温升引 GB/T 1094.11（F 级 100K），130/150℃ 标为厂家常设；三相电流改按 DL/T 572-2010 4.1.5 与 Yyn0 中性线 25%（删“不平衡 ≤10%”）
  - 接地极/接地线补 14D504 图集常用规格（角钢 2.5m、40×4 扁钢）
  - 基本预备费由 10%~20% 改为可研阶段 5%~8%（以当地投资估算规定为准）；cable-sizing 两处同步
- power-calculation SKILL.md 同步以上修改

## [0.7.7] - 2026-12-31

### Added

- `scripts/audit_claims.py`：数值判据出处审计，按行内 / 段落 / 文件级 / 无出处 / 已声明分类统计，可列出明细

### Fixed

- 电缆修正系数改按 GB/T 16895.15（IEC 60364-5-52）：环境温度按表 52-D1、成束敷设按表 52-E1 取具体值；删除无表可依的“桥架多层 ×0.7-0.8”；穿管改述为按敷设方式 B 查表（×0.8 仅作粗估）；铝芯改 70%~80%
- 断路器选型改为 GB 50054-2011 第 6.3.3 条 IB ≤ In ≤ Iz 且 I2 ≤ 1.45 Iz；原“额定电流 ≥ 计算电流 ×1.2-1.3”不是规范要求，改标为经验裕量；cable-sizing SKILL.md 同步
- 上下级配合删除无出处的“上级 ≥ 下级 1.3 倍”：按 GB 50054-2011 第 6.1.2 条写选择性要求，熔断器 1.6:1 引自条文说明，断路器按厂商选择性配合表
- 漏电保护出处补 GB/T 13955-2017 第 5.7 条 a)（≤30mA、无延时、≤0.1s）与 4.4 条（潮湿场所装设）
- 接地扁钢搭接补 GB 50169-2016 第 4.3.4 条（2 倍宽度且不少于 3 个棱边焊接）
- 电机功率—电流表按 Y2 系列 4 极 380V 样本更正（如 4kW 8.8A、22kW 42.9A、75kW 140A，原值偏大 0~8%）
- 电压降公式标注为 cosφ=1 简化估算式并给出常数推导（C = γU²/10⁵）；算例补 cosφ=0.85 时的偏差
- 方案阶段用量 / 回路数 / 报装容量 / 不可预见费等估算标注为经验值

## [0.7.6] - 2026-12-31

### Fixed

- 一行安装失效：`curl -fsSL .../install.sh | bash` 与 `irm .../install.ps1 | iex` 在未克隆仓库时按脚本路径找不到 `skills/`，直接报“找不到技能目录”退出。现两种脚本检测不到本地 `skills/` 时会自动下载 main 分支源码包到临时目录完成安装，结束后清理；`install.ps1` 出错改用 `throw`，避免管道执行时 `exit` 关掉用户的 PowerShell 会话
- 重复安装导致技能目录嵌套（`skills/<name>/<name>/`）：`install.sh` 改为把目录内容复制进目标目录；`install.ps1` 先删除该技能的目标目录再复制

### Changed

- README 安装说明与脚本实际行为对齐：脚本不探测本机装了哪些助手，而是写入全部支持平台的用户级目录（含 `~/.agents/skills`）；兼容性表补“通用 Agent Skills”一行
- 安全流程表述统一为先挂牌上锁、释放储能（放电）、再验电：README 安全说明、contactor-wiring 与 motor-control 的“安全前置”条
- 电缆敷设判据按国标更正：桥架支架间距改为水平 1.5m~3m（设计无要求时，GB 50303-2015）、垂直 ≤2m（原写水平 ≤1.5m）；弯曲半径由“≥10-15 倍外径”改为分类型值（单芯无铠装 ≥20D、单芯有铠装 ≥15D、多芯无铠装 ≥15D、多芯有铠装 ≥12D，GB 50168 常用值），cable-sizing SKILL 同步
- gh-pages 首页「不编造故障码」「安全前置」两处表述与技能正文同步（表内没有的码先检索官方手册并标注出处，查不到明说未核实；安全顺序为断电 → 挂牌上锁 → 放电 → 验电），安装示例补一行安装命令

## [0.7.5] - 2026-12-31

### Fixed

- 伺服 SKILL 编码器分辨率更正：台达 ASDA-B3 为 24 bit（16777216 脉冲/转）、ASDA-B2 为 17 bit（131072），原文笼统写“台达 17 bit”；补充三菱 MR-J4 22 bit（4194304）与安川 Σ-7 24 bit；齿轮比算例补 B2/B3 两种分辨率与最简分数
- 三菱 FREQROL 过流保护动作值：原写“约 200% 额定”，按 FR-E700 手册（约 230%）改为“约 200%~230%，随机型”
- 砂轮机托架间隙补全 GB 4674-2009 第 4.8 条完整要求（≤3 mm 且小于工件最小外形尺寸 1/2）与第 4.11 条（圆周面工作的砂轮禁用侧面）
- 弧焊机空载电压按 GB/T 15579.1 表 13 条件表述：“触电危险性不大的环境，交流空载 ≤80 V 有效值、113 V 峰值”
- 根 SKILL.md description 补 servo alarm/motion troubleshooting，与路由表一致
- vfd SKILL“复位方式”删除无出处的“台达断电重启参数”

## [0.7.4] - 2026-12-31

### Fixed

- 汇川 MD500 故障码按官方手册 10.2 故障码一览表更正：Err05/06/07 为加速/减速/恒速过电压（原表 Err05 写成变频器过载、Err07 写成模块过热）、Err08 为缓冲电源故障；补 Err25/26/30/31/40/41/42/43/45/55/61/62；注明基础机型无 Err24（相间短路见 MD500-PLUS/E 的 Err24.00/E24.00），旧固件制动类为 Err46/Err48
- 接触器选型口径：按使用类别（GB/T 14048.4）选 AC-3 额定电流，替代“负载电流 1.2-1.5 倍”；电气寿命更正为 AC-3 几十万至百万次、AC-4 仅其 1/5~1/10（原写 5 万-10 万次）
- 保养巡检模板“电机外壳 ≤70℃”与关键判据“70~80℃ 常见正常”统一
- 空载电流口径改为 20%~40% 额定（小型机可达 30%~50%）
- 电缆载流量表补口径说明：本表为 GB/T 16895 偏保守值，厂商 3 芯 YJV 样本常高 15%~20%；铝芯改 75%~80%；压降 5% 注明为常用控制值
- PLC/VFD 场景 2 输入电压口径与 GB/T 12325 统一；GB 50053-2013 温度条款标注到 6.3.1 条文说明

## [0.7.3] - 2026-12-31

### Added

- 变频器码表补两张待补表：PowerFlex 753/755（750 系列，按 750-PM001N 故障表，F2~F211 高频条目；注明 9/55 同为过温但与 525 所指部件不同、42/43 相编码与 525 不同）；丹佛斯 FC301/FC302（VLT AutomationDrive Alarm 1~76，按官方设计指南/操作手册整理）
- 原 755 说明里的“F69 制动电阻过载”在 750 系列故障表中查无此条，已删除并改为指向 10.2 码表

### Fixed

- vfd 技能内电压口径统一为 GB/T 12325 ±7%（353~407V）：详表“通用排查判据汇总”与 SKILL 判据原仍写 ±10%（340~420V）
- 伺服技能判据补“供电质量按 GB/T 12325 ±7%，驱动器允许值按规格书”
- 总览表 PowerFlex 与丹佛斯两行更新为两套编号/码表说明；SKILL 与详表资料来源补 750-PM001N 与 FC301/302 设计指南

## [0.7.2] - 2026-12-31

### Fixed

- ABB 表拆成两套码系：ACS580/880/530/380 只用 4 位数字码（2310/2330/2340/3210/3220/4210 等，按公开故障表逐条核对）；ACS355/550/510 的 F0001~F0046 单列（原表把 F 码挂在 ACS580/880 名下，且 F0011、F0027 含义标错）
- 西门子：F0022 是功率组件故障（UCE/IGBT 短路/制动斩波器短路/接地/I/O 板未插好），输入缺相为 F0020（原误写 F0022 缺相）；F0041 改为电动机参数自动检测故障；补 G120X/XA 的 F3000x 码族
- 台达：过载 OL 为 150% 额定电流可承受 60 秒（原写 10 秒）；通讯异常为 CE/cE，cF1~cF3 是存储器类（原表把 CF 当通讯故障）；补 PHL 电源欠相、oL1/oL2 区分、LU 改用 VFD-M 手册直流电压判据（<200/400/517VDC 分级）
- 同步 vfd-fault-codes SKILL.md 总览表对应 3 行

## [0.7.1] - 2026-12-31

### Changed

- 「查不到时怎么办」第 2 条写明官方检索入口并按标准类别分流：国家标准全文公开系统 `openstd.samr.gov.cn`（该系统不含工程建设、环保、食品安全类国标，工程建设类查住房和城乡建设部官网，依据国家标准委"国家标准公开"办事指南）、IEC 标准 `webstore.iec.ch`
- 7 个技能的核心原则中旧的"查不到就明说、以随机手册为准"句式改为与新规则衔接：先按「查不到时怎么办」检索官方手册，仍查不到明说未核实并请用户报型号
- 3 份 references 头部使用说明同步指向「查不到时怎么办」流程（变频器、伺服、PLC/变频器排障）

## [0.7.0] - 2026-12-31

### Added

- 全部 10 个技能新增「查不到时怎么办」规则（核心原则同步加「不会就查，不猜」一条）：本地资料未覆盖型号/故障码/参数/判据时，先查 `SKILL.md` 与 `references/`，再检索厂商官方手册或国家标准，按来源分级采信并标注出处与章节，查不到或无联网能力时明说"未核实"，只给排查方向，不猜结论；安全红线不受检索影响
- `scripts/validate.py` 增加门禁：每个技能的 `SKILL.md` 必须包含「## 查不到时怎么办」小节，且须含"未核实""手册"等关键要求，缺一节即校验失败
- 根 `SKILL.md` How to answer 第 4 条同步为"检索官方资料并标注出处，查不到明说未核实"；README、CONTRIBUTING、ROADMAP 同步

## [0.6.3] - 2026-12-31

### Changed

- README 重写为纯技术说明：去掉营销话术、新年元素、求 star 提示，新增"适用范围与已知限制"和"安全说明"
- 校验脚本说明、CONTRIBUTING、ROADMAP 同步精简；PR/Issue 模板与安装脚本去掉装饰符号和 star 提示
- 仓库页面展示清理：删除全部文件顶部的模板化中英"使用方法"注释（`scripts/annotate.py` 一并移除），删掉 `POST_PLAN.md`、`docs/GITHUB_OPERATIONS.md` 与新年横幅资源
- 技能正文去掉 `⚠️` / `✅` / `❌` 等装饰符号，改为文字表述

### Fixed

- `.gitignore` 中 `# *.log` 与 `__pycache__/` 粘连成一行的问题
- GitHub Pages 落地页：补上遗漏的 `factory-equipment` 卡片，删除不存在的 `load-management`；统计口径与技能正文同步

## [0.6.2] - 2026-12-31

### Fixed

- 判据按国标出处修正：低压线路绝缘电阻 ≥0.5MΩ（GB 50303-2015，原写 ≥1MΩ）；防静电接地 ≤100Ω（GB 12158-2024，原写 ≤10Ω）；380V 三相电压合格范围 353~407V（GB/T 12325 ±7%，原写 342-418V）
- 变压器与红外判据：干变温控器 F 级常用 130℃ 报警 / 150℃ 跳闸（原写 ≤110℃ 报警）；接头过热按 DL/T 664 相对温差法 δ≥35%/80%/95%（原写"温差 >8-10℃"）；PE 线截面补全 GB 50054 三段规则
- 保养与产线：变频器风扇 2~5 年、电解电容 5~10 年（按厂家）；机器人减速机油 FANUC 常见 3 年或约 10000~11520h（原写 6000-12000h）；"90% 第一条报警即根因"改为"多数情况下"
- 伺服 SKILL 场景 1 示例 A.b1 → A.d0（与报警表一致）；安川 A.10 补"或散热器过热"；电池寿命标注品牌差异
- 根 SKILL.md 补伺服技能路由、15 品牌说明；英文 LOTO 顺序改 power off → LOTO → verify

## [0.6.1] - 2026-12-31

### Changed

- **全部 10 个技能 description 按触发公式重写**：做什么 + 口语触发短语 + 负向触发（不用于），对齐 Agent Skills 生态发现率最佳实践（150-400 字符区间、关键词前置）
- 每个技能新增 **"何时不用" 段**（anti-triggers）：与相邻技能划清边界，降低误触发
- `vfd-fault-codes` SKILL.md **362 行瘦身至 103 行**：15 品牌速查表移至 references（渐进披露），正文只留品牌×码制总览表与定位流程

### Fixed

- validate.py 门禁升级：name 禁双连字符/首尾连字符、description 必须单物理行（禁 YAML 块标量）、description ≥120 字符下限（负向测试验证拦截生效）

## [0.6.0] - 2026-12-31

### Added

- 新技能：伺服/运动控制排障（`servo-motion-troubleshooting`）——报警五分类定位（电源/过载/编码器/位置控制/机械）、六大排障场景（位置偏差过大、原点回归失败、震荡增益、绝对值电池、垂直轴抱闸时序、再生异常）与调参计算（电子齿轮比、惯量比、再生电阻选型、增益整定顺序）
- 报警码严格高置信策略：三菱 MR-J4 / 安川 Σ-7 / 台达 ASDA / 松下 MINAS A6 四品牌高频码；汇川 SV660、西门子 V90 仅给查码路径不代读含义
- safety.md 增补伺服专属安全红线（垂直轴防坠、永磁转子、电池上电更换）

## [0.5.0] - 2026-12-31

### Added

- 新技能：变频器品牌故障码速查（`vfd-fault-codes`）——汇川/西门子/ABB/施耐德/三菱/台达六大品牌高频故障码表、排查方向与复位方式，仅收录厂商公开手册资料（附来源说明）

## [0.4.0] - 2026-12-30

### Added

- 3 个新技能：生产线故障排查（`production-lines`）、工厂设备维修（`factory-equipment`）、保养点检计划（`maintenance-plan`）
- README 首屏演示动画 `assets/demo.gif` + 生成脚本 `scripts/make_demo_gif.py`
- README 兼容矩阵（Claude Code / Codex / Cursor / Gemini CLI / Copilot）

### Fixed

- README 占位符统一为实际仓库地址

## [0.3.0] - 2026-12-30

### Added

- 电缆/断路器配比技能（`cable-sizing`）

## [0.2.0] - 2026-12-30

### Added

- PLC/变频器排障技能（`plc-vfd-troubleshooting`）
- 负荷计算/变压器选型技能（`power-calculation`）

## [0.1.0] - 2026-12-30

### Added

- 首个发布版本：接触器/继电器接线（`contactor-wiring`）、电机控制回路（`motor-control`）
- 一键安装脚本（bash / PowerShell）
- 合规验证器 `scripts/validate.py`
- 免责声明 `DISCLAIMER.md`
- MIT License