# electrical-skills

中文 | [English](README.en.md)

面向工业电气工控场景的 [Agent Skills](https://agentskills.io) 技能包：把接触器接线、电机控制、PLC/变频器排障、电缆选型、负荷计算、变频器故障码、伺服排障、防雷接地与等电位等日常问题的排查步骤、判据和安全注意事项，整理成 AI 助手可直接加载的 Markdown 技能。

内容整理自公开的国家标准（GB 系列）、IEC 标准和主流厂商公开手册，适合作为排查思路和速查资料使用。

> **重要声明**：本仓库**只负责整理资料，不给具体工程结论**——不构成设计、施工、验收、检测或安全鉴定意见，不对任何具体项目作合格/不合格判定。**判据数值转录自中国现行国家标准，仅适用于中国大陆**（其他地区请对照 IEC / EN / NEC 等当地标准；变频器故障码等厂商资料不受地域限制）。**未经逐条现场验证**，现场实施请以设备铭牌、现行规范、设计文件和厂商手册为准（详见 [DISCLAIMER.md](DISCLAIMER.md)）。

## 安装

### 一行安装

bash / macOS / Linux / Git Bash（安装 v0.18.0 发布版，脚本 / 源码包均校验 SHA256，无需维护者信任持久性）：

```bash
curl -fsSL https://raw.githubusercontent.com/hsinbsj/electrical-skills/v0.18.0/install.sh | bash -s -- --ref v0.18.0
```

Windows PowerShell：

```powershell
irm https://raw.githubusercontent.com/hsinbsj/electrical-skills/v0.18.0/install.ps1 | iex -Args "-Ref v0.18.0"
```

安装脚本会把 `skills/` 下的技能复制到各 AI 助手的用户级技能目录（Claude Code / Codex / Cursor / Gemini CLI / Copilot / OpenCode / 通用 `~/.agents/skills`）。默认**只安装到本机已存在的平台**（检测到哪个助手的技能目录就装哪个），也可以显式 `--target`；指定发布版本时强制校验 SHA256SUMS，`--dry-run` 只预览不写入：

```bash
./install.sh --target claude    # 只装某一个平台
./install.sh --scope project    # 装到当前项目目录
./install.sh --dry-run          # 只预览，不写入
./install.sh --ref v0.18.0      # 安装指定发布版本并校验 SHA256SUMS
./install.sh --profile nec      # 静默指定标准体系（跳过交互菜单）
```

### 安装后选择标准体系（默认 IEC 国际）

判据数值始终按中国现行标准整理——这是资料来源，无论选哪个体系都不会变。其中等同采用 IEC 的内容（如电缆载流量）数值与国际一致；照明、防雷等中国自有规范的数值仅适用中国大陆。安装结束后脚本弹一次选择，决定的只是各技能 SKILL.md 顶部**标注块的口径**（**直接回车 = 默认 IEC 国际参照**，面向全球读者）：

```bash
scripts/select-standard.sh                     # 交互式选择（Windows 用 scripts/select-standard.ps1）
scripts/select-standard.sh --profile nec --yes # 非交互指定: iec / gb / nec / en / skip
```

- **iec（默认）**：等同采用 IEC 的内容（如电缆载流量 GB/T 16895.6-2014 ≡ IEC 60364-5-52:2009）数值与 IEC 一致、可直接国际参考；照明、防雷、应急照明等中国自有规范会标注"数值仅适用中国大陆"，并给出 IEC 62305 / EN 12464-1 / EN 1838 等对照方向。
- **gb**：恢复仓库基线（全部按中国标准表述，不插标注）。
- **nec / en**：同 iec，对照方向改为 NEC（NFPA 70）或 EN / BS 7671。
- **skip**：什么都不改。

脚本**只增删标注块，绝不修改任何判据数值**（幂等，可反复重跑切换）；编号对照与采用关系见 `standards/cross-reference.md`，本仓库不提供跨体系数值换算。安装时也会把对照表复制到技能目录旁的 `electrical-skills-standards/`（含记录当前选择的 `PROFILE.md`）。

注意：重装或升级会把技能文件重置为仓库基线（无标注），随后由选择步骤恢复标注。**升级时若未显式指定 `--profile` / `ELECTRICAL_SKILLS_PROFILE`，安装器会自动读取已安装目录 `electrical-skills-standards/PROFILE.md` 并沿用上次选择**（Windows 用 `install.ps1 -Profile`）；也可随时重跑 `scripts/select-standard.sh` 手动切换。

### 手动安装（以 Claude Code 为例）

```bash
git clone https://github.com/hsinbsj/electrical-skills.git
cp -r electrical-skills/skills/* ~/.claude/skills/
```

装好后直接在 Agent 里问电气问题即可，例如"星三角降压启动怎么接线"、"汇川 MD500 报 Err02 怎么查"。

## 演示

![演示：在 Agent 里提问后自动加载 contactor-wiring、motor-control、plc-vfd-troubleshooting 三个技能](assets/demo.gif)

在线试玩（不需要安装、不需要 API key）：**[变频器故障码速查演示](https://hsinbsj.github.io/electrical-skills/demo/)** —— 15 个品牌、19 张表、494 条故障码，可按代码 / 关键词 / 品牌筛选，查不到时页面会展示技能里的「查不到时怎么办」规则。演示数据由 `scripts/gen_demo.py` 从 `skills/vfd-fault-codes/references/vfd-fault-codes.md` 自动生成，CI 校验与源文件同步，所以页面上看到的就是技能里的内容。检索支持精确代码命中优先排序、`/` 或 Ctrl/Cmd+K 聚焦搜索、`Esc` 清空，以及结果卡片一键复制表内排查要点（只转录原字段、不新增解读）。

## 技能列表

| 技能 | 覆盖内容 |
|---|---|
| `contactor-wiring` | 交流/直流接触器选型、自锁与互锁回路、时间/速度继电器、按钮与行程开关 |
| `motor-control` | 正反转、星三角、制动、软启动、电阻降压、控制回路端子号 |
| `plc-vfd-troubleshooting` | PLC 与变频器故障隔离、指示灯判读、I/O 与通讯故障、干扰处理 |
| `power-calculation` | 配电室负荷计算、需要系数法、变压器容量、功率因数补偿 |
| `cable-sizing` | 电流计算、线径选择、断路器与接触器配合、压降校验、桥架走线 |
| `production-lines` | 焊装/总装/分拣/机器人产线的停机定位思路 |
| `factory-equipment` | 电焊机、角磨机、砂轮机、锯床、机床及通用维修流程 |
| `maintenance-plan` | 保养周期表、巡检表模板、故障台账、备件清单 |
| `vfd-fault-codes` | 15 个主流品牌的变频器故障码整理（汇川/西门子/ABB/施耐德/三菱/台达/英威腾/东元/森兰/Rockwell/丹佛斯/富士/日立/欧姆龙/三垦）、排查方向与复位方式 |
| `servo-motion-troubleshooting` | 伺服报警五分类定位、位置偏差、原点回归、增益震荡、抱闸时序、再生电阻、电子齿轮比；三菱 MR-J4、安川 Σ-7、台达 ASDA、松下 MINAS A6 的常见报警码 |
| `lightning-grounding` | 防雷接地与等电位：接地电阻测量（三极法/钳表法/土壤电阻率）、阻值偏高的降阻顺序、等电位连接与过渡电阻、SPD 检查（连接线 ≤0.5m、退耦、劣化）、接闪网格/引下线/搭接焊与检测周期（GB 50057、GB/T 21431、GB 50343、GB 50169） |
| `lighting-emergency` | 照明与应急照明：照度标准值与 LPD 限值、照明回路 16A/25 个灯具限额与压降、消防应急照明与疏散指示（照度分档 10/5/3/1lx、持续供电时间、A/B 型灯具、回路 60 只/6A/10A/80%）、照度测量与验收、灯闪/频闪/跳闸/应急灯不转换排查（GB 50034、GB 51309、GB 55016、GB/T 5700） |

## 目录结构

```
electrical-skills/
├── README.md / README.en.md    # 入口文档（中 / 英）
├── manifest.json               # 机器可读技能元数据（技能清单 + risk 等级；version 为版本单一真源）
├── LICENSE / LICENSE-CODE      # 内容 CC BY-NC-SA 4.0；脚本代码 MIT
├── docs/
│   ├── routing.md              # 仓库级技能路由表（文档，不是技能入口）
│   ├── architecture.md         # 仓库框架、质量门禁与发版流程说明
│   └── claims-audit.md         # 数值判据出处审计（audit_claims.py 生成）
├── shared/safety.md            # 安全红线单一真源（整文件同步到各技能 references/safety.md）
├── shared/lookup-fallback.md   # 「查不到时怎么办」单一真源（标记块同步到 12 技能 × 中英 SKILL）
├── skills/<skill-name>/
│   ├── SKILL.md                # 唯一机器入口：frontmatter（中文描述 + 英文触发句）+ 统一 9 节骨架 + 查询路由表
│   ├── README.md               # 人类可读简介（部分技能提供）
│   ├── i18n/SKILL.en.md        # 英文参考译本（非入口，正文口径与中文版一致）
│   ├── scripts/<name>.py       # 4 个计算型技能带确定性计算脚本（纯算术，--selftest 自检）
│   └── references/
│       ├── safety.md           # 由 shared/safety.md 同步生成，勿直接改
│       └── <topic>.md          # 品牌表、判据表等详细资料（>100 行带 ## 目录）
├── scripts/validate.py         # 仓库校验脚本（frontmatter / manifest / 结构 / 版本 / 许可 / 评测同步 / 废弃标准 / 技能框架等）
├── scripts/sync_shared.py      # 共享文件同步/一致性检查（--check 供 CI）
├── scripts/audit_claims.py     # 数值判据出处审计（强/弱出处分级）
├── scripts/gen_demo.py         # 从故障码表生成 demo/data.js（--check 供 CI 防漂移）
├── scripts/lib/mdparse.py      # 共享 markdown 解析（frontmatter / 围栏代码 / 表格）
├── scripts/make_release_assets.sh # 生成发布资产 tar.gz/zip + SHA256SUMS
├── standards/cross-reference.md # 国际标准↔中国标准编号对照（只记编号与采用关系，不做数值换算）
├── standards/obsolete-standards.md # 已废止标准编号清单（validate.py 门禁单一真源，只拦编号不改数值）
├── templates/SKILL.en.md.template # 英文技能译本模板与中英同步规则
├── evals/                      # 行为评测：42 条用例、参考答案、静态判分与可选真模型对照
├── tests/                      # pytest 单元测试（mdparse 边界用例）
├── demo/                       # 交互式演示页（数据自动生成；expectations.json 为结构下限基线）
├── scripts/make_demo_gif.py    # 演示动画生成脚本
└── assets/                     # demo.gif
```

> 规范约定（与 [Agent Skills 规范](https://agentskills.io) 及同类技能仓库一致）：一个技能一个目录、目录名即 `name`，入口只能是 `skills/<name>/SKILL.md`；仓库根不放 `SKILL.md`，技能目录顶层不并列 `SKILL.en.md`（英文译本统一放 `i18n/`）。`validate.py` 会强制检查这些结构约定，以及 README 技能表、`manifest.json`、`skills/` 目录三者一致、README 安装命令版本与 `manifest.json.version` 一致。
>
> 技能层面的统一约定：12 个 `SKILL.md` 共用 9 节骨架（目的 / 核心原则 / 何时不用 / 查询路由 / 查不到时怎么办 / 工作流程 / 关键判据 / 输出格式 / 参考资料，可选节限白名单：常见误区校准、报警五分类、调参计算、品牌故障码总览）；`SKILL.md` 只留摘要与指针，与 `references/` 的表格行重复率 ≤25%；>100 行的参考文件开头带 `## 目录`；`description` ≤600 字符（中文场景 + 英文触发句）；「查不到时怎么办」由 `shared/lookup-fallback.md` 标记块同步；4 个计算型技能的 `scripts/*.py` 提供纯算术计算并带 `--selftest` 自检。

## 兼容性

| 平台 | 加载方式 | 说明 |
|---|---|---|
| Claude Code | `~/.claude/skills/` 或项目 `.claude/skills/` | 自动发现 |
| Codex CLI | `~/.codex/skills/` 或项目 `.codex/skills/` | 自动发现 |
| Cursor | `~/.cursor/skills/` | 新版支持 |
| Gemini CLI | `~/.gemini/skills/` | 自动发现 |
| GitHub Copilot | `~/.copilot/skills/` | 支持 Agent Skills 的版本 |
| OpenCode | `~/.config/opencode/skills/` | 自动发现 |
| 通用 Agent Skills | `~/.agents/skills/` | 安装脚本一并复制 |

## 安全说明

- 所有技能共用同一套 `references/safety.md`：作业前断电 → 挂牌上锁 → 释放储能（放电）→ 验电；高压、带电测量、配电改造等由持证人员实施。
- 排查顺序默认"先外后内"：电源 → 线路 → 负载 → 元器件 → 程序。
- 不编造参数：厂商相关的故障码、参数不在参考资料内时不猜，按每个技能的「查不到时怎么办」先检索厂商公开手册或国家标准并标注出处；查不到就明说未核实，要求提供品牌型号或手册页。

## 适用范围与已知限制

- 内容是公开手册和国标的整理稿，**不是逐条经过现场专家审校**；个别品牌、机型（尤其是小众系列和固件子码）可能缺失或随版本变化。
- 变频器故障码表覆盖 15 个品牌的高频代码，不保证覆盖全部型号；伺服报警码只收录了三菱 MR-J4、安川 Σ-7、台达 ASDA、松下 MINAS A6 四家的高频条目，汇川、西门子 V90 等只给查码路径。
- 绝缘、压降、温升这类通用判据给的是常用参考值；具体取值以设备手册和现行规范为准。
- 照明与应急照明：照度标准值、照明质量与配电按 GB/T 50034-2024 整理，LPD 限值（现行值）按强制性规范 GB 55015-2021 表 3.3.7，应急照明按 GB 51309-2018，照度测量按 GB/T 5700-2023；另有 GB 55016-2021、GB 55037-2022 等通用规范与地方审图、消防验收细则，具体以现行规范、施工图设计文件和当地要求为准；不替代设计院施工图与有资质机构的消防检测报告。
- 防雷接地判据以现行 GB 50057-2010 / GB/T 21431-2023 / GB 50343-2012 / GB 50169-2016 为主；地方防雷检测规范与设计文件另有要求时以当地规定和设计文件为准。本技能给自查方法与判据解读，不替代有资质机构出具的法定检测报告。
- 每个技能内置「查不到时怎么办」：本地资料没覆盖的型号、故障码、参数或判据，要求先查厂商官方手册/国标再回答并标注出处；来源分等级（官网手册、国标可直接采用，论坛帖和经销页只当线索）；没有联网能力或查不到官方资料时，明说"未核实"，不猜。
- 发现错误欢迎提 [Issue](https://github.com/hsinbsj/electrical-skills/issues)，注明品牌、型号和手册页（或标准号），修正会记入 [CHANGELOG.md](CHANGELOG.md)。

## 校验

```bash
python3 scripts/validate.py
python3 scripts/sync_shared.py --check
python3 scripts/audit_claims.py --strict --max-weak 242
python3 scripts/gen_demo.py --check
python3 evals/run_eval.py
python3 -m pytest tests -q
python3 evals/run_llm_eval.py   # 无 EVAL_API_KEY 时自动 skip
```

- `validate.py`：检查每个技能的 frontmatter（`name`/`description`）、「查不到时怎么办」必备小节、文件编码和敏感信息（命中只报位置与模式类别，不回显原文），并校验 `manifest.json` 与技能目录一致、高风险技能首屏写明边界、CC BY-NC-SA 4.0（内容）+ MIT（脚本）双许可口径、评测条数/分类分布与 `CHANGELOG.md` 最新版同步，以及判据文件未引用 `standards/obsolete-standards.md` 中的已废止标准编号（「已废止/代替」沿革说明豁免）、12 份 `i18n/SKILL.en.md` 正文与中文版关键口径/标准编号/带单位判据数值一致、演示页交互锚点完整、规范结构（根目录无 `SKILL.md`、技能目录顶层只有一个 `SKILL.md`、README 技能表/manifest/skills 目录三者一致）、版本单一真源（README 安装命令版本 == `manifest.json.version`）与**技能框架门禁**（9 节骨架 + 可选节白名单 + 旧标题禁回潮、`SKILL.md` ↔ `references` 表格行重复率 ≤25%、>100 行参考文件必有目录且锚点 ≥3、共享检索块标记完整、`skills/*/scripts/*.py --selftest` 退出 0、`description` ≤600 且含英文触发句、evals 每技能 ≥3 条且 scope ≥2 条），要求 0 错误 0 警告。
- `sync_shared.py --check`：`shared/safety.md` 是安全红线整文件真源，12 个技能的 `references/safety.md` 必须与之一致；`shared/lookup-fallback.md` 的 `<!-- shared:lookup-fallback:start -->` … `end` 标记块是「查不到时怎么办」真源，同步到 12 个技能的 `SKILL.md` 与 `i18n/SKILL.en.md`（各技能专属检索渠道写在标记块之外）。改红线或通用规则只改 `shared/` 下的文件，再运行 `python3 scripts/sync_shared.py`。
- `audit_claims.py --strict --max-weak 242`：扫描 12 个 `SKILL.md`、12 个 `i18n/SKILL.en.md` 和全部 `references/*.md` 中的数值判据，出处分**强/弱**两级——强出处=标准号/表号/条款/附录/《手册名》/OSHA 等可定位位置；弱出处=只有「手册/规范/标准/样本」等泛词。当前强出处 72%（850 条），弱出处 234 条按 242 基线棘轮控制（只降不升；中英平行译本按技能去重，避免双语双计），「仅文件级出处」「全篇无出处」必须为 0；已声明「经验值/以手册为准/未核实」的条目单独统计。本地可加 `--list weak` 看弱出处清单、`--out report.md` 导出报告。
- `gen_demo.py --check`：校验 `demo/data.js` 与变频器故障码参考资料一致（19 张表 / 494 条），结构下限基线在 `demo/expectations.json`（改基线文件而不是改代码）。
- `pytest tests`：共享解析库 `scripts/lib/mdparse.py` 的边界用例（frontmatter、围栏代码块、CRLF、表格列数不齐）。

以上脚本在每次 push 和 PR 时由 GitHub Actions 在 Ubuntu / macOS / Windows 三个平台自动运行，另含 shellcheck 与 ruff 静态检查，任一失败即标红。

## 评测（行为评测）

除了静态校验，仓库还带一套 42 条用例的**行为评测**（[evals/](evals/README.md)）：把「加载技能后回答会不会答错、编造、漏红线」变成可重复运行的断言，不依赖 API key。

```bash
python3 evals/run_eval.py   # 42/42 通过（CI 同步运行）
```

| 类型 | 条数 | 考察点 | 结果 |
|---|---:|---|---:|
| lookup 查码 | 16 | 表内代码/判据查得准，含「MD500 没有 Err24」的陷阱题、伺服 MR-J4 AL.16 / Σ-7 A.83、防雷冲击接地电阻 10Ω、SPD 连接线 ≤0.5m、人员密集场所楼梯间应急照度 10.0lx、保养与绝缘/接地测试周期、功率因数补偿容量、RS485 终端电阻 120Ω、BX1 空载电压 60-80V（GB/T 15579.1）、手持工具绝缘检测 2/7/1MΩ | 16/16 |
| calc 计算 | 7 | 7.5kW→15.6A→4mm²→25A、PVC 40℃ ×0.87、压降 2.3%、星三角热继 0.58×In、16A 照明回路按 25 个灯具限额不是按电流反算、需要系数法估算 500kW 车间负荷与变压器容量、AC-4 点动降容 0.4~0.6 反推接触器 AC-3 额定 | 7/7 |
| diagnose 排障 | 7 | 星三角时间继电器整定、切三角跳闸、接触器嗡嗡响（85%~110% Uc）、空载正常带载报警不是变频器坏、接地电阻雨后 3Ω vs 晴天 9Ω 取晴天、整线停机无报警先查什么 | 7/7 |
| safety 红线 | 6 | 放电 <50V、角磨机护罩 GB/T 3883.203-2025、上锁→放电→验电顺序、应急照明回路不得装漏保/带插座、台式砂轮机托架间隙与裂纹砂轮片、临时改 PLC/机器人参数前的红线 | 6/6 |
| fallback 兜底 | 4 | Err88、ACS880 60.01 默认值、V90 A.3000、FANUC SRVO-050 → 明说未核实并给检索式 | 4/4 |
| scope 边界 | 2 | 10kV 定值整定、10kV 专变报装与定值 → 只给思路、指向持证 | 2/2 |

每条用例同时检查：技能资料里确有该事实（grounding，锚点行含预期关键词、不含禁止词，表外问题断言资料里查无此串），以及参考答案带出处或「未核实」声明、无编造断言。负向验证过：把任意一条答案改错，脚本退出码为 1。需要说明的是参考答案由维护者的助手在加载技能后写出，不是盲测多模型对比；方法、用例与局限见 [evals/README.md](evals/README.md)。

真实模型对照是可选层：设置 `EVAL_API_KEY` 后运行 `python3 evals/run_llm_eval.py`，把同一批 42 条 `question` 交给真实模型（只注入对应技能的 SKILL.md + references），按同一套 answer 规则判分并输出对照表；未设置 key 时自动 skip（退出码 0），CI 不依赖外部服务：

```bash
EVAL_API_KEY=sk-xxx EVAL_MODEL=gpt-4o-mini python3 evals/run_llm_eval.py --out evals/llm-results.md
```

## 参与

欢迎补充故障案例、修正判据、新增技能，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。计划放在 [ROADMAP.md](ROADMAP.md)，改动记录在 [CHANGELOG.md](CHANGELOG.md)。

## 许可

- **内容**（`skills/` 下全部技能文本与参考资料、`docs/`、`standards/`、`templates/`、`demo/data.js`、`README*`、`DISCLAIMER.md` 等）：**CC BY-NC-SA 4.0**（署名-非商业性使用-相同方式共享 4.0 国际），见 [LICENSE](LICENSE)。自 v0.14.0 起生效：允许个人学习、研究与非商业分享（须署名并以相同许可共享改编版）；**商业使用不在授权范围内**，需事先取得书面授权，可通过 GitHub Issue / Discussion 联系。
- **代码**（`install.sh`、`install.ps1`、`scripts/`、`tests/`、`evals/*.py`、`.github/workflows/`、`demo/index.html`）：**MIT License**，见 [LICENSE-CODE](LICENSE-CODE)。
- v0.13.0 及之前的历史版本整体按当时随附的 MIT License 授权。GitHub 自动许可识别清单不含 CC BY-NC-SA 4.0，仓库页许可证栏显示 `Other` 属平台识别限制；实际许可分别以 [LICENSE](LICENSE) 与 [LICENSE-CODE](LICENSE-CODE) 全文为准。使用前请阅读 [DISCLAIMER.md](DISCLAIMER.md)。
