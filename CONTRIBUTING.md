# 贡献指南

欢迎补充故障案例、修正判据或新增技能。提 PR 前请先读完本页，重点是合规要求。

## 合规要求（不满足会被拒绝）

1. **只收公开通用知识**：不接受任何来自特定工厂、企业、个人的内部资料、内部故障记录、私有图纸、设备台账。
2. **不逐字复制手册/国标**：法规条文、厂商手册请用自己的话重写，引用规范编号可以（如 GB/T 14048、IEC 60947），但正文必须原创。
3. **不泄露任何标识信息**：不出现真实姓名、工号、厂名、具体工程项目的识别性信息。
4. **安全优先**：带电作业、高压/配电改造内容只给思路并引导持证人员，不给"绕开安全流程"的操作捷径。

拿不准就先开 issue 讨论，宁可不放细节，也不要放入可能涉密的内容。

## 技能结构规范

每个技能是一个独立目录：

```
skills/<skill-name>/
├── SKILL.md            # 唯一机器入口：frontmatter + 统一 9 节骨架 + 查询路由 [必填]
├── i18n/SKILL.en.md    # 英文参考译本（非入口；镜像中文 SKILL.md，不单独维护判据）[可选]
├── README.md           # 人类可读简介 [可选]
├── scripts/<name>.py   # 纯算术计算脚本（可选；带 --selftest 自检）[可选]
└── references/         # 领域知识库 [必填，至少一个 .md]
    ├── safety.md       # 安全红线（由 shared/safety.md 同步，勿手改）
    └── <topic>.md      # 按主题拆分的详细知识（>100 行时开头加 ## 目录）
```

> 规范约定：一个技能目录只允许一个 `SKILL*.md` 入口（即 `SKILL.md`）；不要把 `SKILL.en.md` 与 `SKILL.md` 并列放在技能根目录，英文译本统一放 `i18n/`。仓库根目录不放 `SKILL.md`（路由表见 `docs/routing.md`）。

### SKILL.md 要求

1. **YAML frontmatter** 开头，`name`、`description` 必填。`description` 要写明"什么场景触发"和"覆盖什么内容"，单行，120~600 字符；**中文描述 + 英文触发句**（`Use when ...`，方便英文提问也能触发；完整英文描述可写在 `i18n/SKILL.en.md`）：

   ```yaml
   ---
   name: my-skill
   description: 一句话说明覆盖范围与触发场景（用户问什么时使用本技能）；不用于…… Use when the user asks about ...
   ---
   ```

2. `name` 用 **kebab-case**（小写 + 连字符），必须与目录名一致，如 `cable-sizing`。
3. 正文结构按统一 9 节骨架（`validate.py` 强制，顺序固定）：**目的 → 核心原则 → 何时不用 → 查询路由 → 查不到时怎么办 → 工作流程（按场景分）→ 关键判据 → 输出格式 → 参考资料**；可选节只允许 `常见误区校准`、`报警五分类`、`调参计算`、`品牌故障码总览`。`SKILL.md` 只留摘要与指针，与 `references/` 的表格行重复率须 ≤25%（详细表格只放 references）。
4. 所有可量化的结论必须给**具体判据/数值**（端子号、Ω、mV、A、°C），不写"看情况"。
5. 排查顺序遵守项目统一原则：**电源→线路→负载→元器件→程序**，先外后内、先简后繁。
6. **安全前置**：流程开头先链接 `references/safety.md`，带电/高压环节标注"需持证人员"。
7. 不确定的故障码或参数不要猜：每个技能必须包含「查不到时怎么办」一节（先查本地 → 再查厂商官方手册/国标 → 来源分级 → 标注出处 → 查不到明说"未核实"）；正文其余位置写明"以随机手册为准"或给查码路径。该节由 `shared/lookup-fallback.md` 的 `<!-- shared:lookup-fallback:start -->…end -->` 标记块同步（`python3 scripts/sync_shared.py`），**不要手改标记块内容**；各技能专属检索渠道写在标记块之外的「本技能专属检索渠道」列表里。
8. **查询路由表**：「## 查询路由」用 3~8 行表格把常见提问指到对应场景/小节/`scripts/*.py`；表里没有的问题按「查不到时怎么办」处理。

### references/ 要求

