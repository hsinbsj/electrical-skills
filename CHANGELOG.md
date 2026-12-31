# Changelog

本项目维护频度：每次新增技能、修复判据、平台适配都会记录。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [Semantic Versioning](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### Added

- 计划：配电柜成套装配、防雷接地与等电位（见 [ROADMAP.md](ROADMAP.md)）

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