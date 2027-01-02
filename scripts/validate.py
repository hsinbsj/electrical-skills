#!/usr/bin/env python3
"""electrical-skills 合规验证器。

检查内容：
1. 每个技能目录必须有 SKILL.md 且含合法 YAML frontmatter（name/description 必填）
2. 所有 markdown 文件必须为 UTF-8 且可正常解码
3. references 目录存在且非空
4. 全库敏感信息扫描：私有路径、个人信息、内部标记（可配置白名单）
5. 仓库不含机密关键词
6. 许可口径一致：LICENSE 为 CC BY-NC-SA 4.0 官方全文，各入口不得写回 MIT 现行授权
7. 文档与元数据同步：评测条数/分类分布/manifest.version 与 CHANGELOG 最新版一致
8. 标准时效门禁：技能判据与评测答案不得引用 standards/obsolete-standards.md 中的已废止编号
9. 英文 README 同步：README.en.md 关键口径、互链、评测规模/分类与中英文标准编号、版本引用一致
10. 演示页交互防漂移：精确代码优先排序、快捷键、复制要点锚点完整
11. 英文技能对照防漂移：i18n/SKILL.en.md 与模板、frontmatter、关键口径、标准编号与带单位判据数值逐项一致
12. 规范结构门禁：仓库根不得放 SKILL.md；技能目录顶层只允许一个 SKILL*.md 且必须为 SKILL.md；i18n/ 只放 SKILL.en.md；README 技能表与目录一致
13. 版本单一真源：README 安装命令引用的版本必须等于 manifest.json.version（与 CHANGELOG 最新版一致）
14. 技能框架门禁：统一 9 节骨架（可选节白名单、禁旧标题）、SKILL.md 与 references 表格行重复率 ≤25%、
    >100 行参考文件必有目录且锚点 ≥3、共享检索块标记完整、scripts/*.py --selftest 退出 0、
    description ≤600 且含英文触发句、evals 每技能 ≥3 条且 scope ≥2 条

用法: python3 scripts/validate.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.mdparse import split_frontmatter  # noqa: E402

# Windows 下重定向/管道输出可能是 cp1252/GBK：强制 UTF-8，避免中文与 ✅ 打印崩溃（CI 与本地通用）
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        if sys.stderr is not None and hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# 敏感模式：命中即告警（作为开源仓库不允许出现）
SENSITIVE_PATTERNS = [
    (r"changtao", "作者私有标识"),
    (r"李长涛|长涛", "作者真实姓名"),
    (r"\.workbuddy", "本机私有工具路径"),
    (r"_skillhub", "私有技能元数据"),
    (r"[Cc]:\\\\Users\\\\[^\\\\]+", "本机用户目录路径"),
    (r"sk-[A-Za-z0-9]{20,}", "疑似 API 密钥"),
    (r"password\s*=\s*['\"][^'\"]+['\"]", "疑似密码"),
]

errors, warnings = [], []


def check_frontmatter(path: Path, expected_name: str = "") -> bool:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append(f"{path}: SKILL.md 必须以 YAML frontmatter 开头")
        return False
    # 提取 frontmatter 块（统一用 mdparse.split_frontmatter）
    try:
        fm, _, _ = split_frontmatter(text)
    except ValueError:
        errors.append(f"{path}: frontmatter 未闭合")
        return False
    if fm is None:
        errors.append(f"{path}: SKILL.md 必须以 YAML frontmatter 开头")
        return False
    for field in ("name:", "description:"):
        if not re.search(rf"^{field}", fm, re.M):
            errors.append(f"{path}: 缺少必填字段 {field}")
    # name 与目录名一致性 + kebab-case 规范（Agent Skills 约定）
    nm = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
    if nm:
        name_val = nm.group(1)
        if expected_name and name_val != expected_name:
            errors.append(f"{path}: frontmatter name '{name_val}' 与目录名 '{expected_name}' 不一致")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name_val):
            errors.append(f"{path}: name '{name_val}' 不符合 kebab-case 规范（小写字母/数字/连字符，≤64 字符）")
        elif "--" in name_val or name_val.startswith("-") or name_val.endswith("-"):
            errors.append(f"{path}: name '{name_val}' 不符合规范（禁双连字符、首尾连字符）")
    # description 必须单物理行（多行块标量在部分运行时加载失败）且 ≥120 字符（触发信息量下限）
    dm = re.search(r"^description:\s*(.+)$", fm, re.M)
    if dm:
        desc_val = dm.group(1).strip()
        if desc_val in ("|", ">", "|-", ">-") or desc_val == "":
            errors.append(f"{path}: description 必须为单物理行，禁止 YAML 块标量")
        elif len(desc_val) < 120:
            errors.append(f"{path}: description 仅 {len(desc_val)} 字符，低于 120 字符下限（触发信息不足）")
        elif len(desc_val) > 1024:
            errors.append(f"{path}: description 超过 1024 字符（当前 {len(desc_val)}）")
    return True


def check_unknown_lookup(path: Path, skill_name: str) -> None:
    """每个技能必须包含「查不到时怎么办」小节（本地资料未覆盖时先查官方手册/国标，查不到明说未核实）。"""
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^## 查不到时怎么办\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        errors.append(f"{path}: 缺少「## 查不到时怎么办」小节（检索规则是每个技能的必填项）")
        return
    body = m.group(1)
    for kw in ("未核实", "手册", "出处"):
        if kw not in body:
            errors.append(f"{path}: 「查不到时怎么办」小节缺少关键要求 '{kw}'")


def check_manifest(skill_dirs):
    """校验 manifest.json：技能清单与目录一致；高风险技能首屏须有边界声明（不用于/不得用于/仅用于）。"""
    manifest_path = ROOT / "manifest.json"
    if not manifest_path.exists():
        errors.append("缺少 manifest.json（机器可读技能元数据）")
        return
    try:
        import json

        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errors.append(f"manifest.json 不是合法 JSON: {e}")
        return
    entries = data.get("skills")
    if not isinstance(entries, list) or not entries:
        errors.append("manifest.json 缺少非空的 skills 数组")
        return
    names = []
    for ent in entries:
        nm = ent.get("name")
        risk = ent.get("risk")
        if not nm or not isinstance(nm, str):
            errors.append(f"manifest.json 条目缺少 name: {ent!r}")
            continue
        if risk not in ("high", "standard"):
            errors.append(f"manifest.json 技能 {nm} 的 risk 必须为 high 或 standard（当前 {risk!r}）")
        names.append(nm)
    if len(names) != len(set(names)):
        errors.append("manifest.json 存在重复的技能 name")
    dirs = set(skill_dirs)
    if set(names) != dirs:
        missing = sorted(dirs - set(names))
        extra = sorted(set(names) - dirs)
        if missing:
            errors.append(f"manifest.json 缺少技能: {', '.join(missing)}")
        if extra:
            errors.append(f"manifest.json 多出不存在于 skills/ 的技能: {', '.join(extra)}")
    for ent in entries:
        if ent.get("risk") != "high":
            continue
        nm = ent.get("name")
        skill_md = SKILLS_DIR / nm / "SKILL.md"
        if not skill_md.exists():
            continue
        lines = skill_md.read_text(encoding="utf-8").splitlines()[:30]
        head = "\n".join(lines)
        if not re.search(r"不用于|不得用于|仅用于|只给思路|不替代", head):
            errors.append(
                f"{nm}: 高风险技能须在 SKILL.md 首屏（前 30 行/description）写明边界（不用于/不得用于/仅用于…）"
            )


def check_region_profile_blocks(skill_md: Path) -> None:
    """select-standard 体系标注块必须成对出现且最多 1 对（防止脚本半途失败留下残块）。"""
    text = skill_md.read_text(encoding="utf-8")
    starts = text.count("<!-- region-profile:start -->")
    ends = text.count("<!-- region-profile:end -->")
    if starts != ends:
        errors.append(f"{skill_md}: region-profile 标注块 start/end 不成对（{starts}/{ends}）")
    elif starts > 1:
        errors.append(f"{skill_md}: region-profile 标注块最多允许 1 对（当前 {starts} 对）")
    elif starts == 1:
        si = text.index("<!-- region-profile:start -->")
        ei = text.index("<!-- region-profile:end -->")
        if ei < si:
            errors.append(f"{skill_md}: region-profile 标注块 end 出现在 start 之前")


# 自 v0.14.0 起内容统一 CC BY-NC-SA 4.0（禁止商用）；v0.17.0 起脚本代码另按 MIT（见 LICENSE-CODE）。
# 仅允许在明确的历史版本说明或「代码/LICENSE-CODE」语境中提到 MIT
LICENSE_NOTICE_FILES = ("README.md", "CONTRIBUTING.md", "DISCLAIMER.md", "ROADMAP.md", "demo/index.html")
HISTORY_MIT_CONTEXT = ("v0.13.0 及之前", "取代此前版本", "不受追溯", "不追溯变更")
CODE_MIT_CONTEXT = ("LICENSE-CODE", "脚本代码", "页面代码", "程序代码", "install.", "scripts/", "demo/index.html")
STALE_MIT_PATTERN = re.compile(r"MIT[，,]?\s*(?:见|许可|License|license)|商用自由（MIT）|MIT 可商用")


def _mit_allowed(line: str) -> bool:
    return any(k in line for k in HISTORY_MIT_CONTEXT) or any(k in line for k in CODE_MIT_CONTEXT)


def check_license() -> None:
    """校验许可口径：内容 CC BY-NC-SA 4.0（LICENSE 官方全文）+ 脚本代码 MIT（LICENSE-CODE）双许可。"""
    lic = ROOT / "LICENSE"
    if not lic.exists():
        errors.append("缺少 LICENSE（须为 CC BY-NC-SA 4.0 官方法律文本）")
    else:
        text = lic.read_text(encoding="utf-8")
        norm = " ".join(text.split())
        if "Attribution-NonCommercial-ShareAlike 4.0 International" not in text:
            errors.append("LICENSE 缺少 CC BY-NC-SA 4.0 官方法律文本标题")
        for n in range(1, 9):
            if not re.search(rf"^Section {n} -- ", text, re.MULTILINE):
                errors.append(f"LICENSE 缺少官方法条 Section {n}")
        if "NonCommercial means not primarily intended for or directed towards commercial advantage or monetary compensation" not in norm:
            errors.append("LICENSE 缺少 NonCommercial 官方定义")
        if "须事先取得" not in text:
            errors.append("LICENSE 缺少中文项目声明（商用须事先取得书面授权）")
        if "LICENSE-CODE" not in text:
            errors.append("LICENSE 缺少代码双许可说明（指向 LICENSE-CODE）")
        for lineno, line in enumerate(text.splitlines(), 1):
            if STALE_MIT_PATTERN.search(line) and not _mit_allowed(line):
                errors.append(f"LICENSE:{lineno}: 出现非历史/非代码语境的 MIT 授权口径（内容许可为 CC BY-NC-SA 4.0）")

    code_lic = ROOT / "LICENSE-CODE"
    if not code_lic.exists():
        errors.append("缺少 LICENSE-CODE（脚本代码 MIT 许可全文）")
    else:
        t = code_lic.read_text(encoding="utf-8")
        for needle in ("MIT License", "Permission is hereby granted, free of charge",
                       'THE SOFTWARE IS PROVIDED "AS IS"', "install.sh", "scripts/", "CC BY-NC-SA 4.0"):
            if needle not in t:
                errors.append(f"LICENSE-CODE: 缺少要素「{needle}」")
    for rel in ("README.md", "README.en.md"):
        p = ROOT / rel
        if p.exists() and "LICENSE-CODE" not in p.read_text(encoding="utf-8"):
            errors.append(f"{rel}: 缺少双许可声明（LICENSE-CODE：脚本代码 MIT）")

    for rel in LICENSE_NOTICE_FILES:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"缺少许可口径文件 {rel}")
            continue
        t = p.read_text(encoding="utf-8")
        if "CC BY-NC-SA 4.0" not in t:
            errors.append(f"{rel}: 缺少 CC BY-NC-SA 4.0 许可声明")
            continue
        for lineno, line in enumerate(t.splitlines(), 1):
            if STALE_MIT_PATTERN.search(line) and not _mit_allowed(line):
                errors.append(f"{rel}:{lineno}: 出现非历史/非代码语境的 MIT 授权口径（内容许可为 CC BY-NC-SA 4.0）")


def check_docs_sync() -> None:
    """校验评测条数/类型分布、manifest.version 与 CHANGELOG 最新版在文档间一致，防止发版漂移。"""
    import collections
    import json

    cases_path = ROOT / "evals" / "cases.json"
    if not cases_path.exists():
        errors.append("缺少 evals/cases.json（行为评测用例）")
        return
    try:
        data = json.loads(cases_path.read_text(encoding="utf-8"))
        cases = data["cases"]
    except Exception as e:  # noqa: BLE001
        errors.append(f"evals/cases.json 解析失败: {e}")
        return
    if not isinstance(cases, list) or not cases:
        errors.append("evals/cases.json 缺少非空 cases 数组")
        return
    n = len(cases)
    dist = collections.Counter(c.get("type") for c in cases if isinstance(c, dict))
    types = set(dist)

    def read(rel: str) -> str:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"缺少文档同步校验文件 {rel}")
            return ""
        return p.read_text(encoding="utf-8")

    readme = read("README.md")
    evals_readme = read("evals/README.md")
    contributing = read("CONTRIBUTING.md")
    ci = read(".github/workflows/validate.yml")
    changelog = read("CHANGELOG.md")

    for needle, rel in (
        (f"{n} 条真实电工/电气工程提问", "evals/cases.json"),
        (f"一套 {n} 条用例的", "README.md"),
        (f"{n}/{n} 通过", "README.md"),
        (f"同一批 {n} 条", "README.md"),
        (f"行为评测：{n} 条用例", "README.md"),
        (f"（{n} 条用例）", "CONTRIBUTING.md"),
        (f"把 {n} 条真实电工/电气工程提问", "evals/README.md"),
        (f"用例分布（{n} 条）", "evals/README.md"),
        (f"全部 {n} 条", "evals/README.md"),
        (f"{n} 条是抽样", "evals/README.md"),
        (f"# {n} 条行为评测用例", ".github/workflows/validate.yml"),
    ):
        text = {
            "evals/cases.json": data.get("description", ""),
            "README.md": readme,
            "CONTRIBUTING.md": contributing,
            "evals/README.md": evals_readme,
            ".github/workflows/validate.yml": ci,
        }[rel]
        if needle not in text:
            errors.append(f"{rel}: 评测规模与 cases.json 不同步，缺少「{needle}」（当前 {n} 条）")

    def parse_type_table(text: str, rel: str) -> dict:
        found = {}
        for line in text.splitlines():
            cells = [c.strip() for c in line.split("|")]
            if len(cells) < 4 or not re.fullmatch(r"\d+", cells[2]):
                continue
            head = cells[1].split()[0] if cells[1].split() else ""
            if head in types:
                found[head] = int(cells[2])
        if found != dict(dist):
            errors.append(f"{rel}: 评测分类表与 cases.json 不一致（表中 {found}，实际 {dict(dist)}）")
        return found

    parse_type_table(readme, "README.md")
    parse_type_table(evals_readme, "evals/README.md")

    m = re.search(r"^## \[(\d+\.\d+\.\d+)\] - \d{4}-\d{2}-\d{2}\s*$", changelog, re.M)
    if not m:
        errors.append("CHANGELOG.md 缺少带日期的最新版本标题（## [x.y.z] - YYYY-MM-DD）")
    else:
        try:
            manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
            mv = manifest.get("version")
        except Exception as e:  # noqa: BLE001
            errors.append(f"manifest.json 解析失败: {e}")
            return
        if mv != m.group(1):
            errors.append(f"manifest.json version={mv!r} 与 CHANGELOG 最新版 {m.group(1)!r} 不一致")


def check_readme_en() -> None:
    """校验英文 README 的关键口径、评测/版本同步与中英文标准编号一致性，防止单侧漏改。"""
    import collections
    import json

    en_path = ROOT / "README.en.md"
    cn_path = ROOT / "README.md"
    if not en_path.exists():
        errors.append("缺少 README.en.md（英文 README）")
        return
    if not cn_path.exists():
        errors.append("缺少 README.md（中文 README）")
        return
    en = en_path.read_text(encoding="utf-8")
    cn = cn_path.read_text(encoding="utf-8")

    for needle, rel in (
        ("[English](README.en.md)", "README.md"),
        ("[中文](README.md)", "README.en.md"),
    ):
        if needle not in (cn if rel == "README.md" else en):
            errors.append(f"{rel}: 缺少中英文 README 互链「{needle}」")

    # 关键口径必须逐条存在于英文版，避免机翻或删节改变边界声明
    for phrase in (
        "only organizes reference material and does not give specific engineering conclusions",
        "apply only in mainland China",
        "not item-by-item reviewed by field experts",
        "does not perform cross-system numerical conversion",
        "CC BY-NC-SA 4.0",
        "commercial use is not licensed",
        "what to do when a lookup fails",
    ):
        if phrase not in en:
            errors.append(f"README.en.md: 缺少关键口径「{phrase}」")

    # 评测规模、分类表与版本号同步
    try:
        cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))["cases"]
    except Exception as e:  # noqa: BLE001
        errors.append(f"README.en.md: 读取评测基准失败: {e}")
        return
    n = len(cases)
    dist = collections.Counter(c.get("type") for c in cases if isinstance(c, dict))
    for needle in (f"{n}/{n} passing", f"{n}-case", f"same {n} `question` strings"):
        if needle not in en:
            errors.append(f"README.en.md: 评测规模与 cases.json 不同步，缺少「{needle}」（当前 {n} 条）")
    found = {}
    for line in en.splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 4 or not re.fullmatch(r"\d+", cells[2]):
            continue
        head = cells[1].split()[0] if cells[1].split() else ""
        if head in dist:
            found[head] = int(cells[2])
    if found != dict(dist):
        errors.append(f"README.en.md: 评测分类表与 cases.json 不一致（表中 {found}，实际 {dict(dist)}）")

    ver_re = re.compile(r"\bv\d+\.\d+\.\d+\b")
    cn_ver, en_ver = set(ver_re.findall(cn)), set(ver_re.findall(en))
    if cn_ver != en_ver:
        errors.append(
            f"README.en.md: 版本引用与中文版不一致（仅中文 {sorted(cn_ver - en_ver)}，仅英文 {sorted(en_ver - cn_ver)}）"
        )

    # 12 个技能名与标准编号集合双向一致（只拦单侧漏改，不校验数值）
    skill_names = sorted(d.name for d in SKILLS_DIR.iterdir() if d.is_dir())
    missing_skills = [name for name in skill_names if f"`{name}`" not in en]
    if missing_skills:
        errors.append(f"README.en.md: 缺少技能条目 {missing_skills}")
    std_re = re.compile(r"(?:GB(?:/T)?|IEC|EN|BS|NFPA|DL/T)\s*\d+(?:\.\d+)*(?:-\d{4})?(?::\d{4})?")
    cn_std = {s.strip() for s in std_re.findall(cn)}
    en_std = {s.strip() for s in std_re.findall(en)}
    if cn_std != en_std:
        errors.append(
            f"README.en.md: 标准编号与中文版不一致（仅中文 {sorted(cn_std - en_std)}，仅英文 {sorted(en_std - cn_std)}）"
        )


def check_demo_ux() -> None:
    """校验演示页三项检索体验锚点存在，防止后续改动误删（数据一致性由 gen_demo.py --check 负责）。"""
    p = ROOT / "demo" / "index.html"
    if not p.exists():
        errors.append("缺少 demo/index.html")
        return
    s = p.read_text(encoding="utf-8")
    for needle in (
        "function rankEntry(",
        "function noteText(",
        "function copyText(",
        'class="copy-note" data-idx="',
        'ev.key === "/"',
        'ev.key === "Escape"',
        'ev.target.closest(".copy-note")',
    ):
        if needle not in s:
            errors.append(f"demo/index.html: 缺少检索体验锚点「{needle}」")


EN_STD_RE = re.compile(
    r"(?:GB/T|GB|DL/T|JGJ|AQ|IEC|EN|ISO|OSHA|TIA/EIA|NFPA)\s*\d+(?:\.\d+)*(?:[-—–]\d{4})?(?::\d{4})?"
)
EN_UNIT_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*(mA|mm²|mm|kW|kVA|kvar|W/m²|W|kV|V|lx|MΩ|kΩ·m|kΩ|Ω|µA|μA|℃|°C|kA|µs|μs|MPa|r/min|dB|N|h|s|m)(?![A-Za-z])"
)
EN_HEADING_RE = re.compile(r"^#{2,4}\s+.+$", re.M)


def en_unit_tokens(text: str):
    """提取带单位的判据数值（忽略千分位逗号、比较符与标准编号），用于中英判据一致性校验。"""
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text)
    text = re.sub(r"(\d+(?:\.\d+)?)\s*万小时", lambda m: str(int(float(m.group(1)) * 10000)) + "h", text)
    from collections import Counter
    return Counter(f"{m.group(1)}{m.group(2)}" for m in EN_UNIT_RE.finditer(text))


def check_skill_en() -> None:
    """校验英文技能模板与 12 份 i18n/SKILL.en.md 的 frontmatter、口径、标准号与判据数值同中文版一致。"""
    tpl = ROOT / "templates" / "SKILL.en.md.template"
    if not tpl.exists():
        errors.append("缺少 templates/SKILL.en.md.template（英文技能模板）")
    else:
        tpl_text = tpl.read_text(encoding="utf-8")
        for needle in ("name: <skill-name>", "description:", "English reference translation",
                       "When information is unavailable", "Rules for maintaining English skill files"):
            if needle not in tpl_text:
                errors.append(f"templates/SKILL.en.md.template: 缺少模板要素「{needle}」")

    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        name = skill_dir.name
        cn_path, en_path = skill_dir / "SKILL.md", skill_dir / "i18n" / "SKILL.en.md"
        if not cn_path.exists():
            continue
        if not en_path.exists():
            errors.append(f"{name}: 缺少 i18n/SKILL.en.md（英文对照译本）")
            continue
        check_frontmatter(en_path, name)
        cn_text, en_text = cn_path.read_text(encoding="utf-8"), en_path.read_text(encoding="utf-8")
        cn = cn_text
        en = en_text
        # 正文一致性只比 Markdown 正文（frontmatter 的 description 允许中英并列触发词，不参与判据数值比对）
        _cn_fm, _, cn_body = split_frontmatter(cn_text)
        _en_fm, _, en_body = split_frontmatter(en_text)
        for needle in (
            "**Disclaimer**", "does not constitute a specific engineering conclusion",
            "**English reference translation**", "region-profile",
            "## When information is unavailable", '"unverified"',
            "Safety red lines are unaffected", "## References",
        ):
            if needle not in en:
                errors.append(f"{name}/i18n/SKILL.en.md: 缺少关键口径「{needle}」")
        if len(EN_HEADING_RE.findall(cn_body)) != len(EN_HEADING_RE.findall(en_body)):
            errors.append(f"{name}/i18n/SKILL.en.md: 小节数与中文 SKILL.md 不一致")
        cn_std = sorted(x.strip() for x in EN_STD_RE.findall(cn_body))
        en_std = sorted(x.strip() for x in EN_STD_RE.findall(en_body))
        if cn_std != en_std:
            errors.append(f"{name}/i18n/SKILL.en.md: 标准编号与中文版不一致（仅中文 {sorted(set(cn_std) - set(en_std))}，仅英文 {sorted(set(en_std) - set(cn_std))}）")
        cn_units, en_units = en_unit_tokens(cn_body), en_unit_tokens(en_body)
        if cn_units != en_units:
            errors.append(f"{name}/i18n/SKILL.en.md: 带单位判据数值与中文版不一致（仅中文 {sorted((cn_units - en_units).elements())}，仅英文 {sorted((en_units - cn_units).elements())}）")


STD_CODE_RE = re.compile(r"^[A-Z]{2,}(?:/[A-Z]+)?\s*\d[\d.]*\s*[-—–]\s*\d{4}$")


def check_obsolete_standards() -> None:
    """扫描技能判据与评测答案，命中 standards/obsolete-standards.md 中的已废止标准号即报错。"""
    table = ROOT / "standards" / "obsolete-standards.md"
    if not table.exists():
        errors.append("缺少 standards/obsolete-standards.md（已废止标准清单）")
        return
    mapping = {}
    for lineno, line in enumerate(table.read_text(encoding="utf-8").splitlines(), 1):
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 4 or not STD_CODE_RE.fullmatch(cells[1]) or not STD_CODE_RE.fullmatch(cells[2]):
            continue
        old, new = cells[1], cells[2]
        if old in mapping:
            errors.append(f"standards/obsolete-standards.md:{lineno}: 重复条目 {old}")
        mapping[old] = new
    if not mapping:
        errors.append("standards/obsolete-standards.md 未解析到任何已废止标准条目")
        return

    patterns = []
    for old, new in mapping.items():
        m = re.fullmatch(r"(.+?)\s*[-—–]\s*(\d{4})", old)
        if not m:
            continue
        rx = re.compile(
            r"(?<![A-Za-z0-9])" + re.escape(m.group(1)).replace(r"\ ", r"\s*")
            + r"\s*[-—–]\s*" + m.group(2) + r"(?![0-9])",
            re.I,
        )
        patterns.append((old, new, rx))

    targets = [ROOT / p for p in ("docs/routing.md", "README.md", "DISCLAIMER.md", "CONTRIBUTING.md", "ROADMAP.md")]
    targets += sorted((SKILLS_DIR).rglob("*.md"))
    targets += sorted((ROOT / "evals" / "answers").glob("*.md"))
    targets.append(ROOT / "evals" / "cases.json")
    targets += sorted((ROOT / "demo").glob("*.js"))
    targets += sorted((ROOT / "demo").glob("*.html"))

    # 允许「已废止/代替」的沿革说明（如「GB/T 3883.203-2025 代替 GB/T 3883.3-2007」），
    # 只拦把旧编号当作现行依据的引用；以命中位置前后 40 字的窗口判定语境。
    history_context = ("代替", "已废止", "废止于", "被替")

    for path in targets:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), 1):
            for old, new, rx in patterns:
                m = rx.search(line)
                if not m:
                    continue
                window = line[max(0, m.start() - 40): min(len(line), m.end() + 40)]
                if any(k in window for k in history_context):
                    continue
                errors.append(
                    f"{path.relative_to(ROOT)}:{lineno}: 引用已废止标准 {old}（现行替代：{new}），"
                    "见 standards/obsolete-standards.md；须先核对现行版条款与判据数值再改"
                )

    # 交叉校验：cross-reference.md 若提及表内旧编号，必须处于「已废止/代替」说明语境
    xref = ROOT / "standards" / "cross-reference.md"
    if xref.exists():
        for lineno, line in enumerate(xref.read_text(encoding="utf-8").splitlines(), 1):
            for old, new, rx in patterns:
                if rx.search(line) and not any(k in line for k in ("废止", "代替", "被替")):
                    errors.append(
                        f"standards/cross-reference.md:{lineno}: 提及已废止编号 {old} 但未注明废止/代替关系"
                    )


def check_structure(skill_dirs):
    """规范结构门禁（对齐 agentskills.io 约定）：根目录/技能顶层不得有多余 SKILL*.md，catalog 与目录一致。"""
    if (ROOT / "SKILL.md").exists():
        errors.append(
            "仓库根不得放 SKILL.md（Agent Skills 规范：一个技能一个目录，入口只在 skills/<name>/SKILL.md；"
            "仓库路由表见 docs/routing.md）"
        )
    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        top = sorted(p.name for p in skill_dir.glob("SKILL*.md"))
        if top != ["SKILL.md"]:
            errors.append(
                f"{skill_dir.name}: 技能目录顶层只允许一个 SKILL*.md 且必须为 SKILL.md（当前 {top}；英文译本放 i18n/SKILL.en.md）"
            )
        i18n_dir = skill_dir / "i18n"
        if i18n_dir.exists():
            extra = sorted(p.name for p in i18n_dir.iterdir() if p.name != "SKILL.en.md")
            if extra:
                errors.append(f"{skill_dir.name}/i18n: 只允许 SKILL.en.md（发现 {extra}）")

    def catalog(heading, rel):
        p = ROOT / rel
        if not p.exists():
            return None
        text = p.read_text(encoding="utf-8")
        m = re.search(rf"^## {re.escape(heading)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not m:
            errors.append(f"{rel}: 缺少「## {heading}」技能表小节")
            return None
        found = []
        for line in m.group(1).splitlines():
            s = line.strip()
            if not s.startswith("|"):
                continue
            cell = s.split("|")[1].strip().strip("`")
            if re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", cell) and cell not in ("skill", "skills"):
                found.append(cell)
        if len(found) != len(set(found)):
            errors.append(f"{rel}: 「## {heading}」技能表存在重复技能名")
        if set(found) != set(skill_dirs):
            missing = sorted(set(skill_dirs) - set(found))
            extra = sorted(set(found) - set(skill_dirs))
            errors.append(f"{rel}: 「## {heading}」技能表与 skills/ 目录不一致（缺 {missing}，多 {extra}）")
        return found

    catalog("技能列表", "README.md")
    catalog("Skills", "README.en.md")


INSTALL_URL_RE = re.compile(r"raw\.githubusercontent\.com/hsinbsj/electrical-skills/(v\d+\.\d+\.\d+)/install\.(?:sh|ps1)")
INSTALL_CLI_RE = re.compile(r"(?:--ref|--Ref|-Ref)\s+(v\d+\.\d+\.\d+)")


def check_version_consistency():
    """版本单一真源：README 安装命令引用的版本必须等于 manifest.json.version。"""
    import json

    try:
        mv = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8")).get("version")
    except Exception as e:  # noqa: BLE001
        errors.append(f"manifest.json 解析失败: {e}")
        return
    if not mv:
        errors.append("manifest.json 缺少 version")
        return
    want = f"v{mv}"
    for rel in ("README.md", "README.en.md"):
        p = ROOT / rel
        if not p.exists():
            errors.append(f"缺少 {rel}")
            continue
        text = p.read_text(encoding="utf-8")
        refs = {m.group(1) for m in INSTALL_URL_RE.finditer(text)}
        refs |= {m.group(1) for m in INSTALL_CLI_RE.finditer(text)}
        if not refs:
            errors.append(f"{rel}: 安装命令未引用固定发布版本（应形如 .../electrical-skills/{want}/install.sh | bash -s -- --ref {want}）")
        stale = sorted(r for r in refs if r != want)
        if stale:
            errors.append(f"{rel}: 安装命令引用的版本 {stale} 与 manifest.json version={want} 不一致")

    cff = ROOT / "CITATION.cff"
    if cff.exists():
        cm = re.search(r"^version:\s*(\S+)\s*$", cff.read_text(encoding="utf-8"), re.M)
        if not cm or cm.group(1) != str(mv):
            errors.append(
                f"CITATION.cff: version 与 manifest.json version={mv} 不一致"
                f"（当前 {cm.group(1) if cm else '缺失'}）"
            )


# ── 技能框架门禁（对齐 agentskills.io 三级披露与同类仓库惯例）────────────────
REQUIRED_H2 = [
    "目的", "核心原则", "何时不用", "查询路由", "查不到时怎么办",
    "工作流程", "关键判据", "输出格式", "参考资料",
]
OPTIONAL_H2 = {"常见误区校准", "报警五分类", "调参计算", "品牌故障码总览"}
BANNED_H2 = [
    "关键判据速查", "关键判据汇总", "几个最容易搞错的点（先校准认知）",
    "报警五分类（一切排查从这里开始）", "品牌故障码总览（15 品牌）", "通用判据 / 技巧",
]
SHARED_START = "<!-- shared:lookup-fallback:start -->"
SHARED_END = "<!-- shared:lookup-fallback:end -->"
MAX_TABLE_OVERLAP = 0.25
DESC_MAX = 600


def _h2_titles(text: str):
    titles, in_code = [], False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code and line.startswith("## "):
            titles.append(line[3:].strip())
    return titles


def _table_rows(text: str):
    rows = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") and not re.fullmatch(r"\|[\s:|-]+\|", s):
            rows.append(re.sub(r"\s+", " ", s))
    return rows


def check_skill_framework(skill_names) -> None:
    """技能层面框架门禁：统一骨架、去重、references 目录、共享块、脚本自检、description 长度。"""
    import subprocess

    for name in skill_names:
        skill_dir = SKILLS_DIR / name
        cn_path = skill_dir / "SKILL.md"
        if not cn_path.exists():
            continue
        cn_text = cn_path.read_text(encoding="utf-8")

        # G1 统一骨架：9 个必有小节按序齐全；可选节限白名单；旧标题禁止回潮
        titles = _h2_titles(cn_text)
        for bad in BANNED_H2:
            if bad in titles:
                errors.append(f"{name}/SKILL.md: 出现已废弃的小节标题「## {bad}」（统一骨架禁用旧标题）")
        unknown = [t for t in titles if t not in REQUIRED_H2 and t not in OPTIONAL_H2]
        if unknown:
            errors.append(f"{name}/SKILL.md: 小节不在统一骨架/可选节白名单内：{unknown}")
        core = [t for t in titles if t in REQUIRED_H2]
        if core != REQUIRED_H2:
            missing = [t for t in REQUIRED_H2 if t not in core]
            errors.append(
                f"{name}/SKILL.md: 必有小节缺失或顺序不符（缺 {missing}；实际顺序 {core}）"
            )

        # G2 去重：SKILL.md 表格行与 references 表格行重叠率 ≤25%
        cn_rows = set(_table_rows(cn_text))
        ref_rows = set()
        refs_dir = skill_dir / "references"
        if refs_dir.exists():
            for rf in sorted(refs_dir.glob("*.md")):
                ref_rows |= set(_table_rows(rf.read_text(encoding="utf-8")))
        if cn_rows:
            overlap = cn_rows & ref_rows
            ratio = len(overlap) / len(cn_rows)
            if ratio > MAX_TABLE_OVERLAP:
                errors.append(
                    f"{name}/SKILL.md: 与 references 的表格行重复率 {ratio:.0%} 超过 {MAX_TABLE_OVERLAP:.0%}"
                    f"（{len(overlap)}/{len(cn_rows)} 行，细节只应留在 references）"
                )

        # G3 references 目录：>100 行的主题参考文件必有「## 目录」且锚点 ≥3；不做目录的短文件不强制
        if refs_dir.exists():
            for rf in sorted(refs_dir.glob("*.md")):
                rtext = rf.read_text(encoding="utf-8")
                n_lines = len(rtext.splitlines())
                anchors = len(re.findall(r"\]\(#[^)]+\)", rtext))
                has_toc = "目录" in _h2_titles(rtext)[:1]
                if n_lines > 100 and not has_toc:
                    errors.append(f"{rf.relative_to(ROOT)}: {n_lines} 行但缺少「## 目录」（>100 行的参考文件必须有目录）")
                if has_toc and anchors < 3:
                    errors.append(f"{rf.relative_to(ROOT)}: 目录锚点仅 {anchors} 个（应 ≥3，且目录应为首个 ## 小节）")
                if has_toc and _h2_titles(rtext)[0:1] != ["目录"]:
                    errors.append(f"{rf.relative_to(ROOT)}: 「## 目录」必须是第一个 ## 小节")

        # G4 查不到时怎么办：共享块标记完整存在（内容一致性由 scripts/sync_shared.py --check 负责）
        for rel, txt in (("SKILL.md", cn_text), ("i18n/SKILL.en.md", None)):
            if txt is None:
                ep = skill_dir / rel
                if not ep.exists():
                    continue
                txt = ep.read_text(encoding="utf-8")
            if SHARED_START not in txt or SHARED_END not in txt or txt.index(SHARED_START) > txt.index(SHARED_END):
                errors.append(f"{name}/{rel}: 缺少共享检索块标记（{SHARED_START} … {SHARED_END}）")

        # G7 description：≤600 字符且含英文触发句（完整英文描述留在 i18n/SKILL.en.md）
        m = re.search(r"^description:\s*(.+)$", cn_text, re.M)
        if m:
            desc = m.group(1).strip()
            if len(desc) > DESC_MAX:
                errors.append(f"{name}/SKILL.md: description 超长（{len(desc)} > {DESC_MAX} 字符）")
            if "Use when" not in desc:
                errors.append(f"{name}/SKILL.md: description 缺少英文触发句（Use when ...）")

    # G5 scripts/ 确定性脚本：每个 skills/*/scripts/*.py 的 --selftest 必须退出 0
    for py in sorted(SKILLS_DIR.glob("*/scripts/*.py")):
        try:
            r = subprocess.run(
                [sys.executable, str(py), "--selftest"],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60,
            )
        except Exception as e:  # noqa: BLE001
            errors.append(f"{py.relative_to(ROOT)}: --selftest 运行失败（{e}）")
            continue
        if r.returncode != 0:
            tail = (r.stderr or r.stdout or "").strip().splitlines()[-1:] or [""]
            errors.append(f"{py.relative_to(ROOT)}: --selftest 退出码 {r.returncode}（{tail[0][:160]}）")


def check_eval_coverage(skill_names) -> None:
    """G6 评测覆盖：每个技能 ≥3 条、跨技能路由 scope ≥2 条。"""
    import collections
    import json

    cases_path = ROOT / "evals" / "cases.json"
    if not cases_path.exists():
        return
    try:
        cases = json.loads(cases_path.read_text(encoding="utf-8"))["cases"]
    except Exception:  # noqa: BLE001
        return
    per = collections.Counter(c.get("skill") for c in cases if isinstance(c, dict))
    for name in skill_names:
        if per.get(name, 0) < 3:
            errors.append(f"evals/cases.json: 技能 {name} 仅 {per.get(name, 0)} 条用例（每技能至少 3 条）")
    scope_n = sum(1 for c in cases if isinstance(c, dict) and c.get("type") == "scope")
    if scope_n < 2:
        errors.append(f"evals/cases.json: 跨技能路由 scope 用例仅 {scope_n} 条（至少 2 条）")


def validate():
    if not SKILLS_DIR.exists():
        errors.append(f"缺少技能目录: {SKILLS_DIR}")
        return
    skill_names = []
    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_name = skill_dir.name
        skill_names.append(skill_name)
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{skill_name}: 缺少 SKILL.md")
            continue
        check_frontmatter(skill_md, skill_name)
        check_unknown_lookup(skill_md, skill_name)
        check_region_profile_blocks(skill_md)
        # references 非空
        refs = skill_dir / "references"
        if not refs.exists() or not any(refs.iterdir()):
            warnings.append(f"{skill_name}: references 目录为空或不存在")

    check_manifest(skill_names)
    check_structure(skill_names)
    check_version_consistency()
    check_license()
    check_docs_sync()
    check_readme_en()
    check_demo_ux()
    check_skill_en()
    check_obsolete_standards()
    check_skill_framework(skill_names)
    check_eval_coverage(skill_names)

    # 全库扫描（覆盖 markdown/脚本/配置；排除验证器与批注工具自身——它们的源码必然包含敏感模式定义文本）
    SKIP_SELF = {"validate.py"}
    scanned = 0
    for f in sorted(ROOT.rglob("*")):
        if ".git" in f.parts or not f.is_file():
            continue
        if f.suffix.lower() not in (".md", ".py", ".sh", ".ps1", ".yml", ".yaml", ".html", ".js", ".gitignore") and f.name != ".gitignore":
            continue
        if f.name in SKIP_SELF:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{f}: 非 UTF-8 编码")
            continue
        scanned += 1
        for pattern, desc in SENSITIVE_PATTERNS:
            m = re.search(pattern, text)
            if m:
                # 只报位置与模式类别，不回显命中的原文（避免真实密钥等敏感串进入公开的 CI 日志）
                errors.append(f"{f}: 命中敏感模式 [{desc}] 位置 {m.start()}")

    # 输出
    for w in warnings:
        print(f"  ⚠️  {w}")
    if errors:
        for e in errors:
            print(f"  ❌  {e}")
        print(f"\n共 {len(errors)} 个错误，{len(warnings)} 个警告 — 验证失败（扫描 {scanned} 个文件）")
        sys.exit(1)
    if warnings:
        # 运营门禁要求 0 错误 0 警告：存在警告同样判失败
        print(f"\n共 {len(warnings)} 个警告 — 验证失败（要求 0 警告，扫描 {scanned} 个文件）")
        sys.exit(1)
    print(f"✅ 合规验证通过：{len([d for d in SKILLS_DIR.iterdir() if d.is_dir()])} 个技能，0 错误，0 警告（扫描 {scanned} 个文件）")
    sys.exit(0)


if __name__ == "__main__":
    validate()