- 至少一个 `.md`，按主题拆分（不要把全部内容塞进 SKILL.md）。
- 表格优先：故障码表、整定值表、周期表等，方便检索。
- **超过 100 行的主题参考文件**开头加 `## 目录`（`- [标题](#锚点)` 列表，H2 顶格、H3 两空格缩进，至少 3 个锚点）。
- `safety.md` 由 `shared/safety.md` 同步（`python3 scripts/sync_shared.py`），不要手改。

### scripts/ 要求（可选）

- 只放**纯算术**确定性脚本（标准库，无第三方依赖），系数只取 `SKILL.md` / `references/` 中已有的数值，不新造判据。
- 必须支持 `--selftest`（断言书内算例，退出码 0），`validate.py` 会逐个执行。
- 脚本输出只是计算辅助，出处与边界仍以 `SKILL.md` 的文字为准。

## 质量与校验

仓库自带校验脚本，**提交前必须跑**：

```bash
python3 scripts/validate.py
python3 scripts/audit_claims.py --strict
python3 scripts/gen_demo.py --check
python3 evals/run_eval.py
```

要求 0 错误 0 警告。`validate.py` 检查 frontmatter 完整性、name 与目录一致、description 长度、UTF-8 编码、references 非空，以及敏感信息扫描（私有路径/真实姓名/API 密钥等）。

`audit_claims.py --strict` 检查数值判据的出处：正文里的每个数值判据，要么在行内写清标准号 / 手册名 / 章节（或所在小节标题、表前引导语带出处），要么明确标为「经验 / 以手册为准」；只在文末「资料来源」列手册不算，会判为仅文件级出处并让 CI 失败。新增判据时照着已有条目的写法补一句出处即可。

`evals/run_eval.py` 是行为评测（42 条用例）：改了故障码/判据后请跑一遍；新增技能须在 `evals/cases.json` 补**至少 3 条**用例并在 `evals/answers/` 补参考答案（`validate.py` 的门禁要求每技能 ≥3 条、跨技能路由 scope ≥2 条），写法见 `evals/README.md`。

`gen_demo.py --check` 校验交互演示页数据：演示页 `demo/index.html` 的故障码数据 `demo/data.js` 由 `scripts/gen_demo.py` 从 `skills/vfd-fault-codes/references/vfd-fault-codes.md` 自动生成。改动了这张故障码表后，请运行 `python3 scripts/gen_demo.py` 重新生成（不要手改 `demo/data.js`）。

新增技能后，README 的「技能列表」表格也请同步补一行。

## 提交流程

1. **先找归属**：建议先开 issue 说明要加的内容，或认领已有 issue，避免撞车。
2. Fork 仓库 → 新建分支 `feat/<skill-name>` → 按规范添加内容。
3. 本地跑 `python3 scripts/validate.py`、`python3 scripts/audit_claims.py --strict`、`python3 scripts/gen_demo.py --check`、`python3 evals/run_eval.py`，均须通过。
4. PR 标题格式：`feat: add <skill-name> skill` / `fix: correct <skill> criteria` / `docs: ...`。
5. PR 描述里注明：内容来源（公开教材 / 本人工作经验 / 厂商公开手册），以及是否含特殊数值判据。

## 内容建议（高价值的 PR）

- **真实故障案例**：→ `references/cases.md`，格式：现象 → 排查 → 根因 → 处置，数字要真实可核。
- **常见品牌故障码**：只列厂商公开资料里的编码，注明品牌与来源。
- **接线图/端子图**：文字 + ASCII/示意图均可。
- **新平台适配**：把技能装到更多 CLI/IDE 平台（如 opencode、Windsurf）的安装脚本。

## 行为守则

- 友善、就事论事；对新人贡献者耐心。
- 本仓库内容采用 CC BY-NC-SA 4.0，仅限非商业使用；商业用途需事先取得维护者书面授权。仓库脚本代码（`install.*`、`scripts/`、`tests/`、`evals/*.py`、`demo/index.html`）采用 MIT License（见 [LICENSE-CODE](LICENSE-CODE)），并请尊重上面的合规要求。

## 联系方式

- **Issue / PR**：直接在 GitHub 提交
- **其他事宜**：开 [Discussion](https://github.com/hsinbsj/electrical-skills/discussions) 或 Issue

免责声明：所有贡献内容均为公开通用知识整理，不含任何企业/个人机密；提交前请自查（`python3 scripts/validate.py`、`python3 scripts/audit_claims.py --strict`、`python3 scripts/gen_demo.py --check`）。
