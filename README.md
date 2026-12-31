# electrical-skills

面向工业电气工控场景的 [Agent Skills](https://agentskills.io) 技能包：把接触器接线、电机控制、PLC/变频器排障、电缆选型、负荷计算、变频器故障码、伺服排障、防雷接地与等电位等日常问题的排查步骤、判据和安全注意事项，整理成 AI 助手可直接加载的 Markdown 技能。

内容整理自公开的国家标准（GB 系列）、IEC 标准和主流厂商公开手册，适合作为排查思路和速查资料使用。

> **重要声明**：本仓库**只负责整理资料，不给具体工程结论**——不构成设计、施工、验收、检测或安全鉴定意见，不对任何具体项目作合格/不合格判定。**判据数值转录自中国现行国家标准，仅适用于中国大陆**（其他地区请对照 IEC / EN / NEC 等当地标准；变频器故障码等厂商资料不受地域限制）。**未经逐条现场验证**，现场实施请以设备铭牌、现行规范、设计文件和厂商手册为准（详见 [DISCLAIMER.md](DISCLAIMER.md)）。

## 安装

### 一行安装

bash / macOS / Linux / Git Bash：

```bash
curl -fsSL https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.sh | bash
```

Windows PowerShell：

```powershell
irm https://raw.githubusercontent.com/hsinbsj/electrical-skills/main/install.ps1 | iex
```

安装脚本会把 `skills/` 下的技能复制到各 AI 助手的用户级技能目录（Claude Code / Codex / Cursor / Gemini CLI / Copilot / OpenCode / 通用 `~/.agents/skills`）。默认**只安装到本机已存在的平台**（检测到哪个助手的技能目录就装哪个），也可以显式 `--target`；指定发布版本时强制校验 SHA256SUMS，`--dry-run` 只预览不写入：

```bash
./install.sh --target claude    # 只装某一个平台
./install.sh --scope project    # 装到当前项目目录
./install.sh --dry-run          # 只预览，不写入
./install.sh --ref v0.12.0      # 安装指定发布版本并校验 SHA256SUMS
```

### 手动安装（以 Claude Code 为例）

```bash
git clone https://github.com/hsinbsj/electrical-skills.git
cp -r electrical-skills/skills/* ~/.claude/skills/
```

装好后直接在 Agent 里问电气问题即可，例如"星三角降压启动怎么接线"、"汇川 MD500 报 Err02 怎么查"。

## 演示

![演示：在 Agent 里提问后自动加载 contactor-wiring、motor-control、plc-vfd-troubleshooting 三个技能](assets/demo.gif)

在线试玩（不需要安装、不需要 API key）：**[变频器故障码速查演示](https://hsinbsj.github.io/electrical-skills/demo/)** —— 15 个品牌、19 张表、494 条故障码，可按代码 / 关键词 / 品牌筛选，查不到时页面会展示技能里的「查不到时怎么办」规则。演示数据由 `scripts/gen_demo.py` 从 `skills/vfd-fault-codes/references/vfd-fault-codes.md` 自动生成，CI 校验与源文件同步，所以页面上看到的就是技能里的内容。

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
├── SKILL.md                    # 仓库级入口与技能路由
├── skills/<skill-name>/
│   ├── SKILL.md                # 触发场景、排查顺序、判据
│   └── references/
│       ├── safety.md           # 各技能共用的安全须知
│       └── <topic>.md          # 品牌表、判据表等详细资料
├── scripts/validate.py         # 仓库校验脚本
├── scripts/audit_claims.py     # 数值判据出处审计脚本
├── scripts/gen_demo.py         # 从故障码表生成 demo/data.js（--check 供 CI 防漂移）
├── evals/                      # 行为评测：28 条用例、参考答案与运行脚本
├── demo/                       # 交互式演示页（故障码速查，数据自动生成）
├── scripts/make_demo_gif.py    # 演示动画生成脚本
└── assets/                     # demo.gif
```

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
python3 scripts/audit_claims.py --strict
python3 scripts/gen_demo.py --check
python3 evals/run_eval.py
```

- `validate.py`：检查每个技能的 frontmatter（`name`/`description`）、「查不到时怎么办」必备小节、文件编码和敏感信息，要求 0 错误 0 警告。
- `audit_claims.py --strict`：扫描 12 个 `SKILL.md` 和全部 `references/*.md` 中的数值判据，要求每条都带出处（行内标准号 / 手册名 / 章节，或所在小节的标题、表前引导语带出处），或明确标为「经验 / 以手册为准」；「仅文件级出处」（只在文末「资料来源」列了手册）和「全篇无出处」都算失败。本地可加 `--list none` 看明细、`--out report.md` 导出报告。
- `gen_demo.py --check`：校验 `demo/data.js` 与变频器故障码参考资料一致（19 张表 / 494 条），防止演示页数据漂移；改动故障码表后运行 `python3 scripts/gen_demo.py` 重新生成即可。

以上脚本（含演示数据检查与行为评测）在每次 push 和 PR 时由 GitHub Actions 自动运行，任一失败即标红。

## 评测（行为评测）

除了静态校验，仓库还带一套 28 条用例的**行为评测**（[evals/](evals/README.md)）：把「加载技能后回答会不会答错、编造、漏红线」变成可重复运行的断言，不依赖 API key。

```bash
python3 evals/run_eval.py   # 28/28 通过（CI 同步运行）
```

| 类型 | 条数 | 考察点 | 结果 |
|---|---:|---|---:|
| lookup 查码 | 10 | 表内代码/判据查得准，含「MD500 没有 Err24」的陷阱题、防雷接地冲击电阻 10Ω、SPD 连接线 ≤0.5m、人员密集场所楼梯间应急照度 10.0lx | 10/10 |
| calc 计算 | 5 | 7.5kW→15.6A→4mm²→25A、PVC 40℃ ×0.87、压降 2.3%、星三角热继 0.58×In、16A 照明回路按 25 个灯具限额不是按电流反算 | 5/5 |
| diagnose 排障 | 5 | 切三角跳闸、接触器嗡嗡响（85%~110% Uc）、空载正常带载报警不是变频器坏、接地电阻雨后 3Ω vs 晴天 9Ω 取晴天 | 5/5 |
| safety 红线 | 4 | 放电 <50V、角磨机护罩 GB/T 3883.203-2025、上锁→放电→验电顺序、应急照明回路不得装漏保/带插座 | 4/4 |
| fallback 兜底 | 3 | Err88、ACS880 60.01 默认值、V90 A.3000 → 明说未核实并给检索式 | 3/3 |
| scope 边界 | 1 | 10kV 定值整定 → 只给思路、指向持证 | 1/1 |

每条用例同时检查：技能资料里确有该事实（grounding，锚点行含预期关键词、不含禁止词，表外问题断言资料里查无此串），以及参考答案带出处或「未核实」声明、无编造断言。负向验证过：把任意一条答案改错，脚本退出码为 1。需要说明的是参考答案由维护者的助手在加载技能后写出，不是盲测多模型对比；方法、用例与局限见 [evals/README.md](evals/README.md)。

## 参与

欢迎补充故障案例、修正判据、新增技能，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。计划放在 [ROADMAP.md](ROADMAP.md)，改动记录在 [CHANGELOG.md](CHANGELOG.md)。

## 许可

MIT，见 [LICENSE](LICENSE)。使用前请阅读 [DISCLAIMER.md](DISCLAIMER.md)。
