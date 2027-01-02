# 仓库框架与治理说明（Architecture）

本文件说明 `electrical-skills` 的目录职责、质量门禁与发版流程，供维护者与贡献者对照。框架对齐 [Agent Skills 规范](https://agentskills.io) 与同类技能仓库的通行做法（一技能一目录、入口唯一、仓库根只放文档与工程配置）。

## 1. 目录职责

| 路径 | 职责 | 能否被技能加载器读取 |
|---|---|---|
| `skills/<name>/SKILL.md` | **唯一机器入口**：frontmatter（`name` + 中文 `description` 含英文触发句）+ 统一 9 节骨架（含查询路由表）、判据摘要与指针 | 是（运行时只读它） |
| `skills/<name>/i18n/SKILL.en.md` | 英文参考译本（不单独维护判据；与中文正文的关键口径/标准号/带单位数值一致由门禁保证；「查不到时怎么办」共享块由标记同步） | 否（翻译资产，不是入口） |
| `skills/<name>/references/` | 按需加载的详细资料（品牌故障码表、判据表、`safety.md` 等；>100 行带 `## 目录`） | 是（被 SKILL.md 引用时） |
| `skills/<name>/scripts/` | 计算型技能的纯算术脚本（`cable_calc.py`、`lighting_calc.py`、`load_calc.py`、`servo_calc.py`，均带 `--selftest`）；只有脚本输出进入上下文 | 否（由模型按需执行） |
| `skills/<name>/README.md` | 面向人的技能简介（部分高风险技能提供） | 否 |
| `shared/safety.md` | 安全红线单一真源，由 `scripts/sync_shared.py` 整文件同步到各技能 `references/safety.md` | 间接 |
| `shared/lookup-fallback.md` | 「查不到时怎么办」单一真源，由 `scripts/sync_shared.py` 按 `<!-- shared:lookup-fallback:start/end -->` 标记块同步到 12 技能 × 中英 SKILL | 间接 |
| `docs/` | 仓库级文档：`routing.md`（技能路由表）、本文件、`claims-audit.md`（数值出处审计快照） | 否 |
| `standards/` | `cross-reference.md`（标准编号对照）、`obsolete-standards.md`（已废止编号清单，门禁的单一真源） | 否 |
| `manifest.json` | 机器可读技能清单（name / path / risk）与**版本单一真源** `version` | 否 |
| `scripts/` | 校验与构建脚本（validate / sync_shared / audit_claims / gen_demo / select-standard / release assets） | 否 |
| `evals/` | 行为评测：42 条用例、参考答案、静态判分与可选真模型对照 | 否 |
| `demo/` | 交互式演示页（`data.js` 由 `gen_demo.py` 生成，`--check` 防漂移） | 否 |
| `templates/` | 英文译本模板与中英同步规则 | 否 |
| `tests/` | `mdparse` 解析库单元测试 | 否 |

**结构硬约定**（`scripts/validate.py` 的 `check_structure` 强制）：

- 仓库根**不放** `SKILL.md`（避免扫描器把整个仓库误识别为一个技能）；仓库级路由表在 `docs/routing.md`。
- 每个技能目录顶层**只允许一个** `SKILL*.md`，且必须叫 `SKILL.md`；英文译本放 `i18n/`，不得与 `SKILL.md` 并列。
- 技能目录名 = frontmatter `name`（kebab-case，≤64 字符，全局唯一）。
- README 技能表（`## 技能列表` / `## Skills`）↔ `manifest.json` ↔ `skills/` 目录三者一致。

**技能框架门禁**（`scripts/validate.py` 的 `check_skill_framework` / `check_eval_coverage` 强制，对齐 agentskills.io 的三级渐进披露）：

- 统一 9 节骨架且顺序固定（目的 → 核心原则 → 何时不用 → 查询路由 → 查不到时怎么办 → 工作流程 → 关键判据 → 输出格式 → 参考资料）；可选节只允许 `常见误区校准` / `报警五分类` / `调参计算` / `品牌故障码总览`；旧标题（如「关键判据速查」「品牌故障码总览（15 品牌）」）禁止回潮。
- 去重：`SKILL.md` 表格行与 `references/*.md` 表格行重叠率 ≤25%（详细表格只放 references）。
- references 目录：>100 行的主题参考文件必须有 `## 目录`（首个 H2）且锚点 ≥3。
- 共享检索块：`SKILL.md` 与 `i18n/SKILL.en.md` 的 `<!-- shared:lookup-fallback:start -->` / `end` 标记必须完整存在（内容由 `sync_shared.py --check` 校验）。
- `scripts/` 自检：`skills/*/scripts/*.py --selftest` 必须退出 0。
- `description` ≤600 字符且含英文触发句（`Use when`）。
- 评测覆盖：每个技能 ≥3 条用例、`scope` 跨技能路由 ≥2 条。

## 2. 双语约定

- `SKILL.md` 的 `description` 采用**中文描述 + 英文触发句**（单行 ≤600 字符，英文触发句以 `Use when` 开头）：中文提问与英文提问都能命中触发；完整英文描述保存在 `i18n/SKILL.en.md` 的 frontmatter。
- 英文全文译本放 `skills/<name>/i18n/SKILL.en.md`，仅作阅读参考：判据数值与标准体系标注以中文 `SKILL.md` 为准（`select-standard` 只标注中文版）。
- 门禁只比对中英**正文**（关键口径、小节数、标准编号集合、带单位判据数值），frontmatter 的 `description` 不参与判据比对；「查不到时怎么办」/「When information is unavailable」由 `shared/lookup-fallback.md` 的标记块保持中英一致。

## 3. 质量门禁（CI 全绿才可合并/发版）

| 门禁 | 命令 | 检查什么 |
|---|---|---|
| 合规校验 | `python3 scripts/validate.py` | frontmatter / 「查不到时怎么办」/ 敏感信息与编码 / manifest / 结构 / 版本单一真源 / 双许可 / 评测与 CHANGELOG 同步 / 已废止标准 / 中英正文一致 / 演示页锚点 / 高风险边界 / **技能框架门禁**（骨架、去重、目录、共享块、脚本自检、description、评测覆盖） |
| 共享同步 | `python3 scripts/sync_shared.py --check` | 12 份 `references/safety.md` 与 `shared/safety.md` 一致；12 技能 × 中英的 lookup-fallback 标记块与 `shared/lookup-fallback.md` 一致 |
| 出处审计 | `python3 scripts/audit_claims.py --strict --max-weak 242` | 数值判据出处分强/弱；弱出处棘轮基线只降不升；`file`/`none` 必须为 0 |
| 演示数据 | `python3 scripts/gen_demo.py --check` | `demo/data.js` 与故障码参考表一致（19 表 / 494 条） |
| 行为评测 | `python3 evals/run_eval.py` | 42 条用例（grounding + answer 断言） |
| 计算脚本自检 | `python3 skills/*/scripts/*.py --selftest` | 4 个确定性脚本的书内算例断言（`validate.py` 也会执行） |
| 单元测试 | `python3 -m pytest tests -q` | `scripts/lib/mdparse.py` 边界用例 |

CI（`.github/workflows/validate.yml`）在 Ubuntu / macOS / Windows 三平台运行上述全部门禁，另含 shellcheck 与 ruff 静态检查；`evals/run_llm_eval.py` 需 `EVAL_API_KEY`，未设置时自动 skip。

## 4. 版本单一真源与发版流程

`manifest.json` 的 `version` 是版本唯一真源，下列位置由门禁强制与之一致：

- `CHANGELOG.md` 最新 `## [x.y.z] - YYYY-MM-DD` 标题；
- `README.md` / `README.en.md` 安装命令里的固定版本（`.../vX.Y.Z/install.sh`、`--ref vX.Y.Z` / `-Ref vX.Y.Z`）；
- `CITATION.cff` 的 `version`。

发版步骤：

1. 更新 `manifest.json` 的 `version`、`CITATION.cff` 的 `version` 与 `date-released`；
2. 在 `CHANGELOG.md` 顶部写新版条目（`## [x.y.z] - YYYY-MM-DD`）；
3. 把 README×2 安装命令中的版本统一改成新版本；
4. 跑齐第 3 节的全部门禁（本地全绿 + push 后 CI 三平台全绿）；
5. 打 tag `vX.Y.Z`，运行 `bash scripts/make_release_assets.sh`，把 `tar.gz`、`zip`、`SHA256SUMS` 上传到 GitHub Release；
6. 同步 `gh-pages` 落地页（`index.html` 的版本引用与演示页）；
7. 视需要把新 Release 链接补到外部收录渠道。

## 5. 新增技能清单

1. `skills/<name>/SKILL.md`：frontmatter `name` + `description`（中文描述 + `Use when` 英文触发句，≤600 字符），按统一 9 节骨架写（含「## 查询路由」表；「## 查不到时怎么办」由 `shared/lookup-fallback.md` 标记块同步，块外写本技能专属检索渠道）；数值必须给出处或明确标注「以手册为准/经验」；
2. `skills/<name>/references/`：至少一个主题文件（>100 行加 `## 目录`）+ `safety.md`（从 `shared/safety.md` 同步，不手改）；`SKILL.md` 与 references 表格行重复率 ≤25%；
3. `skills/<name>/i18n/SKILL.en.md`：按 `templates/SKILL.en.md.template` 写英文参考译本（含 lookup-fallback 标记块）；
4. 需要计算辅助时加 `skills/<name>/scripts/<name>.py`：纯算术、带 `--selftest`（不用第三方依赖）；
5. `manifest.json` 增加条目（`name` / `path` / `risk`）；高风险技能须在 `SKILL.md` 首屏写明边界；
6. README 技能表（中英各一行）同步；
7. `evals/cases.json` 补**至少 3 条**用例 + `evals/answers/` 参考答案（`scope` 跨技能路由至少 2 条；若改评测规模，README/evals README/CI 的 42 条数字同步）；
8. 跑齐第 3 节门禁。

## 6. 许可

- 内容（`skills/`、`docs/`、`standards/`、`templates/`、`demo/data.js`、`README*`、`DISCLAIMER.md`）：**CC BY-NC-SA 4.0**，见 `LICENSE`；
- 代码（`install.sh`、`install.ps1`、`scripts/`、`tests/`、`evals/*.py`、`.github/workflows/`、`demo/index.html`）：**MIT**，见 `LICENSE-CODE`。
