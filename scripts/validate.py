#!/usr/bin/env python3
"""electrical-skills 合规验证器。

检查内容：
1. 每个技能目录必须有 SKILL.md 且含合法 YAML frontmatter（name/description 必填）
2. 所有 markdown 文件必须为 UTF-8 且可正常解码
3. references 目录存在且非空
4. 全库敏感信息扫描：私有路径、个人信息、内部标记（可配置白名单）
5. 仓库不含机密关键词
6. 许可口径一致：LICENSE 为 CC BY-NC-SA 4.0 官方全文，各入口不得写回 MIT 现行授权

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


# 自 v0.14.0 起统一 CC BY-NC-SA 4.0（禁止商用）；仅允许在明确的历史版本说明语境中提到旧 MIT 许可
LICENSE_NOTICE_FILES = ("README.md", "CONTRIBUTING.md", "DISCLAIMER.md", "ROADMAP.md", "demo/index.html")
HISTORY_MIT_CONTEXT = ("v0.13.0 及之前", "取代此前版本", "不受追溯", "不追溯变更")
STALE_MIT_PATTERN = re.compile(r"MIT[，,]?\s*(?:见|许可|License|license)|商用自由（MIT）|MIT 可商用")


def check_license() -> None:
    """校验许可口径：LICENSE 官方条款完整，且各入口不得把现行许可写回 MIT。"""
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
        for lineno, line in enumerate(text.splitlines(), 1):
            if STALE_MIT_PATTERN.search(line) and not any(k in line for k in HISTORY_MIT_CONTEXT):
                errors.append(f"LICENSE:{lineno}: 出现非历史语境的 MIT 授权口径（现行许可为 CC BY-NC-SA 4.0）")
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
            if STALE_MIT_PATTERN.search(line) and not any(k in line for k in HISTORY_MIT_CONTEXT):
                errors.append(f"{rel}:{lineno}: 出现非历史语境的 MIT 授权口径（现行许可为 CC BY-NC-SA 4.0）")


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
    check_license()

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